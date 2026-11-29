# 教材「基礎 第3巻　層とコホモロジー」執筆指示書

## 位置づけと読者
- シリーズ「教材：基礎」の第3巻。前提は基礎1（多様体・微分形式・ベクトル束・接続、/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/vol01.pdf）と基礎2（複素多様体と正則ベクトル束、同 course/kiso02/kiso02.pdf、ソース partA/B.tex・front.tex・back.tex）。既出事項（de Rham コホモロジー・Mayer–Vietoris、正則ベクトル束、$\mathcal O(k)$、Dolbeault コホモロジー、$\bar\partial$-Poincaré 補題、Chern 接続と $c_1$）は**繰り返さず参照**（「基礎2 §4.3」のように。節番号は PDF で確認）。
- 読者は森（元博士課程、一般化複素幾何を学んだが基礎を忘れている）。**読み手の負担を軽く**。抽象論（導来関手）は最小限にとどめ、計算できる道具（Čech、細層・acyclic 分解）を中心に。
- この巻の後に使う場所：三種の神器1（Riemann–Roch・Serre 双対）、三種の神器2（Kodaira 消滅・埋め込み）、三種の神器3（HRR、$\chi$）、基礎4（Hodge 理論）、一般化幾何3・4（Poisson 加群の複体 $(\Lambda^\bullet T\otimes E,\ d_E=[\sigma,\cdot]+V\wedge)$ の**超コホモロジー** $\mathbb H$ ＝統合論文の主役）。

## 分量の基準（厳守）
- 本文 55〜80 ページ（解答込みで 90 まで）。問題は全体で **20〜30 問**、**★必須 8〜12 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ。

## 構成（全7節。担当 A：§1〜§4 と front.tex、担当 B：§5〜§7 と back.tex）
**front.tex（担当 A）**：表紙（題、シリーズ「教材：基礎」、「執筆：Claude ／ 企画：森」、2026年11月29日（v1）、注意書き「外部の査読は受けていない教材。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行った。確認できていない出典・記述は【要確認】で示す。」）、「この巻で分かるようになること」（3〜5項目）、「前提」、「最短で読むなら」（担当 B の構成も見て小節単位で）、★問題の番号一覧（\ref）、目次、規約（基礎1・2 を継承。この巻で加わる規約：Čech 余境界の符号 $(\delta c)_{i_0\cdots i_{p+1}}=\sum_k(-1)^kc_{i_0\cdots\widehat{i_k}\cdots i_{p+1}}$、指数完全列 $0\to\Z\to\mathcal O\xrightarrow{\exp(2\pi i\,\cdot)}\mathcal O^*\to0$、連結準同型の符号、$c_1$ の符号）。

- **§1 動機：局所から大域へ**：局所的には解けるが大域的に解けない問題（Mittag-Leffler 問題、$\dd f=\alpha$、直線束の貼り合わせ）。障害が「コホモロジー」になる、という見取り図。de Rham（基礎1 §5）との対比。
- **§2 前層と層**：定義、例（連続・滑らかな関数、$\mathcal O$、$\mathcal O^*$、局所定数層 $\underline\Z,\underline\R,\underline\C$、ベクトル束の切断の層 $\mathcal O(E)$、$\Omega^p$、$\mathcal A^{p,q}$）、茎、層化（主張と例：定数前層）、層の射・核・像・余核、完全列（茎で判定）、例：指数完全列、de Rham 複体 $0\to\underline\R\to\mathcal A^0\to\mathcal A^1\to\cdots$、Dolbeault 複体 $0\to\Omega^p\to\mathcal A^{p,0}\to\mathcal A^{p,1}\to\cdots$ が層の完全列であること（基礎1 の Poincaré 補題、基礎2 の $\bar\partial$-Poincaré 補題）。大域切断は左完全だが右完全でない例。
- **§3 Čech コホモロジー**：被覆に関する Čech 複体、$H^0$＝大域切断、$H^1$ と貼り合わせ（**直線束の同型類＝$\check H^1(X,\mathcal O^*)$**、遷移関数がコサイクル、枠の取り替えがコバウンダリ）、細分と極限（主張）、Leray 被覆（主張）、**計算：$\check H^1(\CP^1,\mathcal O(k))$ を2枚の被覆で Laurent 級数により計算**（$k\ge-1$ で 0、$k\le-2$ で次元 $-k-1$）、$H^0(\CP^1,\mathcal O(k))$ との対比、$S^1$ 上の $\underline\Z$ の $H^1$。
- **§4 層コホモロジーと長完全列**：短完全列から長完全列（Čech でパラコンパクト Hausdorff 上：主張と骨格）、細層（fine sheaf：1の分割）は非輪状（証明）、非輪状分解でコホモロジーが計算できること（主張と骨格、導来関手の定義には深入りしない。必要なら flabby/injective を一段落で）。

- **§5 de Rham の定理と Dolbeault の定理**：$H^k(X,\underline\R)\cong H^k_{\mathrm{dR}}(X)$（細層分解から。Čech–de Rham の二重複体の図で直観）、$H^q(X,\Omega^p)\cong H^{p,q}_{\bar\partial}(X)$。$H^q(X,\mathcal O(E))\cong H^{0,q}_{\bar\partial}(X,E)$。例：$H^1(\CP^1,\mathcal O)=0$、複素トーラスの $H^{0,1}$ の次元（予告と計算、基礎4 で Hodge 理論から）。
- **§6 直線束と第1 Chern 類、因子**：$\mathrm{Pic}(X)=H^1(X,\mathcal O^*)$、指数完全列の連結準同型 $\delta:H^1(\mathcal O^*)\to H^2(X,\Z)$ と Chern–Weil の $c_1$（基礎1・2 の $\frac{i}{2\pi}F$）が一致すること（**符号を規約から確定し、$\int_{\CP^1}c_1(\mathcal O(1))=1$ と一致することを Čech で明示的に計算して示す**）、長完全列 $H^1(\mathcal O)\to\mathrm{Pic}\to H^2(\Z)\to H^2(\mathcal O)$ の読み方（$\mathrm{Pic}^0$、トーラスで $\mathrm{Pic}^0=H^1(\mathcal O)/H^1(\Z)$ の予告）、因子と直線束 $\mathcal O(D)$、Mittag-Leffler・Cousin 問題の解法と障害。
- **§7 層の複体と超コホモロジー（入門）**：層の複体 $\mathcal K^\bullet$ の超コホモロジー $\mathbb H^k(X,\mathcal K^\bullet)$ を Čech 二重複体の全複体として定義、擬同型なら同型、de Rham・Dolbeault の定理を「分解の擬同型」として読み直す、正則 de Rham 複体 $\Omega^\bullet_X$ の超コホモロジー＝$H^\bullet(X,\C)$（正則 Poincaré 補題から）、2つのフィルトレーションからの長完全列/スペクトル系列は主張と「次数の低いところで何が言えるか」だけ、**統合論文への予告**：正則 Poisson 構造 $\sigma$ と Poisson 加群 $E$ に対する複体 $(\Lambda^\bullet T_X\otimes E,\ d_E=[\sigma,\cdot]+V\wedge)$ の超コホモロジー（定義の形だけ。中身は一般化幾何3）。Euler 標数 $\chi$ の超コホモロジー版（各項の $\chi$ の交代和）＝統合論文の Euler 標数公式の出発点（主張と予告のみ。過大な主張をしない）。巻末 back.tex：次に読む巻、参考文献、記号表。

## 表記（最初から守る）
/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。Čech の添字 $i_0,\dots,i_p$（被覆の番号）は和をとらない下付きラベル（一度注記）。$U_{i_0\cdots i_p}=U_{i_0}\cap\cdots\cap U_{i_p}$。正則座標は $z^j$。同次座標 $[z_0:\dots:z_n]$ は下付きラベル（基礎1・2 と同じ注記）。図は `pdftoppm -r 150` で拡大確認、矢印やラベルが他の要素に重ならないこと。可換図式は tikz-cd で、矢印のラベルが線に重ならないこと。

## 体裁・環境
- 作業ディレクトリ：/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso03/ 。プリアンブル `pre_kiso03.tex`（基礎2 と同じ。マクロ \cO \dbar \CP \HH など。基礎2 の pre_kiso02.tex と同じ内容。追加マクロは担当ファイル冒頭で \providecommand し、統合時に集約）。
- 担当 A：`front.tex`、`partA.tex`（先頭 `\setcounter{section}{0}`）、`solA.tex`。担当 B：`partB.tex`（先頭 `\setcounter{section}{4}`）、`solB.tex`、`back.tex`。キー・ラベルの接頭辞 A_ / B_、A: / B:。
- 自分専用ビルド（buildA/ または buildB/）で xelatex 2回、エラー0・Overfull 0・未定義参照0。
- 検算：Python（fractions / numpy。sympy・pip・ネットワーク不可）で check_A.py / check_B.py（例：$\check H^1(\CP^1,\mathcal O(k))$ の次元、Čech の $c_1$ の計算、余境界の $\delta^2=0$）。
- 出典は書名と章まで（Hartshorne『Algebraic Geometry』第II・III章、Griffiths–Harris 第0章、Huybrechts 第2・4章・付録、Bott–Tu 第II章、Voisin I 第4・8章、Godement、Iversen、Forster『Lectures on Riemann Surfaces』）。確信のない章番号は【要確認】。定理番号を作らない。タグ \tC \tP \tQ。
- git、_posts、assets には触らない。5時間制限に当たったら止まって報告してよい。

## 最後に報告
ファイル一覧、節ごとのページ・問題数（★）・図の数、【要確認】箇所、検算した項目、自信のない箇所。
