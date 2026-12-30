#!/usr/bin/env python3
"""表記を直した巻の改訂版を用意する（公開はしない）。
使い方（_archive/course で実行、最後に build_all.sh でもう一度ビルドしてから --pdf）:
  python3 hyoki/release.py 巻...        表紙の日付と版を1つ進める
  python3 hyoki/release.py --pdf 巻...  $W の PDF を assets/pdf に置き、記事（pdf、pdf_version、updated、ページ数、改訂履歴）を直す"""
import sys, re, os, glob, shutil, subprocess, datetime
W = os.environ.get('W', os.path.expanduser('~/hyoki_work')); R = '../..'
d = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).date()
def post(v):
    key = 'course-01-manifolds' if v == 'vol01_v2' else re.sub(r'(\D+)(\d+)', r'\1-\2-', v)
    return [p for p in glob.glob(R + '/_posts/*.md') if key in p][0]
def nxt(ver):
    a = ver[1:].split('.'); return 'v%s.%d' % (a[0], int(a[1]) + 1 if len(a) > 1 else 1)
pdf = '--pdf' in sys.argv
for v in [a for a in sys.argv[1:] if a[0] != '-']:
    p = post(v); s = open(p).read()
    old = re.search(r'^pdf: /assets/pdf/(.*?)\s*$', s, re.M).group(1); ov = re.search(r'^pdf_version: "(.*?)"', s, re.M).group(1); nv = nxt(ov)
    if not pdf:
        f = v + '/front.tex'; t = open(f).read()
        t2, n = re.subn(r'20\d\d ?年 ?\d+ ?月 ?\d+ ?日（v[^）]*）', '%d 年 %d 月 %d 日（%s）' % (d.year, d.month, d.day, nv), t, count=1)
        b = v + '/back.tex'; c = open(b).read() if os.path.exists(b) else ''
        h = re.search(r'section\*\{改訂履歴\}\n\\begin\{itemize\}[^\n]*\n', c)
        if h and nv + '。表記を統一' not in c: open(b, 'w').write(c[:h.end()] + '\\item %s：%s。表記を統一した。番号と数学の内容は変わらない。\n' % (d, nv) + c[h.end():])
        print(v, ov, '→', nv, '表紙', n, '巻末の改訂履歴', bool(h)); open(f, 'w').write(t2); continue
    new = re.sub(r'-v[\d-]+-ja\.pdf$', '-%s-ja.pdf' % nv.replace('.', '-'), old)
    src = W + '/' + v + '/' + ('vol01.pdf' if v == 'vol01_v2' else v + '.pdf')
    pages = lambda x: int(re.search(r'Pages:\s+(\d+)', subprocess.run(['pdfinfo', x], capture_output=True, text=True).stdout).group(1))
    a, b = pages(R + '/assets/pdf/' + old), pages(src); shutil.copy(src, R + '/assets/pdf/' + new)
    s = s.replace('pdf: /assets/pdf/' + old, 'pdf: /assets/pdf/' + new, 1).replace('pdf_version: "%s"' % ov, 'pdf_version: "%s"' % nv, 1)
    s = re.sub(r'^updated:.*$', 'updated: %s' % d, s, count=1, flags=re.M) if re.search(r'^updated:', s, re.M) else s.replace('pdf_version: "%s"' % nv, 'pdf_version: "%s"\nupdated: %s' % (nv, d), 1)
    head, sep, tail = s.partition('## 改訂履歴'); k = 0
    if a != b: head, k = re.subn(r'(?<!\d)%d( ?)(ページ|頁)' % a, r'%d\1\2' % b, head)
    head = head.replace('（%s）' % ov, '（%s）' % nv)
    e = '- %s：%s（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません%s。[前の版（%s）]({{ \'/assets/pdf/%s\' | relative_url }})\n' % (d, nv, '（%dページから%dページになりました）' % (a, b) if a != b else '', ov, old)
    s = head + '## 改訂履歴\n\n' + e + '\n' + tail.lstrip('\n') if sep else head.rstrip('\n') + '\n\n## 改訂履歴\n\n' + e
    open(p, 'w').write(s); print(v, old, '→', new, a, '→', b, '頁  記事のページ数の置き換え', k)
