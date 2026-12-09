# ANATOMY example (user 09.12.2026: "Das wäre ein Top Beispiel"): weapon in the centre, glass labels per attachment with gold callout lines,
# APEX + build code bar. Prototype for the Anatomy post format - needs a gunsmith image showing the exact build before going live.
import json, os, sys
sys.path.insert(0, '.')
import s1_render as S1, render as R
from html import escape as E
d = json.load(open('data/2026-12-09-mw4-snipers-explained.json'))
GX, GY, SC = 40, 640, 1000/1411
pts = {'MUZZLE': (40,118), 'BARREL': (430,128), 'OPTIC': (830,45), 'COMB': (1270,178), 'STOCK': (1385,262)}
P = {k: (GX+x*SC, GY+y*SC) for k,(x,y) in pts.items()}
labels = [  # name, value, box x, box y, w, anchor (box edge point)
 ('MUZZLE','IVANOV QR600',      50, 440, 300),
 ('OPTIC','SCHLAGER 7X',        400, 420, 300),
 ('COMB','TT TYPE 40 COMB',     720, 500, 310),
 ('BARREL','TT BAEM 12"',       120, 960, 330),
 ('STOCK','BRUEN KG-7 MK. IV',  640, 960, 360),
]
H = 96
svg = ['<svg width="1080" height="1440" style="position:absolute;left:0;top:0;z-index:3;pointer-events:none">']
boxes = ''
for k, v, x, y, w in labels:
    px, py = P[k]
    ax = min(max(px, x+30), x+w-30); ay = y+H if y < GY else y
    svg.append(f'<path d="M{ax:.0f},{ay} L{ax:.0f},{(ay+py)/2:.0f} L{px:.0f},{py:.0f}" stroke="#e9c062" stroke-width="2.5" fill="none"/>'
               f'<circle cx="{px:.0f}" cy="{py:.0f}" r="9" fill="#ffd400" stroke="#000" stroke-width="2"/><circle cx="{px:.0f}" cy="{py:.0f}" r="18" fill="none" stroke="rgba(255,212,0,.55)" stroke-width="2"/>')
    boxes += (f'<div class="hud lb" style="position:absolute;left:{x}px;top:{y}px;width:{w}px;height:{H}px;z-index:4">'
              f'<small>{E(k)}</small><b>{E(v)}</b></div>')
svg.insert(1, '<defs><linearGradient id="gl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff3c4"/><stop offset="1" stop-color="#e9c062"/></linearGradient></defs>')
svg.append('</svg>')
css = ('<style>.lb{display:flex;flex-direction:column;justify-content:center;padding:0 22px}'
       '.lb small{font-family:Raj;font-weight:700;font-size:21px;letter-spacing:5px;color:var(--y)}'
       '.lb b{font-family:Anton;font-size:34px;line-height:1.1;color:#f3f3f3;white-space:nowrap}'
       '.gun{position:absolute;z-index:2;filter:drop-shadow(0 0 2px rgba(255,214,120,.9)) drop-shadow(0 0 14px rgba(255,180,40,.35)) drop-shadow(0 24px 30px rgba(0,0,0,.7))}</style>')
body = (css
 + '<div class="kicker" style="top:200px;left:60px;font-size:28px;letter-spacing:10px">ANATOMY · #1 SNIPER</div>'
 + '<div class="fit" style="top:225px" data-size="120" data-max="900"><span class="gr w">KG-7</span>&nbsp;<span class="gr gold">VULCAN</span></div>'
 + f'<img class="gun" src="/weapons/mw4/w_KG7_Vulcan.png" style="left:{GX}px;top:{GY}px;width:1000px">'
 + ''.join(svg) + boxes
 + '<div class="hud" style="position:absolute;left:50px;width:885px;top:1130px;height:120px;display:flex;align-items:center;gap:24px;padding:0 28px;z-index:4">'
   '<div style="flex:1"><small style="font-family:Raj;font-weight:700;font-size:21px;letter-spacing:5px;color:var(--y)">APEX</small>'
   '<b style="display:block;font-family:Anton;font-size:40px;color:#f3f3f3">KG-7 DRILLCHARGE</b></div>'
   '<div style="text-align:right"><small style="font-family:Raj;font-weight:700;font-size:21px;letter-spacing:5px;color:var(--y)">BUILD CODE</small>'
   '<b style="display:block;font-family:Anton;font-size:40px;color:#f3f3f3">R04-2G9Q4-VHSZY-11</b></div></div>')
html = S1.page(body, {**d, 'footer': ''})
os.makedirs('_build', exist_ok=True); open('_build/anatomy.html', 'w').write(html)
srv = R.serve(R.HERE)
from playwright.sync_api import sync_playwright
from PIL import Image, ImageFilter
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width':1080,'height':1440}, device_scale_factor=3)
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build/anatomy.html'); pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(500)
    pg.screenshot(path='/tmp/anat3x.png'); b.close()
im = Image.open('/tmp/anat3x.png').convert('RGB').resize((1080,1440), Image.LANCZOS)
R.save_jpg(im.filter(ImageFilter.UnsharpMask(radius=.8, percent=45, threshold=2)), sys.argv[1] if len(sys.argv) > 1 else '/tmp/Anatomy_Beispiel_KG7.jpg')
