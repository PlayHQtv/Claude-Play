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
.hdr{position:absolute;left:60px;top:118px;display:flex;align-items:center;gap:10px}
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
.src{position:absolute;left:60px;right:60px;bottom:128px;font-family:IT;font-weight:600;font-size:19px;letter-spacing:.5px;color:#fff;opacity:.75;text-align:center}
.prog{position:absolute;left:0;right:0;bottom:40px;display:flex;justify-content:center;gap:8px}
.prog i{display:block;width:36px;height:8px;background:rgba(255,255,255,.22);transform:skewX(-20deg)}
.prog i.on{background:var(--y);width:60px}
.swipe{position:absolute;right:60px;bottom:26px;font-family:AN;font-size:34px;letter-spacing:2px;color:var(--k);background:var(--y);padding:6px 22px;transform:skewX(-12deg)}

/* --- v3 cards: Fortnite item-shop tiles --- */
.row{clip-path:polygon(0 0,calc(100% - 26px) 0,100% 26px,100% 100%,22px 100%,0 calc(100% - 22px));border-radius:0!important;
 background:linear-gradient(100deg,color-mix(in srgb,var(--r) 30%,#14104a) 0%,#120e40 38%,#0c0a30 100%)!important;
 box-shadow:none!important}
.row::after{content:"";position:absolute;inset:0;pointer-events:none;
 background:linear-gradient(180deg,rgba(255,255,255,.10),transparent 40%),repeating-linear-gradient(115deg,rgba(255,255,255,.035) 0 2px,transparent 2px 14px)}
.row::before{width:10px!important;box-shadow:0 0 24px var(--r)}
.rows{filter:drop-shadow(0 14px 22px rgba(0,0,0,.45))}
.grid{position:absolute;left:60px;width:960px;display:grid;gap:18px}
.tile{position:relative;overflow:hidden;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,0 100%);
 background:radial-gradient(120% 90% at 50% 30%,var(--c1) 0%,var(--c2) 55%,var(--c3) 100%)}
.tile::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(115deg,rgba(255,255,255,.07) 0 3px,transparent 3px 22px)}
.tile img{position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);max-width:80%;max-height:66%;min-height:52%;object-fit:contain;filter:drop-shadow(0 12px 18px rgba(0,0,0,.45))}
.tile img.full{inset:0;left:0;top:0;transform:none;width:100%;height:100%;max-width:none;max-height:none;object-fit:cover}
.tile .band{position:absolute;left:0;right:0;bottom:0;padding:12px 16px 12px;background:linear-gradient(180deg,rgba(6,5,24,.0),rgba(6,5,24,.92) 35%)}
.tile .nm{font-family:AN;font-size:30px;line-height:1.02;color:#fff;text-transform:uppercase}
.g4 .tile .nm{font-size:25px}.g4 .tile .ty{font-size:14px;letter-spacing:1px}.g4 .tile .band{padding:10px 12px}
.tile .ty{font-family:IT;font-weight:800;font-size:17px;letter-spacing:2px;color:var(--c4);text-transform:uppercase;margin-top:3px}
.tile .tag{position:absolute;right:14px;top:30px;font-family:AN;font-size:24px;color:#0b0a26;background:#ffe14a;padding:3px 12px;transform:skewX(-12deg)}
.tile .bar{position:absolute;left:0;right:0;bottom:0;height:7px;background:var(--c4)}
.r-uncommon{--c1:#8bea4e;--c2:#3a9a24;--c3:#17460f;--c4:#9cff5c}
.r-rare{--c1:#58c8ff;--c2:#1f6fd0;--c3:#0d2a66;--c4:#6fd3ff}
.r-epic{--c1:#d27cff;--c2:#7a2bd0;--c3:#2e0d66;--c4:#e09bff}
.r-legendary{--c1:#ffc46b;--c2:#d8701f;--c3:#5a2008;--c4:#ffbe5c}
.r-track{--c1:#ff7ad1;--c2:#b0237f;--c3:#3c0a35;--c4:#ff9ee0}
.r-new{--c1:#ff6b5c;--c2:#c0202a;--c3:#4a0710;--c4:#ff8a7a}
.r-vault{--c1:#46e0a0;--c2:#13865a;--c3:#05301f;--c4:#5cf2b4}
.wcard{position:relative;clip-path:polygon(0 0,calc(100% - 30px) 0,100% 30px,100% 100%,26px 100%,0 calc(100% - 26px));
 background:linear-gradient(110deg,color-mix(in srgb,var(--c2) 70%,#120e40) 0%,#141048 45%,#0b0930 100%);padding:28px 34px}
.wcard::after{content:"";position:absolute;inset:0;pointer-events:none;background:repeating-linear-gradient(115deg,rgba(255,255,255,.04) 0 2px,transparent 2px 16px)}
.wcard .wt{display:flex;align-items:baseline;gap:16px}
.wcard .wn{font-family:AN;font-size:58px;line-height:1;color:#fff;text-transform:uppercase}
.wcard .wk{font-family:AN;font-size:30px;letter-spacing:1px;color:#0b0a26;background:var(--c4);padding:3px 14px}
.wcard .wd{font-family:IT;font-weight:600;font-size:26px;line-height:1.3;color:#e9e6ff;margin:12px 0 16px}
.wcard .wd b{color:#ffe14a;font-weight:800}
.chips{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.chips div{background:rgba(255,255,255,.07);border:2px solid rgba(255,255,255,.12);padding:8px 12px}
.chips i{display:block;font-style:normal;font-family:IT;font-weight:800;font-size:15px;letter-spacing:2px;color:var(--c4)}
.chips b{display:block;font-family:AN;font-size:38px;line-height:1.05;color:#fff}
.rar{display:flex;gap:6px;margin-top:14px}
.rar span{flex:1;text-align:center;font-family:AN;font-size:24px;color:#0b0a26;padding:4px 0;transform:skewX(-12deg)}
.info{position:relative;clip-path:polygon(0 0,calc(100% - 24px) 0,100% 24px,100% 100%,0 100%);
 background:linear-gradient(160deg,color-mix(in srgb,var(--c2) 75%,#120e40) 0%,#141048 55%,#0b0930 100%);padding:24px 26px}
.info .wn{font-family:AN;font-size:42px;line-height:1;color:#fff;text-transform:uppercase}
.info .wk{display:inline-block;margin:8px 0 10px;font-family:AN;font-size:21px;color:#0b0a26;background:var(--c4);padding:2px 10px;transform:skewX(-12deg)}
.info .wd{font-family:IT;font-weight:600;font-size:27px;line-height:1.28;color:#e9e6ff}
.info .wd b{color:#ffe14a;font-weight:800}
.info .sp{position:absolute;left:26px;right:26px;bottom:20px;font-family:IT;font-weight:800;font-size:17px;letter-spacing:1px;color:var(--c4);text-transform:uppercase}

/* --- v4: clear card grid, playful tilts --- */
.rows{display:grid!important;grid-template-columns:1fr 1fr;gap:24px 20px!important;filter:drop-shadow(0 16px 22px rgba(0,0,0,.5))}
.rows .row:last-child:nth-child(odd){grid-column:span 2}
.row{flex-direction:column!important;align-items:flex-start!important;padding:16px 22px 20px 26px;min-height:0;
 clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,18px 100%,0 calc(100% - 18px))!important;
 background:linear-gradient(150deg,color-mix(in srgb,var(--r) 38%,#1a1352) 0%,#16114a 42%,#0d0a32 100%)!important}
.row::before{width:100%!important;height:6px!important;top:0!important;bottom:auto!important;box-shadow:0 0 18px var(--r)!important}
.rows .row:nth-child(4n+1){transform:rotate(-1.4deg)}.rows .row:nth-child(4n+2){transform:rotate(1.1deg) translateY(6px)}
.rows .row:nth-child(4n+3){transform:rotate(.9deg)}.rows .row:nth-child(4n+4){transform:rotate(-1deg) translateY(6px)}
.row .k{flex:none!important;padding:0!important;margin:4px 0 8px -4px}
.row .k s{font-size:26px!important;padding:3px 14px!important}
.row .v{padding:0!important;font-size:27px!important;line-height:1.22!important;font-weight:600}
.rows .row:last-child:nth-child(odd){transform:rotate(-.6deg)}
.panel{transform:rotate(-.8deg)}
.grid .tile:nth-child(3n+1){transform:rotate(-1.3deg)}.grid .tile:nth-child(3n+2){transform:rotate(.9deg) translateY(8px)}.grid .tile:nth-child(3n+3){transform:rotate(-.5deg)}
.grid .info:nth-child(odd){transform:rotate(-1.1deg)}.grid .info:nth-child(even){transform:rotate(1deg) translateY(10px)}
.wcard:nth-child(1){transform:rotate(-.9deg)}.wcard:nth-child(2){transform:rotate(.8deg)}
.cnum{display:inline-block;font-family:AN;font-size:30px;color:#0b0a26;background:#fff;padding:0 12px;margin-right:14px;transform:skewX(8deg);letter-spacing:1px}
.toc{position:absolute;left:60px;right:60px;display:flex;flex-wrap:wrap;gap:10px}
.toc span{font-family:AN;font-size:25px;color:#fff;background:rgba(255,255,255,.10);border:2px solid rgba(255,255,255,.22);padding:4px 14px;transform:skewX(-12deg)}
.toc span b{color:#ffe14a;margin-right:8px}
/* --- v5: logo, effects, poster images with overlapping sticker cards --- */
.fnlogo{height:58px;width:auto;display:block;filter:drop-shadow(3px 4px 0 #6b2bff) drop-shadow(0 0 18px rgba(160,90,255,.8));margin-right:16px;transform:rotate(-3deg)}
.hdr .chip:not(.c2){display:none}
.fx{position:absolute;inset:0;pointer-events:none}
.fx i{position:absolute;border-radius:50%;background:#fff}
.fx .spk{position:absolute;background:#ffe14a;clip-path:polygon(50% 0,61% 39%,100% 50%,61% 61%,50% 100%,39% 61%,0 50%,39% 39%);filter:drop-shadow(0 0 10px rgba(255,225,74,.9))}
.beam{position:absolute;left:-200px;top:120px;width:1500px;height:220px;transform:rotate(-12deg);
 background:linear-gradient(90deg,transparent,rgba(130,180,255,.12) 30%,rgba(255,255,255,.16) 50%,rgba(200,120,255,.12) 70%,transparent);filter:blur(18px)}
.plate{position:absolute;left:52px;width:976px;border-radius:26px;transform:rotate(2.2deg);
 background:linear-gradient(120deg,#ffe14a,#ff5ccf 55%,#7a4bff);box-shadow:0 0 50px rgba(255,92,207,.45)}
.panel{border:6px solid #fff!important;box-shadow:0 20px 50px rgba(0,0,0,.55)!important;transform:rotate(-1.4deg)!important}
.panel::after{content:"";position:absolute;inset:0;background:linear-gradient(160deg,rgba(255,255,255,.18),transparent 30%,transparent 70%,rgba(20,10,70,.35));pointer-events:none}
.rows{counter-reset:c}
.row::after{counter-increment:c;content:counter(c,decimal-leading-zero)!important;inset:auto!important;right:22px!important;top:10px!important;background:none!important;font-family:AN;font-size:64px;line-height:1;color:transparent;-webkit-text-stroke:2px rgba(255,255,255,.28);transform:skewX(-10deg)}
.row{background:linear-gradient(150deg,color-mix(in srgb,var(--r) 42%,#1d1660) 0%,#1a1453 40%,#100c3a 100%)!important}
.tile{box-shadow:0 0 0 4px rgba(255,255,255,.9),0 16px 30px rgba(0,0,0,.5)}
.tile::after{content:"";position:absolute;inset:0;background:linear-gradient(155deg,rgba(255,255,255,.28),transparent 28%);pointer-events:none}
.info,.wcard{box-shadow:inset 0 0 0 3px rgba(255,255,255,.14)}

/* --- v7: header band --- */
.hline{position:absolute;left:60px;right:60px;top:214px;height:3px;border-radius:2px;background:linear-gradient(90deg,#ffe14a,#ff5ccf 40%,#7a4bff 70%,rgba(122,75,255,0));box-shadow:0 0 14px rgba(255,92,207,.55)}
/* --- v6: polished gloss + bigger type --- */
.title{text-shadow:0 7px 0 #2a1470,0 12px 26px rgba(0,0,0,.55),0 0 40px rgba(150,90,255,.45)!important}
.title em{text-shadow:0 7px 0 #9a5a00,0 12px 26px rgba(0,0,0,.55),0 0 34px rgba(255,210,60,.45)}
.kick{font-size:36px;text-shadow:0 3px 0 rgba(0,0,0,.45)}
.cnum{box-shadow:0 3px 0 rgba(0,0,0,.35)}
.row{padding:20px 24px 24px 28px!important;box-shadow:inset 0 0 0 2px rgba(255,255,255,.16),inset 0 2px 0 rgba(255,255,255,.35)}
.row::after{background:linear-gradient(180deg,rgba(255,255,255,.17),rgba(255,255,255,.04) 38%,transparent 55%)!important}
.row .k s{font-size:29px!important;padding:4px 16px!important;box-shadow:0 4px 0 rgba(0,0,0,.35)}
.row .v{font-size:31px!important;line-height:1.22!important;text-shadow:0 2px 6px rgba(0,0,0,.45)}
.tile .nm{text-shadow:0 3px 0 rgba(0,0,0,.6)}
.g4 .tile .nm{font-size:26px}.g4 .tile .ty{font-size:18px;letter-spacing:1.5px}
.tile .ty{font-size:19px}
.tile::after{background:linear-gradient(160deg,rgba(255,255,255,.34),rgba(255,255,255,.06) 30%,transparent 45%)!important}
.info{box-shadow:inset 0 0 0 2px rgba(255,255,255,.18),inset 0 2px 0 rgba(255,255,255,.4)!important}
.info::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(170deg,rgba(255,255,255,.14),transparent 40%)}
.info .wn{font-size:48px;text-shadow:0 4px 0 rgba(0,0,0,.45)}
.info .wk{font-size:23px}
.info .wd{font-size:var(--wd,34px);line-height:1.22}
.info .sp{font-size:21px}
.wcard{box-shadow:inset 0 0 0 2px rgba(255,255,255,.18),inset 0 2px 0 rgba(255,255,255,.4)!important}
.wcard::before{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(170deg,rgba(255,255,255,.12),transparent 38%)}
.wcard .wn{text-shadow:0 5px 0 rgba(0,0,0,.45)}
.wcard .wd{font-size:29px}
.chips i{font-size:17px}.chips b{font-size:42px}
.panel{box-shadow:0 0 0 2px rgba(0,0,0,.25),0 24px 60px rgba(0,0,0,.6),0 0 60px rgba(160,90,255,.35)!important}
.panel::before{content:"";position:absolute;inset:0;z-index:2;pointer-events:none;background:linear-gradient(115deg,transparent 35%,rgba(255,255,255,.16) 45%,transparent 55%)}
.bubble{font-size:34px;box-shadow:0 8px 0 rgba(0,0,0,.25)}
.src{font-size:20px;opacity:.82}
"""


def sec_html(s):
    return (f'<span class="cnum">{E(s["chap"])}</span>' if s.get('chap') else '') + E(s['sec'])


def img_html(name, label):
    if name and os.path.exists(os.path.join(R.HERE, IMG_DIR, name)):
        return f'<img src="/{IMG_DIR}/{E(name)}">'
    return f'<div class="ph"><b>OFFICIAL IMAGE</b><span>{E(label or name or "")}</span></div>'


def burst(txt, left, top, rot=-8, scale=1.0):
    return (f'<div class="bwrap" style="left:{left}px;top:{top}px;transform:scale({scale})">'
            f'<div class="burst"><i>{txt}</i></div></div>')


def prog(i, n):
    return '<div class="prog">' + ''.join(f'<i class="{"on" if k == i else ""}"></i>' for k in range(n)) + '</div>'


def fx_html(i):
    import random
    r = random.Random(i * 7 + 3); out = '<div class="beam"></div><div class="fx">'
    for _ in range(46):
        z = r.choice([4, 5, 6, 8, 10, 14]); bl = 0 if z < 9 else 2; x, y = r.randint(0, 1070), r.randint(0, 1430)
        if 170 < y < 380 and x < 930: continue  # keep the title band clean
        out += f'<i style="left:{x}px;top:{y}px;width:{z}px;height:{z}px;opacity:{r.uniform(.25, .8):.2f};filter:blur({bl}px)"></i>'
    for x, y, z in [(r.randint(950, 1000), r.randint(250, 320), 44), (r.randint(30, 90), r.randint(1325, 1350), 34)]:
        out += f'<u class="spk" style="left:{x}px;top:{y}px;width:{z}px;height:{z}px"></u>'
    return out + '</div>'


def page(body, d, i, n, speed=False):
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            + '<div class="bgimg"></div><div class="dots"></div><div class="speed"></div><div class="storm"></div>' + fx_html(i)
            + '<div class="hline"></div>' + f'<div class="hdr"><img class="fnlogo" src="/{IMG_DIR}/fn_logo.png"><div class="chip">FORTNITE</div><div class="chip c2">{E(d["hdr"])}</div></div>'
            + '<img class="logo" src="/assets/logo.png">' + body + prog(i, n)
            + '<script>document.fonts.ready.then(()=>{const im=[...document.images];Promise.all(im.map(x=>x.complete?1:new Promise(r=>{x.onload=x.onerror=r})))'
              '.then(()=>document.body.setAttribute("data-ready",1))})</script></body></html>')


def rows_html(rows, top, big=False):
    return f'<div class="rows{" big" if big else ""}" style="top:{top}px">' + ''.join(
        f'<div class="row"><div class="k"><s>{E(k)}</s></div><div class="v"><span>{v}</span></div></div>' for k, v in rows) + '</div>'


def cover(d, n):
    c = d['cover']
    b = (f'<div class="plate" style="top:246px;height:540px"></div><div class="panel" style="top:240px;height:540px;">{img_html(c.get("img"), c.get("img_label"))}</div>'
         + (burst(c['burst'], 600, 228, 0) if c.get('burst') else '')
         + f'<div class="kick" style="position:absolute;left:60px;top:790px">{E(c["kicker"])}</div>'
         + f'<div class="title out" style="position:absolute;left:70px;top:842px;font-size:{c.get("size", 136)}px">{c["big"]}</div>'
         + rows_html(c['rows'], c.get('rows_top', 1130))
         + (f'<div class="toc" style="top:{c.get("toc_top", 1290)}px">' + ''.join(f'<span><b>{i + 1:02d}</b>{E(t)}</span>' for i, t in enumerate(c['toc'])) + '</div>' if c.get('toc') else '')
         )
    return page(b, d, 0, n, speed=True)


def slide(s, d, i, n):
    if s.get('type'):
        return special(s, d, i, n)
    two = '<br>' in s['title']; size = s.get('size', 104)
    t_end = 290 + int(size * .98 * (2 if two else 1))
    top = s.get('img_top', t_end + 34); h = s.get('img_h', 840 - top)
    if not s.get('img') and not s.get('img_label'):
        return page(f'<div class="kick" style="position:absolute;left:60px;top:240px">{sec_html(s)}</div>'
                    f'<div class="title out" style="position:absolute;left:70px;top:290px;font-size:{size}px">{s["title"]}</div>'
                    + (burst(s['burst'], 790, 290, 0, 1) if s.get('burst') else '')
                    + rows_html(s['rows'], s.get('rows_top', t_end + 150), big=True), d, i, n)
    b = (f'<div class="kick" style="position:absolute;left:60px;top:240px">{sec_html(s)}</div>'
         f'<div class="title out" style="position:absolute;left:70px;top:290px;font-size:{size}px">{s["title"]}</div>'
         f'<div class="plate" style="top:{top + 6}px;height:{h}px"></div>'
         f'<div class="panel" style="top:{top}px;height:{h}px;">{img_html(s.get("img"), s.get("img_label"))}</div>'
         + (burst(s['burst'], s.get('burst_left', 790), s.get('burst_top', top - 26), 0, 1) if s.get('burst') else '')
         + rows_html(s['rows'], s.get('rows_top', top + h - 40))
         + (f'<div class="src">{E(s["src"])}</div>' if s.get('src') else ''))
    return page(b, d, i, n)


def tile_html(t, h):
    im = t.get('img'); full = ' class="full"' if t.get('full') else ''
    img = f'<img{full} src="/{IMG_DIR}/{E(im)}">' if im else ''
    return (f'<div class="tile r-{t.get("rarity", "rare")}" style="height:{h}px">{img}'
            + (f'<div class="tag">{E(t["tag"])}</div>' if t.get('tag') else '')
            + f'<div class="band"><div class="nm">{E(t["name"])}</div><div class="ty">{E(t["type"])}</div></div><div class="bar"></div></div>')


def head_html(s, size):
    return (f'<div class="kick" style="position:absolute;left:60px;top:240px">{sec_html(s)}</div>'
            f'<div class="title out" style="position:absolute;left:70px;top:290px;font-size:{size}px">{s["title"]}</div>'
            + (burst(s['burst'], s.get('burst_left', 790), s.get('burst_top', 290), 0, 1) if s.get('burst') else ''))


RCOL = {'common': '#c9cbd6', 'uncommon': '#9cff5c', 'rare': '#6fd3ff', 'epic': '#e09bff', 'legendary': '#ffbe5c', 'infinite': '#ff7ad1'}


def special(s, d, i, n):
    size = s.get('size', 104); two = '<br>' in s['title']
    t_end = 290 + int(size * .98 * (2 if two else 1))
    top = s.get('top', t_end + 40)
    b = head_html(s, size)
    if s['type'] == 'tiles':
        cols = s.get('cols', 3); h = s.get('tile_h', 300)
        b += (f'<div class="grid{" g4" if cols == 4 else ""}" style="top:{top}px;grid-template-columns:repeat({cols},1fr)">'
              + ''.join(tile_html(t, t.get('h', h)) for t in s['tiles']) + '</div>')
        if s.get('rows'):
            nr = -(-len(s['tiles']) // cols)
            b += rows_html(s['rows'], s.get('rows_top', top + nr * h + (nr - 1) * 18 + 34))
        if s.get('foot'):
            b += f'<div class="src" style="bottom:128px;opacity:.95;font-size:23px">{s["foot"]}</div>'
    elif s['type'] == 'weapons':
        b += f'<div style="position:absolute;left:60px;width:960px;top:{top}px;display:flex;flex-direction:column;gap:18px;filter:drop-shadow(0 16px 24px rgba(0,0,0,.5))">'
        for w in s['weapons']:
            rar = ''.join(f'<span style="background:{RCOL[k]}">{E(v)}</span>' for k, v in w.get('rar', []))
            b += (f'<div class="wcard r-{w["rarity"]}"><div class="wt"><div class="wn">{E(w["name"])}</div><div class="wk">{E(w["kind"])}</div></div>'
                  f'<div class="wd">{w["desc"]}</div><div class="chips">'
                  + ''.join(f'<div><i>{E(k)}</i><b>{E(v)}</b></div>' for k, v in w['stats']) + '</div>'
                  + (f'<div class="rar">{rar}</div>' if rar else '') + '</div>')
        b += '</div>'
        if s.get('rows'):
            b += rows_html(s['rows'], s.get('rows_top', 1110))
        if s.get('foot'):
            b += f'<div class="src" style="bottom:128px;opacity:.95;font-size:21px">{s["foot"]}</div>'
    elif s['type'] == 'info':
        h = s.get('tile_h', 420)
        b += f'<div class="grid" style="top:{top}px;grid-template-columns:repeat(2,1fr);filter:drop-shadow(0 16px 24px rgba(0,0,0,.5));--wd:{s.get("wd", 34)}px">'
        for w in s['items']:
            b += (f'<div class="info r-{w["rarity"]}" style="height:{h}px"><div class="wn">{E(w["name"])}</div><div class="wk">{E(w["kind"])}</div>'
                  f'<div class="wd">{w["desc"]}</div>' + (f'<div class="sp">{E(w["spawn"])}</div>' if w.get('spawn') else '') + '</div>')
        b += '</div>'
        if s.get('rows'):
            b += rows_html(s['rows'], s.get('rows_top', top + 2 * h + 60))
        if s.get('foot'):
            b += f'<div class="src" style="bottom:128px;opacity:.95;font-size:21px">{s["foot"]}</div>'
    elif s['type'] == 'duo':
        h = s.get('tile_h', 470)
        b += (f'<div class="grid" style="top:{top}px;grid-template-columns:repeat(2,1fr)">'
              + ''.join(tile_html(t, h) for t in s['tiles']) + '</div>')
        b += rows_html(s['rows'], top + h + 36)
    return page(b, d, i, n)


def cta(d, n):
    c = d['cta']
    y0 = c.get('top', 230 if c.get('img') else 400) + 30
    b = (f'<div class="title out" style="position:absolute;left:70px;top:{y0}px;font-size:{c.get("size", 128)}px">{c["title"]}</div>'
         f'<div class="bubble" style="left:70px;top:{y0 + 410}px;width:{c.get("bubble_w", 680)}px">{c["bubble"]}</div>'
         + (f'<div class="panel" style="top:820px;height:400px;">{img_html(c.get("img"), c.get("img_label"))}</div>' if c.get('img') else '')
         + (f'<img src="/{IMG_DIR}/{E(c["cut"])}" style="position:absolute;left:{(1080 - c.get("cut_w", 960)) // 2}px;top:{c.get("cut_top", 700)}px;width:{c.get("cut_w", 960)}px;filter:drop-shadow(0 24px 40px rgba(5,4,40,.55))">' if c.get('cut') else '')
         + (rows_html(c['rows'], c.get('rows_top', 800)) if c.get('rows') else '')
         + burst('SAVE THIS', 780, y0 + 310, 0, 1)
         + f'<div class="src" style="bottom:172px;opacity:.95;font-size:26px">{E(c["follow"])}</div>'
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
            open(os.path.join(tmp, nm + '.html'), 'w').write(h)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/{nm}.html')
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
