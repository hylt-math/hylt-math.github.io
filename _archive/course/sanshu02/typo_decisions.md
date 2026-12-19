# 三種の神器 第2巻　記号・用語の統一の決定（T1、2026-12-19）

T2 はこれを読んでから従う。数学の主張は変えない。出力が同じ書き方（マクロの別名：`\Om`/`\Omega`、`\Delta_\dd`/`\Delta_{\dd}`、`\Lam`/`\Lambda`（作用素のとき）など）は直さなくてよい。
件数は 10 ファイル（front, partA〜D, solA〜D, back）を grep で数えた多数派と、brief.md・front の規約表・第1巻の決定（../sanshu01/typo_decisions.md）による。

## 1. Lefschetz の作用素と sl_2
- $\Lef=\omega\wedge$（`\Lef`）、$\Lam=\Lef^*$（`\Lam`）、$H=\sum_k(k-n)\Pi_k$（斜体 $H$）。
- **抽象的な sl_2 の基底は `\sX,\sY,\sH`（$\mathsf X,\mathsf Y,\mathsf H$）**。$X$ は多様体、$H$ は上の具体的な作用素なので区別する（partC の書き方、pre のマクロの意図）。partA §2.2（定義 A:def:sl2rep〜定理 A:thm:sl2rep とその周辺）と front の規約表の斜体 $X,Y,H$ を T1 が `\sX,\sY,\sH` に直す。「$\Lef$ が $\sX$、$\Lam$ が $\sY$、$H$ が $\sH$ にあたる」。
- 用語は「**重み**」（「ウェイト」は使わない。front・partC・partD の多数派。partA の 15 箇所を T1 が直す）。「重み $\lambda$ の空間」。
- 原始的な部分：各点 $\Prim^k$、$\Prim^{p,q}$、コホモロジー $\Prim^m(X)$、$\Prim^{p,q}(X)$、抽象表現 $\Prim_\lambda$（すべて `\Prim`）。用語は「原始的」「原始コホモロジー」。

## 2. Hodge 星・形式・随伴・Laplacian
- Hodge 星 `\star`（$\C$ 線形）、共役線形は $\bar\star$。
- 滑らかな形式 $\cA^{p,q}(X,E)$、$\cA^k(X)$（`\cA`、`A^{p,q}` は不可）。
- 形式的随伴 $\partial^*$、$\dbar^*$、$\dd^*$、$\dbar_E^*$、$(\nabla^{1,0})^*$。Laplacian $\Delta_\dd$、$\Delta_\partial$、$\Delta_{\dbar}$、$\Delta_{\dbar_E}$、$\Delta_{\nabla^{1,0}}$（$=DD^*+D^*D$）。$\Delta_d$（立体でない d）は使わない。
- $\dd^c$ は `\dc`（$=i(\dbar-\partial)$、partB 注意 B:rem:dc）。

## 3. 束係数
- 主に $\nabla=\nabla^{1,0}+\dbar_E$ と書く（front・partA・partC・定理の主張）。**partB の §3 の Nakano の恒等式の節と solB では略記 $\Dp:=\nabla^{1,0}$、$\Dpp:=\dbar_E$、$\Delta':=\Delta_{\nabla^{1,0}}$、$\Delta'':=\Delta_{\dbar_E}$ を併用してよい**（partB l.336 で導入済み。T1 が front の規約表にこの併記を書く）。partC・partD では $\Dp$、$\Dpp$ を新たに使わない。
- 曲率 $F_E$、直線束 $F_L$。曲率項は $[iF_E,\Lam]$（直線束では $[iF_L,\Lam]$）と添字をつける。添字なしの $[iF,\Lam]$ は、束が文脈で一つに決まる箇条書きでも添字を補う（front l.28 は T1、partC l.301・l.662 は T2 の判断で）。
- 正値性の用語：「Nakano 正」「Griffiths 正」（空白あり）、「正の直線束」「豊富」「非常に豊富」。

## 4. コホモロジー
- Dolbeault は `\Hdol^{p,q}(X,E)`（$H^{p,q}_{\dbar}$）。**$H^{p,q}(X)$（$\dbar$ なし）は B の Hodge 分解の部分空間 $H^{p,q}(X)\subset H^{p+q}(X,\C)$ の意味だけに使う**（定理 B:thm:hodgedec の前の定義）。Dolbeault の意味で $\dbar$ なしの $H^{p,q}$ を書いている箇所があれば `\Hdol` に。
- 調和形式 $\cH^{p,q}(X,E)$、$X$ が明らかなら $\cH^{p,q}$。Hodge 数 $h^{p,q}=\dim\Hdol^{p,q}(X)=\dim H^q(X,\Omega^p)$、Betti 数 $b_k$。
- 定数係数のコホモロジーの係数は**コンマ** $H^k(X,\C)$、$H^2(X,\Z)$、$H^1(X,\R)$（この巻では全 90 箇所余りがコンマで例外なし。指数完全列で層係数として使うため）。第1巻はセミコロン多数派だったが、この巻はコンマのまま変えない。
- 正則 $p$ 形式の層 $\Omega^p$（`\Om^p` も可）、$\Omega^p_X$ は $X$ を明示したいとき。

## 5. 直線束・爆発
- 標準束 $K_X$（$K_{\CP^n}$ など）。$X$ が明らかな式で $K$ と書くのは可（第1巻と同じ）。
- 冪 $L^m$（`L^{\otimes m}` は使わない。partD に 1 箇所 → T2）、双対 $L^{-1}$。
- 爆発 $\Bl_xX$、射影 ${\pi:\Bl_xX\to X}$、例外因子 $E\cong\CP^{n-1}$、略記 $\tilde X=\Bl_xX$ は可。複数点 $\Bl_{x,y}X$。
- 線形系 $|L^m|$、Kodaira 写像 $\Phi_m$ などは partD の書き方に従う（T2）。

## 6. 用語
- 「強 Lefschetz の定理」「Hodge--Riemann の双線形関係」（en ダッシュ `--`）、「Kähler 恒等式」（「Kähler の恒等式」不可）、「Kodaira--Akizuki--Nakano」、「Lefschetz の超平面定理」「Lefschetz 分解」「Lefschetz の $(1,1)$ 定理」、「Weil の公式」、「Hodge 指数定理」、「Hodge ダイヤモンド」、「Hodge 多様体」、「爆発」「例外因子」、「Kähler 正規座標」、「形式的随伴」、「基本形式」（Hermite 計量の $\omega$）と「Kähler 形式」（Kähler のとき）は意味で使い分け可、「Frölicher」。
- 「1 形式」：第1巻の決定に合わせ、地の文の数字で `1 形式`（`$1$ 形式` は `1 形式` に。`$2$ 形式`・`$3$ 形式` など数字の次数も同じ）。$(1,1)$ 形式などは数式のまま。
- **本文中の検算ファイル名（`check\_A.py` などの "check"、".py"）は作業メモなので出さない**。「計算機の記号計算で（…）確かめた」のように書き換える（内容・範囲は残す）。T1 は partA・partB・solB、T2 は partC・solC など。

## 7. 体裁（第1巻と同じ）
- 手順の見出しは `\emph{第 N 段：…。}`。文中の写像は `${f:X\to Y}$`（括って Overfull や大きな Underfull が出るなら括らない）。`\S\ref` は `§\ref`、この巻の節の手書き §番号は `§\ref{...}`、前の巻の §番号（「基礎4 §7.1」など）は手書き。問題の小問は (a)(b)(c)、見出しは `§\ref*{…}`。Čech は `\Cech`。

## 8. 追記（T1、点検の途中で決めたこと）
- pre_sanshu02.tex の `\Prim` を演算子名から通常の文字 `\mathrm{P}` に変えた（`\Prim^2\oplus…` で ⊕ の前後の空きが消えていたため。字形は同じ）。T2 のファイルはそのままでよい。
- pre_sanshu02.tex に `\hyphenation{Kähler Hermite}` を足した（人名を行末で分けない）。
- 検算ファイル名を消すときの言い方は「検算として…計算機の記号計算で確かめた」「（計算機の記号計算でも確かめた。）」に揃えた（T1 の担当分）。
