#!/usr/bin/env bash
# Encrypt one URL for fetch/ grab/ request files (tools/secure.py) and retry until the
# ciphertext holds no brand string: the brand clean filter would otherwise rewrite it
# on commit and the runner could not decrypt it (bug found 25.12.2026).
set -euo pipefail
cd "$(dirname "$0")/.."
BR=""
[ -f .vault/brand.json ] && BR=$(python3 -c "import json;print('|'.join(sorted({p[0] for p in json.load(open('.vault/brand.json'))['pairs']},key=len,reverse=True)))")
for i in $(seq 1 200); do
  out=$(python3 tools/secure.py "$1" | tail -1)
  case "$out" in *ERROR*) echo "$out" >&2; exit 1;; esac
  if [ -z "$BR" ] || ! printf '%s' "$out" | grep -qE "$BR"; then printf '%s\n' "$out"; exit 0; fi
done
echo "enc.sh: no brand-free ciphertext after 200 tries" >&2; exit 1
