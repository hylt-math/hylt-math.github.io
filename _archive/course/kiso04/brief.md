# 教材「基礎 第4巻　楕円作用素と Hodge 理論」執筆指示書

## 位置づけと読者
- シリーズ「教材：基礎」の最終巻（第4巻）。前提は基礎1（多様体・微分形式・接続、特に §6 Riemann 計量・Hodge 星・Laplacian と、トーラス上の Hodge の定理の Fourier による証明）、基礎2（複素多様体、$\bar\partial$、Hermite 計量・Chern 接続・Kähler 入門）、基礎3（層、Dolbeault の定理 $H^q(X,\mathcal O(E))\cong H^{0,q}_{\bar\partial}(X,E)$、超コホモロジー）。PDF とソースは /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/ の vol01v2/vol01.pdf、kiso02/kiso02.pdf、kiso03/kiso03.pdf。既出事項は**繰り返さず参照**（節番号は PDF で確認）。
- 読者は森（元博士課程、一般化複素幾何を学んだが基礎を忘れている）。**読み手の負担を軽く**。解析の細部（擬微分作用素の一般論、変数係数の評価の完全な証明）には深入りせず、**トーラス上の定数係数で完全に証明し、一般の場合は「凍結（係数を止める）＋1の分割」の骨格と出典**、という方針。
- この巻の後に使う場所：三種の神器2（Kähler の Hodge 分解・Kodaira 消滅）、三種の神器1・3（$\chi$、Riemann–Roch）、指数定理1（楕円作用素の指数、Atiyah–Singer）、指数定理3（境界・非コンパクトでの Fredholm 性）、ゲージ理論（モジュライ空間の変形複体が楕円複体であること）、一般化幾何4（統合論文の指数予想：非コンパクトでは楕円性だけで Fredholm にならない）。

## 分量の基準（厳守）
- 本文 55〜80 ページ（解答込みで 90 まで）。問題は全体で **20〜30 問**、**★必須 8〜12 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ。

## 構成（全7節。担当 A：§1〜§4 と front.tex、担当 B：§5〜§7 と back.tex）
**front.tex（担当 A）**：表紙（題、シリーズ「教材：基礎」、「執筆：Claude ／ 企画：森」、2026年11月30日（v1）、注意書き「外部の査読は受けていない教材。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行った。確認できていない出典・記述は【要確認】で示す。」）、「この巻で分かるようになること」（3〜5項目）、「前提」、「最短で読むなら」（担当 B の構成も見て小節単位で）、★問題の番号一覧（\ref）、目次、規約（基礎1〜3 を継承。この巻で加わる規約：Fourier 係数 $\hat u(m)=(2\pi)^{-n}\int_{T^n}u\,e^{-im\cdot x}\dd x$、$\langle m\rangle=(1+|m|^2)^{1/2}$、Sobolev ノルム $\|u\|_s^2=\sum\langle m\rangle^{2s}|\hat u(m)|^2$、$D_j=-i\partial_j$、主シンボル $\sigma_P(x,\xi)$ の規約（$\sigma(\partial_j)=i\xi_j$ か $\xi_j$ かを固定し、$\sigma(\Delta)=|\xi|^2$ になるように）、$L^2$ 内積は第1成分で線形（Hermite 計量の規約と同じ）、形式的随伴 $P^*$、$\Delta=dd^*+d^*d$ の符号（正値）、Fredholm 指数 $\mathrm{ind}=\dim\Ker-\dim\mathrm{Coker}$）。

- **§1 動機と見取り図**：Hodge の定理（基礎1 §6 でトーラス上は Fourier で証明済み）を一般の閉多様体へ。なぜ解析が要るか（$\Delta u=f$ を解く、解の滑らかさ、有限次元性）。巻全体の地図。
- **§2 トーラス上の Fourier 解析と Sobolev 空間**：$H^s(T^n)$、稠密性、Sobolev の埋め込み（$s>k+n/2$ なら $C^k$、証明）、Rellich の補題（$s>t$ で $H^s\hookrightarrow H^t$ はコンパクト、証明）、双対性 $H^{-s}=(H^s)^*$。閉多様体上の $H^s$（1の分割と座標で定義、主張：同値なノルム、埋め込み・Rellich も成立）【文献】。
- **§3 微分作用素とシンボル、楕円性**：ベクトル束の間の微分作用素、主シンボル、楕円性、例（Laplacian、$d+d^*$、$\bar\partial+\bar\partial^*$、Hodge–Dolbeault Laplacian、Dirac は予告）、楕円複体（de Rham、Dolbeault：シンボル列の完全性を確認）、形式的随伴と部分積分。
- **§4 楕円評価と正則性**：トーラス上の定数係数楕円作用素で $\|u\|_{s+m}\le C(\|Pu\|_s+\|u\|_s)$（完全な証明）、Gårding の不等式（Laplace 型で証明）、楕円正則性（$Pu\in H^s\Rightarrow u\in H^{s+m}$、トーラス定数係数で証明）、一般の閉多様体・変数係数への拡張（係数の凍結と1の分割の骨格、出典）。

- **§5 Fredholm 作用素と指数**：定義、Atkinson の定理（証明）、指数の安定性（コンパクト摂動・小さい摂動で不変）、ホモトピー不変性、例（$S^1$ 上の $\frac{d}{d\theta}+a$、シフト作用素、Toeplitz：指数 $=-$回転数）。閉多様体上の楕円作用素は $H^{s+m}\to H^s$ で Fredholm（§4 の評価と Rellich から証明）、指数は $s$ によらず主シンボルのホモトピー類だけで決まる（主張）、$\mathrm{ind}(P)=-\mathrm{ind}(P^*)$。非コンパクトでは楕円性だけでは Fredholm にならない例（$\R$ 上の $d/dx$）＝指数定理3・統合論文の指数予想への予告。
- **§6 Hodge 理論**：楕円複体の Hodge 分解（$\Gamma(E_k)=\mathcal H^k\oplus\mathrm{Im}\,d\oplus\mathrm{Im}\,d^*$、証明は §4・§5 から）、de Rham：調和形式 $\cong H^k_{\mathrm{dR}}$、有限次元性、Poincaré 双対（Hodge 星から、証明）、Dolbeault：調和 $(p,q)$ 形式 $\cong H^{p,q}_{\bar\partial}(X,E)$、コンパクト複素多様体上で $H^q(X,\mathcal O(E))$ は有限次元（Cartan–Serre、基礎3 の Dolbeault の定理と合わせて）、Serre 双対 $H^q(X,E)\cong H^{n-q}(X,K_X\otimes E^*)^*$（$\bar\ast$ による証明）、Euler 標数 $\chi(X,E)=\mathrm{ind}(\bar\partial_E+\bar\partial_E^*)$（指数定理1 への橋）、$\chi(X)=\mathrm{ind}(d+d^*)$ と符号数（予告）。例：トーラス、$S^2$、$\CP^1$ 上の $\mathcal O(k)$（基礎3 の Čech 計算と比較）。
- **§7 橋渡しと展望**：Kähler 多様体では $\Delta_d=2\Delta_{\bar\partial}$ と Hodge 分解 $H^k=\bigoplus H^{p,q}$（主張と予告＝三種の神器2）、熱核と指数（予告＝指数定理1）、境界・非コンパクト（APS、b 計算＝指数定理3、統合論文の指数予想＝一般化幾何4：/home/claude/hylt-math.github.io/_posts/2026-11-22-generalized-geometry-poisson-unified.md と assets/pdf の統合論文 PDF に照らして正確に。予想は予想として。番号を捏造しない）、ゲージ理論の変形複体（予告）。巻末 back.tex：次に読む巻、参考文献、記号表。

## 表記（最初から守る）
/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。基礎2・3 の点検記録（course/kiso02/typo.md、course/kiso03/typo.md）の指摘も先回りして防ぐ（余計な作業メモ・スクリプト名を本文に書かない、演算子名は \operatorname、文中の式の不自然な分割を避ける、など）。多重指数 $\alpha$、Fourier の $m\in\Z^n$、$\xi$ の成分 $\xi_j$（余接ベクトルなので下付き）と $x^j$（上付き）の位置を規約どおりに。$|\xi|^2=g^{ij}\xi_i\xi_j$。

## 体裁・環境
- 作業ディレクトリ：/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso04/ 。プリアンブル `pre_kiso04.tex`（基礎3 と同じ。追加マクロは担当ファイル冒頭で \providecommand し、統合時に集約）。
- 担当 A：`front.tex`、`partA.tex`（先頭 `\setcounter{section}{0}`）、`solA.tex`。担当 B：`partB.tex`（先頭 `\setcounter{section}{4}`）、`solB.tex`、`back.tex`。キー・ラベルの接頭辞 A_ / B_、A: / B:。
- 自分専用ビルド（buildA/ または buildB/）で xelatex 2回、エラー0・Overfull 0・未定義参照0。
- 検算：Python（fractions / numpy。sympy・pip・ネットワーク不可）で check_A.py / check_B.py（例：Sobolev 埋め込みの級数の収束条件、トーラスの調和形式の次元、Toeplitz の指数、$\CP^1$ 上の $\mathcal O(k)$ の $\chi$、Serre 双対の次元）。本文に check スクリプト名を書かない。
- 出典は書名と章まで（Lawson–Michelsohn『Spin Geometry』第III章、Wells『Differential Analysis on Complex Manifolds』第IV・V章、Warner 第6章、Griffiths–Harris 第0章、Huybrechts 付録、Roe『Elliptic Operators, Topology and Asymptotic Methods』、Taylor『PDE I』、Folland『Introduction to PDE』）。確信のない章番号は【要確認】。定理番号を作らない。タグ \tC \tP \tQ。
- git、_posts、assets には触らない。5時間制限に当たったら止まって報告してよい。

## 最後に報告
ファイル一覧、節ごとのページ・問題数（★）・図の数、【要確認】箇所、検算した項目、自信のない箇所。
