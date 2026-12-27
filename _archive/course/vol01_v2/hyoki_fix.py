SUBS = [
 ('partB.tex', r'に含まれる——$\rho_V$ の台は $V$ に含まれるから）', r'に含まれる。$\rho_V$ の台は $V$ に含まれるから）'),
 ('back.tex', r'\textbf{対応は読み方の目安であり、「基礎1だけで統合論文の主張が再現できる」という意味ではない。}', r'\emph{対応は読み方の目安であり、「基礎1だけで統合論文の主張が再現できる」という意味ではない}。'),
 ('front.tex', r'\textbf{★必須問題。}\textbf{問題は★の付いたもの（25 問程度）を解けば十分。ほかは余力があれば。}', r'\textbf{★必須問題。}問題は★の付いたもの（25 問程度）を解けば十分。ほかは余力があれば。'),
]
import re
def post(name, s):
    """各節の終わりの順番を、ほかの巻と同じ「つまずきやすい点 → 要点 → 問題」にそろえる"""
    if not name.startswith('part'): return s
    for n in range(1, 11):
        m = re.search(r'(\\begin\{keybox\}\{§%d の要点\}.*?\\end\{keybox\}\n)((?:[ \t]*%%[^\n]*\n|\s*\n|\\[BC]keep\{\d+\}\n)*)((?:\\paragraph\{つまずきやすい点\}|\\subsection\*\{§%d のつまずきやすい点\}).*?)(?=(?:%%[^\n]*\n)*\\subsection\*\{§%d の問題\})' % (n, n, n), s, re.S)
        if not m: continue
        tz = re.sub(r'^\\paragraph\{つまずきやすい点\}[ \t]*', r'\\subsection*{§%d のつまずきやすい点}' % n, m.group(3))
        tz = tz.replace(r'\begin{enumerate}', r'\begin{itemize}').replace(r'\end{enumerate}', r'\end{itemize}')
        s = s[:m.start()] + tz.rstrip('\n') + '\n\n' + m.group(1) + '\n' + s[m.end():]
    return s
