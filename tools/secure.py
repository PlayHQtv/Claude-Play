"""Encrypt a value (URL, params) for the PUBLIC repo with fx/pubkey.pem. The GitHub runners decrypt it with the
private key that lives only in the draft release "grab-private". Output: enc:<b64 rsa-oaep key>:<b64 aes-256-cbc data>
Usage: python3 tools/secure.py "<text>"   (prints one line)
ORIGINALS ONLY (user 11.12.2026): an image URL that asks for a thumbnail / downscaled copy is refused with the original
URL to use instead. Only when no larger version exists anywhere: --allow-small "<url>" (say so in the report)."""
import base64, os, re, subprocess, sys, tempfile

# URL forms that deliver a smaller copy than the original file
SMALL = [
    (r'(/revision/latest)/(scale-to-width(-down)?|scale-to-height(-down)?|smart|zoom-crop|thumbnail|fixed-aspect-ratio|top-crop)(/[^?]*)?', r'\1'),
    (r'/images/thumb/(.+?)/\d+px-[^/?]+', r'/images/\1'),                                     # MediaWiki /thumb/
    (r'-\d{2,4}x\d{2,4}(\.(?:jpe?g|png|webp))', r'\1'),                                         # WordPress size copies
    (r'([?&])(w|h|width|height|imwidth|resize|fit|quality|q|size)=[^&]*&?', r'\1'),            # resize parameters
    (r'_(thumb|small|medium|preview)(\.(?:jpe?g|png|webp))', r'\2'),
]
IMG = re.compile(r'\.(jpe?g|png|webp|gif|avif)(\b|$)|/revision/latest|/images?/', re.I)


def original(url):
    """(is_small, suggested_original_url)"""
    if not re.match(r'https?://', url) or not IMG.search(url):
        return False, url
    out = url
    for pat, rep in SMALL:
        out = re.sub(pat, rep, out, flags=re.I)
    out = re.sub(r'[?&]$', '', out)
    return out != url, out

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def enc(text):
    with tempfile.TemporaryDirectory() as d:
        open(f'{d}/k', 'wb').write(os.urandom(32).hex().encode())
        open(f'{d}/t', 'w').write(text)
        subprocess.run(['openssl', 'pkeyutl', '-encrypt', '-pubin', '-inkey', f'{REPO}/fx/pubkey.pem', '-pkeyopt', 'rsa_padding_mode:oaep', '-in', f'{d}/k', '-out', f'{d}/k.enc'], check=True)
        subprocess.run(['openssl', 'enc', '-aes-256-cbc', '-pbkdf2', '-salt', '-pass', f'file:{d}/k', '-in', f'{d}/t', '-out', f'{d}/t.enc'], check=True)
        return 'enc:' + base64.b64encode(open(f'{d}/k.enc', 'rb').read()).decode() + ':' + base64.b64encode(open(f'{d}/t.enc', 'rb').read()).decode()


if __name__ == '__main__':
    allow = sys.argv[1] == '--allow-small'
    text = sys.argv[-1]
    small, orig = original(text)
    if small and not allow:
        sys.stderr.write(f'SOURCE ERROR: this URL asks for a smaller copy, fetch the original instead:\n  {orig}\n'
                         f'(only if no larger version exists anywhere: --allow-small "<url>" and say so in the report)\n')
        sys.exit(2)
    print(enc(text))
