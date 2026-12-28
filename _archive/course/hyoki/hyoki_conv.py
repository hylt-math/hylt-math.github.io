#!/usr/bin/env python3
"""表記の決まりに合わせて原稿（.tex）を機械で直す。

使い方: hyoki_conv.py [--dry] 巻のフォルダ...
数式・図（tikz）・ラベルは触らない。語の置きかえと見出しの形だけを直し、番号と主張は変えない。
巻ごとの例外は、フォルダの中の hyoki_fix.py（SUBS = [(ファイル名, 前, 後), ...]）に書く。先に適用する。
"""
import re, sys, os, glob, difflib, importlib.util
C = 'ぁ-んァ-ヶー一-龥々'
MATHENV = r'equation|align|gather|multline|eqnarray|alignat|flalign|math|displaymath|tikzcd|tikzpicture'
PROT = re.compile(
    r'(?<!\\)%[^\n]*'                                              # 注釈
    r'|\\begin\{(' + MATHENV + r')(\*?)\}.*?\\end\{\1\2\}'
    r'|(?<!\\)\\\[.*?(?<!\\)\\\]|(?<!\\)\\\(.*?(?<!\\)\\\)'
    r'|(?<!\\)\$\$.*?\$\$'
    r'|(?<!\\)\$(?:\\.|[^$\\]|\\text\{[^{}]*\})*?(?<!\\)\$'
    r'|\\(?:label|input|includegraphics|url|href|definecolor)\{[^{}]*\}', re.S)
BR = r'(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*'         # 入れ子つきの {...} の中身

WORDS = [
    # 数の書き方：数えるものは算用数字
    (r'一対一', '1 対 1'), (r'(?<=\d)対(?=\d)', ' 対 '),
    (r'もう一つ', '@もう1@'), (r'一つひとつ|一つ一つ', '@1つ1つ@'),
    (r'(?<![数同統単])一つ', '1 つ'), (r'ひとつ', '1 つ'),
    (r'(?<![第十])二つ(?!組|葉)', '2 つ'), (r'(?<![第十])三つ(?!組|葉|巴)', '3 つ'),
    (r'四つ', '4 つ'), (r'五つ', '5 つ'), (r'六つ', '6 つ'), (r'七つ', '7 つ'), (r'八つ', '8 つ'),
    (r'二通り', '2 通り'), (r'三通り', '3 通り'), (r'四通り', '4 通り'),
    (r'一次(独立|結合|従属|変換|分数|形式|関数|方程式|写像)', r'1 次\1'), (r'二次形式', '2 次形式'),
    (r'一変数', '1 変数'), (r'(\d)つ', r'\1 つ'),
    (r'線型', '線形'),
    ('@もう1@', 'もう 1 つ'), ('@1つ1つ@', '1 つ 1 つ'),
    # かなと漢字
    (r'全ての', 'すべての'), (r'全て', 'すべて'), (r'例えば', 'たとえば'),
    (r'従って', 'したがって'), (r'及び', 'および'), (r'但し', 'ただし'), (r'又は', 'または'), (r'即ち', 'すなわち'), (r'既に', 'すでに'), (r'更に', 'さらに'),
    (r'特に', 'とくに'), (r'(?<![変い])わか([るらりっ])', r'分か\1'),
    (r'(?<=[とを])よぶ', '呼ぶ'), (r'(?<=[とを])よばれ', '呼ばれ'), (r'(?<=[とを])よび', '呼び'), (r'(?<=[とを])よん[でだ]', lambda m: '呼ん' + m.group(0)[-1]),
    (r'持つ', 'もつ'), (r'持って', 'もって'), (r'持た(?=[なず])', 'もた'), (r'持ち(?=、|う|得)', 'もち'),
    (r'(?<![読受先けみりき])取る', 'とる'), (r'(?<![読受先けみりき])取って(?=[、おもよそ$ ])', 'とって'),
    (r'(?<=[をにと])置く', 'おく'), (r'(?<=[をにと])置いて', 'おいて'), (r'(?<=[をにと])置いた', 'おいた'),
    (r'(?<!そ)(?<!の)他の', 'ほかの'),
    (r'かならず', '必ず'), (r'つねに', '常に'), (r'もっとも(?!ら)', '最も'),
    (r'満たす', 'みたす'), (r'満たさ', 'みたさ'), (r'満たし', 'みたし'), (r'満たせ', 'みたせ'),
    (r'見なす', 'みなす'), (r'見なし', 'みなし'), (r'見なせ', 'みなせ'),
    (r'初めて', 'はじめて'), (r'(?<=[のに])初め', 'はじめ'), (r'初めに', 'はじめに'),
    (r'揃', 'そろ'), (r'たがいに', '互いに'), (r'(?<![最前])後で(?=[、使示述扱見証])', 'あとで'),
    (r'良い', 'よい'), (r'易しい', 'やさしい'), (r'のあいだ', 'の間'), (r'周り', 'まわり'), (r'まったく同', 'まったく同'), (r'全く', 'まったく'),
    (r'(?<=[のこそ])下で(?=[、はも]|$)', 'もとで'),
    (r'に他なら', 'にほかなら'), (r'(?<![その自])他(?=[はもにでが](?!なら))', 'ほか'),
    # 自分の巻・節の呼び方
    (r'本(?=巻[^末])', 'この'), (r'(?<![基根])本節(?!点)', 'この節'), (r'(?<![日和洋絵])本書(?=[のではをにと])', 'この巻'), (r'本講座', 'この教材'),
    (r'Lie 環', 'Lie 代数'), (r'Gronwall', 'Grönwall'),
    (r'第一(?= ?Chern|回帰|近似)', '第1'), (r'第二(?= ?Chern|種|の型)', '第2'),
    # 段の名前
    (r'(?:ステップ|Step|step|段階) ?(\d)', r'第 \1 段'),
]

def words(t):
    for a, b in WORDS: t = re.sub(a, b, t)
    return t

def heads(t):
    # \paragraph の句点・コロン
    t = re.sub(r'(\\paragraph\*?\{' + BR + r')[。：]\}', r'\1}', t)
    t = re.sub(r'\\(?:emph|textbf)\{\(([^(){}]*[' + C + r'][^(){}]*?)。?\)\}', r'\\komidashi{\1}', t)
    # 行頭・箇条書きの頭・句点の後にある「太字や強調＋句点・コロン」＝段落の中の小見出し
    pat = re.compile(r'(?P<pre>(?:^|\\item(?:\[[^\]]*\])?|\\begin\{proof\}(?:\[[^\]]*\])?|\n[ \t]*|。|\\qquad|\\quad|\)|(?<=\}))[ \t~\n]*(?:\\ )?)'
                     r'\\(?:emph|textbf)\{(?P<b>' + BR + r')(?:[。：]\}|\}：)[ \t]*', re.S)
    def rep(m):
        b = m.group('b')
        if '。' in b: return m.group(0)
        b = re.sub(r'^(\d)\. ?(.*)$', r'第 \1 段（\2）', b)
        return m.group('pre') + r'\komidashi{' + re.sub(r'^\((第 \d+ 段)\) ?(.*)$', r'\1（\2）', b) + '}'
    return pat.sub(rep, t)

def refs(t):
    k = '定理|命題|補題|系|定義|例|注意|問|解答|図|表|節'
    t = re.sub(r'(' + k + r')(?: |\\,|\\ |)\\ref', r'\1~\\ref', t)
    t = re.sub(r'(?<=[' + C + r'])\\ref', r' \\ref', t)
    t = re.sub(r'§(?:~| |\\,)\\ref', r'§\\ref', t)
    t = re.sub(r'(?<![式～])(?:(?<=[^' + C + r'])|(?<=の)|(?<=を)|(?<=に)|(?<=は)|(?<=と)|(?<=、))式~\\eqref', r'\\eqref', t)
    t = re.sub(r'（\\eqref(\{[^{}]*\})', r'（式~\\eqref\1', t)
    t = re.sub(r'(?<=[' + C + r'])\\eqref', r' \\eqref', t)
    t = re.sub(r'(\\(?:eq)?ref\{[^{}]*\})(?=[' + C + r'])', r'\1 ', t)
    t = re.sub(r'(\\ref\{[^{}]*\})[ ~]\((?=[\dia-z]+\))', r'\1(', t)
    t = re.sub(r'(?<=）), (?=[\ue000' + C + r'])', '、', t); t = re.sub(r'(?<=[' + C + r']), (?=[' + C + r'])', '、', t)
    # 範囲は 〜、節は両側に § を付ける
    t = re.sub(r'(§(?:\\ref\{[^{}]*\}|[A-Z]?\d*(?:\.\d+)?))--§?(\\ref\{[^{}]*\}|[A-Z]?\d)', r'\1〜§\2', t)
    t = re.sub(r'(§(?:\\ref\{[^{}]*\}|[A-Z]?\d+(?:\.\d+)?))〜(\\ref\{[^{}]*\}|\d)', r'\1〜§\2', t)
    t = re.sub(r'((?:' + k + r')~\\ref\{[^{}]*\})--(\\ref\{[^{}]*\})', r'\1〜\2', t)
    t = re.sub(r'§ (?=\d)', '§', t)
    t = re.sub(r'(?<!§)(\\ref\{[^{}]*:ss?:[^{}]*\}) ?節', r'§\1', t)
    t = re.sub(r'(?<![A-Za-z}])([0-9A-Za-z])-(?=[ァ-ヶ一-龥])', r'\1 ', t)  # 「1-インスタントン」「B-場」
    return t

def spaces(t):
    t = re.sub(r'(?<=[^\s\\&])(?:\\ | )+(?=[（「『、。）」』])', '', t)
    t = re.sub(r'(?<=[（「『])[ ]+', '', t)
    t = re.sub(r' ?＝ ?', '＝', t)
    t = re.sub(r'(?<=[' + C + r']) +(?=[ぁ-ん])|(?<=[ぁ-ん]) +(?=(?:\\emph\{)?[' + C + r'])', '', t)
    t = re.sub(r'付録 (?=定理|補題|命題|定義|系)', '付録の', t)
    t = re.sub(r'(?<=[' + C + r'])\n(?=[' + C + r'])', '', t)
    return t

def caption(t):  # 体言だけの説明には句点を付けない
    def rep(m):
        b = m.group(2)
        return m.group(1) + (b[:-1] if b.count('。') == 1 and re.search(r'[ァ-ヶー一-龥々）」\ue001]。$', b) else b) + '}'
    t = re.sub(r'\\centerline\{表~\\thetable: ((?:[^{}]|\{[^{}]*\})*?)。?\}', r'\\hyoumidashi{\1}', t)
    return re.sub(r'(\\caption\{)(' + BR + r')\}', rep, t)

def titles(t):
    t = re.sub(r'\\subsection\*\{問題（§(\d+)）\}', r'\\subsection*{§\1 の問題}', t)
    t = t.replace(r'\begin{goalbox}{この節の位置づけ}', r'\begin{goalbox}{この節のねらい}').replace(r'\begin{goalbox}{この節の要点}', r'\begin{goalbox}{この節のねらい}')
    t = t.replace(r'\begin{goalbox}{この巻の学習目標}', r'\begin{goalbox}{この巻で分かるようになること}')
    return t

def macro(s):  # 数式の中も含めて直す
    s = s.replace(r'\ldots', r'\dots').replace(r'\Leftrightarrow', r'\iff')
    s = re.sub(r'\\neq(?![a-zA-Z])', r'\\ne', s)
    s = re.sub(r'\\leq(?![a-zA-Z])', r'\\le', s); s = re.sub(r'\\geq(?![a-zA-Z])', r'\\ge', s)
    return s

def unbrace(s):  # ${...}$ のように全体を括弧で固めた数式も、改行できずに行が開くので外す
    return re.sub(r'(?<!\\)\$\{((?:[^{}$]|\{(?:[^{}$]|\{(?:[^{}$]|\{[^{}$]*\})*\})*\})*)\}\$', r'$\1$', s)

def unbox(s):  # 長い数式を \mbox で固めると行の字間が開くので外す（改行しにくさは relpenalty で足りる）
    return re.sub(r'\\mbox\{(\$[^$]{18,}\$)\}', r'\1', s)

def ragged(s):  # 表の折り返す列は左寄せ（両端そろえだと、狭い列で字間が開く）
    def spec(m):
        return m.group(1) + re.sub(r'(?<!arraybackslash\})(?<!centering\})(?<!centering\\arraybackslash\})p\{', lambda _: r'>{\raggedright\arraybackslash}p{', m.group(2)) + '}'
    return re.sub(r'(\\begin\{(?:tabular|longtable)\}(?:\[[^\]]*\])?\{)(' + BR + r')\}', spec, s)

def bib(s):  # 巻末（文献など英文の多い箇条書き）は左寄せ
    s = re.sub(r'\\begin\{(itemize|description)\}(?!\[)', r'\\begin{\1}[before=\\raggedright]', s)
    return re.sub(r'(\\begin\{(?:itemize|description)\}\[)(?![^\]]*raggedright)([^\]]*)\]', r'\1\2,before=\\raggedright]', s)

def bun_shoumei(s):  # 行の初めの「証明：」
    return re.sub(r'(?m)^(証明|略証|証明の方針|証明の概略)：', r'\\komidashi{\1}', s)

def qedtag(s):  # 別行立ての式の終わりの □ は、右端に置く
    return re.sub(r'\\q?quad\s*\\(?:qed|square|Box)\s*(?=\\\])', lambda _: '\\tag*{\\qedsymbol}\n', s)

def mokuji(s):  # 「問題の解答」も目次に載せる
    return re.sub(r'(\\section\*\{問題の解答\})(?!\\phantom|\\addcont)', r'\1\\phantomsection\\addcontentsline{toc}{section}{問題の解答}', s)

def setsumatsu(s):  # 節の終わりは「つまずきやすい点」（箇条書き）→「要点」→「問題」の順
    T = r'\\subsection\*\{§(?:\d+|\\ref\*?\{[^{}]*\}) ?のつまずきやすい点\}'; H = r'(?:[ \t]*%[^\n]*\n|[ \t]*\\Needspace\*?\{[^\n]*\}[ \t]*\n|[ \t]*\n)*'
    def ten(m):
        b = m.group(0)
        return b.replace(r'\begin{enumerate}', r'\begin{itemize}').replace(r'\end{enumerate}', r'\end{itemize}')
    s = re.sub(T + H + r'\\begin\{enumerate\}(?:(?!\\(?:begin|end)\{enumerate\}).)*?\\end\{enumerate\}', ten, s, flags=re.S)
    K = r'((?:[ \t]*(?:%[^\n]*|\\Needspace\*?\{[^\n]*\})\n)*\\begin\{keybox\}\{§(?:\d+|\\ref\*?\{[^{}]*\}) ?の要点[^\n]*\}(?:(?!\\end\{keybox\}).)*?\\end\{keybox\}[ \t]*\n)'
    return re.sub(K + r'(' + H + T + r'.*?\n)(?=(?:[ \t]*(?:%[^\n]*|\\Needspace\*?\{[^\n]*\}|\\clearpage|)\n)*\\(?:sub)*section)', lambda m: m.group(2).lstrip('\n').rstrip('\n') + '\n\n' + m.group(1), s, flags=re.S)

def shoumei(s):  # 段落の途中で始まり □ で終わる証明は、証明環境にする
    s = re.sub(r'\n*(?:\\noindent)?\\komidashi\{証明\}((?:(?!\\komidashi\{証明\}|\\begin\{proof\}|\n\n\\(?:sub)?section).)*?)\s*\$\\square\$[ ]*\n?', lambda m: '\n\\begin{proof}\n' + m.group(1).strip() + '\n\\end{proof}\n', s, flags=re.S)
    return re.sub(r'(\$[^$\n]+\$)-(?=[ぁ-んァ-ヶ一-龥])', r'\1', s)  # 「$D$-正則」→「$D$ 正則」

def danraku(s):  # 段落の途中の小見出しは、そこで段落を改める
    return re.sub(r'。[ ]*\n?(?=\\komidashi\{)', '。\n\n', s)

def hinto(s):  # 本文と同じ字の（ヒント：…）は、ほかと同じ小さい灰色の \\hint に
    k = 0
    while (i := s.find('（ヒント：', k)) >= 0:
        d = 0; j = i
        while j < len(s):
            d += (s[j] == '（') - (s[j] == '）')
            if d == 0: break
            j += 1
        b = s[i + 5:j]
        if '\n\n' in b or '\\[' in b: k = i + 5; continue
        r = '\\hint{' + b.rstrip('。') + '}'; s = s[:i] + r + s[j + 1:]; k = i + len(r)
    return s

def convert(s):
    s = qedtag(hinto(bun_shoumei(mokuji(setsumatsu(shoumei(ragged(unbox(unbrace(s)))))))))
    keep = []
    def hide(m): keep.append(m.group(0)); return '\ue000%d\ue001' % (len(keep) - 1)
    t = PROT.sub(hide, s)
    # \text{...} の中の語も直す
    keep = [re.sub(r'\\text\{([^{}]*)\}', lambda m: r'\text{' + words(m.group(1)) + '}', macro(k)) if not k.startswith('%') else k for k in keep]
    keep = [words(k) if k.startswith('\\begin{tikz') else k for k in keep]
    t = titles(words(t)); t = refs(t); t = heads(t); t = spaces(t); t = caption(t); t = macro(t)
    # 数式と数式を並べる読点
    inl = lambda i: keep[int(i)].startswith('$')
    t = re.sub('\ue000(\\d+)\ue001,[ \\n](?=\ue000(\\d+)\ue001)', lambda m: m.group(0)[:-2] + '、' if inl(m.group(1)) and inl(m.group(2)) else m.group(0), t)
    t = re.sub(r'(?<=[\d}])(?<!~\d), ?(?=§)', '、', t); t = re.sub(r'(ref\{[^{}]*\}), ?(?=\\(?:eq)?ref|（|[ぁ-龥])', r'\1、', t)
    for _ in range(3): t = re.sub('\ue000(\\d+)\ue001', lambda m: keep[int(m.group(1))], t)
    return danraku(t)

SKIP = ('pre_', 'main_', 'hyoki', 'template')
def files(d):
    for f in sorted(glob.glob(d + '/*.tex')):
        b = os.path.basename(f)
        if b.startswith(SKIP) or b in ('vol01.tex',): continue
        yield f

if __name__ == '__main__':
    dry = '--dry' in sys.argv
    for d in [a for a in sys.argv[1:] if not a.startswith('--')]:
        fix = []; post = None
        p = d.rstrip('/') + '/hyoki_fix.py'
        if os.path.exists(p):
            sp = importlib.util.spec_from_file_location('fx', p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); fix = m.SUBS; post = getattr(m, 'post', None)
        n = 0
        for f in files(d):
            s = s0 = open(f, encoding='utf8').read()
            for name, a, b in fix:
                if name == os.path.basename(f) or name == '*':
                    if a not in s:
                        if name != '*' and b not in s: print('!! 見つからない:', f, a[:60])
                        continue
                    s = s.replace(a, b)
            s = convert(s)
            if post: s = post(os.path.basename(f), s)
            if os.path.basename(f) == 'back.tex': s = bib(s)
            if s != s0:
                n += sum(1 for l in difflib.ndiff(s0.split('\n'), s.split('\n')) if l.startswith('- ')) if len(s) < 4e5 else 0
                if not dry: open(f, 'w', encoding='utf8').write(s)
        print(d, '直した行', n)
