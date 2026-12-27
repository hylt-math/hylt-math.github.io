#!/usr/bin/env python3
"""表記の決まりに反する所を原稿から探す。使い方: hyoki_lint.py フォルダ...   何も出なければ合格"""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hyoki_conv import PROT, C, BR, files, convert, bib
RULES = [
    ('小見出しの句点・コロン', r'\\(?:paragraph\*?|komidashi|subsection\*?|section\*?)\{' + BR + r'[。：]\}'),
    ('見出しらしい太字・強調（\\komidashi に）', r'(?:\\item|\n)[ \t]*\\(?:emph|textbf)\{' + BR + r'(?:[。：]\}|\}：)'),
    ('参照の前後の空き', r'(?:定理|命題|補題|系|定義|例|注意|問|図|表)(?: |\\,|)\\ref|§[ ~]|[' + C + r']\\(?:eq)?ref|\\(?:eq)?ref\{[^{}]*\}[' + C + r']|\\ref\{[^{}]*\}[ ~]\([\dia-z]+\)'),
    ('半角括弧の中に和文', r'\([^()\\]*[' + C + r'][^()]*\)'),
    ('和文のあとの半角の句読点', r'[' + C + r'）」][,.;:!?](?![\d.])'),
    ('全角の句読点（，．）・波ダッシュの字', r'[，．～]'),
    ('約物の前後の空白', r'[^\s\\&] +[（「『、。）」』]|[（「『] +'),
    ('範囲の --', r'§[^ 、。（）]{0,12}--'),
    ('ダッシュ', r'——|―'),
    ('文字の空き命令', r'(?<=[' + C + r'。、）])\\[,;:!]'),
    ('番号なし見出しのゆれ', r'この節の(?:要点|位置づけ)\}|\\{問題（§|この巻の学習目標'),
    ('同じ語の繰り返し', r'をを|がが|(?<!も)のの|にに|はは(?!じ)|(?<![こもおひ])とと(?![もるれっ])|でで'),
]
ng = 0
for d in sys.argv[1:]:
    for f in files(d):
        s = open(f, encoding='utf8').read()
        if (bib(convert(s)) if f.endswith("back.tex") else convert(s)) != s: print(f, '← hyoki_conv.py で直る所が残っている'); ng += 1
        t = PROT.sub(lambda m: '\ue000' + '\n' * m.group(0).count('\n'), s)
        for name, pat in RULES:
            for m in re.finditer(pat, t):
                ng += 1; a = max(0, m.start() - 12)
                print('%s:%d [%s] …%s…' % (f, t.count('\n', 0, m.start()) + 1, name, t[a:m.end() + 12].replace('\n', '⏎').replace('\ue000', '$')))
print('見つかった所:', ng)
