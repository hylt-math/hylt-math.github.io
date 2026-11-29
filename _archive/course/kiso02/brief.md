# 教材「基礎 第2巻　複素多様体と正則ベクトル束」執筆指示書

## 位置づけと読者
- シリーズ「教材：基礎」の第2巻。前提は基礎第1巻（多様体・微分形式・ベクトル束・接続、145頁）。第1巻の PDF とソースは /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/（vol01.pdf, partA/B/C.tex）。第1巻で済んだ内容（複素構造 $J$ の線形代数 §1.5、ベクトル束・接続・曲率・Chern–Weil の入口）は**繰り返さず参照**する（「基礎1 §8.3」のように）。
- 読者は森（元博士課程、一般化複素幾何を学んだが基礎を忘れている）。**読み手の負担を軽く**：第1巻より軽い本にする。
- この巻の後に使う場所：基礎3（層）、基礎4（楕円作用素と Hodge 理論）、三種の神器シリーズ（Riemann 面、Kähler と Kodaira、HRR）、一般化幾何シリーズ（複素構造を一般化複素構造の特別な場合として見る、正則 Poisson 構造 $\sigma\in H^0(\Lambda^2T^{1,0})$）、ゲージ理論（Hermite–Einstein の予告）。

## 分量の基準（厳守）
- 本文 60〜85 ページ（解答込みで 90 まで）。
- 問題は全体で **20〜30 問**、そのうち **★必須を 8〜12 問**（レベル引数の先頭に★：`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。
- 図は必要なところだけ（目安：1節1枚程度）。

## 構成（全7節。担当 A：§1〜§4、担当 B：§5〜§7）
**冒頭（担当 A が書く、front.tex）**：表紙（題、シリーズ「教材：基礎」、「執筆：Claude ／ 企画：森」、日付 2026年11月29日（v1）、注意書き「外部の査読は受けていない教材。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行った。確認できていない出典・記述は【要確認】で示す。」）、「この巻で分かるようになること」（3〜5項目）、「前提」、「最短で読むなら」（必須の節・飛ばせる節）、目次、規約（第1巻 §1.1 の規約表を継承し、この巻で加わる規約：$\partial_j=\frac12(\partial_{x^j}-i\partial_{y^j})$、$\dd z^j$、$\Lambda^{p,q}$、Hermite 計量は第1成分で線形、$\omega=g(J\cdot,\cdot)$ の符号、Fubini–Study の正規化、$c_1=\frac{i}{2\pi}F$ など）。

- **§1 複素線形代数の続き**：$V\otimes\C=V^{1,0}\oplus V^{0,1}$（基礎1 §1.5 を短く復習）、$\Lambda^k=\bigoplus\Lambda^{p,q}$、Hermite 内積と $g,\omega,J$ の三つ組（どれか2つで残りが決まる）、正定値 $(1,1)$ 形式。
- **§2 多変数の正則関数（必要最小限）**：Cauchy–Riemann、多重円板の Cauchy 積分公式（証明）、一致の定理・最大値原理（系として）、Hartogs の現象（主張と例：$\C^2\setminus\{0\}$）。証明は短いものだけ。
- **§3 複素多様体**：定義、例（$\C^n$、$\CP^n$、複素トーラス $\C^n/\Lambda$、射影超曲面、Hopf 多様体は軽く）、正則写像、コンパクト連結なら正則関数は定数（証明）、概複素構造と Nijenhuis テンソル、Newlander–Nirenberg（主張のみ、$\Lambda^{0,1}$ の可積分性と $\bar\partial^2=0$ の同値まで）。
- **§4 $\partial,\bar\partial$ と Dolbeault コホモロジー**：$\dd=\partial+\bar\partial$（可積分性の下で）、Dolbeault コホモロジー、$\bar\partial$-Poincaré 補題（1変数は証明、多変数は骨格）、$H^{p,q}$ の簡単な例（$\C$ 上は 0、トーラスは基礎4への予告）。
- **§5 正則ベクトル束**：定義（正則な遷移関数）、例（$\mathcal O(k)$ on $\CP^n$、$T^{1,0}X$、標準束 $K_X$、法束と添加公式）、$\bar\partial$ 作用素による特徴づけ（$\bar\partial_E^2=0$ と正則構造の同値：主張、直線束の場合は証明）、$H^0(\CP^n,\mathcal O(k))$＝$k$ 次斉次多項式（証明は $n=1$ をきちんと、一般は Hartogs で）、因子と直線束の入口（基礎3・三種の神器1への予告）。
- **§6 Hermite 計量と Chern 接続**：存在と一意性（証明）、曲率は $(1,1)$ 型、直線束では $F=\bar\partial\partial\log h$（符号は規約から確定）、$\mathcal O(1)$ と Fubini–Study 形式、$\int_{\CP^1}c_1(\mathcal O(1))=1$（基礎1 の $\int c_1(\mathcal O(-1))=-1$ と整合させる）、正の直線束（Kodaira への予告）。
- **§7 Kähler 多様体入門**：定義（$\dd\omega=0$）、例（$\C^n$、トーラス、$\CP^n$ と Fubini–Study、Kähler 多様体の複素部分多様体）、局所 Kähler ポテンシャル、正則座標で2次まで標準的（主張と証明の骨格）、$TX$ 上で Levi-Civita＝Chern 接続（証明）、Ricci 形式＝$K_X^{-1}$ の曲率（$c_1(X)$）、Hodge 理論・Kodaira は後の巻への予告。巻末に「次に読む巻」の短い橋渡し（基礎3・4、三種の神器、一般化幾何、ゲージ理論）。

## 表記（第1巻 v2.1 で読者から指摘があった点。最初から守る）
/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/typo_brief.md の「添字の規則」「図・見た目の規則」を**全部**守る。とくに：Einstein の和は上下1回ずつ、自由添字の位置は両辺で一致、行列成分は段違い `A^i{}_j`、$\delta^i{}_j$ と $\delta_{ij}$ の使い分け、正則座標 $z^j$（上付き）、$\partial_j$・$\partial_{\bar k}$（下付き）、$h_{j\bar k}$、$g_{j\bar k}$、$\omega=i\,g_{j\bar k}\dd z^j\wedge\dd\bar z^k$（係数の規約を冒頭で固定）、同次座標 $[z_0:\dots:z_n]$ は下付きのラベル（和をとらない旨を一度注記、基礎1 と同じ）。図の矢印・ラベルが他の要素に重ならないこと。図は `pdftoppm -r 150` で拡大して確認。

## 体裁・環境
- 作業ディレクトリ：/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso02/ 。プリアンブル `pre_kiso02.tex`（基礎1 と同じ環境・マクロ。必要なマクロは自分の担当ファイル冒頭で \providecommand）。
- 担当 A：`front.tex`、`partA.tex`（§1〜§4。先頭で `\setcounter{section}{0}`）、`solA.tex`。担当 B：`partB.tex`（§5〜§7。先頭で `\setcounter{section}{4}`）、`solB.tex`、`back.tex`（橋渡し・参考文献・記号表）。キーとラベルの接頭辞は A_ / B_ と A: / B:。
- 解答は `\begin{soll}{キー}...\end{soll}`。自分専用のビルドで確認（担当 A は buildA/、担当 B は buildB/ に main を作る。`\input{pre_kiso02.tex}`、`\begin{document}`、自分のファイル、`\end{document}`）。xelatex 2回、エラー0・Overfull 0・未定義参照0。
- 検算：非自明な計算は Python（fractions / numpy。sympy・pip・ネットワーク不可）で `check_A.py` / `check_B.py` に。
- 出典は書名と章まで（Huybrechts『Complex Geometry』、Griffiths–Harris、Wells『Differential Analysis on Complex Manifolds』、Kodaira『Complex Manifolds and Deformation of Complex Structures』、Voisin『Hodge Theory and Complex Algebraic Geometry I』、Demailly『Complex Analytic and Differential Geometry』）。確信がない章番号は【要確認】。定理番号を作らない。
- タグ：\tC（文献）、\tP（証明あり）、\tQ（要確認）。
- git、_posts、assets には触らない。5時間制限に当たったら止まって報告してよい。

## 最後に報告
ファイル一覧、節ごとのページ・問題数（★の数）・図の数、【要確認】箇所、検算した項目、自信のない箇所。
