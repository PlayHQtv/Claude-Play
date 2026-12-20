#!/usr/bin/env python3
"""Hard gate for the design/content rules of 09.12.2026 (user: "Für alle Posts müssen nun die neuen Regeln gelten").
usage: rules_check.py <renderer> <data.json>   -> exit 1 on any error"""
import json, os, re, subprocess, sys
R, D = sys.argv[1], sys.argv[2]
d = json.load(open(D)); err = []
GTA = R.startswith('gta')  # 18.12.2026: GTA renderers use official screenshot ambients instead of the MW4 wallpaper
FN = R.startswith('fn')  # 20.12.2026: Fortnite renderer - official Epic key art cover + official outfit render on the CTA
if FN:
    if not (d.get('cover') or {}).get('img'): err.append('Fortnite cover without official key art (cover.img)')
elif GTA:
    if not (d.get('cover') or {}).get('amb'): err.append('GTA cover without official ambient background (cover.amb)')
elif not d.get('wallpaper'): err.append('no official wallpaper block')
if not d.get('topic_keys'): err.append('no topic_keys')
# build slides = anatomy design
if R == 'build_render' or d.get('weapons'):
    err.append('build slides must use anatomy_render (data "anatomy"), not build_render/"weapons"')
if R == 'anatomy_render' and not d.get('anatomy'): err.append('anatomy_render without "anatomy" entries')
for a in d.get('anatomy', []):
    for b in a.get('builds', [a]):
        if not b.get('why') and not a.get('why'): err.append(f"anatomy {a.get('gun', a.get('name','?'))}: no WHY line")
# CTA v2 + standing operator, same size/position
c = d.get('cta') or {}; cut = c.get('cutout') or {}
if c.get('no_comment_card'): err.append('CTA comment button disabled (CTA v2 is standard)')
if c.get('chips'): err.append('CTA chips are not allowed (CTA v2)')
if FN:
    if not (re.match(r'fn_[a-z0-9_]+\.png$', c.get('cut', '')) or re.match(r'fn_[a-z0-9_]+\.(jpg|png)$', c.get('img', '')) or c.get('rows')):
        err.append('Fortnite CTA without official outfit render (cta.cut) or official image (cta.img) from _build/fn or a recap block (cta.rows)')
elif not cut.get('img'): err.append('CTA without operator cut-out')
elif (cut.get('right'), cut.get('top'), cut.get('w')) != (20, 1000, 360):
    err.append(f"CTA cut-out must be right 20 / top 1000 / w 360 (is {cut.get('right')}/{cut.get('top')}/{cut.get('w')})")
if cut.get('img') and GTA and not re.match(r'cut_[a-z_]+\.png$', cut['img']):
    err.append(f"GTA CTA cut-out {cut['img']} must be an official character cut-out (_build/gta/cut_*.png)")
if cut.get('img') and not GTA and not FN and not re.search(r'(skin|cx_|operator)', cut['img']):
    err.append(f"CTA cut-out {cut['img']} is not an official operator render (standing full body)")
# caption lint
cap = d.get('caption', '')
if not cap: err.append('no caption')
else:
    out = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'qa.py'), '--caption', cap], capture_output=True, text=True).stdout
    if 'caption OK' not in out: err.append('caption lint: ' + out.strip()[:200])
if not d.get('tiktok_title'): err.append('no tiktok_title')
if not d.get('first_comment'): err.append('no first_comment')
for e in err: print('RULES ERROR:', e)
print('rules OK' if not err else f'{len(err)} rule errors'); sys.exit(1 if err else 0)
