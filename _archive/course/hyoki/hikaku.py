"""直す前と後の同じ箇所を左右に並べた画像を作る：python3 hikaku.py 前.pdf 後.pdf "見出しの文字列" 出力.png [高さpt]"""
import pymupdf, sys
from PIL import Image, ImageDraw, ImageFont
a, b, key, out = sys.argv[1:5]; H = float(sys.argv[5]) if len(sys.argv) > 5 else 520
F = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 34); ims = []
for p, t in ((a, '直す前'), (b, '直した後')):
    d = pymupdf.open(p); hit = None
    for i in range(6, len(d)):
        r = [x for x in d[i].search_for(key) if x.x0 < 110]
        if r: hit = (i, r[0]); break
    i, r = hit; pg = d[i]; w = pg.rect.width; y = max(0, r.y0 - 12); y = min(y, pg.rect.height - H)
    q = pg.get_pixmap(dpi=130, clip=pymupdf.Rect(52, y, w - 52, y + H)); im = Image.frombytes('RGB', (q.width, q.height), q.samples)
    c = Image.new('RGB', (im.width, im.height + 60), 'white'); c.paste(im, (0, 60)); ImageDraw.Draw(c).text((20, 8), t, font=F, fill=(180, 30, 30) if t == '直す前' else (20, 90, 170)); ims.append(c)
W = Image.new('RGB', (ims[0].width * 2 + 24, ims[0].height), (120, 120, 120)); W.paste(ims[0], (0, 0)); W.paste(ims[1], (ims[0].width + 24, 0)); W.save(out)
