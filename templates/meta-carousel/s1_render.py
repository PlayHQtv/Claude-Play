"""__BRx06__ season/news carousel (design v3 HUD, image cards like streak_render).
Usage: python3 s1_render.py data/<file>.json [out_dir]. Images are read from _build/s1/ (private, never committed)."""
import json, os, re, sys
import render as R
import streak_render as S

E = R.E
CSS = """
.s1c{display:flex;align-items:center;gap:22px;padding:14px 20px 14px 14px}
.s1c .im{flex:none;width:270px;height:150px;background-size:cover;background-position:center;border:2px solid rgba(255,212,0,.55);clip-path:polygon(0 0,100% 0,100% 82%,88% 100%,0 100%)}
.s1c .im.ct{background-size:contain;background-repeat:no-repeat;background-color:rgba(255,255,255,.04)}
.s1c .im.dk{background-color:#0b0b0b;background-size:120px}
.s1c .tx{flex:1;min-width:0}
.s1c .hd{display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.s1c .nm{font-family:Anton;font-size:46px;line-height:1.05;color:#f3f3f3}
.s1c .cp{font-weight:700;font-size:19px;letter-spacing:3px;color:#111;background:#3ddc84;padding:3px 10px}
.s1c .cp.ng{background:#ff4b3e;color:#fff}
.s1c p{font-weight:600;font-size:28px;line-height:1.25;color:#d9d9d9;margin-top:6px}
.s1c.cm{padding:10px 18px 10px 12px}.s1c.cm .im{height:118px;width:236px}.s1c.cm .nm{font-size:42px}.s1c.cm p{font-size:26px;margin-top:3px}
.s1ft{position:absolute;left:50px;width:885px;font-weight:700;font-size:22px;letter-spacing:4px;color:var(--y);text-align:center}
.s1hero{position:absolute;left:50px;width:885px;height:400px;background-size:cover;background-position:center;border:2px solid rgba(255,212,0,.6);clip-path:polygon(0 0,100% 0,100% 90%,94% 100%,0 100%)}
.st{display:flex;align-items:center;gap:20px;padding:18px 26px}
.st .l{flex:1;min-width:0}.st .l b{display:block;font-family:Anton;font-size:40px;line-height:1.08;color:#f3f3f3}
.st .l p{font-weight:600;font-size:25px;line-height:1.25;color:#cfcfcf;margin-top:4px}
.st .v{flex:none;max-width:330px;text-align:right;font-family:Anton;font-size:46px;line-height:1.05;color:var(--y)}
.cv2 .ch2{display:flex;gap:12px;position:absolute;left:50px;width:885px}
.cv2 .ch2 span{flex:1;text-align:center;font-family:Anton;font-size:30px;padding:16px 4px;color:#f1f1f1}
.bleed{position:absolute;left:0;width:1080px;background-size:100% 100%;box-shadow:0 30px 60px rgba(0,0,0,.6)}
.bleed::after{content:"";position:absolute;left:0;right:0;bottom:0;height:4px;background:linear-gradient(90deg,var(--y),rgba(255,212,0,0))}
.bleed::before{content:"";position:absolute;left:0;right:0;top:0;height:4px;background:linear-gradient(90deg,var(--y),rgba(255,212,0,0))}
.mtag{position:absolute;right:50px;font-family:Anton;font-size:34px;letter-spacing:2px;padding:8px 18px 6px;line-height:1}
.mtag.new{background:#3ddc84;color:#0b0b0b}.mtag.old{background:rgba(255,255,255,.1);color:#f1f1f1;border:2px solid rgba(255,255,255,.45)}
.mtag.tech{background:var(--y);color:#111}
.shotcap{position:absolute;left:50px;width:870px}
.shotcap .ln{display:flex;gap:22px;align-items:baseline;margin-bottom:22px}
.shotcap .ln b{flex:none;width:215px;font-family:Anton;font-size:40px;color:var(--y);letter-spacing:1px}
.shotcap .ln p{flex:1;font-weight:600;font-size:35px;line-height:1.28;color:#e6e6e6}
.gr2{display:flex;align-items:center;gap:16px;padding:16px 22px 16px 8px}
.gr2 .gw{flex:none;width:500px;height:200px;display:flex;align-items:center;justify-content:center;filter:drop-shadow(0 24px 20px rgba(0,0,0,.85))}
.gr2 .gw img{max-width:492px;max-height:192px;filter:drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.5))}
.gr2 .tx{flex:1;min-width:0}
.gr2 .hd{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
.gr2 .nm{font-family:Anton;font-size:46px;line-height:1.04;color:#f3f3f3}
.gr2 .cp{font-weight:700;font-size:18px;letter-spacing:2px;color:#111;background:var(--y);padding:3px 9px}
.gr2 p{font-weight:600;font-size:29px;line-height:1.24;color:#dcdcdc;margin-top:8px}
.gr2.c4{padding:10px 22px 10px 8px}.gr2.c4 .gw{width:440px;height:160px}.gr2.c4 .gw img{max-width:432px;max-height:154px}.gr2.c4 .nm{font-size:40px}.gr2.c4 p{font-size:26px}

.s1c .cp.gd{background:var(--y);color:#111}
.sampl{position:absolute;font-weight:700;font-size:16px;letter-spacing:3px;color:#fff;background:rgba(0,0,0,.62);padding:4px 10px;border:1px solid rgba(255,255,255,.35)}
.stage{position:absolute;left:50px;width:870px;height:400px;display:flex;align-items:center;justify-content:center;overflow:hidden;
 background:radial-gradient(ellipse 60% 55% at 50% 58%,rgba(255,196,64,.22),rgba(255,196,64,0) 70%),linear-gradient(180deg,rgba(255,255,255,.06),rgba(0,0,0,.35));
 border:1px solid rgba(255,212,0,.45);clip-path:polygon(0 0,100% 0,100% 90%,94% 100%,0 100%)}
.stage::after{content:"";position:absolute;left:8%;right:8%;bottom:58px;height:3px;background:linear-gradient(90deg,rgba(255,212,0,0),var(--y),rgba(255,212,0,0))}
.stage img{max-width:780px;max-height:300px;transform:rotate(-3deg);filter:drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 4px rgba(255,196,64,.55)) drop-shadow(0 34px 26px rgba(0,0,0,.85)) brightness(1.15)}
.tnh{position:absolute;left:50px;display:flex;align-items:center;gap:16px}
.tnh b{font-family:Anton;font-size:44px;letter-spacing:3px;line-height:1;padding:10px 22px 8px}
.tnh.up b{background:linear-gradient(170deg,var(--g1),var(--g2) 55%,var(--g3));color:#111}
.tnh.dn b{background:linear-gradient(170deg,#ff6a55,#d8281c);color:#fff}
.tnh i{display:block;width:520px;height:3px}
.tnh.up i{background:linear-gradient(90deg,var(--y),rgba(255,212,0,0))}.tnh.dn i{background:linear-gradient(90deg,#ff4b3e,rgba(255,75,62,0))}
.tn{left:50px;width:850px;height:116px;display:flex;align-items:center;gap:18px;padding:0 20px 0 18px}
.tn::after{content:"";position:absolute;left:0;top:0;bottom:0;width:7px}
.tn.up::after{background:linear-gradient(180deg,var(--g1),var(--g3))}.tn.dn::after{background:linear-gradient(180deg,#ff6a55,#c41f14)}
.tn .gw{flex:none;width:210px;height:86px;display:flex;align-items:center;justify-content:center}
.tn .gw img{max-width:206px;max-height:78px;filter:drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.5)) brightness(1.2)}
.tn .tx{flex:1;min-width:0}
.tn .nm{font-family:Anton;font-size:40px;line-height:1;color:#f3f3f3}
.tn .sl{font-weight:600;font-size:23px;color:#cfcfcf;margin-top:6px;white-space:nowrap}
.tn .sl em{font-style:normal;font-weight:800;color:#fff}
.tn .bar{position:relative;height:12px;margin-top:9px;width:100%;background:rgba(255,255,255,.07);border-radius:5px}
.tn .bar s{position:absolute;left:0;top:0;bottom:0;background:rgba(255,255,255,.34);border-radius:5px 0 0 5px}
.tn .bar u{position:absolute;top:0;bottom:0;border-radius:0 5px 5px 0}
.tn .bar u.cut{background:repeating-linear-gradient(90deg,#ff4b3e 0 7px,transparent 7px 12px) !important}
.tn.up .bar u{background:linear-gradient(90deg,var(--g1),var(--g2))}.tn.dn .bar u{background:linear-gradient(90deg,#ff8a6a,#ff4b3e)}
.tn .dl{flex:none;width:150px;text-align:center;font-family:Anton;font-size:46px;line-height:1;padding:10px 0 8px}
.tn.up .dl{color:#111;background:linear-gradient(170deg,var(--g1),var(--g2) 55%,var(--g3))}
.tn.dn .dl{color:#fff;background:linear-gradient(170deg,#ff6a55,#d8281c)}
.tn .dl small{display:block;font-family:inherit;font-size:17px;letter-spacing:2px;margin-top:3px;font-weight:700}
/* CODEX grid (user 04.12.2026: official in-game images for every item, 8px spacing scale, type scale 100/40/28/20) */
.cx{position:absolute;left:50px;width:890px;display:grid;gap:16px}
.cx .tl{position:relative;display:flex;flex-direction:column;padding:0 0 14px;overflow:hidden}
.cx .tl .vi{position:relative;width:100%;background-size:cover;background-position:center;background-repeat:no-repeat}
.cx .tl .vi.ct{background-size:contain;background-color:transparent}
.cx .tl .vi.ic{background-size:58%;background-color:rgba(0,0,0,.35)}
.cx .tl .vi.gl{filter:drop-shadow(0 0 14px rgba(255,196,64,.35)) drop-shadow(0 18px 18px rgba(0,0,0,.8))}
.cx .tl .vi::after{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:linear-gradient(90deg,var(--y),rgba(255,212,0,0))}
.cx .tl .vi.nl::after{display:none}
.cx .tl.bare{background:none!important;border:0!important;box-shadow:none!important;backdrop-filter:none!important;padding:0}
.cx .tl.bare::before,.cx .tl.bare::after{display:none!important}
.cx .tl.bare .vi::after{display:none}
.cx .tl b{display:block;font-family:Anton;font-weight:400;font-size:var(--nm,32px);line-height:1.06;color:#f3f3f3;padding:12px 16px 0}
.cx .tl small{display:block;font-weight:700;font-size:var(--sb,20px);line-height:1.25;letter-spacing:1.5px;color:#cfcfcf;padding:6px 16px 0}
.cx .tl small em{font-style:normal;color:var(--y)}
.cx .tl .bd{position:absolute;top:12px;left:12px;font-family:Anton;font-size:var(--bd,30px);line-height:1;padding:8px 12px 6px;color:#111;background:linear-gradient(170deg,var(--g1),var(--g2) 55%,var(--g3));z-index:2}
.cx .tl .bd i{font-style:normal;font-family:Inter,sans-serif;font-weight:800;font-size:14px;letter-spacing:2px;margin-left:5px}
.cx .tl .bd.rd{background:linear-gradient(170deg,#ff6a55,#d8281c);color:#fff}
.cx.cen .tl{align-items:center;text-align:center}.cx.cen .tl b,.cx.cen .tl small{padding-left:8px;padding-right:8px}
.cxh{position:absolute;left:50px;display:flex;align-items:center;gap:16px;font-family:Anton;font-size:34px;letter-spacing:3px;color:var(--y)}
.cxh i{display:block;width:420px;height:3px;background:linear-gradient(90deg,var(--y),rgba(255,212,0,0))}
.lu{position:absolute;left:30px;width:1020px;display:flex;justify-content:center;align-items:flex-end}
.lu .op{position:relative;flex:none;display:flex;flex-direction:column;align-items:center}
.lu .op img{display:block;filter:drop-shadow(0 0 1px rgba(255,226,150,.8)) drop-shadow(0 0 10px rgba(255,196,64,.25)) drop-shadow(0 30px 24px rgba(0,0,0,.9))}
.lu .op b{font-family:Anton;font-weight:400;font-size:30px;line-height:1;color:#f3f3f3;margin-top:12px;white-space:nowrap}
.lu .op small{font-weight:700;font-size:19px;letter-spacing:2px;color:var(--y);margin-top:6px;white-space:nowrap}
.lufl{position:absolute;left:60px;width:960px;height:60px;background:radial-gradient(ellipse 50% 50% at 50% 50%,rgba(255,196,64,.28),rgba(255,196,64,0) 70%)}
.sw{position:absolute;left:50px;width:890px;display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.sw div{height:80px;display:flex;flex-direction:column;justify-content:flex-end;padding:0 12px 10px;position:relative;border:1px solid rgba(255,255,255,.18)}
.sw div b{align-self:flex-start;font-family:Anton;font-weight:400;font-size:26px;line-height:1;color:#fff;background:rgba(0,0,0,.72);padding:5px 9px 3px}
.sw div small{position:absolute;top:8px;right:10px;font-weight:800;font-size:16px;letter-spacing:1px;color:#fff;background:rgba(0,0,0,.6);padding:2px 7px}
"""


def guns(s, d):
    """Weapon-render rows (official camo renders, cut out, fine gold edge glow) + name, chip, requirement."""
    tag = f'<div class="mtag {s.get("tag_cls", "tech")}" style="top:252px">{E(s["tag"])}</div>' if s.get('tag') else ''
    c4 = ' c4' if len(s['guns']) >= 4 else ''
    rows = ''.join(f'<div class="pc hud gr2{c4}"><div class="gw"><img src="/_build/s1/{g["img"]}"></div><div class="tx"><div class="hd"><span class="nm">{E(g["name"].upper())}</span>'
                   + (f'<span class="cp">{E(g["chip"])}</span>' if g.get('chip') else '') + f'</div><p>{E(g["desc"])}</p></div></div>' for g in s['guns'])
    body = (f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:235px" data-size="120" data-max="{s.get("title_max", 700)}"><span class="gr w">{E(s["title"])}</span></div>'
            + tag + f'<div class="stack" style="top:385px;gap:18px">{rows}{rules(s["rules"]) if s.get("rules") else ""}</div>'  # optional explain rows under the guns (no half-empty slides)
            + (f'<div class="s1ft" style="top:1250px">{E(s["foot"])}</div>' if s.get('foot') else ''))
    return page(body, {**d, 'footer': ''})


def bleed(img, top):
    """Screenshot full-bleed across the whole 1080 width, COMPLETE (no crop, own aspect ratio)."""
    from PIL import Image
    iw, ih = Image.open(os.path.join(R.HERE, '_build', 's1', img)).size
    h = round(1080 * ih / iw)
    return f'<div class="bleed" style="top:{top}px;height:{h}px;background-image:url(/_build/s1/{img})"></div>', h


def shot(s, d):
    """Graphics showcase slide: section line, big title + status tag (NEW S1 / LAUNCH MAP), full-bleed screenshot, 2 caption lines."""
    tag = f'<div class="mtag {s.get("tag_cls", "old")}" style="top:252px">{E(s["tag"])}</div>' if s.get('tag') else ''
    bb, h = bleed(s['shot'], 400)
    cap = ''.join(f'<div class="ln"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in s['rules'])
    body = (f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:235px" data-size="120" data-max="700"><span class="gr w">{E(s["title"])}</span></div>'
            + tag + bb + (sample(416, 66) if s.get('sample') else '') + f'<div class="stack" style="top:{400 + h + 26}px;gap:10px">{rules(s["rules"])}</div>')
    return page(body, {**d, 'footer': ''})


def hero(img, top, maxh, maxw=885, left=50):
    """Hero image shown COMPLETE (no crop): fit the image's own aspect into maxw x maxh, centred."""
    from PIL import Image
    iw, ih = Image.open(os.path.join(R.HERE, '_build', 's1', img)).size
    w, h = maxw, round(maxw * ih / iw)
    if h > maxh:
        h, w = maxh, round(maxh * iw / ih)
    x = left + (maxw - w) // 2
    return f'<div class="s1hero hud" style="top:{top}px;left:{x}px;width:{w}px;height:{h}px;background:url(/_build/s1/{img}) center/100% 100% no-repeat !important"></div>', h


def page(body, d):
    return S.page(body, d).replace('</style>', CSS + '</style>', 1)


def card(c, cm=False):
    cls = 'im' + (' ct' if c.get('fit') == 'contain' else '') + (' dk' if c.get('dark') else '')
    return (f'<div class="pc hud s1c{" cm" if cm else ""}"><div class="{cls}" style="background-image:url(/_build/s1/{c["img"]})"></div>'
            f'<div class="tx"><div class="hd"><span class="nm">{E(c["name"].upper())}</span><span class="cp{" ng" if c.get("neg") else (" gd" if c.get("gold") else "")}">{E(c["chip"])}</span></div>'
            f'<p>{E(c["desc"])}</p></div></div>')


def _pct(v):
    m = re.match(r'\s*([+-]?\d+(?:\.\d+)?)%', v)
    return float(m.group(1)) if m else None


def statbar(v, top, lower_better=False):
    """Flat before/after bar (user 16.11.2026): grey = old value (100 %), gold = change that helps the player,
    red = change that hurts the player, dashed = the part that was removed. bars: true (higher is better) or "lower" (e.g. flinch)."""
    p = _pct(v)
    if p is None:
        return ''
    W = lambda x: f'{x / top * 100:.1f}%'
    gold = 'linear-gradient(90deg,var(--g1),var(--g2))'
    good = (p < 0) if lower_better else (p > 0)
    col = gold if good else 'linear-gradient(90deg,#ff5a4a,#ff8a6a)'
    if p >= 0:
        seg = f'<i style="width:{W(100)};background:rgba(255,255,255,.28)"></i><i style="width:{W(p)};background:{col}"></i>'
    else:
        seg = (f'<i style="width:{W(100 + p)};background:rgba(255,255,255,.28)"></i>'
               f'<i style="width:{W(-p)};background:repeating-linear-gradient(90deg,{"var(--g2)" if good else "#ff5a4a"} 0 6px,transparent 6px 11px)"></i>')
    return f'<div class="sbar" style="display:flex;height:8px;margin-top:7px;width:460px;border-radius:4px;overflow:hidden;background:rgba(255,255,255,.06)">{seg}</div>'


_WDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'weapons', 'mw4')


def gun_icon(name):
    """Small weapon render next to the name (user 16.11.2026: "fügst du die Waffen in klein jeweils mit ein").
    Matched by normalised name against weapons/mw4/w_*.png; rows without a weapon (classes, modes) get none."""
    key = re.sub(r'[^a-z0-9]', '', name.lower())
    for f in sorted(os.listdir(_WDIR)) if os.path.isdir(_WDIR) else []:
        if f.startswith('w_') and re.sub(r'[^a-z0-9]', '', f[2:-4].lower()) == key:
            return (f'<img src="/weapons/mw4/{f}" style="height:40px;max-width:170px;object-fit:contain;margin-left:20px;vertical-align:middle;'
                    'filter:drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.45)) brightness(1.2)">')
    return ''


def settings(rs, bars=False):
    top = 100 + max([p for r in rs for p in [_pct(r[1])] if p and p > 0] or [0]) if bars else 0
    return ''.join(f'<div class="pc hud st"><div class="l"><b style="display:flex;align-items:center">{E(r[0])}{gun_icon(r[0]) if bars else ""}</b>' + (f'<p>{E(r[2])}</p>' if len(r) > 2 and r[2] else '')
                   + (statbar(r[1], top, bars == 'lower') if bars else '')
                   + f'</div><div class="v">{E(r[1])}</div></div>' for r in rs)


def rules(rs):
    return ''.join(f'<div class="pc hud ru"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in rs)


def sample(top, left):
    """Small 'SAMPLE IMAGE' badge for stand-in images in design examples (never in real posts)."""
    return f'<div class="sampl" style="top:{top}px;left:{left}px">SAMPLE IMAGE</div>'


def stage(s, d):
    """Weapon spotlight: big official render on a glowing stage, status tag, 2-3 caption lines."""
    tag = f'<div class="mtag {s.get("tag_cls", "tech")}" style="top:252px">{E(s["tag"])}</div>' if s.get('tag') else ''
    cap = ''.join(f'<div class="ln"><b>{E(a)}</b><p>{E(b)}</p></div>' for a, b in s['rules'])
    body = (f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:235px" data-size="120" data-max="{s.get("title_max", 700)}"><span class="gr w">{E(s["title"])}</span></div>'
            + tag + f'<div class="stage" style="top:395px"><img src="/weapons/mw4/{s["stage"]}"></div>'
            + (sample(410, 66) if s.get('sample') else '')
            + f'<div class="stack" style="top:825px;gap:10px">{rules(s["rules"])}</div>')
    return page(body, {**d, 'footer': ''})


def tuning(s, d):
    """Patch winners/losers (user 27.11.2026: buffs/nerfs must stand out): gold ▲ BUFFED block, red ▼ NERFED block,
    each row = weapon render, name, stat old → new, before/after bar (grey = old, colour = new), big delta chip."""
    def wpath(name):
        key = re.sub(r'[^a-z0-9]', '', name.lower())
        for f in sorted(os.listdir(_WDIR)):
            if f.startswith('w_') and re.sub(r'[^a-z0-9]', '', f[2:-4].lower()) == key:
                return f
        return None
    y = 372; out = ''
    for kind, label, rows in (('up', '▲ BUFFED', s.get('buffs', [])), ('dn', '▼ NERFED', s.get('nerfs', []))):
        if not rows:
            continue
        out += f'<div class="tnh {kind}" style="top:{y}px"><b>{label}</b><i></i></div>'; y += 74
        for r in rows:
            old, new = float(r['old']), float(r['new']); top = max(old, new)
            w = wpath(r.get('img') or r['name'])  # 'img' = weapon render for Apex rows (e.g. Hyeon Auto -> Hyeon Burst)
            img = f'<img src="/weapons/mw4/{w}">' if w else ''
            out += (f'<div class="pc hud tn {kind}" style="position:absolute;top:{y}px"><div class="gw">{img}</div><div class="tx"><div class="nm">{E(r["name"].upper())}</div>'
                    f'<div class="sl">{E(r["stat"])} <em>{E(r["from_to"])}</em></div>'
                    f'<div class="bar"><s style="width:{min(old, new) / top * 100:.1f}%"></s><u class="{"cut" if new < old else ""}" style="left:{min(old, new) / top * 100:.1f}%;width:{abs(new - old) / top * 100:.1f}%"></u></div></div>'
                    f'<div class="dl">{E(r["delta"])}<small>{E(r.get("unit", ""))}</small></div></div>')
            y += 128
        y += 14
    body = (f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:240px" data-size="100" data-max="860"><span class="gr gold">{E(s["title"])}</span></div>'
            + out + (f'<div class="s1ft" style="top:{y + 4}px">{E(s["foot"])}</div>' if s.get('foot') else '')
            + (f'<div class="stack" style="top:{y + 70}px;gap:10px">{rules(s["rules"])}</div>' if s.get('rules') else ''))  # explain rows below the bars (no half-empty slides)
    return page(body, {**d, 'footer': ''})


def cx_tiles(b):
    """Grid of official item images (emblems, camos, streak/perk art) with name, sub line and optional badge (kill cost, level)."""
    cols, h = b.get('cols', 3), b.get('h', 200)
    var = ''.join(f'--{k}:{b[k]}px;' for k in ('nm', 'sb', 'bd') if b.get(k))
    out = ''
    for t in b['tiles']:
        fit = t.get('fit', b.get('fit', ''))
        pos = f'background-position:{t["pos"]};' if t.get('pos') else ''
        bd = (f'<div class="bd{" rd" if t.get("red") else ""}">{E(t["badge"])}' + (f'<i>{E(t["unit"])}</i>' if t.get('unit') else '') + '</div>') if t.get('badge') else ''
        out += (f'<div class="tl {"bare" if b.get("bare") else "hud"}">{bd}<div class="vi {fit}" style="height:{h}px;{pos}background-image:url(/_build/s1/{t["img"]})"></div>'
                + (f'<b>{E(t["name"])}</b>' if t.get('name') else '') + (f'<small>{t["sub"]}</small>' if t.get('sub') else '') + '</div>')
    return f'<div class="cx{" cen" if b.get("center") else ""}" style="position:relative;left:0;grid-template-columns:repeat({cols},1fr);{var}{"gap:%dpx;" % b["gap"] if b.get("gap") else ""}">{out}</div>'


def cx_lineup(b, absolute_top=None):
    """Operator line-up: official full-body skin renders (transparent PNG), overlapping, gold rim + floor glow, name + unlock line."""
    from PIL import Image
    h, ov = b.get('h', 520), b.get('overlap', 40)
    ops = ''
    for i, o in enumerate(b['lineup']):
        iw, ih = Image.open(os.path.join(R.HERE, '_build', 's1', o['img'])).size
        hh = round(h * o.get('scale', 1))
        ops += (f'<div class="op" style="{"margin-left:%dpx;" % -ov if i else ""}z-index:{o.get("z", 1)}"><img src="/_build/s1/{o["img"]}" style="height:{hh}px;width:{round(hh * iw / ih)}px">'
                + (f'<b>{E(o["name"])}</b>' if o.get('name') else '') + (f'<small>{E(o["sub"])}</small>' if o.get('sub') else '') + '</div>')
    st = f'top:{absolute_top}px' if absolute_top is not None else 'position:relative;left:-20px'
    return f'<div class="lu" style="{st}{";gap:0" }">{ops}</div>'


def cx_swatches(b):
    return '<div class="sw" style="position:relative;left:0">' + ''.join(
        f'<div style="background:{c}"><small>{E(lv)}</small><b>{E(n)}</b></div>' for n, c, lv in b['swatches']) + '</div>'


def codex(s, d):
    """CODEX slide (MW4 complete guide): section line + title, then blocks of headers, image grids, line-ups, swatches, rule rows."""
    inner = ''
    for b in s['blocks']:
        if b.get('head'):
            inner += f'<div class="cxh" style="position:relative;left:0">{E(b["head"])}<i></i></div>'
        if b.get('tiles'):
            inner += cx_tiles(b)
        if b.get('lineup'):
            inner += cx_lineup(b)
        if b.get('swatches'):
            inner += cx_swatches(b)
        if b.get('rules'):
            inner += rules(b['rules'])
        if b.get('settings'):
            inner += settings(b['settings'])
        if b.get('foot'):
            inner += f'<div style="font-weight:700;font-size:20px;letter-spacing:3px;color:#bdbdbd;text-align:center;width:890px">{E(b["foot"])}</div>'
    body = (f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:240px" data-size="{s.get("title_size", 100)}" data-max="860"><span class="gr {s.get("title_cls", "w")}">{E(s["title"])}</span></div>'
            + f'<div class="stack" style="top:{s.get("top", 372)}px;gap:{s.get("gap", 18)}px;width:890px">{inner}</div>')
    return page(body, {**d, 'footer': ''})


def slide(s, d):
    if s.get('blocks'):
        return codex(s, d)
    if s.get('shot'):
        return shot(s, d)
    if s.get('guns'):
        return guns(s, d)
    if s.get('stage'):
        return stage(s, d)
    if s.get('buffs') or s.get('nerfs'):
        return tuning(s, d)
    head = f'<div class="sec">{E(s["sec"])}</div><div class="fit" style="top:240px" data-size="100" data-max="860"><span class="gr w">{E(s["title"])}</span></div>'
    if s.get('hero'):
        hw = s.get('hero_w', 885); hh, h = hero(s['hero'], 365, s.get('hero_max', 470), maxw=hw, left=(1080 - hw) // 2 if hw > 885 else 50)
        body = head + hh + f'<div class="stack" style="top:{365 + h + 22}px;gap:10px">{rules(s["rules"])}</div>'
        if s.get('foot'):  # 18.12.2026: hero slides can carry a short footnote under the rules
            body += f'<div class="s1ft" style="top:{s.get("foot_top", 1262)}px">{E(s["foot"])}</div>'
    else:
        inner = ''.join(card(c, len(s.get('cards', [])) >= 5) for c in s.get('cards', [])) + (rules(s['rules']) if s.get('rules') else '') + (settings(s['settings'], s.get('bars')) if s.get('settings') else '')
        body = head + f'<div class="stack" style="top:365px;gap:{10 if s.get("bars") else 16}px">{inner}</div>'
        if s.get('foot'):
            body += f'<div class="s1ft" style="top:1230px">{E(s["foot"])}</div>'
    # MW4 cut-out against empty slides (user 15.11.2026): drawn first = behind all text/cards
    if s.get('cutout'):
        body = R.cutout_html(s['cutout']) + body
    return page(body, {**d, 'footer': ''})


def cover_rows(c):
    """Cover variant without photo: one weapon render (gold edge glow) + numbered HUD rows (label + teaser)."""
    gun = (f'<div class="gunbox" style="top:620px;height:270px;width:900px"><div style="display:inline-block;transform:rotate(-4deg);filter:drop-shadow(0 40px 30px rgba(0,0,0,.85))">'
           f'<img style="display:block;max-height:250px;max-width:820px;filter:drop-shadow(0 0 1px rgba(255,226,150,.95)) drop-shadow(0 0 3px rgba(255,196,64,.5)) brightness(1.2) contrast(1.08)" src="/weapons/{c["gun"]}"></div></div>'
           '<div class="floor" style="top:880px"></div><div class="line" style="top:897px"></div>') if c.get('gun') else ''
    rows = ''.join(f'<div class="row hud" style="top:{915 + i * 76}px;height:66px"><div class="n" style="font-size:44px">{i + 1:02d}</div>'
                   f'<b style="font-size:30px">{E(a)}</b><small>{E(b)}</small></div>' for i, (a, b) in enumerate(c['rows']))
    return gun + rows


def cover(d):
    c = d['cover']
    if c.get('bleed'):
        return cover_bleed(d)
    if c.get('lineup'):  # CODEX cover: official operator renders line-up + emblem, title on top
        lt = c.get('lineup_top', 640)
        emb = (f'<img src="/_build/s1/{c["emblem"]}" style="position:absolute;right:{c.get("emblem_right", 60)}px;top:{c.get("emblem_top", 150)}px;width:{c.get("emblem_w", 230)}px;'
               'filter:drop-shadow(0 0 18px rgba(255,196,64,.45)) drop-shadow(0 20px 20px rgba(0,0,0,.85))">') if c.get('emblem') else ''
        chips = ''.join(f'<span class="hud">{E(x)}</span>' for x in c.get('chips', []))
        body = (emb + cx_lineup(c, lt) + f'<div class="lufl" style="top:{lt + c.get("h", 520) - 36}px"></div>'
                + f'<div class="kicker" style="top:200px;left:60px;font-size:28px">{E(c["kicker"])}</div>'
                + f'<div class="fit" style="top:245px" data-size="190" data-max="{c.get("big_max", 700)}"><span class="gr gold">{E(c["big"])}</span></div>'
                + f'<div class="fit" style="top:450px" data-size="120" data-max="{c.get("small_max", 860)}"><span class="gr w">{E(c["small"])}</span></div>'
                + f'<div class="kicker" style="top:590px;left:62px;font-size:24px;letter-spacing:6px;color:#d9d9d9">{E(c["sub"])}</div>'
                + (f'<div class="cv2"><div class="ch2" style="top:{c.get("chips_top", 1150)}px">{chips}</div></div>' if chips else '')
                + f'<div class="swipe" style="top:{c.get("swipe_top", 1255)}px;font-size:28px;right:110px">{E(c["swipe"])}</div>')
        return page(body, {**d, 'footer': '', 'cover_logo': 1})
    chips = ''.join(f'<span class="hud">{E(x)}</span>' for x in c.get('chips', []))
    body = (f'<div class="kicker" style="top:200px;left:60px;font-size:28px">{E(c["kicker"])}</div>'
            + f'<div class="fit" style="top:245px" data-size="190" data-max="860"><span class="gr gold">{E(c["big"])}</span></div>'
            + f'<div class="fit" style="top:450px" data-size="120" data-max="860"><span class="gr w">{E(c["small"])}</span></div>'
            + f'<div class="kicker" style="top:590px;left:62px;font-size:24px;letter-spacing:6px;color:#d9d9d9">{E(c["sub"])}</div>'
            + (cover_rows(c) if c.get('rows') else hero(c['img'], 650, 420)[0]
               + f'<div class="cv2"><div class="ch2" style="top:1095px">{chips}</div></div>')
            + f'<div class="swipe" style="top:1235px;font-size:28px;right:110px">{E(c["swipe"])}</div>')
    return page(body, {**d, 'footer': '', 'cover_logo': 1})


def cover_bleed(d):
    """Catchy cover: full-bleed screenshot, free-standing operator cut-out BEHIND the title, hook line."""
    c = d['cover']
    bb, h = bleed(c['bleed'], c.get('bleed_top', 610))
    body = (bb + (R.cutout_html(c['cutout']) if c.get('cutout') else '')
            + f'<div class="kicker" style="top:200px;left:60px;font-size:28px">{E(c["kicker"])}</div>'
            + f'<div class="fit" style="top:245px" data-size="190" data-max="{c.get("big_max", 960)}"><span class="gr gold">{E(c["big"])}</span></div>'
            + f'<div class="fit" style="top:445px" data-size="125" data-max="700"><span class="gr w">{E(c["small"])}</span></div>'
            + (f'<div class="mtag tech" style="top:{c.get("bleed_top", 610) + h - 70}px;left:50px;right:auto">{E(c["stamp"])}</div>' if c.get('stamp') else '')
            + f'<div class="swipe" style="top:{c.get("bleed_top", 610) + h + 30}px;font-size:28px;right:110px">{E(c["swipe"])}</div>')
    return page(body, {**d, 'footer': '', 'cover_logo': 1})


def cta(d):
    c = d['cta']
    body = (f'<div class="fit" style="top:230px" data-size="130" data-max="860"><span class="gr w">{E(c["white"])}</span></div>'
            + f'<div class="fit" style="top:375px" data-size="130" data-max="860"><span class="gr gold">{E(c["gold"])}</span></div>'
            + f'<div class="kicker" style="top:540px;left:60px;font-size:24px;letter-spacing:5px;color:#d9d9d9">{E(c["sub"])}</div>'
            + f'<div class="t hud save" style="position:absolute;left:150px;width:640px;top:680px;height:130px;justify-content:center"><div class="tx" style="text-align:center;padding:0"><small style="font-size:20px">{E(c.get("save_kicker","YOUR SEASON 1 CHEAT SHEET"))}</small><b style="font-size:60px">SAVE THIS</b></div></div>'
            + '<img src="/assets/logo.png" style="position:absolute;left:60px;top:900px;width:120px">'
            + '<div style="position:absolute;left:205px;top:912px;font-family:Anton;font-size:62px;line-height:1;letter-spacing:3px">FOLLOW <span style="background:linear-gradient(170deg,var(--g1),var(--g2) 45%,var(--g3));-webkit-background-clip:text;color:transparent">@__BRx00__</span></div>'
            + f'<div style="position:absolute;left:207px;top:985px;font-weight:700;color:#cfcfcf;letter-spacing:6px;font-size:22px">{E(c["follow_sub"])}</div>')
    # COMMENT CARD = STANDARD (user 09.12.2026 picked variant 2; "sieht seltsam aus" -> tidied): a glass button the same size as
    # SAVE THIS directly under it (two CTAs as one group, centred), FOLLOW block moves down; no loose chips.
    v = os.environ.get('CTA_V', 'g')
    if not c.get('no_comment_card') and v == 'g':
        bubble = ('<svg width="44" height="40" viewBox="0 0 44 40" style="flex:none"><path d="M6 4h32a4 4 0 0 1 4 4v18a4 4 0 0 1-4 4H18l-9 8v-8H6a4 4 0 0 1-4-4V8a4 4 0 0 1 4-4z" '
                  'fill="none" stroke="#e9c062" stroke-width="3" stroke-linejoin="round"/><circle cx="14" cy="17" r="2.6" fill="#e9c062"/><circle cx="22" cy="17" r="2.6" fill="#e9c062"/><circle cx="30" cy="17" r="2.6" fill="#e9c062"/></svg>')
        body = body.replace('top:900px;width:120px', 'top:1040px;width:120px').replace('left:205px;top:912px', 'left:205px;top:1052px').replace('left:207px;top:985px', 'left:207px;top:1125px')
        body += ('<div class="t hud" style="position:absolute;left:150px;width:640px;top:830px;height:110px;justify-content:center;gap:22px;z-index:4">'
                 + bubble + f'<div class="tx" style="padding:0"><small style="font-size:19px;letter-spacing:5px;color:var(--g2);font-weight:700">{E(c.get("comment_kicker", "DROP YOUR ANSWER"))}</small>'
                 '<b style="display:block;font-family:Anton;font-size:44px;letter-spacing:2px;line-height:1.05;color:#f3f3f3">IN THE COMMENTS</b></div></div>')
    elif not c.get('no_comment_card'):
        body += ('<div class="t hud" style="position:absolute;left:60px;width:600px;top:1075px;height:120px;flex-direction:column;align-items:flex-start;justify-content:center;padding:0 34px">'
                 f'<small style="font-size:19px;letter-spacing:5px;color:var(--g2);font-weight:700">{E(c.get("comment_kicker", "DROP YOUR ANSWER"))}</small><b style="font-family:Anton;font-size:46px;letter-spacing:2px;line-height:1.1">IN THE COMMENTS</b></div>'
                 '<div style="position:absolute;left:62px;top:1222px;display:flex;gap:14px">'
                 + ''.join(f'<span style="border:1.5px solid rgba(233,192,98,.6);border-radius:9px;padding:10px 20px;font-weight:700;font-size:23px;letter-spacing:5px;color:#ececec;background:rgba(0,0,0,.4)">{x}</span>' for x in ('BUILDS', 'NEWS', 'TIPS'))
                 + '</div>')
    if c.get('cutout'):  # behind everything (user 15.11.2026: MW4 cut-outs against empty slides)
        body = R.cutout_html(c['cutout']) + body
    return page(body, {**d, 'footer': ''})


def main(data_path, out_dir):
    d = json.load(open(data_path))
    os.makedirs(out_dir, exist_ok=True)
    tmp = os.path.join(R.HERE, '_build'); os.makedirs(tmp, exist_ok=True)
    pages = [('01_cover', cover(d))] + [(f'{i + 2:02d}_slide', slide(s, d)) for i, s in enumerate([x for x in d['slides'] if not x.get('skip')])]  # 'skip' = TODO slot in drafts
    pages.append((f'{len(pages) + 1:02d}_cta', cta(d)))
    # TIME RULE (user 04.12.2026: "Zeit sparen soll eine feste Regel sein"): ONLY=03,15 re-renders just those slides
    if os.environ.get('ONLY'):
        keep = {x.zfill(2) for x in os.environ['ONLY'].split(',')}
        pages = [(n, h) for n, h in pages if n[:2] in keep]
    srv = R.serve(R.HERE)
    from playwright.sync_api import sync_playwright
    from PIL import Image, ImageFilter
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440}, device_scale_factor=3)
        for nm, h in pages:
            open(os.path.join(tmp, nm + '.html'), 'w').write(h)
            pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/{nm}.html')
            pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(400)
            bot = pg.evaluate("Math.max(...[...document.querySelectorAll('.stack')].map(e=>e.getBoundingClientRect().bottom),0)")
            print(nm, 'stack bottom', round(bot))
            raw = os.path.join(tmp, nm + '@3x.png'); pg.screenshot(path=raw, type='png')
            im = Image.open(raw).convert('RGB').resize((1080, 1440), Image.LANCZOS)
            R.save_jpg(im.filter(ImageFilter.UnsharpMask(radius=0.8, percent=45, threshold=2)), os.path.join(out_dir, nm + '.jpg'))
        b.close()
    srv.shutdown()


if __name__ == '__main__':
    main(*sys.argv[1:])
