# 教材「指数定理 第1巻　Atiyah–Singer の指数定理」執筆指示書

## 位置づけと読者
- シリーズ「教材：指数定理」の第1巻（このシリーズ：1 Atiyah–Singer、2 族の指数定理、3 APS と b 計算）。前提は基礎シリーズ全4巻のみ：基礎1（多様体・接続・Chern–Weil の入口 §10）、基礎2（複素多様体・Chern 接続・Kähler）、基礎3（層・Dolbeault の定理）、基礎4（Sobolev・楕円作用素・Fredholm 指数・Hodge 理論・$\chi(X,E)=\operatorname{ind}(\bar\partial_E+\bar\partial_E^*)$・McKean–Singer の公式 §7.2）。PDF とソース：/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/ の vol01v2/vol01.pdf、kiso02/kiso02.pdf、kiso03/kiso03.pdf、kiso04/kiso04.pdf。既出事項は**繰り返さず参照**（節番号は PDF で確認）。
- 「三種の神器3（特性類と HRR）」はまだ無いので、**この巻の中で必要な特性類（分解原理、Chern 指標、Todd 類、$\hat A$ 類、L 類、Euler 類）を Chern–Weil の続きとして簡潔に導入**する（基礎1 §10 の規約 $c(F)=\det(I+\frac{i}{2\pi}F)$ を継承）。HRR は指数定理の特別な場合として導く。
- 読者は森（元博士課程、一般化複素幾何を学んだが基礎を忘れている）。**読み手の負担を軽く**：証明の完全さより「何が言えて、なぜ成り立ち、どう計算するか」を優先。指数定理の証明は2つの考え方（熱核と K 理論）の**骨格**を示し、細部は出典に任せる。
- 旧版（第1版）の第8巻「Atiyah–Singer の指数定理」の原稿と査読記録が /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol08/（part*.tex、review.md、lib8.py、verify8.py、verify9.py）にある。**内容・検算の参考にしてよい**（とくに review.md で見つかった誤り：Landau 準位の例の共変微分の符号、余境界の節の根拠のない記述、統合論文の定理22 の「Td で割る」→「掛ける」、予想94 の断定）。ただし表記規約・分量・体裁は新しい基準で書き直す。
- この巻の後に使う場所：指数定理2（族の指数定理）、指数定理3（APS）、ゲージ理論2・3（モジュライの次元、Seiberg–Witten の spin$^c$ Dirac）、三種の神器2・3、一般化幾何4（統合論文 §10 の指数予想）。

## 分量の基準（厳守。基礎より軽く）
- 本文 45〜65 ページ（解答込みで 75 まで）。問題は全体で **12〜15 問**、**★必須 5〜6 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ。

## 構成（全7節。担当 A：§1〜§4 と front.tex、担当 B：§5〜§7 と back.tex）
**front.tex（担当 A）**：表紙（題、シリーズ「教材：指数定理」、「執筆：Claude ／ 企画：森」、2026年12月5日（v1）、注意書き「外部の査読は受けていない教材。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行った。確認できていない出典・記述は【要確認】で示す。」）、「この巻で分かるようになること」（3〜5項目）、「前提」（基礎1〜4 のどの節を使うか）、「最短で読むなら」（担当 B の構成も見て小節単位で）、★問題の番号一覧（\ref）、目次、規約（基礎1〜4 を継承。この巻で加わる規約：Chern 指標 $\operatorname{ch}(F)=\operatorname{tr}\exp(\frac{i}{2\pi}F)$、Todd・$\hat A$・L の生成関数 $\frac{x}{1-e^{-x}}$、$\frac{x/2}{\sinh(x/2)}$、$\frac{x}{\tanh x}$、Clifford 関係式の符号 $v\cdot v=-|v|^2$、Lichnerowicz $D^2=\nabla^*\nabla+\frac{\mathrm{scal}}4$、符号数作用素の対合は基礎4 §7 と同じ正規化、次数の規約 $\operatorname{ind}=\dim\Ker-\dim\operatorname{Coker}$、向き）。

- **§1 動機：指数は位相的に決まる**：基礎4 で見た例（$S^1$ の Toeplitz 作用素の指数$=-$回転数、Riemann 面上の $\chi(\mathcal O(D))$、$\chi(M)=\operatorname{ind}(\dd+\dd^*)$ と Gauss–Bonnet）から、「解析的指数＝位相的指数」という主張を一行で述べ、巻の地図を示す。
- **§2 特性類の道具**：分解原理、Chern 根、Chern 指標・Todd 類（乗法性・加法性）、実ベクトル束の Pontryagin 類、$\hat A$ 類・L 類、Euler 類（Pfaffian）。計算：$\CP^n$ の $\operatorname{ch}$・$\operatorname{Td}$・$L$、曲面、K3 の特性数（$c_2=24$、$\sigma=-16$）。Chern–Weil で微分形式として表せること（基礎1 §10 の続き）。証明は分解原理の骨格まで。
- **§3 Clifford 代数・スピノル・Dirac 作用素**：Clifford 代数（低次元の具体例：$\R^2$、$\R^3$、$\R^4$ とパウリ行列）、スピノル表現と次数（$S=S^+\oplus S^-$）、スピン構造（第2 Stiefel–Whitney 類の障害は主張のみ）、Dirac 作用素、ねじれ Dirac 作用素、Lichnerowicz の公式（証明の骨格）と系（正のスカラー曲率なら調和スピノルなし）、spin$^c$ と Kähler 多様体上で $\sqrt2(\bar\partial+\bar\partial^*)$ が spin$^c$ Dirac であること。4つの古典的作用素（$\dd+\dd^*$ の2通りの次数付け、$\bar\partial+\bar\partial^*$、Dirac）をこの枠で並べる。
- **§4 Atiyah–Singer の指数定理（主張と4つの特殊化）**：コホモロジー版の主張（ねじれ Dirac：$\operatorname{ind}D_E=\int_M\hat A(M)\operatorname{ch}(E)$、一般形は出典）、特殊化：Gauss–Bonnet–Chern、Hirzebruch の符号数定理、Hirzebruch–Riemann–Roch（曲線の Riemann–Roch、曲面の Noether の公式）、$\hat A$ 種数。例：$\CP^n$ 上の $\mathcal O(k)$（$\chi=\binom{n+k}{n}$）、K3（$\hat A=2$）、$\CP^2$ はスピンでない、Rokhlin の定理（主張）。**符号・規約は4つの特殊化すべてで一致するように固定**し、検算する。

- **§5 証明の考え方 I：熱核**：McKean–Singer の公式（基礎4 §7.2 を参照）、熱核の漸近展開、局所指数定理（被積分関数が特性形式になること）の主張、Getzler の再スケーリングの考え方（骨格）。具体例：$S^1$、$T^2$ で超トレースが t によらないこと、$S^2$ で Gauss–Bonnet が熱核の定数項から出ること（数値検算）。
- **§6 証明の考え方 II：K 理論と位相的指数**：$K^0(X)$、コンパクト台の $K$ 群、主シンボルの $K$ 類、Bott 周期性・Thom 同型（主張）、位相的指数の構成（埋め込みと Thom 同型、骨格）、公理的な証明の筋（出典）。$S^1$ の Toeplitz の例で解析的指数と位相的指数が一致することを確認。
- **§7 橋渡しと展望**：族の指数定理（指数定理2）、境界つき（APS、指数定理3）、ゲージ理論での使い方（ASD 接続のモジュライの次元 $8k-3(1-b_1+b^+)$、基礎4 §7.4 の続き。Seiberg–Witten の spin$^c$ Dirac）、統合論文 §10 の指数予想（/home/claude/hylt-math.github.io/_posts/2026-11-22-generalized-geometry-poisson-unified.md と assets/pdf の統合論文 PDF に照らして正確に。予想は予想として、番号を捏造しない）。巻末 back.tex：次に読む巻、参考文献、記号表。

## 表記（最初から守る）
/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。基礎2〜4 の点検記録（course/kiso02/typo.md、kiso03/typo.md、kiso04/typo.md）の指摘も先回りして防ぐ（作業メモ・スクリプト名を本文に書かない、演算子名は \operatorname、Hodge 星は \star、文中の式の不自然な分割を避ける、記号の衝突を避ける、など）。Clifford の添字 $e_i$（正規直交枠）は上下を区別しない旨を注記し、和は $\sum$ を明記。曲率 $R_{ijkl}$ の添字の規約を基礎1 §8 と合わせる。

## 体裁・環境
- 作業ディレクトリ：/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/shisu01/ 。プリアンブル `pre_shisu01.tex`（基礎4 と同じ設定）。ヘッダは「教材：指数定理」。追加マクロは担当ファイル冒頭で \providecommand し、統合時に集約。
- 担当 A：`front.tex`、`partA.tex`（先頭 `\setcounter{section}{0}`）、`solA.tex`。担当 B：`partB.tex`（先頭 `\setcounter{section}{4}`）、`solB.tex`、`back.tex`。キー・ラベルの接頭辞 A_ / B_、A: / B:。B から A の参照は「§4 の定理」のように書き `% REF-A: ラベル` コメントを付ける。
- 自分専用ビルド（buildA/ または buildB/）で xelatex 2回、エラー0・Overfull 0・未定義参照0。
- 検算：Python（fractions / numpy。sympy・pip・ネットワーク不可）で check_A.py / check_B.py（例：$\CP^n$ の Todd・L 種数、$\chi(\CP^n,\mathcal O(k))$、K3 の特性数、Clifford 関係式と Lichnerowicz の代数部分、$S^2$ の熱核の数値）。本文にスクリプト名を書かない。
- 出典は書名と章まで（Lawson–Michelsohn『Spin Geometry』、Berline–Getzler–Vergne『Heat Kernels and Dirac Operators』、Roe『Elliptic Operators, Topology and Asymptotic Methods』、Milnor–Stasheff『Characteristic Classes』、Hirzebruch『Topological Methods in Algebraic Geometry』、Atiyah–Singer の原論文 I・III、Gilkey）。確信のない章番号は【要確認】。定理番号を作らない。タグ \tC \tP \tQ。
- git、_posts、assets には触らない。5時間制限に当たったら止まって報告してよい。

## 最後に報告
ファイル一覧、節ごとのページ・問題数（★）・図の数、【要確認】箇所、検算した項目、自信のない箇所。
