# 三種の神器 第3巻　記号・用語の統一の決定（T1、2026-12-19）

T2 はこれを読んでから従う。数学の主張は変えない。出力が同じ書き方（マクロの別名：`\Om`/`\Omega`、`\chitop`/`\chi_{\mathrm{top}}`、`\mathrm{pr}_1`/`\pr_1` など）は直さなくてよい。
件数は 10 ファイル（front, partA〜D, solA〜D, back）を grep で数えた多数派と、brief.md の規約・front の規約表・第1・2巻の決定（../sanshu01・../sanshu02 の typo_decisions.md）による。

## 1. 射影束・Chern 類
- 射影束 $\PP(E)$（`\PP(E)`、$E$ の**直線**の族）、射影 ${\pi:\PP(E)\to X}$、タウトロジー直線束 $\cO_{\PP(E)}(-1)=:S\subset\pi^*E$、$\zeta:=c_1(\cO_{\PP(E)}(1))=c_1(S^*)$。文脈で明らかなら $\cO(1)$ と略してよい。商束 $Q=\pi^*E/S$。
- Grothendieck の関係式 $\zeta^r+c_1(E)\zeta^{r-1}+\dots+c_r(E)=0$（front 規約表・partA 定義~A:def:chern。$CP^n=\PP(\C^{n+1})$ で確認済み）。
- 全 Chern 類 $c(E)=1+c_1(E)+\dots+c_r(E)$、$c_k(E)\in H^{2k}(X)$。Chern 根 $x_1,\dots,x_r$（用語「Chern 根」「分解原理」「旗束 $\Fl(E)$」：`\mathrm{Fl}` は `\Fl` に＝partD 2 箇所、T2）。
- 複素多様体の Chern 類は $c_k(X):=c_k(T^{1,0}X)$（多数派。$c_1(X)$ 約 50、$c_n(X)$ 11）。`c_n(TX)` は front l.71・partB l.16 の 2 箇所だけ → `c_n(X)` に（T1）。$c_1(T^{1,0}X)$ と書くのは定義・言い換えの箇所で可。
- 超平面類 $h:=c_1(\cO(1))\in H^2(\CP^n)$（全ファイル一致）。直線（因子）は $H$。
- 冪 $\Sym^k$、外積 $\Lambda^k$、$\rk E$、自明束 $\underline\C$（`\underline{\C}` も同じ出力で可）。

## 2. ch・Td・種数
- $\ch(E)=\sum e^{x_i}$、$\Td(E)=\prod x_i/(1-e^{-x_i})$、$\Td(X):=\Td(T^{1,0}X)$（$\Td(X)$ が圧倒的多数。$\Td(T^{1,0}X)$ は定義・規約表のみ）。**`\Td(TX)` は partA の 1 箇所 → `\Td(X)` に（T1）**。次数 $2k$ の部分は $\Td_k$（partB 式~B:eq:tdexp）。問題 A の $\Td_Q$ はそのまま。
- 用語：「Todd 類」「Todd 種数」「算術種数」「乗法的な列」。
- Euler 標数（層）$\chi(X,E)=\sum_q(-1)^qh^q(X,E)$、$h^q(X,E)=\dim H^q(X,E)$。$X$ が明らかなら $\chi(E)$、$\chi(L)$、$\chi(\cO_X)$（曲面の節では $\chi(\cO)$ も可：partD の多数派）。
- **位相的 Euler 標数は $\chitop(X)$**（`\chitop`＝`\chi_{\mathrm{top}}`、計 25 箇所の多数派・brief）。**$e(X)$ は §6〜§7 の曲面の公式（Noether の公式、爆発、$\chi_y$）でだけ使ってよい略記**とし、その節で最初に使うところに「$e(X):=\chitop(X)$」と一度断る（T2 が partD で確認し、なければ足す）。front の規約表にもこの一文を T1 が足す。

## 3. 交叉数・標準束（曲面）
- 交叉数 $D\cdot D'=\int_Xc_1(\cO(D))c_1(\cO(D'))$、直線束でも $L\cdot M$、自己交叉 $L^2:=L\cdot L$、$D^2$、$K^2$。
- 標準束：$K_X$ を基本（定義・規約表、他の多様体と並ぶとき $K_{\tilde X}$、$K_{\CP^2}$）、$X$ が明らかな式では $K$ でよい（第1・2巻と同じ。一括置換はしない）。1 つの式の中で $K$ と $K_X$ を混ぜない。

## 4. コホモロジー・Poincaré 双対
- de Rham $H^*(X)$（実または複素係数、規約表）。偶数次 $H^{\mathrm{ev}}(X)$。**`H^\bullet` は partB の 4 箇所 → `H^*` に（T1）**、partD l.698 の $H^\bullet$ は超コホモロジーの次数付きなので可（T2 判断）。
- 係数を書くときは**セミコロン** $H^2(X;\Z)$、$H^{2k}(X;\Q)$、$H^*(X;\C)$（多数派。第1巻と同じ）。層係数はコンマ $H^q(X,E)$、$H^q(X,\cO_X)$。**partC の `(X,\C)` 1 箇所は確認して特異/de Rham の意味ならセミコロンに（T2）**。
- Dolbeault は `\Hdol^{p,q}(X,E)`（$H^{p,q}_{\dbar}$）。$\dbar$ なしの $H^{0,q}$ は Dolbeault の意味なら `\Hdol^{0,q}` に（partD 1 箇所、T2 判断）。
- Poincaré 双対の類は `\PD`（演算子名）。**partD の `\mathrm{PD}` 2 箇所は `\PD` に（T2）**。用語「Poincaré 双対」。

## 5. 引用の書き方
- Hirzebruch の本：「Hirzebruch『Topological Methods in Algebraic Geometry』第 4 章」（統一済み）。
- 熱核による HRR：「指数定理1 定理 4.8」。注記を引くときは「指数定理1 定理 4.8 の証明の直後の注記」（partA l.120・partD l.698・back と一致）。
- 前の巻の番号は「基礎1 定義 10.1」「三種の神器2 系 5.10」のように巻名と番号の間に半角空白。

## 6. 用語・体裁（第1・2巻と同じ）
- 用語：射影束、タウトロジー直線束、分解原理、旗束、Chern 根、Todd 類、乗法的な列、横断的（「横断性」は名詞として可）、完全交叉、超平面切断、簡約定理、算術種数、Todd 種数、交叉数、爆発、例外曲線/例外因子、Poincaré 双対、Leray--Hirsch・Gauss--Bonnet・Chern--Weil・Riemann--Roch・Hirzebruch--Riemann--Roch（en ダッシュ `--`）。
- 「1 形式」「2 形式」：地の文の数字（`$1$ 形式`・`$2$ 形式` は `1 形式`・`2 形式` に。partA・partB は T1）。$(p,q)$ 形式は数式のまま。
- 手順の見出しは `\emph{第 N 段：…。}`。文中の写像は `${f:X\to Y}$`（括って Overfull や大きな Underfull が出るなら括らない）。`\S\ref` は `§\ref`、この巻の節の手書き §番号は `§\ref{...}`、前の巻の §番号（「基礎4 §7.1」など）は手書き。問題の小問は (a)(b)(c)、問題・解答の見出しは `§\ref*{…}`。Čech は `\Cech`。
- 作業メモ（"check"、".py"、"REF"、"担当"、"TODO"、"統合"、"brief"、"前任"、"並行"）を本文に出さない。検算は「計算機の記号計算で確かめた」と書く（第2巻と同じ言い方）。

## 7. 追記（点検の途中で決めたこと）
- 用語「位相的 Euler 標数」（$\chitop$ を言葉で言うとき。front の「位相的 Euler 数」、partC の「位相的な Euler 数」は「位相的 Euler 標数」に。partC は T2）。前の巻を引く「Euler 数」（三種の神器2 例 6.21 の言い方）はそのまま可。
- 「タウトロジー束」は「タウトロジー直線束」に（brief の用語。partA・solA・front は T1）。
- front の規約表の Euler 標数の行を「位相的 Euler 標数 $\chitop(X)=\sum_k(-1)^kb_k(X)$（§6・§7 の曲面の公式では $e(X)$ とも書く）」にした。partD はこれで足りるが、§6 で $e$ を最初に使うところに「$e=e(X)=\chitop(X)$」の一言があるか T2 が確認。
- 「Whitney 和公式」（多数派 12。partA の「Whitney の和公式」3・「Whitney 公式」1、partB の「Whitney 積公式」1 は T1 が直す）。
- 「$1$ の分割」（partA の多数派 5。partB 2 は T1、partD 1 は T2 が `$1$ の分割` に）。
- 問題の参照は `問~\ref{pr:…}`（多数派 10。front・partA の `問\,\ref` 6 は T1 が直す）。
- 「整数係数」（「整係数」は不可。partB 1 は T1）。
