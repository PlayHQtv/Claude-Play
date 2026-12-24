#!/usr/bin/env python3
"""git clean/smudge filter: the repo stores neutral tokens, the local working copy has the real names.
Mapping lives only in .vault/brand.json (restored by bin/vault.sh unlock). Without it the content passes unchanged."""
import json, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
data = sys.stdin.buffer.read()
try:
    pairs = json.load(open(os.path.join(root, '.vault', 'brand.json')))['pairs']
except Exception:
    sys.stdout.buffer.write(data); sys.exit(0)
clean = sys.argv[1] == 'clean'
for a, b in sorted(((p[0], p[1]) if clean else (p[1], p[0]) for p in pairs), key=lambda x: -len(x[0])):
    data = data.replace(a.encode(), b.encode())
sys.stdout.buffer.write(data)
