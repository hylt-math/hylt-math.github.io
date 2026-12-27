#!/usr/bin/env python3
"""直す前と後の aux を比べ、定理・式・問・節の番号が変わっていないことを確かめる。使い方: hyoki_labels.py 前.aux 後.aux"""
import re, sys
def rd(f):
    d = {}
    for m in re.finditer(r'\\newlabel\{([^}]*)\}\{\{((?:[^{}]|\{[^{}]*\})*)\}\{', open(f, encoding='utf8', errors='replace').read()): d[m.group(1)] = m.group(2)
    return d
a, b = rd(sys.argv[1]), rd(sys.argv[2])
bad = [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
print(sys.argv[2], 'ラベル', len(a), '個、違い', len(bad)); [print('  ', *x) for x in bad[:20]]
