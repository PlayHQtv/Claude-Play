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
@font-face{font-family:AN;src:url(/assets/fonts/Anton-Regular.ttf)}
@font-face{font-family:LG;src:url(/assets/fonts/LuckiestGuy.woff2)}
@font-face{font-family:IT;src:url(/assets/fonts/InterTight-600.woff2);font-weight:600}
@font-face{font-family:IT;src:url(/assets/fonts/InterTight-700.woff2);font-weight:700}
@font-face{font-family:IT;src:url(/assets/fonts/InterTight-800.woff2);font-weight:800}
*{margin:0;padding:0;box-sizing:border-box}
:root{--y:#ffe14a;--leg:#ff9d2b;--epic:#b14cff;--rare:#2fa8ff;--unc:#5ad13b;--k:#070b2a}
html,body{width:1080px;height:1440px;overflow:hidden}
body{position:relative;color:#fff;font-family:IT;-webkit-font-smoothing:antialiased;background:#07061c}
.bgimg{position:absolute;inset:0;background:url(/_build/fn/fn_bg.jpg) center/cover}
.dots{position:absolute;inset:0;background:
 linear-gradient(180deg,rgba(9,8,38,.30) 0%,rgba(14,10,52,.18) 28%,rgba(22,10,66,.70) 58%,rgba(8,5,30,.96) 100%),
 radial-gradient(700px 460px at 95% 4%,rgba(170,70,255,.60),transparent 70%),
 radial-gradient(640px 460px at 0% 70%,rgba(40,160,255,.40),transparent 70%),
 radial-gradient(1000px 420px at 50% 108%,rgba(255,60,200,.40),transparent 70%)}
.dots::before{content:"";position:absolute;inset:0;
 background:linear-gradient(rgba(190,140,255,.10) 2px,transparent 2px) 0 0/72px 72px,linear-gradient(90deg,rgba(190,140,255,.10) 2px,transparent 2px) 0 0/72px 72px;
 transform:perspective(900px) rotateX(58deg) scale(2.2);transform-origin:50% 100%;
 -webkit-mask-image:linear-gradient(180deg,transparent 45%,#000 100%)}
.dots::after{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.10) 1.5px,transparent 2px) 0 0/16px 16px;
 -webkit-mask-image:linear-gradient(160deg,#000 0%,transparent 35%)}
.speed{position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.05) 0 3px,transparent 3px 46px);
 -webkit-mask-image:linear-gradient(200deg,#000 0%,transparent 40%)}
.storm{position:absolute;left:0;right:0;top:0;height:8px;background:linear-gradient(90deg,#7b2dff,#c04bff,#3fd0ff,#7b2dff)}
.hdr{position:absolute;left:60px;top:100px;display:flex;align-items:center;gap:10px}
.chip{font-family:AN;font-size:30px;letter-spacing:2px;color:var(--k);background:var(--y);padding:6px 22px;transform:skewX(-12deg);
 box-shadow:0 6px 18px rgba(0,0,0,.25)}
.chip.c2{background:#fff}
.chip.c3{background:linear-gradient(90deg,#8a2cff,#c04bff);color:#fff}
.logo{position:absolute;right:60px;top:84px;width:88px;filter:drop-shadow(0 8px 18px rgba(0,0,0,.35))}
.panel{position:absolute;left:60px;width:960px;border-radius:22px;overflow:hidden;background:#123;
 box-shadow:0 0 0 3px rgba(255,255,255,.85),0 0 0 9px rgba(140,70,255,.35),0 30px 60px rgba(0,0,0,.6)}
.panel::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 60%,rgba(7,11,42,.45));pointer-events:none}
.panel img{width:100%;height:100%;object-fit:cover;display:block}
.ph{width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;
 background:linear-gradient(135deg,rgba(177,76,255,.55),rgba(47,168,255,.45)),repeating-linear-gradient(-55deg,#1c2370 0 22px,#18205f 22px 44px)}
.ph b{font-family:AN;font-size:46px;letter-spacing:3px;color:#fff;transform:skewX(-10deg)}
.ph span{font-family:IT;font-weight:700;font-size:22px;letter-spacing:4px;color:#fff;opacity:.85;text-transform:uppercase}
.bwrap{position:absolute}
.burst{background:var(--y);color:var(--k);font-family:AN;font-size:40px;line-height:1;padding:12px 26px;transform:skewX(-12deg);
 box-shadow:0 10px 24px rgba(0,0,0,.35);text-align:center;white-space:nowrap}
.burst i{font-style:normal;display:block;transform:skewX(12deg)}
.kick{font-family:AN;font-size:34px;letter-spacing:4px;color:var(--y);transform:skewX(-8deg);transform-origin:left}
.title{font-family:AN;color:#fff;line-height:.98;letter-spacing:1px;text-transform:uppercase;transform:skewX(-8deg);transform-origin:left}
.title em{font-style:normal;color:var(--y)}
.out{text-shadow:0 6px 0 rgba(60,20,140,.9),0 0 40px rgba(150,80,255,.45),0 18px 40px rgba(0,0,0,.6)}
.rows{position:absolute;left:60px;width:960px;display:flex;flex-direction:column;gap:14px}
.row{position:relative;display:flex;align-items:stretch;border-radius:16px;overflow:hidden;background:linear-gradient(90deg,rgba(24,18,74,.92),rgba(12,10,44,.88));
 box-shadow:inset 0 0 0 2px rgba(255,255,255,.10),inset 0 2px 0 rgba(255,255,255,.12),0 14px 30px rgba(0,0,0,.45)}
.row::before{content:"";position:absolute;left:0;top:0;bottom:0;width:8px;background:var(--r)}
.row:nth-child(4n+1){--r:var(--leg)}.row:nth-child(4n+2){--r:var(--epic)}.row:nth-child(4n+3){--r:var(--rare)}.row:nth-child(4n+4){--r:var(--unc)}
.row .k{flex:0 0 250px;display:flex;align-items:center;padding:0 0 0 28px}
.row .k s{text-decoration:none;font-family:AN;font-size:32px;letter-spacing:1px;color:var(--k);background:var(--r);padding:6px 18px;transform:skewX(-12deg);display:inline-block}
.row .v{flex:1;color:#fff;font-family:IT;font-weight:600;font-size:29px;line-height:1.25;padding:20px 26px 20px 6px;display:flex;align-items:center}
.row .v span{display:block}
.rows.big{gap:34px}.rows.big .row .k{flex-basis:320px}.rows.big .row .v{font-size:36px;padding:44px 30px 44px 6px}.rows.big .row .k s{font-size:40px}
.row .v b{font-weight:800;color:var(--y)}
.bubble{position:absolute;background:#fff;color:var(--k);border-radius:28px;padding:22px 34px;font-family:IT;font-weight:800;font-size:32px;line-height:1.25;
 box-shadow:0 18px 40px rgba(5,4,40,.4)}
.bubble::after{content:"";position:absolute;left:80px;bottom:-26px;border:14px solid transparent;border-top:16px solid #fff;border-left:18px solid #fff}
.src{position:absolute;left:60px;right:60px;bottom:78px;font-family:IT;font-weight:600;font-size:19px;letter-spacing:.5px;color:#fff;opacity:.75;text-align:center}
.prog{position:absolute;left:0;right:0;bottom:40px;display:flex;justify-content:center;gap:8px}
.prog i{display:block;width:36px;height:8px;background:rgba(255,255,255,.22);transform:skewX(-20deg)}
.prog i.on{background:var(--y);width:60px}
.swipe{position:absolute;right:60px;bottom:26px;font-family:AN;font-size:34px;letter-spacing:2px;color:var(--k);background:var(--y);padding:6px 22px;transform:skewX(-12deg)}
"""


def img_html(name, label):
    if name and os.path.exists(os.path.join(R.HERE, IMG_DIR, name)):
        return f'<img src="/{IMG_DIR}/{E(name)}">'
    return f'<div class="ph"><b>OFFICIAL IMAGE</b><span>{E(label or name or "")}</span></div>'


def burst(txt, left, top, rot=-8, scale=1.0):
    return (f'<div class="bwrap" style="left:{left}px;top:{top}px;transform:scale({scale})">'
            f'<div class="burst"><i>{txt}</i></div></div>')


def prog(i, n):
    return '<div class="prog">' + ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n)) + '</div>'


def page(body, d, i, n, speed=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            + '<div class="bgimg"></div><div class="dots"></div><div class="speed"></div><div class="storm"></div>'
            + f'<div class="hdr"><div class="chip">FORTNITE</div><div class="chip c2">{E(d["hdr"])}</div></div>'
            + '<img class="logo" src="/assets/logo.png">' + body + prog(i, n)
            + '<script>document.fonts.ready.then(()=>{const im=[...document.images];Promise.all(im.map(x=>x.complete?1:new Promise(r=>{x.onload=x.onerror=r})))'
              '.then(()=>document.body.setAttribute("data-ready",1))})</script></body></html>')


def rows_html(rows, top, big=False):
    return f'<div class="rows{" big" if big else ""}" style="top:{top}px">' + ''.join(
        f'<div class="row"><div class="k"><s>{E(k)}</s></div><div class="v"><span>{v}</span></div></div>' for k, v in rows) + '</div>'


def cover(d, n):
    c = d['cover']
    b = (f'<div class="panel" style="top:200px;height:560px;">{img_html(c.get("img"), c.get("img_label"))}</div>'
         + (burst(c['burst'], 760, 176, 0) if c.get('burst') else '')
         + f'<div class="kick" style="position:absolute;left:60px;top:790px">{E(c["kicker"])}</div>'
         + f'<div class="title out" style="position:absolute;left:56px;top:842px;font-size:{c.get("size", 136)}px">{c["big"]}</div>'
         + rows_html(c['rows'], c.get('rows_top', 1130))
         + f'<div class="swipe out">{E(c.get("swipe", "SWIPE ›"))}</div>')
    return page(b, d, 0, n, speed=True)


def slide(s, d, i, n):
    two = '<br>' in s['title']; size = s.get('size', 104)
    t_end = 248 + int(size * .98 * (2 if two else 1))
    top = s.get('img_top', t_end + 34); h = s.get('img_h', 840 - top)
    if not s.get('img') and not s.get('img_label'):
        return page(f'<div class="kick" style="position:absolute;left:60px;top:196px">{E(s["sec"])}</div>'
                    f'<div class="title out" style="position:absolute;left:56px;top:248px;font-size:{size}px">{s["title"]}</div>'
                    + (burst(s['burst'], 790, 250, 0, 1) if s.get('burst') else '')
                    + rows_html(s['rows'], s.get('rows_top', t_end + 150), big=True), d, i, n)
    b = (f'<div class="kick" style="position:absolute;left:60px;top:196px">{E(s["sec"])}</div>'
         f'<div class="title out" style="position:absolute;left:56px;top:248px;font-size:{size}px">{s["title"]}</div>'
         f'<div class="panel" style="top:{top}px;height:{h}px;">{img_html(s.get("img"), s.get("img_label"))}</div>'
         + (burst(s['burst'], s.get('burst_left', 790), s.get('burst_top', top - 26), 0, 1) if s.get('burst') else '')
         + rows_html(s['rows'], s.get('rows_top', 892))
         + (f'<div class="src">{E(s["src"])}</div>' if s.get('src') else ''))
    return page(b, d, i, n)


def cta(d, n):
    c = d['cta']
    y0 = c.get('top', 230 if c.get('img') else 400)
    b = (f'<div class="title out" style="position:absolute;left:56px;top:{y0}px;font-size:{c.get("size", 128)}px">{c["title"]}</div>'
         f'<div class="bubble" style="left:56px;top:{y0 + 410}px;width:680px">{c["bubble"]}</div>'
         + (f'<div class="panel" style="top:820px;height:400px;">{img_html(c.get("img"), c.get("img_label"))}</div>' if c.get('img') else '')
         + (f'<img src="/{IMG_DIR}/{E(c["cut"])}" style="position:absolute;left:{(1080 - c.get("cut_w", 960)) // 2}px;top:{c.get("cut_top", 700)}px;width:{c.get("cut_w", 960)}px;filter:drop-shadow(0 24px 40px rgba(5,4,40,.55))">' if c.get('cut') else '')
         + burst('SAVE THIS', 780, y0 + 310, 0, 1)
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
