# 教材「指数定理 第2巻　K 理論と Bott 周期性」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：指数定理」（全7巻、計画は ../PLAN_v3.md の末尾）の第2巻。1 Atiyah–Singer（熱核、公開済み）→ **2 K 理論と Bott 周期性（この巻）** → 3 擬微分作用素 → 4 指数定理の K 理論による証明 → 5 族の指数定理 → 6 APS → 7 b 計算。
- 前提：基礎1（多様体・ベクトル束 §7・de Rham §5・Chern–Weil §10）、基礎3（Čech コホモロジー。§7 でのみ）、指数定理1（§2 の特性類・Chern 指標・Todd 類、§7 の K 理論の概観。この巻は §7 の【文献】部分をすべて証明する）。位相の初歩（コンパクト Hausdorff 空間、商空間、1 点コンパクト化、Urysohn の補題、Tietze の拡張定理、有限の開被覆に従属する 1 の分割）は引用してよい（「位相の初歩」と明記し、出典は Munkres『Topology』など）。
- 前提の巻の PDF と本文テキスト：/home/claude/hylt-math.github.io/assets/pdf/ の course-01-v3-ja.pdf（基礎1）、kiso-02-v2-ja.pdf、kiso-03-v2-ja.pdf、kiso-04-v2-ja.pdf、shisu-01-v1-1-ja.pdf（指数定理1）。テキスト版は /home/claude/ref/*.txt（grep 用）。指数定理1 のソースは ../shisu01/（とくに partA.tex §2、partD.tex §7 の \label{D:ss:K}〜\label{D:ss:bott}）。**参照する番号は必ず PDF で確認**し、「基礎1 定理 7.21」「指数定理1 定義 7.2」のように書く。
- 読者は森（元博士課程。一般化複素幾何を学んだが基礎は復習中）。**この巻の方針：証明はすべて完全な形で書く**（PLAN_v3.md 2026-12-05/06 の追記）。
- この巻の後に使う場所：指数定理4（シンボル類 $[\pi^*E,\pi^*F,\sigma]\in K_c(T^*X)$、Thom 同型、位相的指数、Chern 指標による $\ch$ の公式）、指数定理5（族の指数、$K(B)$ の元としての指数束）、一般化幾何5（twisted K 理論）。とくに **差の三つ組と $K_c$、Thom 同型、Koszul 類 $\lambda_E$、Chern 指標** は指数定理4 がそのまま使うので、主張を正確に、使いやすい形で。

## 「完全な証明」の基準
- 本文の定理・命題・補題は、この巻と前提の巻で証明済みの結果、および上の「位相の初歩」だけから、省略なく証明する（「同様に」「容易に分かる」で飛ばさない。連続性・コンパクト性・一様収束・well-defined 性・群演算との両立まで書く）。
- 引用してよいもの（引用は【文献】タグと出典、主証明のどこで使うかを明記）：位相の初歩（上記）；§7 の有理同型の部分だけ、特異コホモロジー（有理係数）の公理と胞体の計算、位相的な複素ベクトル束の Chern 類の存在と公理（Milnor–Stasheff 第14章）、滑らかな場合に Chern–Weil の類と一致すること、de Rham の Thom 同型（Bott–Tu §6・§12）。それ以外は証明する。とくに **Fejér の定理（連続関数の Cesàro 和の一様収束）は §4 で証明する**（基礎1 では引用だった）。
- 主張に要る仮定（コンパクト Hausdorff、対の閉部分集合、基点、局所コンパクト Hausdorff など）を毎回はっきり書く。

## 記号・規約（最初から守る。担当間で共通）
- 「ベクトル束」は連続な複素ベクトル束（有限階数、局所自明。階数は連結成分ごとに一定でなくてよい）。$X$ 上の自明束 $X\times\C^n$ は $\triv n$（マクロ \triv{n}）。同型類の集合 $\Vect(X)$、階数 $n$ のもの $\Vect_n(X)$。
- $K(X)=K^0(X)$（Grothendieck 群）、簡約 $\Kt(X)=\Ker(K(X)\to K(x_0))$（基点つき）、対 $K(X,Y):=\Kt(X/Y)$（$X/\emptyset=X_+:=X\sqcup\{\mathrm{pt}\}$）、$K^{-n}(X,Y):=\Kt(\Sus^n(X/Y))$（$\Sus$ は簡約懸垂 $S^1\wedge$）、局所コンパクト Hausdorff $Y$ で $\Kc(Y):=\Kt(Y^+)$（$Y^+$ は 1 点コンパクト化、基点は $\infty$。$Y$ がコンパクトなら $Y^+=Y_+$ で $\Kc(Y)=K(Y)$）。指数定理1 定義 7.?（D:def:K、D:def:triple）と矛盾しないこと（指数定理1 は $K_c(Y)=\Ker(K^0(Y^+)\to\Z)$ と書いた。同じもの）。
- 差の三つ組：$(E_0,E_1,\sigma)$、$\sigma:E_0\to E_1$ はコンパクト集合の外で同型な準同型（局所コンパクト $Y$ 上）、または対 $(X,Y)$ では $\sigma:E_0|_Y\to E_1|_Y$ の同型。類は $[E_0,E_1,\sigma]$。指数定理1 の規約どおり。
- 直線束：$\CP^n$ の**トートロジー直線束** $\cO(-1)$ を $L$ と書き、$H:=[\cO(1)]=[L^*]\in K(\CP^n)$（指数定理1 例 7.? と同じ。$K(\CP^n)=\Z[H]/(H-1)^{n+1}$）。$S^2=\CP^1$。
- Bott 元：$\beta:=[\triv1,\triv1,z]\in\Kc(\C)$（$z$ を掛ける）。指数定理1 例 D:ex:chbeta の $\int_\C\ch(\beta)=-1$（複素向き）と一致させる。$\Kc(\C)=\Kt(\C^+)$ と $\Kt(\CP^1)$ の同一視（$\C\ni z\mapsto[z:1]$、$\infty\mapsto[1:0]$）で $\beta\leftrightarrow[L]-1$ となるかを担当 A が**計算で確定**して命題にする（向き・符号を含めて。ずれるなら $\beta\leftrightarrow1-[L]$ などの正しい形で書き、全担当で使う）。
- Koszul 類（Thom 類）：Hermite 計量つき複素ベクトル束 $\pi:E\to X$ に対し $\lambda_E:=[\pi^*\Lambda^{\mathrm{ev}}E,\pi^*\Lambda^{\mathrm{odd}}E,\ \ext_v+\iota_v]\in\Kc(E)$（$v\in E$、$\ext_v=v\wedge$、$\iota_v$ はその随伴）。指数定理1 §7 と同じ（$\lambda_\C=\beta$）。
- 外積代数の作用素は $\ext_v$、$\iota_v$（指数定理1 の規約。$\varepsilon$ は使わない）。演算子名は \operatorname（\Vect、\rk、\tr、\det、\End、\Hom、\id、\Ker、\Coker）。
- Chern 指標：$\ch(E)=\tr\exp(\frac i{2\pi}F)$（指数定理1 表 A:tab:conv、基礎1 定義 10.1 の $c(E)=\det(I+\frac i{2\pi}F)$）。Todd：$\frac{x}{1-e^{-x}}$。
- 添字・図の規則：../vol01_v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。基礎2〜4・指数定理1 の点検記録（../kiso02/typo.md、../kiso03/typo.md、../kiso04/typo.md、../shisu01/typo_1.md、typo_2.md）の指摘も先回りして防ぐ（作業メモ・スクリプト名を本文に書かない、文中の式の不自然な分割を避ける、記号の衝突を避ける、全角/半角、見出しの孤立）。

## 分量の基準
- 全体 100〜130 ページ（証明の完全さを優先。冗長にはしない）。問題は全体で **14〜18 問、★必須 6〜7 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ（1 節 1 枚が目安。clutching、懸垂・錐、$P(E\oplus1)$ と $E$ の関係など）。
- 各節の末尾に「要点」（短い箇条書き）。冒頭（front.tex）に「この巻で分かるようになること」（3〜5 項目）、「前提」（巻と節の番号）、「最短で読むなら」（小節単位）、★問題の番号一覧（\ref）、目次、規約表。

## 構成（全7節）と担当

### 担当 A：front.tex、§1〜§3（partA.tex、先頭 `\setcounter{section}{0}`）、solA.tex
- **§1 動機と地図**（短い、3〜4 頁）：基礎4 定理 5.12（$S^1$ の Toeplitz 作用素の指数 $=-$回転数）と指数定理1 §7 から、「指数はシンボルの（安定）ホモトピー類で決まる」→ そのホモトピー類を扱う群が $K$ 群。$S^2$ 上の直線束と clutching、Bott 周期性の主張（予告）、巻の地図（図 1 枚）、指数定理4 で使う形（Thom 同型・シンボル類）。
- **§2 ベクトル束の位相**：コンパクト Hausdorff $X$ 上で（必要なら一般の空間で定義してから）
  - 定義（基礎1 §7 の滑らかな場合との対応）、準同型、$\Hom$ 束、切断、引き戻し、直和・テンソル積・外積。準同型の束としての連続性。
  - A:lem:extsec 閉集合上の切断の拡張（Tietze）、A:lem:extiso 閉集合 $Y$ 上の同型は $Y$ の近傍上の同型に延びる。
  - A:prop:metric Hermite 計量の存在、A:prop:complement 補束：$E\oplus E'\cong\triv N$。系：ベクトル束 ↔ 連続な射影 $p:X\to\Mat_N(\C)$（$p^2=p$）の像。A:lem:proj 近い射影（$\|p-q\|<1$）の像は同型。
  - A:thm:htpy ホモトピー不変性：$X$ コンパクト Hausdorff、$E\to X\times[0,1]$ なら $E\cong\mathrm{pr}^*(E|_{X\times\{0\}})$。系：ホモトピックな写像の引き戻しは同型、可縮なら自明。
  - A:prop:clutch clutching：$X=X_1\cup X_2$（閉）、$A=X_1\cap X_2$、$\phi:E_1|_A\cong E_2|_A$ から $E_1\cup_\phi E_2$。$\phi$ のホモトピー類だけで同型類が決まる。$\GL_n(\C)$ は連結（証明）。A:prop:vectsn $\Vect_n(S^k)\cong[S^{k-1},\GL_n(\C)]$（自由ホモトピー類）。$S^2$ の直線束は回転数で分類され、$L=\cO(-1)$ の clutching 関数を明示（向きと符号を確定）。
  - A:prop:smooth 閉多様体（境界つきでもよい）上で、連続な束は滑らかな束と同型で、滑らかな束が連続に同型なら滑らかに同型（射影の滑らかな近似と A:lem:proj）。→ 以後 Chern–Weil を使える。
- **§3 $K$ 群**：
  - A:def:K Grothendieck 群、元は $[E]-[\triv n]$、$[E]=[F]\iff E\oplus\triv n\cong F\oplus\triv n$（A:prop:stable）。環構造、関手性、ホモトピー不変性。$K(\mathrm{pt})=\Z$。簡約 $\Kt$、$K(X)=\Kt(X)\oplus\Z$。
  - A:def:Krel 相対 $K$：$K(X,Y)=\Kt(X/Y)$。A:lem:quot $Y$ 上で自明化された束は $X/Y$ 上の束に降りる（自明化のホモトピー類だけで決まる）。A:prop:exact3 $K(X,Y)\to K(X)\to K(Y)$ が完全。A:lem:contract $A\subset X$ が閉で可縮なら $\Kt(X/A)\to\Kt(X)$ は同型。
  - A:def:Kn 懸垂と $K^{-n}$、A:thm:les 長完全列 $\cdots\to K^{-1}(Y)\xrightarrow\delta K(X,Y)\to K(X)\to K(Y)$（錐 $X\cup CY$ と Puppe 列。すべて証明）。$Y$ が $X$ の retract のとき分裂。A:prop:prodpt $K^{-n}(X\times Y,\ X\times y_0)$ など、後で使う分裂。
  - A:prop:K1GL $K^{-1}(X)\cong\varinjlim_N[X,\GL_N(\C)]$（$X$ コンパクト、$K^{-1}(X)=\Kt(\Sus X_+)$。群演算は行列の積＝ブロック和）。$K^{-1}(S^1)\cong\Z$（回転数、$\det$ の回転数）。基礎4 の Toeplitz の指数との関係（指数は $K^{-1}(S^1)\to\Z$ の準同型、主張と証明は基礎4 定理 5.12 を使う）。
  - A:def:prod 外積 $K(X)\otimes K(Y)\to K(X\times Y)$ と簡約版 $\Kt(X)\otimes\Kt(Y)\to\Kt(X\wedge Y)$、$K^{-m}\otimes K^{-n}\to K^{-m-n}$。基点の扱い、可換性の符号は主張に要る範囲で。
  - A:def:Kc 局所コンパクト Hausdorff $Y$ の $\Kc(Y)$、$\Kc^{-n}(Y)=\Kc(Y\times\R^n)$（$\Kt(\Sus^nY^+)$ と同じであることを示す）。A:def:triple 差の三つ組と A:thm:triple：コンパクト対 $(X,Y)$ で三つ組の同値類の群 $L(X,Y)$ から $K(X,Y)$ への写像 $\chi$ が well-defined な同型（Atiyah『K-Theory』§2.6 の方法。全部証明）。局所コンパクト $Y$ で $\Kc(Y)$ を三つ組で表す形（指数定理1 定義 D:def:triple の主張をここで証明）。A:prop:betaL $\beta$ と $[L]-1$ の対応（上の規約の項を参照）。
- §1〜§3 の問題 5〜6 問（★2）。例：$\Vect_1(S^2)$ の回転数、$K(X\sqcup Y)$、$\Kt(S^1)=0$ と $K^{-1}(S^1)=\Z$、三つ組の具体例、$K(\RP^2)$ の一部など（Bott を使わずに解けるものだけ）。

### 担当 B：§4（partB.tex、先頭 `\setcounter{section}{3}`）、solB.tex
- **§4 Bott 周期性（Atiyah–Bott の初等的証明）**：Atiyah『K-Theory』§2.2、Atiyah–Bott 1964（Acta Math.）、Hatcher『Vector Bundles and K-Theory』§2.2 の証明を、完全な形で。
  - B:thm:bott（主定理）：$X$ コンパクト Hausdorff。$\mu:K(X)\otimes K(S^2)\to K(X\times S^2)$、$a\otimes b\mapsto\mathrm{pr}_1^*a\cdot\mathrm{pr}_2^*b$ は環の同型。系 B:cor:S2：$K(S^2)=\Z[\ell]/(\ell-1)^2$（$\ell=[L]$。担当 A の §2 の clutching の結果と、この定理を $X=\mathrm{pt}$ に使う順番に注意：循環しないように）。
  - 証明の段：(1) clutching 関数 $f:p^*E\to p^*E$（$X\times S^1$ 上の自己同型）から $X\times S^2$ 上の束 $[E,f]$、すべての束がこの形、$f$ のホモトピー類で決まる（担当 A の A:prop:clutch を使う）。(2) **Fejér の定理を証明**し、Laurent 多項式の clutching 関数に一様近似（可逆性は近似で保たれる）。(3) $z^{m}$ を掛けて多項式へ（$[E,z^mf]=[E,f]\otimes H^{?}$ の形を符号まで確定）。(4) 次数 $n$ の多項式を $(n+1)E$ 上の 1 次式に置き換える（行列の変形とホモトピーを明示）。(5) 1 次式 $a(x)z+b(x)$ の clutching：射影 $Q=\frac1{2\pi i}\oint(\ldots)^{-1}\ldots\,\dd z$ で $E=E_+\oplus E_-$ に分解し、$[E,az+b]\cong[E_+,z]\oplus[E_-,1]$。(6) 逆写像 $\nu$ の定義、well-defined 性（ホモトピーと次数の上げ下げに対して）、$\nu\mu=\id$、$\mu\nu=\id$。
  - B:cor:per 周期性：$\Kt(X)\to\Kt(S^2\wedge X)=\Kt^{-2}(X)$、$a\mapsto(\ell-1)*a$（外積）は同型。対 $(X,Y)$ と局所コンパクトの形：$K^{-n}(X,Y)\cong K^{-n-2}(X,Y)$、$\Kc(Y)\cong\Kc(Y\times\C)$（$a\mapsto a\boxtimes\beta$）。担当 A の A:thm:les の自然性と外積を使って導く。
  - 問題 3 問（★1〜2）。例：$X=\mathrm{pt}$ での 1 次式の分解の計算、Laurent 多項式近似の具体例、$K(S^2\times S^2)$。

### 担当 C：§5〜§6（partC.tex、先頭 `\setcounter{section}{4}`）、solC.tex
- **§5 周期性の帰結と射影束**：$\Kt(S^{2k})=\Z$（生成元 $\beta^{k}$／$(\ell-1)^{*k}$）、$\Kt(S^{2k+1})=0$、$\Z/2$ 次数つき $K^*=K^0\oplus K^1$、6 項完全列（C:thm:six、連結準同型 $K^0(Y)\to K^1(X,Y)$ を周期性と合成で定義）、閉被覆 $X=A\cup B$ の Mayer–Vietoris（C:prop:MV）、$K^*(X\times S^{2k})$、$K(\CP^n)=\Z[H]/(H-1)^{n+1}$（C:thm:CPn）、**射影束の定理**（C:thm:projbundle：$K^*(P(E))$ は $1,H,\dots,H^{r-1}$ を基底とする自由 $K^*(X)$ 加群で、関係式 $\sum_i(-1)^i\lambda^i(E)H^{?}=0$。証明は $E$ が自明になる有限閉被覆についての Mayer–Vietoris の帰納法と 5 項補題、自明な場合は $\CP^{r-1}$ の胞体のフィルトレーションと $K^*(A\times S^{2k})$。Hatcher VBKT 定理 2.16 の方針をコンパクト Hausdorff で）、分裂原理（C:thm:splitting：$K^*(X)\to K^*(F(E))$ は単射で、引き戻すと直線束の直和）。$\lambda^i$ と $\lambda_t$ の基本性質（必要な範囲）。$K^*(T^n)$（例）。
- **§6 Thom 同型とコンパクト台の $K$ 群**：$\Kc$ の関手性（固有写像の引き戻し、開埋め込み $j:U\to Y$ の零延長 $j_!$、$K(X)$ 加群構造）、$\Kc(E)=K(D(E),S(E))=K(P(E\oplus\C),P(E))$ の同一視（証明）、Koszul 類 $\lambda_E$（上の規約）、乗法性 $\lambda_{E\oplus F}=\lambda_E\boxtimes\lambda_F$、零切断への制限 $i^*\lambda_E=\sum_i(-1)^i[\Lambda^iE]$、**Thom 同型 C:thm:thom**：$X$ コンパクト Hausdorff、$\varphi_E:K^*(X)\to\Kc^*(E)$、$a\mapsto\pi^*a\cdot\lambda_E$ は同型（射影束の定理から。全部証明）。系 C:cor:bottCn：$\Kc(\C^n)=\Z\beta^n$、$\lambda_{\C^n}=\beta^{n}$（外積）、$\Kc(Y\times\C^n)\cong\Kc(Y)$。局所コンパクトな底空間は必要なら注意で。
- §5〜§6 の問題 4〜5 問（★2）。

### 担当 D：§7（partD.tex、先頭 `\setcounter{section}{6}`）、solD.tex、back.tex
- **§7 Chern 指標**：
  - 滑らかな場合（D:def:ch）：閉多様体（境界つき可）$X$ で、A:prop:smooth により $\ch:K(X)\to H^{\mathrm{ev}}_{\mathrm{dR}}(X;\R)$ が環準同型として定まる（指数定理1 §2 の Chern–Weil、基礎1 §10）。$K^{-1}$ への拡張（懸垂と $S^1$ 方向の積分、または $\ch(g)=\sum_k c_k\tr((g^{-1}\dd g)^{2k+1})$ の明示式。どちらかを完全に、係数を確定）。相対版・コンパクト台版（$\Kc(Y)\to H^{\mathrm{ev}}_c(Y;\R)$、指数定理1 §7 の三つ組の Chern 指標と一致）。$\int_\C\ch\beta=-1$、$\int_{\C^n}\ch\beta^n=(-1)^n$、$\ch(H)=e^{x}$ と $K(\CP^n)\otimes\Q\cong H^{\mathrm{ev}}(\CP^n;\Q)$。
  - D:prop:chlambda：$i^*\ch(\lambda_E)=\prod_j(1-e^{x_j})=(-1)^rc_r(E)\,\Td(E)^{-1}e^{c_1(E)}$ の形（指数定理1 補題 D:lem:chlambda と、Todd の生成関数の向きを照合して符号まで確定）。de Rham の Thom 同型（【文献】Bott–Tu）を使った $\Phi^{-1}\ch(\lambda_E)=\prod_j\frac{1-e^{x_j}}{x_j}$ の形（指数定理4 で使う）。
  - D:thm:chQ（有理同型）：有限 CW 複体 $X$ で $\ch:K^*(X)\otimes\Q\to H^{*}(X;\Q)$（$K^0\to H^{\mathrm{ev}}$、$K^1\to H^{\mathrm{odd}}$）は同型。引用（特異コホモロジーの公理・胞体の計算・位相的 Chern 類）を明示し、自然性、懸垂との両立（$\ch(\beta)$ の計算から）、球面での同型、胞体の帰納法と 5 項補題を完全に。
  - 例と問題 3 問（★1）。
- **back.tex**：次に読む巻（指数定理3・4・5、一般化幾何5 でどの節を使うか）、参考文献（Atiyah『K-Theory』、Atiyah–Bott 1964、Hatcher『Vector Bundles and K-Theory』、Karoubi『K-Theory: An Introduction』、Husemoller『Fibre Bundles』、Lawson–Michelsohn『Spin Geometry』第I章、Milnor–Stasheff、Bott–Tu、Hatcher『Algebraic Topology』、Munkres『Topology』。章番号に確信がなければ\tQ）、記号表、この巻で引用したもの（【文献】）の一覧。

## 担当間の接続（ラベル）
- 他担当の結果は、まだ書かれていなくても上のラベル名で書いた主張を使ってよい。参照は「§2 の命題（補束の存在）」のように書き、`% REF-A: A:prop:complement` のコメントを付ける（統合時に \ref に直す）。自分の担当の新しいラベルは接頭辞 A:/B:/C:/D:、問題キーは A_/B_/C_/D_。
- 担当 C・D は、作業開始時に担当 A・B の partA.tex・partB.tex が（あれば）読んで記号と主張を合わせる。主張を少し変えたい場合は自分の担当範囲で補題として補い、integ_notes に書く。
- 追加マクロは担当ファイル冒頭で \providecommand し、統合時に pre_shisu02.tex に集約。既存マクロ（pre_shisu02.tex 末尾）を優先して使う。

## 体裁・ビルド
- 作業ディレクトリ：/home/claude/hylt-math.github.io/_archive/course/shisu02/（正本）。プリアンブル pre_shisu02.tex（指数定理1 と同じ設定）。ヘッダは「教材：指数定理」。
- 自分専用のビルド：`main_X.tex`（pre と自分のファイルだけを \input。front がない担当は簡単な表紙なし）を作り、`build_X/` で xelatex 2 回（`xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_X -jobname=X main_X.tex`）。エラー 0・Overfull 0・自分の範囲の未定義参照 0。メインの main.tex・build.sh は触らない（統合は統括が行う）。
- 問題：`\begin{probl}{★基本}{A_xx} ... \end{probl}`、解答 `\begin{soll}{A_xx} ... \end{soll}`（指数定理1 と同じ）。
- 検算：計算を含む命題・例・解答は Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で検算し、スクリプトを check_X.py に置く（本文にスクリプト名を書かない）。例：clutching の回転数、1 次式の分解 $Q$ の数値、$K(\CP^n)$ の関係式、$\ch$ の係数、$\prod(1-e^{x_j})$ と Todd の展開。
- 出典は書名と章まで。確信のない章番号は\tQ。定理番号を作らない。タグ \tC（文献）\tP（証明あり）\tQ（要確認）。
- git、_posts、assets には触れない。作業メモ integ_notes_X.md に：ファイル一覧、節ごとのページ数・問題数（★）・図の数、他担当への参照（REF コメント）の一覧、引用（【文献】）の一覧と使い場所、検算した項目、自信のない箇所。


## 統合時の決定（2026-12-12）
- §7 命題 D:prop:chlambda(d) の一般階数の証明で、Grassmann 多様体のコホモロジー（Milnor–Stasheff 第6章・第14章、\tQ）と基礎2 例 3.10 の引用を認める。前提に基礎2 例 3.10 を加えた。
- S^1∧S^1≅S^2 は §4（B:cor:per）で立体射影と R^2=C により固定し、§5 もそれに従う。
