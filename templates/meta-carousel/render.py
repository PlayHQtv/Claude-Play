"""__BRx06__ META carousel generator (design v3 "digital HUD", approved 29.10.2026).
Usage: python3 render.py data/<file>.json [out_dir]
Slides: cover, one per weapon, cta. 1080x1440 (3:4) JPG. All components are free (OFL fonts, own textures/icons, ISNet cutouts)."""
import json, os, re, sys, html, threading, functools, http.server, socketserver

HERE = os.path.dirname(os.path.abspath(__file__))
E = html.escape

CSS = """
@font-face{font-family:Anton;src:url(/assets/fonts/Anton-Regular.ttf)}
@font-face{font-family:Raj;src:url(/assets/fonts/Rajdhani-Bold.ttf);font-weight:700}
@font-face{font-family:Raj;src:url(/assets/fonts/Rajdhani-SemiBold.ttf);font-weight:600}
@font-face{font-family:Raj;src:url(/assets/fonts/Rajdhani-Medium.ttf);font-weight:500}
*{margin:0;padding:0;box-sizing:border-box}
:root{--y:#ffd400;--g1:#fff3c4;--g2:#e9c062;--g3:#a8761c}
body{width:1080px;height:1440px;overflow:hidden;background:#070707;font-family:Raj;color:#fff;position:relative}
.bg{position:absolute;inset:0;background:radial-gradient(ellipse 620px 300px at 560px 690px,rgba(255,200,60,.22),transparent 70%),radial-gradient(ellipse 900px 700px at 900px 200px,rgba(255,212,0,.07),transparent 70%),linear-gradient(180deg,#0d0d0c 0%,#080807 55%,#050505 100%)}
.topo{position:absolute;inset:0;background:url(/assets/topo.png)}
.streak{position:absolute;width:1600px;height:2px;background:linear-gradient(90deg,transparent,rgba(255,212,0,.45),transparent);transform:rotate(-32deg)}
.vign{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(0,0,0,.6) 100%)}
.corner{position:absolute;width:80px;height:80px;border-color:rgba(255,212,0,.8);border-style:solid}
.top{position:absolute;left:60px;top:134px;display:flex;align-items:center;gap:18px}
.cod{font-family:Anton;font-size:30px;letter-spacing:1px;color:#f3f3f3}
.dmz{font-family:Anton;font-size:26px;color:var(--y);padding:0 12px;line-height:38px;border:1px solid rgba(255,212,0,.6);background:linear-gradient(135deg,rgba(255,212,0,.18),rgba(255,212,0,.04))}
.logo{position:absolute;right:170px;top:118px;width:96px;filter:drop-shadow(0 6px 18px rgba(0,0,0,.6))}
.top:has(.glogo){top:108px}
.glogo{display:block;height:66px;filter:drop-shadow(0 4px 12px rgba(0,0,0,.7))}
.gr{display:inline-block;-webkit-mask-image:url(/assets/grunge.png);-webkit-mask-size:1400px 700px}
.w{color:#ededed}
.gold{background:linear-gradient(170deg,var(--g1) 0%,var(--g2) 35%,var(--g3) 60%,#f5d27a 80%,var(--g2) 100%);-webkit-background-clip:text;color:transparent;-webkit-mask-position:400px 120px}
.fit{position:absolute;left:62px;font-family:Anton;line-height:1;letter-spacing:4px;white-space:nowrap}
.hud{background:linear-gradient(180deg,rgba(18,17,12,.92),rgba(8,8,7,.92));border:1px solid rgba(255,212,0,.28);position:relative;clip-path:polygon(0 0,calc(100% - 22px) 0,100% 22px,100% 100%,22px 100%,0 calc(100% - 22px))}
.hud::before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(255,255,255,.025) 0 1px,transparent 1px 4px);pointer-events:none}
.hud::after{content:"";position:absolute;left:0;top:0;width:34px;height:3px;background:var(--y);box-shadow:0 0 10px rgba(255,212,0,.7)}
.foot{position:absolute;left:0;right:0;top:1395px;text-align:center;font-weight:700;font-size:24px;letter-spacing:8px;color:#9a9a9a}
.foot b{color:var(--y)}
.sub{position:absolute;left:70px;font-weight:700;font-size:54px;letter-spacing:15px;color:#f2f2f2;white-space:nowrap}
.cls{position:absolute;left:70px;font-size:38px;font-weight:600;letter-spacing:2px;display:flex;align-items:center;gap:14px;color:#cfcfcf}
.cls i{display:block;width:44px;height:5px;background:var(--y)}
.cls b{color:var(--y);font-weight:700}
.rank{position:absolute;right:150px;top:400px;text-align:right}
.rank small{display:block;font-size:24px;letter-spacing:6px;color:#bdbdbd;font-weight:700}
.rank strong{font-family:Anton;font-size:70px;line-height:1;background:linear-gradient(170deg,var(--g1),var(--g2) 45%,var(--g3));-webkit-background-clip:text;color:transparent}
.gunbox{position:absolute;left:30px;width:1020px;display:grid;place-items:center}
.gun{max-width:1000px;transform:rotate(-4deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.85)) drop-shadow(0 0 2px rgba(255,220,140,.35))}
.floor{position:absolute;left:190px;width:700px;height:40px;border-radius:50%;background:radial-gradient(ellipse,rgba(255,212,0,.35),transparent 70%);filter:blur(6px)}
.line{position:absolute;left:150px;width:780px;height:2px;background:linear-gradient(90deg,transparent,rgba(255,212,0,.7),transparent)}
.hdr{position:absolute;left:50px;right:145px;top:862px;height:64px;display:flex;align-items:center;padding:0 30px}
.hdr span{font-weight:700;font-size:30px;letter-spacing:10px}
.ticks{margin-left:auto;display:flex;align-items:center;gap:18px}
.ticks i{display:block;width:120px;height:10px;background:repeating-linear-gradient(90deg,rgba(255,212,0,.6) 0 2px,transparent 2px 10px)}
.ticks em{font-style:normal;font-size:23px;letter-spacing:6px;color:var(--y);font-weight:700}
.grid{position:absolute;left:50px;right:145px;top:938px;display:grid;grid-template-columns:1fr 1fr;gap:12px}
.t{height:100px;display:flex;align-items:center;gap:14px;padding:0 12px}
.ic{width:118px;height:74px;flex:none;position:relative;display:grid;place-items:center;background:linear-gradient(rgba(255,212,0,.06) 1px,transparent 1px) 0 0/12px 12px,linear-gradient(90deg,rgba(255,212,0,.06) 1px,transparent 1px) 0 0/12px 12px,radial-gradient(ellipse at 50% 50%,rgba(255,212,0,.10),rgba(0,0,0,0) 70%);border:1px solid rgba(255,212,0,.18)}
.ic::before,.ic::after{content:"";position:absolute;width:12px;height:12px;border-color:var(--y);border-style:solid}
.ic::before{left:-1px;top:-1px;border-width:2px 0 0 2px}.ic::after{right:-1px;bottom:-1px;border-width:0 2px 2px 0}
.ic img{width:110px}
.num{position:absolute;right:14px;top:8px;font-size:15px;font-weight:700;letter-spacing:3px;color:rgba(255,212,0,.45)}
.tx b{display:block;white-space:nowrap;font-weight:700;font-size:27px;color:#fff;letter-spacing:1px;line-height:1.05}
.tx small{display:block;font-weight:700;font-size:17px;color:var(--y);letter-spacing:4px;margin-top:5px}
.save{background:linear-gradient(135deg,#ffe88f,#e9c062 50%,#b8862a);border:none}
.save::after{background:#111;box-shadow:none}
.save .tx{padding-left:14px}
.save .tx b{color:#140f00;font-family:Anton;font-size:38px;font-weight:400;letter-spacing:1px}
.save .tx small{color:#3a2a00;letter-spacing:4px;font-size:17px;margin:0 0 2px}
.kicker{position:absolute;left:70px;font-weight:700;font-size:34px;letter-spacing:14px;color:var(--y)}
.card{position:absolute;width:430px;height:262px}
.card .badge{position:absolute;left:18px;top:18px;font-family:Anton;font-size:44px;line-height:60px;width:60px;text-align:center;color:#140f00;background:linear-gradient(135deg,#ffe88f,#e9c062 50%,#b8862a);clip-path:polygon(0 0,100% 0,100% 70%,70% 100%,0 100%)}
.card .cimg{position:absolute;left:20px;right:20px;top:56px;height:128px;display:grid;place-items:center}
.card .cimg img{max-width:350px;max-height:115px;filter:drop-shadow(0 16px 12px rgba(0,0,0,.8))}
.card .nm{position:absolute;left:22px;bottom:22px;font-weight:700;font-size:28px;letter-spacing:2px}
.card .cl{position:absolute;right:20px;bottom:30px;font-weight:700;font-size:15px;letter-spacing:3px;color:var(--y)}
.swipe{position:absolute;left:0;right:0;text-align:center;font-weight:700;font-size:34px;letter-spacing:12px;color:var(--y)}
.row{position:absolute;left:50px;right:150px;height:96px;display:flex;align-items:center;gap:24px;padding:0 26px}
.row .n{font-family:Anton;font-size:56px;width:70px;text-align:center;background:linear-gradient(170deg,var(--g1),var(--g2) 45%,var(--g3));-webkit-background-clip:text;color:transparent}
.row img{width:180px;max-height:76px;object-fit:contain;filter:drop-shadow(0 10px 8px rgba(0,0,0,.8))}
.row b{font-weight:700;font-size:34px;letter-spacing:3px}
.row small{margin-left:auto;font-weight:700;font-size:22px;letter-spacing:5px;color:var(--y)}
"""

FRAME = """<div class="bg"></div><div class="topo"></div>
<div class="streak" style="left:-300px;top:560px"></div><div class="streak" style="left:200px;top:1260px;opacity:.6"></div>
<div class="vign"></div>
<div class="corner" style="left:28px;top:28px;border-width:3px 0 0 3px"></div><div class="corner" style="right:28px;top:28px;border-width:3px 3px 0 0"></div>
<div class="corner" style="left:28px;bottom:28px;border-width:0 0 3px 3px"></div><div class="corner br" style="right:28px;bottom:28px;border-width:0 3px 3px 0"></div>
<div class="top"><div class="cod">{game}</div><div class="dmz">{badge}</div></div>
<img class="logo" src="/assets/logo.png">"""

# Auto-fit: shrink every .fit element until it is <= data-max px wide.
FITJS = """<script>document.fonts.ready.then(()=>{for(const e of document.querySelectorAll('.fit,.shrink')){let s=+e.dataset.size;e.style.fontSize=s+'px';while(e.scrollWidth>+e.dataset.max&&s>16){s-=2;e.style.fontSize=s+'px'}if(e.dataset.zone){const[t,h]=e.dataset.zone.split(',').map(Number);e.style.top=(t+(h-s)/2)+'px'}}document.body.dataset.ready=1})</script>"""


def save_jpg(im, path, quality=95):
    """JPEG q95, 4:4:4 chroma, then a lossless mozjpeg pass (same pixels, smaller file -> less re-compression on TikTok)."""
    import io
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=quality, subsampling=0, optimize=True)
    data = buf.getvalue()
    try:
        import mozjpeg_lossless_optimization as mz
        data = mz.optimize(data)
    except ImportError:
        pass
    open(path, 'wb').write(data)


def cutout_html(k):
    """Free-standing operator cut-out BEHIND the title (put it first in the body), bleeding off the right edge, fading out at the bottom.
    Layers: padded outer div = bottom fade mask, inner div = rim glow + shadow, img. The glow is drawn on the full figure
    and faded together with it, and the 60px padding keeps the mask box from cutting the glow into a hard rectangle
    (verifier 19.11.2026)."""
    p = 60
    hide = '<style>.corner.br{display:none}</style>' if k.get('hide_br') else ''  # figure covers the bottom-right corner
    return hide + (f'<div style="position:absolute;right:{k.get("right", 0) - p}px;top:{k["top"] - p}px;width:{k["w"]}px;padding:{p}px;'
            f'-webkit-mask-image:linear-gradient(180deg,#000 {k.get("fade", 62)}%,transparent 98%)">'
            '<div style="filter:' + ('drop-shadow(0 0 2px rgba(255,214,120,.95)) drop-shadow(0 0 14px rgba(255,190,60,.45)) ' if k.get('rim') else '')
            + f'drop-shadow(-22px 12px 30px rgba(0,0,0,.9)) brightness({k.get("bright", 1.04)})">'
            f'<img src="/_build/s1/{k["img"]}" style="display:block;width:100%"></div></div>')


GAME_LOGO = '/_build/s1/logo_mw4.png'  # official MW4 wordmark, private (_build is git-ignored)


def frame(d):
    """EVERY MW4 slide (cover + inner slides, user 11.11.2026) shows the official game logo instead of the
    'CALL OF DUTY · MW4' text. Set "cover_logo": 0 to switch it off for a non-MW4 game."""
    f = FRAME.format(game=E(d.get('game', 'CALL OF DUTY · MW4')), badge=E(d.get('badge', 'DMZ')))
    mw4 = any(k in d.get('game', 'CALL OF DUTY · MW4').upper() for k in ('MW4', 'MODERN WARFARE', 'WARZONE', 'DMZ', 'CALL OF DUTY'))
    if d.get('cover_logo', 1 if mw4 else 0) and os.path.exists(os.path.join(HERE, GAME_LOGO.lstrip('/'))):
        f = f.replace(f'<div class="cod">{E(d.get("game", "CALL OF DUTY · MW4"))}</div>', f'<img class="glogo" src="{d.get("logo", GAME_LOGO)}">', 1)
    return f


# GLASS STYLE = standard since 20.11.2026 (user: "So ist es gut"): darker smoked-glass cards, subtle aurora light,
# topo pattern re-layered above the light. Opt out per post with "style": "hud".
GLASS = """<style>
.aurora{position:absolute;inset:0;z-index:0;pointer-events:none;
 background:radial-gradient(circle at 82% 28%,rgba(255,170,30,.24),transparent 38%),
 radial-gradient(circle at 12% 70%,rgba(40,100,220,.16),transparent 42%),
 radial-gradient(circle at 70% 88%,rgba(230,100,30,.12),transparent 40%);filter:blur(30px);mix-blend-mode:screen;opacity:.85}
.topo2{position:absolute;inset:0;z-index:0;background:url(/assets/topo.png);opacity:.75;mix-blend-mode:screen;pointer-events:none}
.hud{background:linear-gradient(135deg,rgba(255,255,255,.09),rgba(255,255,255,.02)),rgba(6,6,8,.45) !important;
 backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);
 border:1px solid rgba(255,255,255,.22) !important;border-radius:24px;clip-path:none !important;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.35),inset 0 -1px 0 rgba(255,255,255,.06),0 24px 48px rgba(0,0,0,.5)}
.hud::before{background:linear-gradient(180deg,rgba(255,255,255,.10),transparent 45%) !important;border-radius:24px}
.hud::after{left:24px !important;top:-1px !important;width:60px !important;height:3px !important;border-radius:3px}
.hud.save{background:linear-gradient(135deg,rgba(255,214,90,.85),rgba(200,140,20,.75)) !important}
.hud.save::after{background:rgba(255,255,255,.75) !important}
</style><div class="aurora"></div><div class="topo2"></div>"""


def wallpaper_html(w):
    """Official key art as a dimmed background layer (user 24.11.2026: official wallpapers in the background).
    Sits above the base gradient and under the glass layer; the topo pattern stays on top (topo2, screen blend).
    Keys: img (in _build/s1, official Activision press key art, no faces behind text), bright, sat, pos (CSS background-position),
    top/bottom (mask fade stops in %, the image fades to black towards the edges so text keeps its contrast)."""
    if not w:
        return ''
    t, b = w.get('top', 18), w.get('bottom', 70)
    return (f'<div style="position:absolute;inset:0;background:url(/_build/s1/{w["img"]}) {w.get("pos", "center")}/cover no-repeat;'
            f'filter:brightness({w.get("bright", .55)}) saturate({w.get("sat", .9)}) contrast(1.05);'
            f'-webkit-mask-image:linear-gradient(180deg,rgba(0,0,0,{w.get("edge", .25)}) 0%,#000 {t}%,#000 {b}%,rgba(0,0,0,.22) {b + 12}%,rgba(0,0,0,{w.get("edge", .25)}) 100%)"></div>'
            '<div style="position:absolute;inset:0;background:radial-gradient(ellipse 760px 900px at 50% 48%,transparent 40%,rgba(0,0,0,.55) 100%)"></div>')


# FADE_RIGHT = STANDARD (user 26./27.11.2026: "Die Glaskasten können auch auslaufen zum rechten Ende hin" + "Alle sollen so auslaufen" + "auch die Linien Kasten"): every glass box runs out
# to the right canvas edge and fade softly instead of ending in a hard border. Text keeps its place (padding-right).
FADE_RIGHT = """<style>
.hud:not(.save):not(.s1hero){background:none !important;border-color:transparent !important;box-shadow:none !important;
 backdrop-filter:none !important;-webkit-backdrop-filter:none !important;isolation:isolate;overflow:visible}
.hud:not(.save):not(.s1hero)::before{content:"";position:absolute;top:0;bottom:0;left:0;right:0;z-index:-1;pointer-events:none;
 background:linear-gradient(180deg,rgba(255,255,255,.10),transparent 45%),linear-gradient(135deg,rgba(255,255,255,.09),rgba(255,255,255,.02)),rgba(6,6,8,.45) !important;
 border:1px solid rgba(255,255,255,.22);border-right:none;border-radius:24px 0 0 24px !important;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.35),inset 0 -1px 0 rgba(255,255,255,.06);
 backdrop-filter:blur(22px) saturate(150%);-webkit-backdrop-filter:blur(22px) saturate(150%);
 -webkit-mask-image:linear-gradient(90deg,#000 0,#000 45%,transparent 100%);mask-image:linear-gradient(90deg,#000 0,#000 45%,transparent 100%)}
.hud.ru::before,.hud.st::before,.hud.row::before,.hud.hdr::before,.grid>.t.hud:nth-child(2n):not(.save)::before{right:-240px;
 -webkit-mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 330px),transparent 100%);mask-image:linear-gradient(90deg,#000 0,#000 calc(100% - 330px),transparent 100%)}
</style>"""


GLASS_IMG_BUG = re.compile(r'class="[^"]*\\bhud\\b[^"]*"[^>]*style="[^"]*background-image:url')


def page(body, d):
    # Guard (26.11.2026): the glass .hud rule sets background with !important and wipes a background-image that sits on the
    # same element (empty key-art frame on the Reloaded example). Images on .hud elements must use an inline
    # "background:url(...) ... !important" or an inner element.
    if d.get('style', 'glass') == 'glass' and GLASS_IMG_BUG.search(body):
        raise ValueError('glass style would hide a background-image on a .hud element - use inline background:... !important or an inner div')
    f = frame(d)
    if d.get('wallpaper'):
        f = f.replace('<div class="topo"></div>', '<div class="topo"></div>' + wallpaper_html(d['wallpaper']), 1)
        f = re.sub(r'<div class="streak"[^>]*></div>', '', f)  # the thin diagonal light lines read as stray lines over key art (verifier 24.11.)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
            + f + (GLASS if d.get('style', 'glass') == 'glass' else '') + (FADE_RIGHT if d.get('fade_right', True) and d.get('style', 'glass') == 'glass' else '') + body
            + f'<div class="foot">{d.get("footer", "FOLLOW <b>@__BRx00__</b> FOR DAILY MW4 META")}</div>' + FITJS + '</body></html>')


def title_html(white, gold, top, size=250, max_w=950, mask=None):
    """One line if it fits at >=200px, otherwise white on line 1 and gold on line 2."""
    if len(white) + len(gold) <= 10:
        return (f'<div class="fit" style="top:{top}px" data-size="{size}" data-max="{max_w}" data-zone="{top},{size + 10}">'
                f'<span class="gr w">{E(white)}</span><span class="gr gold" style="margin-left:28px">{E(gold)}</span></div>')
    h = size // 2
    return (f'<div class="fit" style="top:{top}px" data-size="{h}" data-max="{max_w}"><span class="gr w">{E(white)}</span></div>'
            f'<div class="fit" style="top:{top + h + 6}px" data-size="{h}" data-max="{max_w}"><span class="gr gold"{f' style="-webkit-mask-position:{mask}"' if mask else ''}>{E(gold)}</span></div>')


def gun_html(img, br, glow=None, top=520, height=320, maxh=290):
    """Weapon render on the build slide. glow: None (classic) | 'aura' (soft gold halo) | 'sheen' (halo + light sweep over the metal)
    | 'hero' (sheen + rim light + floor reflection)."""
    src = f'/weapons/{img}'
    base = 'drop-shadow(0 40px 30px rgba(0,0,0,.85)) drop-shadow(0 0 2px rgba(255,220,140,.35))'
    if glow == 'edge':  # tight gold outline glow (small radius, no big blur halo)
        base = 'drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.5))'
    if glow == 'edge2':  # same, a bit stronger
        base = 'drop-shadow(0 0 1.5px rgba(255,230,160,1)) drop-shadow(0 0 4px rgba(255,196,64,.55))'
    if glow in ('aura', 'sheen', 'hero'):
        base = ('drop-shadow(0 34px 26px rgba(0,0,0,.85)) drop-shadow(0 0 3px rgba(255,226,150,.55)) '
                'drop-shadow(0 0 16px rgba(255,196,64,.38)) drop-shadow(0 0 46px rgba(255,170,30,.22))')
    im = f'<img style="display:block;max-height:{maxh}px;max-width:860px;filter:{base} brightness({br}) contrast(1.08)" src="{src}">'
    lay = ''
    if glow in ('sheen', 'hero'):  # light sweep, clipped to the weapon's own silhouette
        lay += (f'<div style="position:absolute;inset:0;-webkit-mask:url({src}) center/100% 100% no-repeat;mix-blend-mode:screen;'
                'background:linear-gradient(118deg,transparent 22%,rgba(255,236,190,.10) 30%,rgba(255,240,205,.30) 36%,rgba(255,236,190,.10) 42%,transparent 52%)"></div>')
    if glow == 'hero':  # warm rim light from top-left, clipped to the silhouette
        lay += (f'<div style="position:absolute;inset:0;-webkit-mask:url({src}) center/100% 100% no-repeat;mix-blend-mode:screen;'
                'background:radial-gradient(120% 90% at 0% 0%,rgba(255,206,110,.45),transparent 50%)"></div>')
    wrap = 'filter:drop-shadow(0 34px 26px rgba(0,0,0,.85));' if glow in ('edge', 'edge2') else ''  # dark shadow separately, so the gold edge stays tight
    gun = f'<div style="position:relative;display:inline-block;transform:rotate(-4deg);{wrap}">{im}{lay}</div>'
    refl = ''
    if False:  # floor reflection: hidden behind the ATTACHMENTS bar on build slides -> off
        refl = (f'<div style="position:absolute;left:0;right:0;top:{height - 8}px;display:grid;place-items:center;opacity:.22;'
                '-webkit-mask-image:linear-gradient(180deg,#000,transparent 45%)">'
                f'<img style="display:block;max-height:{maxh}px;max-width:860px;transform:rotate(4deg) scaleY(-1);filter:blur(1.5px) brightness({br})" src="{src}"></div>')
    return f'<div class="gunbox" style="top:{top}px;height:{height}px;width:900px">{gun}</div>' + refl.replace('position:absolute;left:0;right:0;', f'position:absolute;left:90px;width:900px;', 1)


def weapon_slide(w, d):
    tiles = ''.join(
        f'<div class="t hud"><span class="num">{i + 1:02d}</span><div class="ic"><img src="/assets/icons/{a["type"]}.svg"></div>'
        + (f'<div class="tx"><b class="shrink" data-size="27" data-max="226">{E(a["name"])}</b>' if len(a["name"]) <= 18 else f'<div class="tx"><b style="font-size:23px;white-space:normal;max-width:206px;line-height:1.08">{E(a["name"])}</b>')
        + f'<small>{E(a["label"])}</small></div></div>'
        for i, a in enumerate(w['attachments'][:5]))
    if w.get('apex'):
        tiles += (f'<div class="t hud save"><div class="ic" style="background:rgba(0,0,0,.18);border-color:rgba(0,0,0,.35)"><img src="/assets/icons/apex.svg" style="filter:brightness(.25)"></div>'
                  f'<div class="tx" style="padding-left:0"><small>APEX</small><b class="shrink" data-size="36" data-max="220">{E(w["apex"])}</b></div></div>')
    else:
        tiles += '<div class="t hud save"><div class="tx"><small>DON\'T LOSE IT</small><b>SAVE THIS BUILD</b></div></div>'
    br = w.get('brightness', 1.18)
    body = (title_html(w['title_white'], w['title_gold'], 205, size=180, max_w=850, mask=w.get('mask_pos'))
            + f'<div class="fit sub" style="top:415px;left:60px;font-family:Raj;letter-spacing:11px" data-size="40" data-max="700">{E(w.get("tagline", "EXTRACTION READY"))}</div>'
            + f'<div class="cls" style="top:468px;left:60px;font-size:30px"><i></i>{E(w["class"])} — <b>{E(w.get("class_note", "Meta Loadout"))}</b></div>'
            + f'<div class="rank"><small>{E(d.get("rank_label", "META RANK"))}</small><strong>#{w["rank"]}</strong></div>'
            + '<div class="floor" style="top:826px"></div><div class="line" style="top:843px"></div>'
            + gun_html(w["image"], br, d.get('glow', w.get('glow', 'edge')))
            + f'<div class="hdr hud"><span>ATTACHMENTS</span><div class="ticks"><i style="width:60px"></i><div style="text-align:right;line-height:1.1"><small style="display:block;font-size:14px;letter-spacing:4px;color:#bdbdbd;font-weight:700">{E(w.get("code_label", "BUILD CODE"))}</small><em style="font-size:19px;letter-spacing:4px">{E(w.get("build_code", ""))}</em></div></div></div>'
            + f'<div class="grid">{tiles}</div>')
    return page(body, {**d, 'footer': ''})


def cover_slide(d):
    c = d['cover']
    pos = [(50, 620), (500, 620), (50, 900), (500, 900)]
    cards = ''.join(
        f'<div class="card hud" style="left:{x}px;top:{y}px"><div class="badge">{w["rank"]}</div>'
        f'<div class="cimg"><img src="/weapons/{w["image"]}" style="filter:drop-shadow(0 16px 12px rgba(0,0,0,.8)) brightness({w.get("brightness", 1.18)})"></div>'
        f'<div class="nm">{E(w["short"])}</div><div class="cl">{E(w["class"].upper())}</div></div>'
        for (x, y), w in zip(pos, d['weapons']))
    body = (f'<div class="kicker" style="top:200px;left:60px;font-size:28px">{E(c.get("kicker", "UPDATED"))}</div>'
            + f'<div class="fit" style="top:240px" data-size="210" data-max="860"><span class="gr gold">{E(c["big"])}</span></div>'
            + f'<div class="fit" style="top:465px" data-size="120" data-max="860"><span class="gr w">{E(c["small"])}</span></div>'
            + cards + f'<div class="swipe" style="top:1190px;font-size:28px;right:110px">{E(c.get("swipe", "SWIPE FOR THE LOADOUTS ›"))}</div>')
    return page(body, {**d, 'footer': ''})


def cta_slide(d):
    c = d['cta']
    rows = ''.join(
        f'<div class="row hud" style="top:{575 + i * 110}px"><div class="n">{w["rank"]}</div><img src="/weapons/{w["image"]}" style="filter:drop-shadow(0 10px 8px rgba(0,0,0,.8)) brightness({w.get("brightness", 1.18)})">'
        f'<b>{E(w["short"])}</b><small>{E(w["class"].upper())}</small></div>' for i, w in enumerate(d['weapons']))
    body = (f'<div class="fit" style="top:205px" data-size="140" data-max="860"><span class="gr w">{E(c["white"])}</span></div>'
            + f'<div class="fit" style="top:355px" data-size="140" data-max="860"><span class="gr gold">{E(c["gold"])}</span></div>'
            + f'<div class="kicker" style="top:515px;left:60px;font-size:26px;letter-spacing:7px;color:#d9d9d9">{E(c.get("sub", "DROP THE NUMBER IN THE COMMENTS"))}</div>'
            + rows
            + '<img src="/assets/logo.png" style="position:absolute;left:420px;top:1030px;width:120px;filter:drop-shadow(0 10px 24px rgba(0,0,0,.7))">'
            + '<div style="position:absolute;left:0;right:0;top:1165px;text-align:center;font-family:Anton;font-size:66px;right:100px;line-height:1;letter-spacing:3px">FOLLOW <span style="background:linear-gradient(170deg,var(--g1),var(--g2) 45%,var(--g3));-webkit-background-clip:text;color:transparent">@__BRx00__</span></div>'
            + f'<div class="swipe" style="top:1245px;color:#cfcfcf;letter-spacing:7px;font-size:24px;right:100px">{E(c.get("follow_sub", "FOR DAILY MW4 META"))}</div>')
    if c.get('cutout'):  # MW4: cut-out only on the last slide (user 15.11.2026), drawn first = behind all text
        body = cutout_html(c['cutout']) + body
        # free the right side for the cut-out: FOLLOW block left-aligned (same look as the s1 CTA)
        y = c.get('follow_top', 1045)
        body = body.split('<img src="/assets/logo.png"')[0] + (
            f'<img src="/assets/logo.png" style="position:absolute;left:60px;top:{y}px;width:110px;filter:drop-shadow(0 10px 24px rgba(0,0,0,.7))">'
            f'<div style="position:absolute;left:190px;top:{y + 14}px;font-family:Anton;font-size:58px;line-height:1;letter-spacing:3px">FOLLOW <span style="background:linear-gradient(170deg,var(--g1),var(--g2) 45%,var(--g3));-webkit-background-clip:text;color:transparent">@__BRx00__</span></div>'
            f'<div style="position:absolute;left:192px;top:{y + 84}px;font-weight:700;color:#cfcfcf;letter-spacing:6px;font-size:21px">{E(c.get("follow_sub", "FOR DAILY MW4 META"))}</div>')
    return page(body, {**d, 'footer': ''})


def serve(root):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    h.log_message = lambda *a: None
    s = socketserver.TCPServer(('127.0.0.1', 0), h)
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s


def main(data_path, out_dir=None):
    d = json.load(open(data_path))
    out_dir = out_dir or os.path.join(HERE, 'out', os.path.splitext(os.path.basename(data_path))[0])
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(HERE, '_build'); os.makedirs(tmp, exist_ok=True)
    pages = [('01_cover', cover_slide(d))]
    for i, w in enumerate(d['weapons']):
        pages.append((f'{i + 2:02d}_{os.path.basename(w["image"]).split(".")[0]}', weapon_slide(w, d)))
    pages.append((f'{len(pages) + 1:02d}_cta', cta_slide(d)))
    srv = serve(HERE)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440}, device_scale_factor=2)
        for name, h in pages:
            open(os.path.join(tmp, name + '.html'), 'w').write(h)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/{name}.html')
            pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(300)
            raw = os.path.join(tmp, name + '@2x.png')
            pg.screenshot(path=raw, type='png')
            # 2x supersampling -> 1080x1440, light sharpen, JPEG q95 without chroma subsampling (crisp coloured text)
            from PIL import Image, ImageFilter
            im = Image.open(raw).convert('RGB').resize((1080, 1440), Image.LANCZOS)
            im = im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2))
            save_jpg(im, os.path.join(out_dir, name + '.jpg'))
            print(os.path.join(out_dir, name + '.jpg'))
        b.close()
    srv.shutdown()


if __name__ == '__main__':
    main(*sys.argv[1:])
