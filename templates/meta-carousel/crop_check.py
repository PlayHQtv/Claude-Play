#!/usr/bin/env python3
"""crop_check.py <out_dir>  ->  exit 1 when a rendered slide shows a person whose face/head is cut by the image crop.
Warnings: an opaque photo shown clearly larger than its source pixels (blurry upscale).

Weekly quality review 20.12.2026: the same mistake happened 3x in one week and was only caught by the user / a late audit:
  - 15.12. Out in the Cold: Makarov face cropped in a tile (audit 18.12.)
  - 19.12. movement post: cover head cut + face crops on the summary slide (audit 18.12.)
  - 18.12. DMZ keep gear: headless operator, cut UI crops, blurry upscales (user complaint -> v2 rebuild)
How: re-opens _build/<slide>.html (like qa.py), reads every visible <img> and CSS background image with its box, computes
the part of the source that is really visible (object-fit / background-size cover + position), runs YuNet on the source
and flags every face whose head box (face box + 20 % above = forehead, 5 % at the sides) is not completely inside the visible part.
Transparent cut-outs (qa.py checks those), blurred / faint layers (filter blur, opacity < .35) and images under 60 px are ignored. Needs /tmp/models/yunet.onnx (bin/models.sh);
without the model the face check is skipped with a NOTE (not silently).
"""
import os, re, sys, glob
import render as R

JS = r"""() => {
 const out = [];
 const skip = e => { for (let x = e; x && x !== document.body; x = x.parentElement) { const s = getComputedStyle(x);
   if (/blur\(/.test(s.filter) || parseFloat(s.opacity) < .35 || s.visibility === 'hidden' || s.display === 'none') return true; } return false; };
 const pos = (v, i) => { const p = (v || '50% 50%').split(' '); const t = p[i] || p[0]; return t; };
 for (const e of document.querySelectorAll('body *')) {
  const r = e.getBoundingClientRect(); if (r.width < 60 || r.height < 60 || r.bottom < 0 || r.top > 1440) continue;
  const s = getComputedStyle(e);
  if (e.tagName === 'IMG' && e.naturalWidth) {
   if (skip(e)) continue;
   out.push({src: e.getAttribute('src'), w: r.width, h: r.height, x: r.left, y: r.top, fit: s.objectFit, px: pos(s.objectPosition, 0), py: pos(s.objectPosition, 1)});
  } else {
   const m = s.backgroundImage.match(/url\("?([^")]+)"?\)/); if (!m || /gradient/.test(m[1])) continue;
   if (skip(e)) continue;
   out.push({src: m[1], w: r.width, h: r.height, x: r.left, y: r.top, fit: s.backgroundSize === 'cover' ? 'cover' : (s.backgroundSize === 'contain' ? 'contain' : 'bg:' + s.backgroundSize),
             px: pos(s.backgroundPosition, 0), py: pos(s.backgroundPosition, 1)});
  }
 }
 return out;
}"""


def frac(v):
    m = re.match(r'(-?[\d.]+)%', v or '')
    if m: return float(m.group(1)) / 100
    return {'left': 0, 'top': 0, 'right': 1, 'bottom': 1}.get(v, .5)


def visible(it, nw, nh):
    """(x0, y0, x1, y1) of the source that is visible, and display scale (screen px per source px)."""
    w, h, fit = it['w'], it['h'], it['fit']
    if fit == 'cover':
        s = max(w / nw, h / nh); vw, vh = w / s, h / s
        x0 = (nw - vw) * frac(it['px']); y0 = (nh - vh) * frac(it['py'])
        return (x0, y0, x0 + vw, y0 + vh), s
    if fit.startswith('bg:'):
        m = re.match(r'bg:([\d.]+)px(?: ([\d.]+)px)?', fit)
        if m:  # explicit size: visible part = element box mapped into the scaled image
            sw = float(m.group(1)); sh = float(m.group(2)) if m.group(2) else sw * nh / nw; s = sw / nw
            ox = (w - sw) * frac(it['px']); oy = (h - sh) * frac(it['py'])
            x0, y0 = max(0, -ox / s), max(0, -oy / s)
            return (x0, y0, min(nw, x0 + w / s), min(nh, y0 + h / s)), s
        if fit == 'bg:auto' or fit == 'bg:auto auto':
            return (0, 0, min(nw, w), min(nh, h)), 1.0
    s = min(w / nw, h / nh) if fit in ('contain', 'scale-down', 'bg:contain') else max(w / nw, h / nh)
    return (0, 0, nw, nh), s


def faces(path, det_cache={}):
    mp = os.path.join(os.environ.get('__BRx09___MODELS', '/tmp/models'), 'yunet.onnx')
    if not os.path.isfile(mp): return None
    import cv2
    im = cv2.imread(path, cv2.IMREAD_COLOR)
    if im is None: return []
    H, W = im.shape[:2]; k = min(1.0, 1600 / max(W, H))
    if k < 1: im = cv2.resize(im, (int(W * k), int(H * k)))
    det = cv2.FaceDetectorYN.create(mp, '', (im.shape[1], im.shape[0]), 0.6)
    _, f = det.detect(im)
    return [] if f is None else [tuple(v / k for v in r[:4]) for r in f]


def opaque(path):
    from PIL import Image
    im = Image.open(path)
    if 'A' not in im.getbands(): return True
    a = im.getchannel('A'); w, h = im.size
    return min(a.getpixel(c) for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))) > 245


def check(out_dir):
    from PIL import Image
    from playwright.sync_api import sync_playwright
    errs, warns, note, seen_any = [], [], None, False
    srv = R.serve(R.HERE); port = srv.server_address[1]
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1440})
        for f in sorted(glob.glob(os.path.join(out_dir, '*.jpg'))):
            nm = os.path.splitext(os.path.basename(f))[0]
            if not os.path.exists(os.path.join(R.HERE, '_build', nm + '.html')): continue
            seen_any = True
            pg.goto(f'http://127.0.0.1:{port}/_build/{nm}.html'); pg.wait_for_selector('body[data-ready]'); pg.wait_for_timeout(200)
            seen = set()
            for it in pg.evaluate(JS):
                src = re.sub(r'^https?://127\.0\.0\.1:\d+/', '', it['src']).split('?')[0].lstrip('/')
                if src.startswith('data:'): continue
                path = os.path.join(R.HERE, src) if not src.startswith('..') else os.path.normpath(os.path.join(R.HERE, '_build', src))
                if not os.path.isfile(path):
                    path = os.path.normpath(os.path.join(R.HERE, '_build', src))
                if not os.path.isfile(path) or (src, round(it['w']), round(it['h'])) in seen: continue
                seen.add((src, round(it['w']), round(it['h'])))
                nw, nh = Image.open(path).size
                (x0, y0, x1, y1), s = visible(it, nw, nh)
                short = os.path.basename(src)
                if opaque(path) and s > 1.6 and it['w'] * it['h'] > 160000:
                    warns.append(f'{nm}: {short} shown at {s:.1f}x its source size ({nw}x{nh} -> {it["w"]:.0f}x{it["h"]:.0f} px) - blurry upscale, use a larger official image')
                if not opaque(path): continue  # cut-outs: qa.py checks cropped cut-outs
                fs = faces(path)
                if fs is None: note = 'NOTE: yunet model missing (bin/models.sh) - face crop check skipped'; continue
                for fx, fy, fw, fh in fs:
                    if fw * s < 60: continue  # small figures in scenes (silhouettes, crowds) are not judged
                    hx0, hy0, hx1, hy1 = fx - .05 * fw, fy - .20 * fh, fx + 1.05 * fw, fy + fh  # forehead to chin
                    inside = x0 - 1 <= hx0 and y0 - 1 <= hy0 and hx1 <= x1 + 1 and hy1 <= y1 + 1
                    gone = hx1 < x0 or hx0 > x1 or hy1 < y0 or hy0 > y1
                    # the face itself (YuNet box, mid-face cut) -> ERROR; only the forehead/hairline margin -> WARN (look at it)
                    ix = max(0, min(fx + fw, x1) - max(fx, x0)); iy = max(0, min(fy + fh, y1) - max(fy, y0))
                    vis = ix * iy / (fw * fh)  # share of the face box that is on the slide
                    if vis < .25: continue  # face (almost) outside the crop: a sliver at the edge, not a cut face
                    face_cut = vis < .9
                    if os.environ.get("CROP_DEBUG"): print("DEBUG", nm, short, round(vis, 2))
                    if not inside and not gone:
                        (errs if face_cut else warns).append(
                            f'{nm}: {short} cuts a {"FACE" if face_cut else "head (forehead/hair)"} at the crop edge (face {fw * s:.0f}px on the slide) - show the full image (hero) or move the crop')
                    # a head already cut in the FILE itself (pre-cropped file, forehead touches the file edge)
                    elif inside and (hy0 < 0 or hx0 < 0 or hx1 > nw):
                        warns.append(f'{nm}: {short} - the source file itself cuts a head (face {fw * s:.0f}px) - prefer the uncropped official image')
        b.close()
    srv.shutdown()
    if not seen_any: errs.append(f'no rendered slides with _build html found in {out_dir}')
    for e in errs: print('ERROR', e)
    for w in warns: print('WARN', w)
    if note: print(note)
    print(f'CROP CHECK {len(errs)} errors / {len(warns)} warnings')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(check(sys.argv[1]))
