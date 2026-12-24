#!/bin/bash
# grabget.sh <outdir> <name>...  -> downloads files that the grab-private workflow put into the draft release
R_GH=${__BRx09___REPO:-}; [ -n "$R_GH" ] || R_GH=$( (git -C "$(dirname "$0")/.." remote get-url github 2>/dev/null || git -C "$(dirname "$0")/.." remote get-url origin) | sed -E 's|.*github\.com/||; s|\.git$||')
R=repos/$R_GH; O=$1; shift; mkdir -p "$O"; L=$(mktemp)
rid=$(for r in $(gh api "$R/releases" -q '.[]|select(.name=="grab-private")|.id'); do echo "$(gh api "$R/releases/$r/assets?per_page=100" -q length) $r"; done | sort -rn | head -1 | cut -d" " -f2)
for pg in 1 2 3 4; do gh api "$R/releases/$rid/assets?per_page=100&page=$pg" -q '.[]|(.id|tostring)+" "+.name'; done > $L
for n in "$@"; do id=$(awk -v n="$n" '$2==n{print $1}' $L | head -1); [ -n "$id" ] && gh api -H "Accept: application/octet-stream" "$R/releases/assets/$id" > "$O/$n" && echo "got $n" || echo "missing $n"; done; rm -f $L
