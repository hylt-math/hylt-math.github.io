"""ページの割れ方の点検：□だけが次のページに送られた所、行がほとんどないページ、見出しで終わるページ。python3 hyoki_page.py 巻.pdf ..."""
import pymupdf, sys, re
for p in sys.argv[1:]:
    d = pymupdf.open(p)
    for i, g in enumerate(d):
        if i == 0: continue
        H = g.rect.height; L = {}
        for b in g.get_text('dict')['blocks']:
            for l in b.get('lines', []):
                y = l['bbox'][3]
                if 60 < y < H - 55: L.setdefault(round(y / 5), []).append((l['bbox'][0], ''.join(s['text'] for s in l['spans']), l['spans'][0]['font'], y))
        ks = sorted(L); n = len(ks)
        if not n: print(p.split('/')[-1], i, '空'); continue
        t = ''.join(x[1] for x in sorted(L[ks[0]])).strip()
        top = min(x[3] for x in L[ks[0]]) - 12
        q = [r['rect'] for r in g.get_drawings() if r['rect'].x0 > g.rect.width - 80 and r['rect'].height < 9 and 60 < r['rect'].y1 < top]
        if q: print(p.split('/')[-1], i, '□だけが先頭に')
        if len(t) <= 2 and t not in ('証明', '目次', '方針', '例', '注意') and re.match('[ぁ-ん一-龥。、]', t): print(p.split('/')[-1], i, '先頭の行が', repr(t))
        if n <= 6 and not g.get_drawings(): print(p.split('/')[-1], i, '行数', n, t[:30])
        z = sorted(L[ks[-1]]); f = z[0][2]
        if 'Sans' in f and 'Bold' in f and re.match(r'^(§?\d|証明$)', ''.join(x[1] for x in z).strip()) and z[0][3] > H - 130 and len(''.join(x[1] for x in z)) < 40: print(p.split('/')[-1], i, '見出しで終わる', ''.join(x[1] for x in z)[:40])
