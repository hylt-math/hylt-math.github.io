SUBS = [
 # 二重複体の図の矢印を、可換図式の標準の大きさに
 ('partB.tex', r'ar/.style={-{Stealth[length=2.2mm]},thin,gray!70!black}', r'ar/.style={kakan,gray!70!black}'),
 (r'partA.tex', r'4 より各重なりは平面の', r'(4) より各重なりは平面の'),
 (r'partA.tex', r'条件 1・2 をみたせない', r'条件 (1)・(2) をみたせない'),
 (r'front.tex', '\\end{minipage}\\par\n\nおおむね', '\\end{minipage}\\par\\smallskip\n\nおおむね'),
]
