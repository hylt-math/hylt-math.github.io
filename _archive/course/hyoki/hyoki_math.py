#!/usr/bin/env python3
"""数式だけを取り出して、直す前（git の REV）と今を比べる。使い方: python3 hyoki/hyoki_math.py REV 巻..."""
import collections, sys, re, glob, subprocess, difflib, os
M = re.compile(r'(?<!\\)\\\[.*?\\\]|\\begin\{(equation|align|gather|tikzcd)(\*?)\}.*?\\end\{\1\2\}', re.S)
def math(s):
    s = re.sub(r'(?m)(?<!\\)%.*$', '', s); out = []
    disp = M
    ms = [m.group(0) for m in disp.finditer(s)]; s = disp.sub('◆', s)
    s = re.sub(r'\\(text|mbox)\{[^{}]*\}', r'\\text', s)
    for q in re.split(r'\n', s): ms += re.findall(r'(?<!\\)\$(?:[^$\\]|\\.)+\$', q)
    for x in ms:
        for a, b in [(r'\ldots', r'\dots'), (r'\Leftrightarrow', r'\iff'), (r'\tag*{\qedsymbol}', ''), (r'\qed', ''), (r'\square', '')]: x = x.replace(a, b)
        x = re.sub(r'\\(ne|le|ge)q(?![a-z])', r'\\\1', x); x = re.sub(r'\\text\{[^{}]*\}', r'\\text', x)
        x = re.sub(r'\\q?quad|\\[,;! ]|[\s、,.。$]|\\\[|\\\]', '', x)
        while re.fullmatch(r'\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\}', x): x = x[1:-1]  # ${...}$ の括弧
        if x: out.append(x)
    return out
rev = sys.argv[1]
for v in sys.argv[2:]:
    n = 0; tot = 0
    for f in sorted(glob.glob(v + '/*.tex')):
        if 'hyoki' in f or 'pre_' in f or f.endswith('vol01.tex'): continue
        r = subprocess.run(['git', 'show', '%s:./%s' % (rev, f)], capture_output=True, text=True)
        if r.returncode: continue
        a, b = math(r.stdout), math(open(f).read()); tot += len(b)
        A, B = collections.Counter(a), collections.Counter(b)
        x, y = list((A - B).elements()), list((B - A).elements())
        if ''.join(sorted(''.join(x))) == ''.join(sorted(''.join(y))): continue
        n += max(len(x), len(y)); print(' ', f, '\n    前', x, '\n    後', y)
    print(v, '数式', tot, '個、違い', n)
