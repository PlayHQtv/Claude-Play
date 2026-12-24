#!/bin/bash
# vault.sh – private files live encrypted in vault/ (AES-256-CBC, pbkdf2 200k), never as plain text in git.
#   unlock [--archive]  fresh clone/runner: get the key, unpack the core vault (+ archive), enable the name filter, re-checkout
#   pack                after changing private files: re-encrypt the core vault if (and only if) its content changed
#   pack-archive        one-time: encrypt the static archive (old renders/media)
#   status              show what is private and whether the vault is current
#   keycheck            both key copies (draft releases grab-private + keys-backup) present and valid
# Key: random 32 bytes in .vault/key (local, gitignored). In git only as vault/key.enc (RSA-OAEP with fx/pubkey.pem);
# the matching private key is an asset of the draft release (not public).
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"
CORE=(templates/meta-carousel/data templates/tip-carousel/data docs TOOLS.md brand templates/meta-carousel/assets/logo.png .vault/brand.json)
ARCH=(templates/meta-carousel/out media templates/video-frame/out)
K=.vault/key; mkdir -p .vault vault; chmod 700 .vault
R_GH=${__BRx09___REPO:-}; [ -n "$R_GH" ] || R_GH=$(git remote get-url github 2>/dev/null || git remote get-url origin) && R_GH=$(echo "$R_GH" | sed -E 's|.*github\.com/||; s|\.git$||')
tarc(){ local out=$1; shift; local ex=(); for p in "$@"; do [ -e "$p" ] && ex+=("$p"); done
  tar --sort=name --mtime=@0 --owner=0 --group=0 --numeric-owner --exclude=__pycache__ -cf "$out" "${ex[@]}"; }
mac(){ openssl dgst -sha256 -hmac "$(od -An -tx1 $K | tr -d " \n")" "$1" | awk '{print $NF}'; }
enc(){ openssl enc -aes-256-cbc -pbkdf2 -iter 200000 -salt -pass file:$K -in "$1" -out "$2"; }
dec(){ openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -pass file:$K -in "$1" -out "$2"; }
getkey(){
  [ -s $K ] && return 0
  [ -f vault/key.enc ] || { echo "VAULT: no vault/key.enc"; exit 1; }
  local d; d=$(mktemp -d); chmod 700 $d
  if [ -n "$GITHUB_ACTIONS" ]; then gh release download grab-private -p fx_key_v2.pem -D $d --clobber
  else id=$(gh api "repos/$R_GH/releases" -q '[.[]|.assets[]|select(.name=="fx_key_v2.pem")][0].id')
       gh api "repos/$R_GH/releases/assets/$id" -H 'Accept: application/octet-stream' > $d/fx_key_v2.pem; fi
  openssl pkeyutl -decrypt -inkey $d/fx_key_v2.pem -pkeyopt rsa_padding_mode:oaep -in vault/key.enc -out $K
  chmod 600 $K; shred -u $d/fx_key_v2.pem 2>/dev/null || rm -f $d/fx_key_v2.pem; rm -rf $d
}
filter_on(){
  git config filter.brand.clean "python3 bin/brandfilter.py clean"
  git config filter.brand.smudge "python3 bin/brandfilter.py smudge"
  git config filter.brand.required true
}
case "$1" in
  init)   # one-time: new key
    [ -s $K ] && { echo "VAULT: key exists"; exit 1; }
    head -c 32 /dev/urandom > $K; chmod 600 $K
    openssl pkeyutl -encrypt -pubin -inkey fx/pubkey.pem -pkeyopt rsa_padding_mode:oaep -in $K -out vault/key.enc
    echo "VAULT: new key, vault/key.enc written" ;;
  pack)
    getkey; t=$(mktemp); tarc $t "${CORE[@]}"; m=$(mac $t)
    if [ -f vault/core.mac ] && [ "$(cat vault/core.mac)" = "$m" ]; then echo "VAULT: core unchanged"
    else gzip -9n < $t > $t.gz; enc $t.gz vault/core.tgz.enc; echo "$m" > vault/core.mac; echo "VAULT: core re-encrypted ($(stat -c%s vault/core.tgz.enc) bytes)"; fi
    rm -f $t $t.gz ;;
  pack-archive)
    getkey; t=$(mktemp); tarc $t "${ARCH[@]}"; enc $t vault/archive.tar.enc; mac $t > vault/archive.mac; rm -f $t
    echo "VAULT: archive encrypted ($(stat -c%s vault/archive.tar.enc) bytes)" ;;
  unlock)
    getkey; t=$(mktemp)
    dec vault/core.tgz.enc $t.gz && gunzip -c $t.gz > $t
    [ "$(mac $t)" = "$(cat vault/core.mac)" ] || { echo "VAULT ERROR: core MAC mismatch"; exit 1; }
    tar -xf $t; rm -f $t $t.gz
    if [ "$2" = --archive ] && [ -f vault/archive.tar.enc ]; then
      dec vault/archive.tar.enc $t; [ "$(mac $t)" = "$(cat vault/archive.mac)" ] || { echo "VAULT ERROR: archive MAC"; exit 1; }
      tar -xf $t; rm -f $t; fi
    filter_on
    # apply the names to the checked-out files in place (no index tricks), then refresh the index
    git ls-files -z | xargs -0 git check-attr filter -- | awk -F': ' '$3=="brand"{print $1}' | while IFS= read -r f; do
      [ -f "$f" ] || continue; python3 bin/brandfilter.py smudge < "$f" > "$f.vtmp" && cat "$f.vtmp" > "$f" && rm -f "$f.vtmp"; done
    git update-index -q --refresh >/dev/null || true
    n=$(git diff --name-only | wc -l); [ "$n" = 0 ] || { echo "VAULT WARNING: $n tracked files differ after unlock"; git diff --name-only | head -5; }
    echo "VAULT: unlocked" ;;
  keycheck)   # both key copies exist, match fx/pubkey.pem and open vault/key.enc
    want=$(openssl pkey -pubin -in fx/pubkey.pem -outform DER | sha256sum | cut -c1-64); ok=0
    for rel in grab-private keys-backup; do d=$(mktemp -d); chmod 700 $d
      id=$(gh api "repos/$R_GH/releases" -q "[.[]|select(.name==\"$rel\")|.assets[]|select(.name==\"fx_key_v2.pem\")][0].id")
      if [ -n "$id" ] && [ "$id" != null ]; then gh api "repos/$R_GH/releases/assets/$id" -H 'Accept: application/octet-stream' > $d/k.pem
        got=$(openssl pkey -in $d/k.pem -pubout -outform DER 2>/dev/null | sha256sum | cut -c1-64)
        if [ "$got" = "$want" ] && openssl pkeyutl -decrypt -inkey $d/k.pem -pkeyopt rsa_padding_mode:oaep -in vault/key.enc -out $d/v 2>/dev/null; then echo "KEY OK: $rel"; ok=$((ok+1)); else echo "KEY BAD: $rel"; fi
      else echo "KEY MISSING: $rel"; fi; shred -u $d/* 2>/dev/null; rm -rf $d; done
    [ $ok = 2 ] && echo "KEYCHECK OK (2 copies)" || { echo "KEYCHECK WARNING: only $ok copy/copies - push keybackup/request.txt to restore the backup copy"; exit 1; } ;;
  status)
    t=$(mktemp); getkey; tarc $t "${CORE[@]}"
    [ "$(mac $t)" = "$(cat vault/core.mac 2>/dev/null)" ] && echo "VAULT: core current" || echo "VAULT: core CHANGED -> run: bin/vault.sh pack"
    rm -f $t; git config filter.brand.clean >/dev/null && echo "filter: on" || echo "filter: OFF -> run: bin/vault.sh unlock" ;;
  *) sed -n 2,8p "$0"; exit 1 ;;
esac
