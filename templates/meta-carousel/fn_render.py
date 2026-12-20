"""__BRx06__ Fortnite carousel v1 – comic style (user 20.12.2026: "Fortnite ist mehr comicartig").
Bold black outlines, halftone dots, speed lines, starburst badges, yellow display type (Luckiest Guy / Bangers, OFL).
Official images live in _build/fn/ (private, git-ignored). A missing image renders as a clearly marked placeholder panel
so a draft can be previewed before the official art is in; rules_check refuses placeholders for scheduling.
Usage: python3 fn_render.py data/<file>.json <out_dir>"""
import json, os, sys
import render as R

E = R.E
IMG_DIR = '_build/fn'
CSS = """
@font-face{font-family:LG;src:url(/assets/fonts/LuckiestGuy.woff2)}
@font-face{font-family:BG;src:url(/assets/fonts/Bangers.woff2)}
@font-face{font-family:IT;src:url(/assets/fonts/InterTight-700.woff2);font-weight:700}
@font-face{font-family:IT;src:url(/assets/fonts/InterTight-800.woff2);font-weight:800}
*{margin:0;padding:0;box-sizing:border-box}
:root{--y:#ffe34d;--b:#1f6bff;--c:#35e0ff;--p:#8a2cff;--pk:#ff3fa4;--k:#0b0b14}
html,body{width:1080px;height:1440px;overflow:hidden}
body{position:relative;color:#fff;font-family:IT;-webkit-font-smoothing:antialiased;
 background:radial-gradient(1200px 900px at 50% 0%,#3d8bff 0%,#2248d8 38%,#3a1aa8 72%,#22086b 100%)}
.dots{position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.16) 2.6px,transparent 3.2px) 0 0/24px 24px;
 -webkit-mask-image:linear-gradient(160deg,#000 0%,transparent 45%,transparent 60%,#000 100%)}
.speed{position:absolute;inset:-200px;background:repeating-conic-gradient(from 0deg at 50% 38%,rgba(255,255,255,.10) 0deg 3deg,transparent 3deg 9deg);
 -webkit-mask-image:radial-gradient(circle at 50% 38%,transparent 260px,#000 700px)}
.out{text-shadow:-5px -5px 0 var(--k),5px -5px 0 var(--k),-5px 5px 0 var(--k),5px 5px 0 var(--k),0 -6px 0 var(--k),0 6px 0 var(--k),-6px 0 0 var(--k),6px 0 0 var(--k),10px 12px 0 var(--k)}
.hdr{position:absolute;left:56px;top:96px;display:flex;align-items:center;gap:14px}
.chip{font-family:BG;font-size:40px;letter-spacing:2px;color:var(--k);background:var(--y);padding:4px 18px 0;border:5px solid var(--k);
 box-shadow:6px 6px 0 var(--k);transform:rotate(-2deg)}
.chip.c2{background:#fff;transform:rotate(1.5deg)}
.logo{position:absolute;right:56px;top:84px;width:92px;filter:drop-shadow(5px 5px 0 var(--k))}
.panel{position:absolute;left:56px;width:968px;border:7px solid var(--k);box-shadow:14px 14px 0 var(--k);background:#123;overflow:hidden}
.panel img{width:100%;height:100%;object-fit:cover;display:block}
.ph{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;
 background:repeating-linear-gradient(45deg,#2b2f6e 0 26px,#252960 26px 52px)}
.ph b{font-family:BG;font-size:44px;letter-spacing:3px;color:var(--y)}
.ph span{font-family:IT;font-weight:800;font-size:24px;letter-spacing:3px;color:#fff;opacity:.85;text-transform:uppercase}
.burst{position:absolute;width:230px;height:230px;display:flex;align-items:center;justify-content:center;text-align:center;
 background:var(--pk);color:#fff;font-family:LG;font-size:44px;line-height:.95;padding:30px;
 clip-path:polygon(50% 0,61% 18%,82% 8%,80% 30%,100% 36%,85% 52%,99% 70%,77% 72%,77% 94%,59% 82%,45% 100%,38% 79%,15% 90%,19% 68%,0 60%,16% 46%,4% 26%,26% 25%,25% 3%,41% 17%)}
.burst i{font-style:normal;text-shadow:3px 3px 0 var(--k)}
.bwrap{position:absolute;filter:drop-shadow(7px 7px 0 var(--k))}
.kick{font-family:BG;font-size:46px;letter-spacing:3px;color:var(--c)}
.title{font-family:LG;color:var(--y);line-height:.92;letter-spacing:1px}
.rows{position:absolute;left:56px;width:968px;display:flex;flex-direction:column;gap:18px}
.row{display:flex;align-items:stretch;border:6px solid var(--k);box-shadow:9px 9px 0 var(--k);background:#fff}
.row:nth-child(odd){transform:rotate(-.6deg)}.row:nth-child(even){transform:rotate(.5deg)}
.row .k{flex:0 0 280px;background:var(--y);color:var(--k);font-family:LG;font-size:36px;line-height:1;padding:18px 18px 12px;
 border-right:6px solid var(--k);display:flex;align-items:center}
.row .v{flex:1;color:var(--k);font-family:IT;font-weight:700;font-size:29px;line-height:1.22;padding:14px 22px;display:flex;align-items:center}
.row .v span{display:block}
.row .v b{font-weight:800;background:linear-gradient(transparent 58%,rgba(53,224,255,.55) 58%)}
.bubble{position:absolute;background:#fff;color:var(--k);border:6px solid var(--k);border-radius:46px;padding:20px 34px;
 font-family:IT;font-weight:800;font-size:30px;line-height:1.25;box-shadow:9px 9px 0 var(--k)}
.bubble::after{content:"";position:absolute;left:90px;bottom:-40px;width:46px;height:40px;background:#fff;border:6px solid var(--k);
 border-top:none;border-left:none;clip-path:polygon(0 0,100% 0,0 100%);transform:skewX(-8deg)}
.src{position:absolute;left:56px;right:56px;bottom:74px;font-family:IT;font-weight:700;font-size:19px;letter-spacing:1px;color:#fff;opacity:.75;text-align:center}
.prog{position:absolute;left:0;right:0;bottom:36px;display:flex;justify-content:center;gap:10px}
.prog i{display:block;width:34px;height:10px;border:3px solid var(--k);background:rgba(255,255,255,.35);transform:skewX(-20deg)}
.prog i.on{background:var(--y)}
.swipe{position:absolute;right:56px;bottom:22px;font-family:LG;font-size:40px;color:var(--y);transform:rotate(-3deg)}
"""


def img_html(name, label):
    if name and os.path.exists(os.path.join(R.HERE, IMG_DIR, name)):
        return f'<img src="/{IMG_DIR}/{E(name)}">'
    return f'<div class="ph"><b>OFFICIAL IMAGE</b><span>{E(label or name or "")}</span></div>'


def burst(txt, left, top, rot=-8, scale=1.0):
    return (f'<div class="bwrap" style="left:{left}px;top:{top}px;transform:rotate({rot}deg) scale({scale})">'
            f'<div class="burst"><i>{txt}</i></div></div>')


def prog(i, n):
    return '<div class="prog">' + ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n)) + '</div>'


def page(body, d, i, n, speed=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            + ('<div class="speed"></div>' if speed else '') + '<div class="dots"></div>'
            + f'<div class="hdr"><div class="chip">FORTNITE</div><div class="chip c2">{E(d["hdr"])}</div></div>'
            + '<img class="logo" src="/assets/logo.png">' + body + prog(i, n)
            + '<script>document.fonts.ready.then(()=>{const im=[...document.images];Promise.all(im.map(x=>x.complete?1:new Promise(r=>{x.onload=x.onerror=r})))'
              '.then(()=>document.body.setAttribute("data-ready",1))})</script></body></html>')


def rows_html(rows, top):
    return f'<div class="rows" style="top:{top}px">' + ''.join(
        f'<div class="row"><div class="k">{E(k)}</div><div class="v"><span>{v}</span></div></div>' for k, v in rows) + '</div>'


def cover(d, n):
    c = d['cover']
    b = (f'<div class="panel" style="top:200px;height:560px;transform:rotate(-1.5deg)">{img_html(c.get("img"), c.get("img_label"))}</div>'
         + (burst(c['burst'], 800, 150, 10) if c.get('burst') else '')
         + f'<div class="kick" style="position:absolute;left:60px;top:800px">{E(c["kicker"])}</div>'
         + f'<div class="title out" style="position:absolute;left:56px;top:858px;font-size:{c.get("size", 150)}px">{c["big"]}</div>'
         + rows_html(c['rows'], c.get('rows_top', 1130))
         + f'<div class="swipe out">{E(c.get("swipe", "SWIPE ›"))}</div>')
    return page(b, d, 0, n, speed=True)


def slide(s, d, i, n):
    two = '<br>' in s['title']; size = s.get('size', 104)
    t_end = 248 + int(size * .92 * (2 if two else 1))
    top = s.get('img_top', t_end + 34); h = s.get('img_h', 840 - top)
    b = (f'<div class="kick" style="position:absolute;left:60px;top:196px">{E(s["sec"])}</div>'
         f'<div class="title out" style="position:absolute;left:56px;top:248px;font-size:{size}px">{s["title"]}</div>'
         f'<div class="panel" style="top:{top}px;height:{h}px;transform:rotate({s.get("rot", 1)}deg)">{img_html(s.get("img"), s.get("img_label"))}</div>'
         + (burst(s['burst'], s.get('burst_left', 820), s.get('burst_top', top - 70), 8, .85) if s.get('burst') else '')
         + rows_html(s['rows'], s.get('rows_top', 892))
         + (f'<div class="src">{E(s["src"])}</div>' if s.get('src') else ''))
    return page(b, d, i, n)


def cta(d, n):
    c = d['cta']
    b = (f'<div class="title out" style="position:absolute;left:56px;top:230px;font-size:{c.get("size", 128)}px">{c["title"]}</div>'
         f'<div class="bubble" style="left:56px;top:620px;width:720px">{c["bubble"]}</div>'
         f'<div class="panel" style="top:820px;height:400px;transform:rotate(-1deg)">{img_html(c.get("img"), c.get("img_label"))}</div>'
         + burst('SAVE<br>THIS!', 800, 560, 12, .9)
         + f'<div class="src" style="bottom:150px;opacity:.95;font-size:26px">{E(c["follow"])}</div>'
         + f'<div class="src">{E(d["source"])}</div>')
    return page(b, d, n - 1, n, speed=True)


def main(data_path, out_dir):
    d = json.load(open(data_path)); os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(R.HERE, '_build'); os.makedirs(tmp, exist_ok=True)
    n = len(d['slides']) + 2
    pages = [('01_cover', cover(d, n))] + [(f'{k + 2:02d}_slide', slide(s, d, k + 1, n)) for k, s in enumerate(d['slides'])]
    pages.append((f'{n:02d}_cta', cta(d, n)))
    srv = R.serve(R.HERE)
    from playwright.sync_api import sync_playwright
    from PIL import Image
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440}, device_scale_factor=2)
        for nm, h in pages:
            open(os.path.join(tmp, 'fn_' + nm + '.html'), 'w').write(h)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/fn_{nm}.html')
            pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(400)
            over = pg.evaluate("(()=>{const r=[...document.querySelectorAll('.rows,.src,.title,.bubble')].map(e=>e.getBoundingClientRect());"
                               "return r.filter(x=>x.right>1050||x.bottom>1415).length})()")
            if over: print(f'WARN {nm}: {over} element(s) outside the safe area')
            raw = os.path.join(tmp, 'fn_' + nm + '@2x.png'); pg.screenshot(path=raw, type='png')
            im = Image.open(raw).convert('RGB').resize((1080, 1440), Image.LANCZOS)
            R.save_jpg(im, os.path.join(out_dir, nm + '.jpg')); print(os.path.join(out_dir, nm + '.jpg'))
        b.close()
    srv.shutdown()


if __name__ == '__main__':
    main(*sys.argv[1:])
