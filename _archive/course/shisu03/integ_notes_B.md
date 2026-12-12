# integ_notes_B（担当 B：§3 シンボルと振動積分、§4 記号計算と有界性）

## ファイル
- partB.tex（§3–§4、先頭 `\setcounter{section}{2}`。`\providecommand{\Os}`、`\providecommand{\Opt}` を冒頭に置いた）
- solB.tex（§3・§4 の解答、`\subsection*{§3 の解答}` / `\subsection*{§4 の解答}`）
- main_B.tex（単独ビルド用）、check_B.py（検算）、build_B/（ビルド出力）

## 分量（main_B.pdf 31 頁、A4）
- §3：pp.1–16（約 16 頁）。問題 2（★0）：B_symb、B_comm。図 1（B:fig:borel、漸近和の切り落とし）。
- §4：pp.17–28（約 12 頁）。問題 3（★2）：B_leib★、B_expo★、B_norm。図 1（B:fig:L2、L^2 有界性の証明の流れ）。
- 解答：pp.29–31。
- 図は 2 枚とも pdftoppm -r 150 で目視確認済み（重なりなし）。

## brief のラベルと実際
- brief 指定のラベルはすべて定義済み：B:def:symbol, B:lem:symbolalg, B:prop:borel, B:lem:asymptest, B:def:op, B:def:osc, B:thm:amplitude, B:prop:kernel, B:thm:comp, B:thm:adj, B:thm:L2, B:cor:Hs, B:prop:elliptic-param, B:prop:garding（任意分も書いた）。
- 追加の主なラベル：B:lem:funcalc, B:def:asym, B:prop:opS, B:prop:opSprime, B:rem:opconsist, B:lem:opinj, B:def:ampB, B:def:regfam, B:thm:osc, B:prop:osprop, B:lem:Iest, B:def:amp, B:lem:iterated, B:lem:smoothker, B:cor:disjoint, B:cor:algebra, B:cor:comm, B:def:classical, B:cor:classical（古典的シンボルの演算）, B:lem:schur, B:lem:L2neg, B:lem:L2half, B:cor:pseudoloc, B:def:elliptic, B:lem:ellcl。
- partA.tex が参照している B ラベル（B:prop:kernel, B:thm:comp, B:prop:borel, B:prop:elliptic-param, B:cor:Hs, B:thm:L2）はすべてある。A:rem:multCb が B:cor:Hs に先送りした C_b^∞ との積は B:cor:Hs(b) で示した。
- 楕円正則性は B:prop:elliptic-param(c)、古典的なパラメトリクス（主シンボル a_m^{-1}）は同 (b)。

## 他担当への参照（コメント `% REF-X: label`、本文は「§2 の命題（…）」の形）
- REF-A：A:def:schwartz, A:def:tempered, A:lem:jpint(×3), A:lem:leibniz, A:lem:peetre, A:prop:FS(×3), A:prop:Sbasic, A:prop:dualsob(×2), A:prop:multsob, A:prop:sobbasic(×4), A:ss:cite, A:thm:fourier, A:thm:plancherel, A:thm:sobemb。いずれも partA.tex に label があることを grep で確認。
- §2 の (L1)–(L6)（Lebesgue 積分の事実）を (L2)(L3)(L5)(L6) の名前で直接引用している。
- REF-C：C:def:psidoM（定義~\ref{B:def:symbol} の後の注意、多様体上の擬微分作用素の定義への前向き参照）。
- 前の巻：基礎4 定義 3.3（主シンボル）、命題 3.4(2)（σ_{PQ}=σ_Pσ_Q）、定義 3.5・命題 3.6（形式的随伴、σ_{P*}=σ_P^*）、定義 3.8（楕円型）。番号は /home/claude/ref/kiso-04-v2-ja.txt で確認。

## 引用（\tQ）
- §3 冒頭「方針と出典」：Kumano-go『Pseudo-Differential Operators』第1章、Abels『Pseudodifferential and Singular Integral Operators』第3章、Hörmander III §18.1、Shubin 第I章 §1–§3。
- §4 冒頭「方針」：Hörmander III §18.1、Kumano-go 第2章、Taylor『Pseudodifferential Operators』第II章。
- 定理 B:thm:L2 の後の注意：最良の微分の回数（Calderón–Vaillancourt 型）について Hörmander III §18.1。章・節番号は記憶によるので \tQ のまま（統合時に要確認）。

## 検算（check_B.py、すべて OK、約 4 秒）
1. 合成の公式（Σ(1/γ!)∂_ξ^γ p D_x^γ q）が微分作用素の Leibniz 則と一致（n=1,2、Gauss 有理数で厳密、多項式に作用させて比較）。符号 ξ#x^2 = x^2ξ − 2ix も確認。
2. 随伴の公式（Σ(1/γ!)∂_ξ^γ D_x^γ p†）が形式的随伴 Σ D^α∘conj(a_α) と一致（厳密）。(p#q)*=q*#p*、(p*)*=p、結合律、交換子の最高次 = −i{p,q}（厳密）。
3. (Pu,v)=(u,P*v) を数値積分で（複素係数の 2 階作用素）。
4. 問 B_comm(a)、B_expo(b)（Taylor との一致は厳密、剰余の次数 <ξ>^{m−N} と評価式は数値）、B_norm(b)（比 √2、sup|a|=1）、B_norm(c)（随伴 e^{−ix}conj g(ξ−1)）。
5. 振動積分 Os[h(y)]=h(0)、Os[ηh]=−ih'(0) を Gauss 正則化で。
6. L^2 定理の定数：⟨z⟩^{2N0} の係数和 (1+n)^{N0}、κ 漸化式、κ_0 < 12n²+12n、2κ_0+4n+7 < K(n)=24n²+28n+6（n=1..12）、各段のセミノルム添字。

## ビルド
- `xelatex -output-directory=build_B main_B.tex` ×2：エラー 0、Overfull 0、未定義参照 0（A/C は本文で \ref せず REF コメントだけなので未定義も出ない）。

## 自信のない箇所・統合時の注意
- **共通プリアンブルの \dslash が壊れている**：pre_shisu03.tex の `\mathchar'26\mkern-12mu\mathrm d` は、このフォント設定では数式 family 0 が Noto Serif CJK になっているため U+0016 の欠字（PDF で □）になる（main_B.log に Missing character 86 件）。担当外のファイルなので直していない。/tmp での試験では
  `\newcommand{\dslash}{{\text{\fontencoding{OT1}\fontfamily{cmr}\selectfont\char"16}\mkern-12mu\mathrm d}}`
  で正しく đ が出た。統合時に pre_shisu03.tex の定義を差し替えることを勧める（全担当に影響）。
- §3 の各補題のセミノルムの添字（K1=n+1+⌈|l|⌉ など）は check_B.py で漸化式の整合だけを確かめた。最良ではない（本文でも断っている）。
- B:prop:garding はスカラーの場合だけ（行列値は扱っていない）。
- B:lem:funcalc(a) の評価定数の形 (1+|q|_k)^k は粗いが正しい側。
- 例・本文中の \emph の日本語でイタリック欠如の警告（Font shape TU/NotoSerifCJKJP(0)/m/it undefined）が 1 件出る。他担当と共通のはず。
- 定理番号の付いた A の結果は本文では「§2 の命題（$H^s$ の基本性質）」のように名前で書いた。統合で \ref に置き換えるときは REF-A コメントの行を目印に。
