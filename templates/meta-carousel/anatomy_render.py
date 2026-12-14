#!/usr/bin/env python3
"""anatomy_render.py <data.json> <out_dir>  - ANATOMY carousel (user 09.12.2026: "Das wäre ein Top Beispiel").
Cover + slides + CTA come from s1_render; each entry in data['anatomy'] becomes one slide: the weapon big in the
centre, one glass label per attachment with a gold callout line to its point on the gun (parts: [label, name, fx, fy]
with fx/fy = position on the TRIMMED weapon image, 0..1), APEX + build code bar at the bottom."""
import json, os, sys
from html import escape as E
from PIL import Image, ImageFilter
import s1_render as S1, render as R

LBL = ('<style>.lb{display:flex;flex-direction:column;justify-content:center;padding:0 22px}'
       '.lb small{font-family:Raj;font-weight:700;font-size:21px;letter-spacing:5px;color:var(--y)}'
       '.lb b{font-family:Anton;font-size:32px;line-height:1.1;color:#f3f3f3;white-space:nowrap}'
       '.agun{position:absolute;z-index:2;filter:drop-shadow(0 0 2px rgba(255,214,120,.9)) drop-shadow(0 0 14px rgba(255,180,40,.35)) drop-shadow(0 24px 30px rgba(0,0,0,.7))}'
       '.bar small{font-family:Raj;font-weight:700;font-size:21px;letter-spacing:5px;color:var(--y)}.bar b{display:block;font-family:Anton;font-size:38px;color:#f3f3f3}</style>')


def anatomy(a, d):
    """Callout-line layout (user 09.12.2026: "Das wäre ein Top Beispiel" + "Das mit den Linien ist schon gut so"):
    big weapon with numbered points, glass labels above/below their part with straight gold lines, a one-line WHY under
    the title (explained posts work best), APEX + code bar."""
    src = os.path.join(R.HERE, 'weapons', a['img'])
    im = Image.open(src).convert('RGBA'); bb = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    GH = a.get('gun_h', 350)  # compact guns (tall mag/bipod) may use more height
    sc = min(1000 / tw, GH / th); gw, gh = tw * sc, th * sc
    gx, gy = (1080 - gw) / 2 - 10, 600 + (350 - gh) / 2
    ix, iy, iw = gx - bb[0] * sc, gy - bb[1] * sc, im.width * sc
    pts = [(lab, name, gx + fx * gw, gy + fy * gh) for lab, name, fx, fy in a['parts']]
    up = sorted([p for p in pts if p[3] <= gy + gh * .5], key=lambda p: p[3])
    lo = sorted([p for p in pts if p[3] > gy + gh * .5], key=lambda p: -p[3])
    while len(up) > 3: lo.append(up.pop())
    while len(lo) > 3: up.append(lo.pop())
    top, bot = sorted(up, key=lambda p: p[2]), sorted(lo, key=lambda p: p[2])
    num = {id(p): i + 1 for i, p in enumerate(top + bot)}  # reading order: top row left->right, then bottom row
    H, svg, boxes = 96, [], ''
    for grp, y in ((top, 425), (bot, int(gy + gh + 55))):
        if not grp:
            continue
        w = 320 if len(grp) == 3 else 380
        xs = [min(max(p[2] - w / 2, 40), 1040 - w) for p in grp]
        for i in range(1, len(xs)):
            xs[i] = max(xs[i], xs[i - 1] + w + 16)
        over = xs[-1] + w - 1040
        if over > 0:
            xs[-1] -= over
            for i in range(len(xs) - 2, -1, -1):
                xs[i] = min(xs[i], xs[i + 1] - w - 16)
        for pt, x in zip(grp, xs):
            lab, name, px, py = pt; n = num[id(pt)]
            fs = 32 if len(name) <= 14 else (28 if len(name) <= 17 else 25)
            ax = min(max(px, x + 40), x + w - 40); ay = y + H if y < gy else y
            rm = name.upper().startswith('NO ')  # removed part (e.g. NO STOCK): red marker, the part in the image is NOT used
            c1, c2, tx = ('#ff5a52', 'rgba(255,90,82,.7)', '#fff') if rm else ('#ffd400', 'rgba(255,212,0,.7)', '#111')
            svg.append(f'<line x1="{ax:.0f}" y1="{ay}" x2="{px:.0f}" y2="{py:.0f}" stroke="{"#ff5a52" if rm else "#e9c062"}" stroke-width="2" stroke-opacity=".9"/>'
                       f'<circle cx="{ax:.0f}" cy="{ay}" r="4" fill="{"#ff5a52" if rm else "#e9c062"}"/>'
                       f'<circle cx="{px:.0f}" cy="{py:.0f}" r="20" fill="{"rgba(255,90,82,.18)" if rm else "rgba(255,212,0,.16)"}" stroke="{c2}" stroke-width="2"/>'
                       f'<circle cx="{px:.0f}" cy="{py:.0f}" r="13" fill="{c1}" stroke="#000" stroke-width="2"/>'
                       f'<text x="{px:.0f}" y="{py + 6:.0f}" text-anchor="middle" font-family="Anton" font-size="17" fill="{tx}">{"✕" if rm else n}</text>')
            boxes += (f'<div class="hud lb" style="position:absolute;left:{x:.0f}px;top:{y}px;width:{w}px;height:{H}px;z-index:4">'
                      f'<small><span style="color:#fff;margin-right:10px">{n:02d}</span>{E(lab)}</small><b style="font-size:{fs}px{";color:#ff7a72" if rm else ""}">{E(name)}{" · REMOVED" if rm and len(name) < 10 else ""}</b></div>')
    title = f'<span class="gr w">{E(a["white"])}</span>' + (f'&nbsp;<span class="gr gold">{E(a["gold"])}</span>' if a.get('gold') else '')
    apex = (f'<div style="flex:1"><small>APEX</small><b>{E(a["apex"])}</b></div>' if a.get('apex') and a['apex'] != '—'
            else f'<div style="flex:1"><small>BUILD</small><b>{E(a.get("note", "BEST BUILD"))}</b></div>')
    bar_y = int(gy + gh + 55 + H + 45)
    body = (LBL + f'<div class="kicker" style="top:200px;left:60px;font-size:28px;letter-spacing:10px">{E(a["cls"])}</div>'
            + f'<div class="fit" style="top:235px" data-size="120" data-max="900">{title}</div>'
            + (f'<div style="position:absolute;left:62px;top:362px;font-family:Raj;font-weight:700;font-size:26px;letter-spacing:2px;color:#d6d6d6;z-index:4">{E(a["why"].upper())}</div>' if a.get('why') else '')
            + f'<img class="agun" src="/weapons/{a["img"]}" style="left:{ix:.0f}px;top:{iy:.0f}px;width:{iw:.0f}px">'
            + '<svg width="1080" height="1440" style="position:absolute;left:0;top:0;z-index:3;pointer-events:none">' + ''.join(svg) + '</svg>' + boxes
            + f'<div class="hud bar" style="position:absolute;left:50px;width:885px;top:{bar_y}px;height:110px;display:flex;align-items:center;gap:24px;padding:0 28px;z-index:4">'
            + apex + f'<div style="text-align:right"><small>{E(a.get("code_label", a.get("note", "BUILD") + " · CODE"))}</small><b>{E(a["code"])}</b></div></div>')
    return S1.page(body, {**d, 'footer': ''})


def main(path, out):
    d = json.load(open(path)); os.makedirs(out, exist_ok=True)
    pages = [('01_cover', S1.cover(d))] + [(f'{i + 2:02d}_slide', S1.slide(s, d)) for i, s in enumerate(d.get('slides', []))]
    pages += [(f'{len(pages) + i + 1:02d}_anatomy', anatomy(a, d)) for i, a in enumerate(d['anatomy'])]
    pages += [(f'{len(pages) + i + 1:02d}_slide', S1.slide(s, d)) for i, s in enumerate(d.get('slides_after', []))]
    pages.append((f'{len(pages) + 1:02d}_cta', S1.cta(d)))
    if os.environ.get('ONLY'):
        keep = {x.zfill(2) for x in os.environ['ONLY'].split(',')}; pages = [p for p in pages if p[0][:2] in keep]
    tmp = os.path.join(R.HERE, '_build'); srv = R.serve(R.HERE)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440}, device_scale_factor=3)
        for nm, h in pages:
            open(os.path.join(tmp, nm + '.html'), 'w').write(h)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/{nm}.html'); pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(400)
            raw = os.path.join(tmp, nm + '@3x.png'); pg.screenshot(path=raw, type='png')
            im = Image.open(raw).convert('RGB').resize((1080, 1440), Image.LANCZOS)
            R.save_jpg(im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2)), os.path.join(out, nm + '.jpg'))
        b.close()


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
