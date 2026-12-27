#!/usr/bin/env python3
"""組み上がった PDF で、語と番号の間・番号の後ろ・和文と数式や英数字の間の空き（単位は字の大きさ＝em）を測る。
使い方: hyoki_measure.py file.pdf ...   （pymupdf が要る）"""
import sys, re, warnings; warnings.simplefilter("ignore")
import fitz, collections
KU = '定理|命題|補題|系|定義|例|注意|問|解答|図|表|節'
jp = lambda c: 'ぁ' <= c <= 'ヿ' and c not in '・ー' or '一' <= c <= '鿿'
def run(p):
    D = collections.defaultdict(list); ex = collections.defaultdict(list)
    for pn, page in enumerate(fitz.open(p), 1):
        for b in page.get_text('rawdict')['blocks']:
            for l in b.get('lines', []):
                ch = [(c['c'], c['bbox'], s['size']) for s in l['spans'] for c in s['chars']]
                ch = [c for c in ch if c[0] != ' ' and c[1][2] > c[1][0]]
                ch.sort(key=lambda c: c[1][0])
                t = ''.join(c[0] for c in ch)
                def gap(i): return (ch[i][1][0] - ch[i-1][1][2]) / ch[i][2] if abs(ch[i][2] - ch[i-1][2]) < 0.2 else None
                for m in re.finditer(r'(' + KU + r')(?=[A-Z]?\d)', t):
                    g = gap(m.end())
                    if g is not None and -0.1 < g < 1.5: D['語→番号'].append(g); ex['語→番号'].append((g, pn, t[m.start():m.end()+6]))
                for m in re.finditer(r'(?:' + KU + r')[A-Z]?\d+(?:\.\d+)?(?=[ぁ-ん一-鿿])', t):
                    g = gap(m.end())
                    if g is not None and -0.1 < g < 1.5: D['番号→和文'].append(g); ex['番号→和文'].append((g, pn, t[m.start():m.end()+4]))
                for i in range(1, len(ch)):
                    a, c = ch[i-1][0], ch[i][0]
                    if (jp(a) and c.isascii() and c.isalnum()) or (a.isascii() and a.isalnum() and jp(c)):
                        g = gap(i)
                        if g is not None and -0.1 < g < 1.0: D['和文と英数字'].append(g); ex['和文と英数字'].append((g, pn, t[max(0,i-5):i+5]))
                    if jp(a) and jp(c):
                        g = gap(i)
                        if g is not None and -0.1 < g < 0.9: D['和文の字間'].append(g); ex['和文の字間'].append((g, pn, t[max(0,i-5):i+5]))
    print(p)
    for k, v in D.items():
        v.sort(); n = len(v); q = lambda x: v[min(n-1, int(n*x))]
        print('  %s\t%d か所  最小 %.3f  5%% %.3f  中央 %.3f  95%% %.3f  最大 %.3f' % (k, n, v[0], q(.05), q(.5), q(.95), v[-1]))
        if '-v' in sys.argv:
            for g in sorted(ex[k])[:4] + sorted(ex[k])[-8:]: print('      %.3f p.%d %s' % g)
def loose(p, lim=0.12):
    """字間が開きすぎた行を挙げる"""
    out = []
    for pn, page in enumerate(fitz.open(p), 1):
        for b in page.get_text('rawdict')['blocks']:
            for l in b.get('lines', []):
                ch = [(c['c'], c['bbox'], s['size']) for s in l['spans'] for c in s['chars'] if c['c'] != ' ']
                g = [(ch[i][1][0]-ch[i-1][1][2])/ch[i][2] for i in range(1, len(ch)) if jp(ch[i][0]) and jp(ch[i-1][0])]
                g = [x for x in g if 0 <= x < 1.2]
                if len(g) >= 3:
                    m = sorted(g)[len(g)//2]
                    if m > lim: out.append((m, pn, ''.join(c[0] for c in ch)[:60]))
    print('  字間の開きすぎた行（中央値 > %.2f em）: %d' % (lim, len(out)))
    for m, pn, t in sorted(out, reverse=True)[:60]: print('    %.2f p.%d %s' % (m, pn, t))
for p in sys.argv[1:]:
    if p in ('-v', '-l'): continue
    run(p)
    if '-l' in sys.argv: loose(p)
