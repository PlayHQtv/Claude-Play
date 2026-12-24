#!/bin/bash
# leakscan.sh [--history]  ->  gitleaks gate before every commit/push (exit 1 = leak, do NOT commit/push)
#   default    scans the STAGED changes + the identity of every commit not yet on github/brand-assets
#   --history  scans the complete git history of all branches
# Rules: .gitleaks.toml (generic, no private values) + one private rule from $__BRx09___LEAK (regex, lives only in /tmp/__BRx10__.env)
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"
V=8.30.1; E=${__BRx09___EXT:-/tmp/ext}; G=$E/bin/gitleaks; mkdir -p "$E/bin"
if [ ! -x "$G" ] || [ "$("$G" version)" != "$V" ]; then
  d=$(mktemp -d); u=https://github.com/gitleaks/gitleaks/releases/download/v$V
  curl -sSfL -o $d/g.tgz $u/gitleaks_${V}_linux_x64.tar.gz && curl -sSfL -o $d/s.txt $u/gitleaks_${V}_checksums.txt
  (cd $d && grep linux_x64.tar.gz s.txt | awk '{print $1"  g.tgz"}' | sha256sum -c --quiet) || { echo "LEAKSCAN ERROR: gitleaks checksum"; exit 1; }
  tar xzf $d/g.tgz -C $d gitleaks && mv $d/gitleaks "$G" && rm -rf $d
fi
[ -n "$__BRx09___LEAK" ] || { [ -f /tmp/__BRx10__.env ] && set -a && . /tmp/__BRx10__.env && set +a; }
# no __BRx09___LEAK (fresh session): build the private rule from the account values in /tmp/__BRx10__.env; the generic rules
# (any e-mail address, cloud delivery URLs, API keys) still run. Add __BRx09___LEAK=<leak grep pattern> to /tmp/__BRx10__.env for the full set.
if [ -z "$__BRx09___LEAK" ]; then
  __BRx09___LEAK=$(printf '%s\n' "$__BRx09___CLOUD" "$__BRx09___KEY" | grep -v '^$' | sed 's/[][\.^$*+?(){}|/]/\\&/g' | paste -sd'|')
  echo "LEAKSCAN NOTE: __BRx09___LEAK not set - private rule from account values only"
  [ -n "$__BRx09___LEAK" ] || __BRx09___LEAK='a^'   # nothing private known: rule that never matches
fi
C=$(mktemp /tmp/gl_XXXX.toml); chmod 600 $C; trap 'rm -f $C' EXIT
printf "[extend]\npath = \"%s/.gitleaks.toml\"\n[[rules]]\nid = \"private\"\ndescription = \"private account values\"\nregex = '''(?i)(%s)'''\n" "$ROOT" "$__BRx09___LEAK" > $C
bad=0
if [ "$1" = --history ]; then
  "$G" git . -c $C --no-banner --redact -l warn --log-opts="--all" || bad=1
  ids=$(git log --all --format='%ae%n%ce')
else
  "$G" git . -c $C --no-banner --redact -l warn --pre-commit --staged || bad=1
  ids=$(git log github/brand-assets..HEAD --format='%ae%n%ce' 2>/dev/null; git config user.email)
fi
# brand names + private paths: the repo may only hold neutral tokens (bin/brandfilter.py) and the encrypted vault/
if [ -f .vault/brand.json ]; then
  BR=$(python3 -c "import json;print('|'.join(sorted({p[0] for p in json.load(open('.vault/brand.json'))['pairs']},key=len,reverse=True)))")
  if [ "$1" = --history ]; then hb=$( (git log --all -p; git log --all --format=%B; git log --all --name-only --format=) | grep -cE "$BR" || true)
  else hb=$( (git diff --cached -U0 | grep '^+'; git diff --cached --name-only --diff-filter=AMR; git log github/brand-assets..HEAD --format=%B 2>/dev/null) | grep -cE "$BR" || true); fi
  [ "$hb" = 0 ] || { echo "LEAKSCAN ERROR: $hb brand-name hits (filter off? run bin/vault.sh unlock)"; bad=1; }
else echo "LEAKSCAN NOTE: .vault/brand.json missing - brand rule skipped (run bin/vault.sh unlock)"; fi
pp=$(git diff --cached --name-only --diff-filter=AM | grep -cE '^(templates/meta-carousel/data/|templates/tip-carousel/data/|docs/|TOOLS\.md|brand/|templates/meta-carousel/assets/logo\.png|templates/meta-carousel/out/|media/|templates/video-frame/out/|\.vault/)' || true)
[ "$pp" = 0 ] || { echo "LEAKSCAN ERROR: $pp private files staged in plain text (use bin/vault.sh pack)"; bad=1; }
# commit identity: only the neutral identities may ever appear (gitleaks does not look at author/committer)
n=$(echo "$ids" | grep -v '^$' | grep -cvE '^(noreply@anthropic\.com|41898282\+github-actions\[bot\]@users\.noreply\.github\.com)$' || true)
[ "$n" = 0 ] || { echo "LEAKSCAN ERROR: $n commit identity entries are not neutral"; bad=1; }
[ $bad = 0 ] && echo "LEAKSCAN OK" || { echo "LEAKSCAN ERROR - stop"; exit 1; }
