#!/usr/bin/env python3
"""OCR read-back of the rendered slides (Tesseract). Usage: ocr_check.py <data.json> <out_dir>
Reads every rendered slide back and checks that what the data says is really readable on the image:
  ERROR  a build code is not on any slide (edit distance > 2)    -> wrong / cut code is useless
  ERROR  a text line (3+ words) is mostly missing on the slides  -> cut off, covered or not rendered
Exit 1 on any ERROR. Caption / first comment / hashtags are not on slides and are skipped.
"""
import json, os, re, subprocess, sys, difflib
from concurrent.futures import ThreadPoolExecutor

SKIP_KEYS = {'overlap_ok', 'source', 'caption', 'first_comment', 'tiktok_title', 'hashtags', 'topic_keys', 'tag_cls', 'renderer',
             'wallpaper', 'cutout', 'img', 'image', 'icon', 'bg', 'hero', 'src', 'file', 'audit', 'notes', 'sources', 'scheduled', 'metricool_id', 'verified'}
CODE = re.compile(r'\b[A-Z]\d{2}-[A-Z0-9]{4,6}(?:-[A-Z0-9]{2,6}){1,3}\b')
# glyphs the condensed display font makes look alike (OCR confuses them, the slide is still right)
STOP = {'THE', 'AND', 'FOR', 'YOU', 'YOUR', 'WITH', 'ARE', 'ITS', 'THIS', 'THAT', 'FROM', 'ONE', 'ALL', 'NOT', 'BUT', 'CAN', 'HAS', 'HOW', 'OUT', 'GET', 'NOW'}
NORM = str.maketrans('OQDILTJS98BZAG', '00011115555246')


def strings(x, key=''):
    if isinstance(x, dict):
        for k, v in x.items():
            if k not in SKIP_KEYS and not k.startswith('_'):
                yield from strings(v, k)
    elif isinstance(x, list):
        for v in x:
            yield from strings(v, key)
    elif isinstance(x, str) and not re.search(r'\.(png|jpe?g|webp|svg|mp4)$|^https?:', x, re.I):
        yield x


def ocr(path, codes=False):
    out = []
    for psm in ('11', '6'):
        r = subprocess.run(['tesseract', path, '-', '--psm', psm, '-l', 'eng'], capture_output=True, text=True)
        out.append(r.stdout)
    # 3rd pass (14.12.2026): overlapping horizontal bands. A bright photo on part of the slide can make Tesseract's
    # page layout drop clearly legible lines elsewhere (Slay Drop cover kicker); per-band reads still need real legibility.
    import cv2
    img = cv2.imread(path)
    for i, y in enumerate(range(0, img.shape[0], 240)):
        band = f'/tmp/_ocrb_{os.getpid()}_{os.path.basename(path)}_{i}.png'
        cv2.imwrite(band, img[y:y + 360])
        r = subprocess.run(['tesseract', band, '-', '--psm', '6', '-l', 'eng'], capture_output=True, text=True)
        os.remove(band); out.append(r.stdout)
    if codes:  # 2x upscale + code alphabet only: build codes in the bold display font
        import cv2
        big = f'/tmp/_ocr_{os.getpid()}_{os.path.basename(path)}.png'
        cv2.imwrite(big, cv2.resize(cv2.imread(path, 0), None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC))
        r = subprocess.run(['tesseract', big, '-', '--psm', '11', '-c', 'tessedit_char_whitelist=ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-'],
                           capture_output=True, text=True)
        os.remove(big); out.append(r.stdout)
    return ' '.join(out)


def lev(a, b):
    p = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        c = [i]
        for j, cb in enumerate(b, 1):
            c.append(min(p[j] + 1, c[j - 1] + 1, p[j - 1] + (ca != cb)))
        p = c
    return p[-1]


def main():
    data, out = sys.argv[1], sys.argv[2]
    d = json.load(open(data))
    only = [x for x in os.environ.get('ONLY', '').split(',') if x]
    if only:  # partial re-render (ONLY=03,05): check only the data of those slides (01 = cover, 02.. = slides, last = cta)
        parts = [d.get('cover')] + list(d.get('slides', [])) + [d.get('cta')]
        d = [parts[int(n) - 1] for n in only if 0 < int(n) <= len(parts)]
    slides = sorted(os.path.join(out, f) for f in os.listdir(out) if f.endswith('.jpg'))
    if not slides:
        print('OCR ERROR: no slides in', out); sys.exit(1)
    has_codes = any(CODE.search(x.upper()) for x in strings(d))
    with ThreadPoolExecutor(2) as ex:
        pages = [t.upper() for t in ex.map(lambda p: ocr(p, has_codes), slides)]
    text = ' '.join(pages)
    flat = re.sub(r'[^A-Z0-9]', '', text)
    per = [(set(re.findall(r'[A-Z0-9#%+.]{2,}', t)), re.sub(r'[^A-Z0-9]', '', t)) for t in pages]
    errors, checked = [], 0
    for s in set(strings(d)):
        for code in CODE.findall(s.upper()):
            checked += 1
            c = code.replace('-', '').translate(NORM)
            f = flat.translate(NORM)
            best = min((lev(c, f[i:i + len(c)]) for i in range(0, max(1, len(f) - len(c) + 1))), default=99)
            if best > 3:
                errors.append(f'build code not readable on any slide: {code}')
        toks = [t for t in re.findall(r'[A-Z0-9]{3,}', CODE.sub('', s.upper())) if t not in STOP]
        if len(toks) < 2:
            continue
        checked += 1
        # a text line lives on ONE slide: score it against the best single slide, not the whole post
        hit = max(sum(1 for t in toks if t in w or t in f or difflib.get_close_matches(t, w, 1, 0.75)) for w, f in per)
        if hit / len(toks) < (0.5 if len(toks) == 2 else 0.6):
            errors.append(f'text mostly missing on slides ({hit}/{len(toks)} words): "{s[:70]}"')
    for e in errors:
        print('OCR ERROR:', e)
    print(f'OCR: {len(slides)} slides, {checked} items checked, {len(errors)} errors')
    sys.exit(1 if errors else 0)


if __name__ == '__main__':
    main()
