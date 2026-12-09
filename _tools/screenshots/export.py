"""Crops, scales and converts the raw shots to WebP.

Usage: export.py out ../../assets/images/pairings [NAME,NAME...]

With a list of names, only those shots are exported."""
import os, sys
from PIL import Image
src, dst = sys.argv[1], sys.argv[2]
ONLY = set(sys.argv[3].split(',')) if len(sys.argv) > 3 else None
os.makedirs(dst, exist_ok=True)
CROPS = {  # in CSS pixels; the shots are at 2x
    'pair-menu': (760, 0, 1440, 170),
    'winners-window': (0, 0, 1296, 560),
    'unpublished': (262, 0, 1440, 520),
    'in-play': (262, 0, 1440, 340),
    'manual-pairing': (262, 0, 1440, 340),
    'verify-mismatch': (262, 0, 1440, 420),
    'ranking': (262, 0, 1440, 560),
    'round-to-pair': (262, 0, 1440, 560),
    'players-check-in': (262, 0, 1010, 640),
    'check-in-screen': (0, 0, 1440, 400),
}
SKIP = {'unpair-button'}
SCALE = 2 / 3
for lang in ('en', 'fr'):
    for f in sorted(os.listdir(os.path.join(src, lang))):
        name = f[:-4]
        if name in SKIP or (ONLY and name not in ONLY): continue
        im = Image.open(os.path.join(src, lang, f)).convert('RGB')
        if name in CROPS:
            im = im.crop(tuple(v * 2 for v in CROPS[name]))
        im = im.resize((round(im.width * SCALE), round(im.height * SCALE)), Image.LANCZOS)
        out = os.path.join(dst, f'{name}.{lang}.webp')
        im.save(out, 'WEBP', quality=82, method=6)
        print(out.split('/')[-1], im.size, os.path.getsize(out) // 1024, 'KB')
