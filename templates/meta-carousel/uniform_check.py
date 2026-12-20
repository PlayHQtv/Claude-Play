#!/usr/bin/env python3
"""uniform_check.py <data.json>  ->  exit 1 on non-uniform weapon/item images (weekly quality review 06.12.2026).

Repeated mistake 05.12. (Apex reference + sniper post): grey gunsmith photos next to cut-outs, and canvases made for
another tile aspect (guns ended up tiny). Rules (skill: UNIFORMITY = STANDARD):
  1. one tile grid never mixes opaque images with transparent cut-outs;
  2. the cover gun has the same treatment as the weapon cut-outs in the tiles (no grey gunsmith photo next to cut-outs);
  3. a contain-fit ("ct") cut-out must fill its tile: rendered object >= 75 % of the tile width or height;
  4. cut-outs in one grid fill their tiles the same way (spread of the fill <= 0.15).
Checks 1, 3 and 4 apply to grids with weapon images (wr_/wx_/wt_/w_/a_/gs*); emblem/camo grids with natural shape
differences (approved unlock guide 04.12.) are not flagged.
Tile geometry follows s1_render.cx_tiles: grid 890 px wide, gap (default 16), height h (default 200).
"""
import json, os, sys
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOTS = ['_build/s1', '_build/fn', 'weapons', 'weapons/mw4', 'assets']


def find(p):
    for r in [''] + ROOTS:
        f = os.path.join(HERE, r, p)
        if os.path.isfile(f):
            return f
    return None


def info(p):
    """(transparent?, bbox, size) of an image; transparent = at least one corner pixel fully see-through."""
    im = Image.open(p)
    if 'A' not in im.getbands():
        return False, (0, 0) + im.size, im.size
    a = im.getchannel('A'); w, h = im.size
    corners = [a.getpixel(c) for c in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1))]
    bb = a.point(lambda v: 255 if v > 40 else 0).getbbox() or (0, 0, w, h)
    return min(corners) < 10, bb, (w, h)


WEAPON = ('wr_', 'wx_', 'wt_', 'w_', 'a_', 'gs')


def blocks(o):
    if isinstance(o, dict):
        if isinstance(o.get('tiles'), list):
            yield o
        for v in o.values():
            yield from blocks(v)
    elif isinstance(o, list):
        for v in o:
            yield from blocks(v)


def faces(path):
    """Width of the largest face relative to the image width (YuNet, models from bin/models.sh); None when the model is missing."""
    mp = os.path.join(os.environ.get('__BRx09___MODELS', '/tmp/models'), 'yunet.onnx')
    if not os.path.isfile(mp):
        return None
    import cv2
    im = cv2.imread(path)
    sc = 1280 / max(im.shape[:2])
    if sc < 1:
        im = cv2.resize(im, None, fx=sc, fy=sc)
    det = cv2.FaceDetectorYN.create(mp, '', (im.shape[1], im.shape[0]), 0.8)
    r = det.detect(im)[1]
    return 0.0 if r is None else max(float(x[2]) for x in r) / im.shape[1]  # widest face / image width


def banner_checks(d):
    """User 09.12.2026 ("Der letzte Post war richtig schlecht optisch umgesetzt" - War on Christmas post):
      5. a person (face) shown as an OPAQUE photo crop in a tile -> use a full cut-out instead (Klaus banner);
      6. a transparent cut-out that is tiny on the slide: rendered object < 360 px wide AND < 160 px high
         in a full-width banner (weapons in 140 px banners, emblem strip, small operator in a wide banner);
      7. the same image used twice on the inner slides of one post (a cover map/photo may reappear in a list)."""
    errs, seen = [], {}
    for n, b in enumerate(blocks(d), 1):
        cols, h, gap = b.get('cols', 3), b.get('h', 200), b.get('gap', 16)
        tw = (890 - (cols - 1) * gap) / cols
        for t in b['tiles']:
            if not t.get('img'):
                continue
            seen.setdefault(os.path.basename(t['img']), []).append(f'block {n}')
            f = find(t['img'])
            if not f:
                continue
            tr, bb, (w, hh) = info(f)
            if not tr:
                fr = faces(f)
                if fr and fr >= 0.12:  # portrait-size face = a person cropped as a photo (gameplay scenes with small figures pass)
                    errs.append(f'block {n}: {t["img"]} shows a person as an opaque photo crop - use a full cut-out')
                continue
            s = min(tw / w, h / hh)
            pw, ph = (bb[2] - bb[0]) * s, (bb[3] - bb[1]) * s  # rendered object size in slide px (1080 wide)
            if cols == 1 and pw < 360 and ph < 160:  # full-width banners only (grids are covered by rules 3+4)
                errs.append(f'block {n}: {t["img"]} is tiny on the slide ({pw:.0f}x{ph:.0f} px in a {tw:.0f}x{h} tile) - enlarge the tile/canvas or drop the banner')
    for img, where in seen.items():
        if len(where) > 1 and not img.startswith(WEAPON):
            errs.append(f'{img} is used {len(where)}x in one post ({", ".join(where)})')
    return errs


def main(path):
    d = json.load(open(path)); errs = []; cut_weapons = 0
    for n, b in enumerate(blocks(d), 1):
        cols, h, gap = b.get('cols', 3), b.get('h', 200), b.get('gap', 16)
        tw = (890 - (cols - 1) * gap) / cols
        kinds, fills, weap = {}, [], False
        for t in b['tiles']:
            if not t.get('img'):
                continue
            f = find(t['img'])
            if not f:
                errs.append(f'block {n}: image not found {t["img"]}'); continue
            tr, bb, (w, hh) = info(f); kinds.setdefault(tr, []).append(t['img'])
            fit = t.get('fit', b.get('fit', ''))
            isw = os.path.basename(t['img']).startswith(WEAPON); weap |= isw
            if tr and isw and 'ct' in fit.split():
                s = min(tw / w, h / hh)
                fill = max((bb[2] - bb[0]) * s / tw, (bb[3] - bb[1]) * s / h)
                fills.append((fill, t['img']))
                if fill < 0.74:
                    errs.append(f'block {n}: {t["img"]} fills only {fill:.0%} of its {tw:.0f}x{h} tile (canvas {w}x{hh} made for another tile aspect?)')
                cut_weapons += 1
        if len(kinds) == 2 and weap:
            errs.append(f'block {n}: mixes opaque images {kinds[False]} with cut-outs {kinds[True]}')
        if len(fills) > 1 and max(fills)[0] - min(fills)[0] > 0.15:
            errs.append(f'block {n}: uneven fill {min(fills)[0]:.0%} ({min(fills)[1]}) vs {max(fills)[0]:.0%} ({max(fills)[1]})')
    errs += banner_checks(d)
    g = (d.get('cover') or {}).get('gun')
    if g and cut_weapons:
        f = find(g)
        if f and not info(f)[0]:
            errs.append(f'cover gun {g} is not a transparent cut-out while the tiles use weapon cut-outs')
    for e in errs:
        print('UNIFORM ERROR:', e)
    print('uniform OK' if not errs else f'uniform: {len(errs)} error(s)')
    return 1 if errs else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
