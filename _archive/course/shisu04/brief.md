# 教材「指数定理 第4巻　K 理論による指数定理の証明」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：指数定理」（全7巻、計画は ../PLAN_v3.md）の第4巻。1 Atiyah–Singer（熱核、公開済み）→ 2 K 理論と Bott 周期性（公開済み、../shisu02/）→ 3 擬微分作用素（完成、../shisu03/）→ **4 K 理論による指数定理の証明（この巻）** → 5 族の指数定理 → 6 APS → 7 b 計算と非コンパクト。
- この巻の目標：指数定理1 §7 で【文献】として述べた次の主張を、前提の巻から**完全に証明する**（Atiyah–Singer I の方法）。
  1. 解析的指数 $\inda:\Kc(T^*X)\to\Z$ が well-defined な準同型であること（指数定理1 定理 7.6）。
  2. 位相的指数 $\indt$ の定義と、埋め込みによらないこと。
  3. $\inda=\indt$（指数定理1 定理 7.9）。
  4. コホモロジー形 $\ind P=(-1)^n\int_{T^*X}\ch[\sigma_P]\,\pi^*\Td(T_{\C}X)$（指数定理1 定理 7.10）。指数定理1 §7.2 の (a)〜(d) の符号・向きの追跡を、指数定理2 の $\ch_c$（定理 7.10）と Koszul 類の Chern 指標（命題 7.20）で厳密にする。
- 前提：基礎1（多様体、ベクトル束、Whitney の埋め込み 定理 2.26、付録 A.5）、基礎4（Sobolev、Fredholm 作用素 §5、Hodge 理論 系 6.4、Poincaré 双対 定理 6.5）、指数定理2（K 理論全部）、指数定理3（擬微分作用素全部）。指数定理1 は記号・規約と例で使う。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja=基礎1、kiso-02/03/04-v2-ja、shisu-01-v1-1-ja=指数定理1、**shisu-02-v1-ja=指数定理2、shisu-03-v1-ja=指数定理3**）。ソースは ../shisu02/、../shisu03/（ラベル番号は各 build/*.aux）。**参照する番号は必ず本文テキストで確認**して「指数定理3 系 7.8」「指数定理2 定理 6.5」のように書く。
- 読者は森（元博士課程。一般化複素幾何を学んだが解析・K 理論は復習中）。**証明はすべて完全な形で書く**。
- この巻の後に使う場所：指数定理5（族）は §2 の $\mathcal A$（$\Psi^0_{\mathrm{cl}}$ のノルム閉包）、§3 の乗法性の構成、§5 の位相的指数の定義の型をそのまま族に延ばす。指数定理6（APS）は §6 のコホモロジー形と例を使う。

## よく使う前の巻の番号（作業開始時に本文テキストで再確認すること）
- 指数定理2：定義 3.21（$\Kc$）、命題 3.22（$\Kc$ の基本性質）、定義 3.23・補題 3.24・定理 3.25（差の三つ組、$L(X,Y)$ の関係は「同型」と「初等的な三つ組の直和」。初等的＝$E_0=E_1$ で $\sigma$ が $\id$ とホモトピック）、系 3.27（$\Kc$ の三つ組による表示。(c) ホモトピー、(d) 等）、定義 5.6（三つ組の積：$\mu=\begin{pmatrix}\sigma\otimes1&-1\otimes\tau^*\\1\otimes\tau&\sigma^*\otimes1\end{pmatrix}$）、命題 5.8・5.9（積と三つ組）、系 5.10、補題 5.17（Koszul 三つ組）、命題 6.1（$\Kc$ の関手性：(a) 引き戻し、(c)(d) 開埋め込みの零延長と加群構造）、定義 6.3・命題 6.4（Koszul 類 $\lambda_E=[\pi^*\Lambda^{\mathrm{ev}}E,\pi^*\Lambda^{\mathrm{odd}}E,\ext_v+\iota_v]$、$\lambda_{\C}=\beta=[\C,\C,z]$、乗法性、$\lambda_{\C^n}=\beta^{\boxtimes n}$）、定理 6.5（Thom 同型。**底空間はコンパクト**、局所コンパクトな底は証明していないと注意がある）、系 6.6（$\Kc(\C^n)=\Z\beta^{\boxtimes n}$）、定理 7.10（$\ch_c$）、系 7.19（$\int_{\C^n}\ch(\beta^{\boxtimes n})=(-1)^n$）、命題 7.20（Koszul 類の Chern 指標。(b)(d) は【文献】）。
- 指数定理3：定理 5.24（C:thm:symbexact、主シンボルの完全列と量子化 $\Op_\cD$）、命題 5.31（C:prop:normdep、作用素ノルムのシンボルによる評価と連続性）、定理 5.29・5.30（Sobolev、有界性・コンパクト性）、定理 6.5（パラメトリクス）、定理 6.10（Fredholm）、命題 6.12（指数の性質）、命題 7.1（階数の引き下げ $\Lambda_s$）、定理 7.5（ホモトピー不変性）、補題 7.7（連続なシンボルの近似）、系 7.8（**$\ind:[S^*M;\mathrm{Iso}(\pi^*E,\pi^*F)]\to\Z$、連続な可逆切断で定義、$\ind[q^*]=-\ind[q]$ など**）、補題 7.10（円周上の Fourier 乗数）、例 7.11（Toeplitz：$P_{f,g}=\Pi_+f\Pi_++(1-\Pi_+)g(1-\Pi_+)$、主シンボルは $\xi>0$ で $f$、$\xi<0$ で $g$、$\ind P_{f,g}=\wind g-\wind f$）、例 7.12（Dirac 型）。**本質的ノルムの評価は指数定理3 では省いた**ので、この巻の §2 で証明する。
- 指数定理1：§7（定義 7.3、定理 7.6・7.7・7.9・7.10、補題 7.8、公理 (A)(B)(C)、§7.3 Toeplitz の計算）。規約：$T^*X$ の点 $(x,\xi)$ を局所座標で $x+i\xi$ とみて複素構造・向き $\dd x_1\wedge\dd\xi_1\wedge\cdots>0$、$T^*\R^N=\C^N$、$T(T^*X)\cong\pi^*(T_\C X)$。シンボル類 $[\sigma_P]=[\pi^*E_0,\pi^*E_1,\sigma_P]\in\Kc(T^*X)$（基礎4 §3 の規約 $\sigma(\partial_j)=i\xi_j$）。
- 基礎1 定理 2.26（Whitney）、付録 A.5。基礎4 系 6.4（Hodge）、定理 6.5（Poincaré 双対）、§5（Fredholm、Atkinson 定理 5.7、安定性 5.8）。

## 「完全な証明」の基準
- 本文の定理・命題・補題は、この巻と前提の巻で証明済みの結果、および下の「引用してよいもの」だけから、省略なく証明する（「同様に」「標準的な議論で」で飛ばさない。well-defined 性、極限の交換、定数が何によるか、向き・符号の規約まで書く）。
- 引用してよいもの（【文献】タグ \tC と出典、どこで使うかを明記）：
  - コンパクト Lie 群の Haar 測度（両側不変な確率測度の存在と一意性）。表現論：有限次元表現の完全可約性、指標の直交性、**仮想表現は指標で決まる**（$R(G)\to C(G)$ の単射）。出典：Bröcker–tom Dieck『Representations of Compact Lie Groups』第I・II章（章番号に確信がなければ \tQ）。
  - 管状近傍定理（閉部分多様体 $X\subset\R^N$ の法束 $\nu$ と開近傍 $U\cong\nu$）。出典：基礎1 にあれば番号、なければ Lang『Differential and Riemannian Manifolds』IV §5 など。
  - コンパクト作用素の基本（ノルム極限で閉じる、コンパクト自己随伴作用素のスペクトル分解＝有限階作用素によるノルム近似）、Hilbert 空間のテンソル積 $L^2(X\times F)=L^2(X)\hat\otimes L^2(F)$ の基本。
  - 指数定理2 で \tC になっている主張（命題 7.20(b)(d) など）はそのまま \tC として引用（「指数定理2 で引用した」と明記）。
- 上記以外（本質的ノルムの公式、$\mathcal A$ の性質、解析的指数の well-defined 性、切除、乗法性、同変指数、Bott 類の指数、Thom 同型との整合、位相的指数の well-defined 性、$\inda=\indt$、コホモロジー形）は**すべて証明する**。
- 主張に要る仮定（閉多様体、開多様体の場合は閉多様体の開集合として埋め込めること、群のコンパクト性、束の計量、シンボルの連続性/滑らかさ）を毎回はっきり書く。

## 記号・規約（最初から守る。担当間で共通）
- 指数定理3 の記号をそのまま使う：$\Psi^m_{\mathrm{cl}}(M;E,F)$、$\sigma_m$、$S^*M$、$\Lambda_s$、$\Op_\cD$、$\jp\xi$、$\ind$。$L^2$ は $M$ の滑らかな正の密度と $E,F$ の Hermite 計量で定める。
- $X$ は**閉多様体**（コンパクト・境界なし）。開多様体は $U$、$V$ などで書く。$n=\dim X$。
- $\mathcal A(M;E,F)$：$\Psi^0_{\mathrm{cl}}(M;E,F)$ の $\mathcal B(L^2(M;E),L^2(M;F))$ での**作用素ノルムの閉包**。$\mathcal K$ はコンパクト作用素。$\sigma:\mathcal A\to C(S^*M;\Hom(\pi^*E,\pi^*F))$ は §2 で延ばす主シンボル（記号 \sigma のまま、必要なら $\sigma_0$）。
- 本質的ノルム $\|A\|_{\mathrm{ess}}:=\inf_{K\in\mathcal K}\|A+K\|$。
- K 理論の記号は指数定理2 に合わせる：$\Kc$、三つ組 $[E_0,E_1,\sigma]$、$\boxtimes$、$\lambda_V$、$\beta=[\C,\C,z]$、$\ch$。$T^*X$ の複素構造・向きは指数定理1 §7.2 の規約（$x+i\xi$）。$\Kc(T^*X)=K(B^*X,S^*X)$（$B^*X$ は単位余球束。指数定理2 系 3.27 の形で）。
- 解析的指数 $\inda$（マクロ \inda）、位相的指数 $\indt$（\indt）。開多様体 $U$ の解析的指数を $\ind_U$、閉多様体 $X$ のものを $\ind_X$ とも書く。
- 同変：$G$ はコンパクト Lie 群、$R(G)$ は表現環（有限次元複素表現の Grothendieck 群）。$G$ 不変な楕円型作用素 $A$ の同変指数 $\ind_GA:=[\Ker A]-[\Coker A]\in R(G)$（$\Coker$ は $\Ker A^*$ と同一視）。
- 微分形式・Chern 指標・Todd 類は指数定理1・2 の規約（$\ch$ は $\exp(\frac{i}{2\pi}F)$ 型、$\int_{\C}\ch(\beta)=-1$）。
- 演算子名は \operatorname（\Op、\ind、\Ker、\Coker、\tr、\End、\Hom、\id）。$\ext$（\ext）、$\iota$。
- 添字・図の規則：../vol01_v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。指数定理1〜3 の点検記録（../shisu01/typo_2.md の §0〜§1、../shisu02/typo_1.md・typo_2.md、../shisu03/typo_1.md・typo_2.md）の指摘を先回りして防ぐ（作業メモ・スクリプト名・担当名・REF を本文に書かない、文中の式の不自然な分割、記号の衝突、全角/半角、見出しの孤立、`\S\ref` でなく `§\ref`、引用番号の誤り、前提の巻の番号の書き漏れ）。

## 分量の基準
- 全体 110〜130 ページ。問題は全体で **16〜18 問、★必須 7〜8 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ（巻の地図、$\inda=\indt$ の図式、切除の台の図、積の図、球面の極と回転、管状近傍と $T^*U$ など）。
- 各節の末尾に「つまずきやすい点」と「問題」。冒頭（front.tex）に「この巻で分かるようになること」（3〜5 項目）、「前提と読み方」（巻と節の番号）、「最短で読むなら」（小節単位）、★問題の番号一覧（\ref）、目次、規約表（\label{A:tab:conv}）。

## 構成（全6節）と担当

### 担当 A：front.tex、§1〜§2（partA.tex、先頭 `\setcounter{section}{0}`）、solA.tex
- **§1 主定理と地図**（短い、5〜7 頁）：指数定理1 §7 の主張（定理 7.6・7.9・7.10）をこの巻の定理番号で述べ直す：A:thm:main（$\inda=\indt$）、A:thm:maincoh（コホモロジー形）。証明の地図（図）：§2 解析的指数と切除 → §3 乗法性（積・同変・ねじれ積）→ §4 Bott 類の指数（$\ind(\text{Bott})=1$、$O(k)$ 同変版）→ §5 Thom 同型との整合と $\inda=\indt$ → §6 Chern 指標。指数定理1 の公理 (A)(B)(C) がどの定理になるか。なぜ擬微分作用素の**ノルム閉包**が要るか（積の作用素 $A\otimes1$ は擬微分作用素にならない。§3 の予告）。
- **§2 解析的指数**：
  - A:thm:essnorm（本質的ノルム、Gohberg–Seeley 型）：$A\in\Psi^0_{\mathrm{cl}}(M;E,F)$ について $\|A\|_{\mathrm{ess}}=\sup_{S^*M}|\sigma_0(A)|$（各点の作用素ノルム）。
    - $\le$：$\mu>\sup|\sigma_0(A)|$ について $B:=\mu^2-A^*A\in\Psi^0_{\mathrm{cl}}$ は主シンボルが正定値。$C\in\Psi^0_{\mathrm{cl}}$ で $\sigma_0(C)=\sigma_0(B)^{1/2}$（量子化、指数定理3 定理 5.24）をとると $R:=B-C^*C\in\Psi^{-1}_{\mathrm{cl}}$ は $L^2$ 上コンパクト自己随伴（必要なら $(R+R^*)/2$）。$\|Au\|^2\le\mu^2\|u\|^2+(Ru,u)$。$R=R_1+R_2$（$R_1$ 有限階自己随伴、$\|R_2\|<\delta$）とし、$W:=(\operatorname{im}R_1)^\perp$ の上で $\|Au\|\le(\mu^2+\delta)^{1/2}\|u\|$、よって $A=AP_W+A(1-P_W)$ で $\|A\|_{\mathrm{ess}}\le(\mu^2+\delta)^{1/2}$。Calkin 代数の $C^*$ 性は使わない。
    - $\ge$：$(x_0,\xi_0)\in S^*M$ と単位ベクトル $e$ について、座標の中の「波束」$u_t(x)=t^{n/4}\chi(t^{1/2}(x-x_0))e^{itx\cdot\xi_0}e$（$t\to\infty$）を作り、(i) $u_t\to0$ 弱収束、$\|u_t\|\to c>0$、(ii) $\|Au_t-\sigma_0(A)(x_0,\xi_0)u_t\|\to0$ を示す（Fourier 側の計算。指数定理3 の記号計算・$L^2$ 有界性を使い、剰余を評価）。コンパクト $K$ について $Ku_t\to0$（ノルム）なので $\|A+K\|\ge|\sigma_0(A)(x_0,\xi_0)e|$。
  - A:def:calA $\mathcal A(M;E,F)$、A:prop:calA：(a) 合成・随伴で閉じ、$\mathcal K\subset\mathcal A$（平滑化作用素の閉包が $\mathcal K$ を含むこと：有限階作用素は滑らかな核の作用素で近似できる）。(b) $\sigma_0$ は $\mathcal A\to C(S^*M;\Hom)$ に連続に延び（$|\sigma_0(A)|\le\|A\|$）、乗法的・$*$ を保ち、**全射**（連続な切断を滑らかなもので一様近似）。(c) $\Ker\sigma=\mathcal K$（$\le$ を極限に使う）。(d) $A\in\mathcal A$ が Fredholm $\iff$ $\sigma(A)$ が $S^*M$ 上で各点可逆（$\Leftarrow$：$\sigma(A)^{-1}$ を近似する $B$ で $\|AB-1\|_{\mathrm{ess}}<1$、Neumann 級数と基礎4 の Atkinson。$\Rightarrow$：Fredholm なら $\|u\|\le C\|Au\|+\|Ku\|$ 型の評価があり、波束で $\sigma(A)$ が各点単射、$A^*$ にも使って可逆）。(e) Fredholm な $A\in\mathcal A$ の指数は $\sigma(A)$ の可逆切断としてのホモトピー類だけで決まり、指数定理3 系 7.8 の $\ind[\sigma(A)]$ に等しい。
  - A:lem:triplerep $\Kc(T^*X)$ の元は三つ組 $[\pi^*E_0,\pi^*E_1,\sigma]$（$E_i\to X$ は束、$\sigma$ は $S^*X$ 上の可逆な連続切断）で表され、二つの表示は (i) 束の同型、(ii) $S^*X$ 上の可逆切断のホモトピー、(iii) $(\pi^*E,\pi^*E,\id)$ の直和、で移り合う（指数定理2 定理 3.25・系 3.27 を $B^*X$ が $X$ にレトラクトすることと合わせて）。
  - A:thm:inda 解析的指数 $\inda:\Kc(T^*X)\to\Z$、$[\pi^*E_0,\pi^*E_1,\sigma]\mapsto\ind[\sigma]$（指数定理3 系 7.8 の写像、あるいは $\sigma(A)=\sigma$ となる $A\in\mathcal A$ の指数）は well-defined な準同型。楕円型 $P\in\Psi^m_{\mathrm{cl}}$ について $\inda[\sigma_P]=\ind P$（$[\sigma_P]$ は $S^*X$ への制限で定める。微分作用素では指数定理1 定義と一致）。すべての元が楕円型 $\Psi^0_{\mathrm{cl}}$ の作用素で実現される。
  - A:prop:indabasic 基本性質：(a) 規格化：$X=\mathrm{pt}$ では $\inda=$ 恒等（$\Kc(\mathrm{pt})=\Z$）。(b) 微分同相 $f:X\to X'$ について $\inda\circ(f^*)=\inda$（向きはいらない。$T^*$ の自然な写像）。(c) 非連結な $X=X_1\sqcup X_2$ で和。(d) $\inda(-a)=-\inda(a)$（随伴）。
  - A:thm:excision 切除：$U$ を開多様体、$j:U\hookrightarrow X$、$j':U\hookrightarrow X'$ を閉多様体への開埋め込みとする。$a\in\Kc(T^*U)$ について $\inda^X(j_*a)=\inda^{X'}(j'_*a)$（$j_*$ は零延長、指数定理2 命題 6.1）。証明の道筋：(1) A:lem:excrep：$a$ は、$U$ のコンパクト集合 $L$ と、$L$ のコンパクト近傍上の三つ組 $(\triv N,\triv N,\sigma)$ で $\sigma$ が $L$ の外（すべての $\xi$）で恒等なものの類として表せる（$\triv N$ に足す補束を使う）。(2) $\sigma-1$ は $\pi^{-1}(L)$ に台をもつので、$\varphi,\varphi'\in\Cinf_c(U)$（$L$ の近くで 1）で $P:=1+\varphi Q\varphi'$（$Q$ は $\sigma-1$ の量子化）とすると $P\in\mathcal A$、$\sigma(P)=\sigma$、$P-1$ の核は $\supp\varphi\times\supp\varphi'$ に台をもつ（$Q$ が $\mathcal A$ の元のときは、核の台を「$\varphi\cdot\varphi'$ ではさんだ作用素」で言い換える）。(3) $Pu=0$ なら $u=-\varphi Q\varphi'u$ は $\supp\varphi$ に台をもつ。$P^*$ も同じ。よって $\Ker P$、$\Ker P^*$ は $U$ の中のコンパクト集合に台をもつ関数からなり、$X$ と $X'$ で（$U$ を通して）同じ。
  - A:def:indU 開多様体 $U$ が閉多様体に開埋め込みできるとき $\ind_U:=\inda^X\circ j_*$（切除により $X$ によらない）。A:cor:excision 開埋め込み $U\subset V$ について $\ind_V\circ j_*=\ind_U$。
  - A:prop:twist（担当 B・D が使う）束 $W\to X$ について $\inda(a\cdot\pi^*[W])$ は $A$ を $W$ でねじった作用素 $A_W$（局所自明化と 1 の分割で作る。主シンボル $\sigma(A)\otimes\id_W$）の指数。
- §1〜§2 の問題 4〜5 問（★2）。例：$\|A\|_{\mathrm{ess}}$ の具体例（$S^1$ 上の $\Pi_+f\Pi_+$）、$\mathcal A$ に入るが $\Psi^0$ に入らない作用素、Toeplitz の指数を $\inda$ で、切除で指数が変わらないことの具体例（$\R\subset S^1$）、点の規格化。

### 担当 B：§3（partB.tex、先頭 `\setcounter{section}{2}`）、solB.tex
- **§3 乗法性**（積・同変指数・ねじれ積）：
  - B:lem:prodtype（積型の作用素）：閉多様体 $X$、$F$ と $A\in\Psi^1_{\mathrm{cl}}(X;E_0,E_1)$ について、$A\otimes1$（$y$ ごとに $A$ を施す）は $\Cinf(X\times F)$ に作用し $H^1(X\times F)\to L^2$ 有界。$\Lambda:=\Lambda_1^{X\times F}$（指数定理3 命題 7.1）について $(A\otimes1)\Lambda^{-1}\in\mathcal A(X\times F)$ で、主シンボルは $S^*(X\times F)$ 上の連続関数 $\sigma_1(A)(x,\xi)/|(\xi,\eta)|$（$\xi=0$ では $0$）。証明：$\psi_\varepsilon(\xi,\eta)$（$|\xi|\ge\varepsilon|\eta|$ で 1、$|\xi|\le\varepsilon|\eta|/2$ で 0 の 0 次斉次関数）で切り、$p(x,\xi)\psi_\varepsilon(\xi,\eta)|(\xi,\eta)|^{-1}$ が本物の古典的シンボルになること、残りのノルムが $\varepsilon\to0$ で $0$ になること（$|\xi|\le\varepsilon|\eta|$ の部分で $|\sigma_1(A)|/|(\xi,\eta)|\le C\varepsilon$。作用素ノルムの評価は $\|A\otimes1\,u\|\le C\|u\|_{H^1_x}$ と Fourier/局所化で）。$1\otimes Q$ も同様。
  - B:thm:mult（積の乗法性）：$a\in\Kc(T^*X)$、$b\in\Kc(T^*F)$ について $\inda^{X\times F}(a\boxtimes b)=\inda^X(a)\,\inda^F(b)$（$T^*(X\times F)=T^*X\times T^*F$、$\boxtimes$ は指数定理2 の外積で三つ組の積 定義 5.6）。証明：$a,b$ を 1 階の楕円型 $A$、$Q$ のシンボル類で表し（$\Lambda_1$ を掛けて階数を上げる）、
    $\tilde D=\begin{pmatrix}A\otimes1&-1\otimes Q^*\\1\otimes Q&A^*\otimes1\end{pmatrix}$ とする。$\tilde D\Lambda^{-1}\in\mathcal A$ で主シンボルは三つ組の積 $\mu$（を $|(\xi,\eta)|$ で正規化したもの。$\mu^*\mu=(|\sigma|^2+|\tau|^2)\otimes1$ が可逆）。$\tilde D^*\tilde D=\mathrm{diag}(A^*A\otimes1+1\otimes Q^*Q,\ AA^*\otimes1+1\otimes QQ^*)$（交差項が消えることを計算）から $\Ker\tilde D=\Ker A\otimes\Ker Q\oplus\Ker A^*\otimes\Ker Q^*$、$\Ker\tilde D^*$ も同様、よって $\ind\tilde D=\ind A\cdot\ind Q$。$H^1$ の元に対する部分積分の正当化（稠密性）と、$(A\otimes1)u=0\Rightarrow u\in\Ker A\otimes L^2(F)$ を丁寧に。三つ組の積の類が $a\boxtimes b$ であること（指数定理2 命題 5.9）。
  - B:def:Gind（同変指数）：$G$ がコンパクト Lie 群で閉多様体 $F$ に滑らかに作用し、$E_0,E_1$ が $G$ 束（$G$ 不変な計量）。$G$ 不変な楕円型 $Q$（あるいは $\mathcal A$ の Fredholm 元）について $\Ker Q$、$\Ker Q^*$ は有限次元 $G$ 表現で、$\ind_GQ:=[\Ker Q]-[\Ker Q^*]\in R(G)$。B:prop:Gav 平均化：$Q\in\mathcal A$ について $\bar Q:=\int_Gg\,Q\,g^{-1}\,\dd g$（Haar、強収束の積分として定義）は $\mathcal A$ に入り $G$ 不変、$\sigma(\bar Q)$ は $\sigma(Q)$ の平均。$\sigma(Q)$ が $G$ 同変なら $\bar Q-Q\in\mathcal K$。B:prop:Ghtpy：$G$ 同変な可逆シンボルの（$G$ 同変な）ホモトピーで $\ind_G$ は不変（各既約表現の重複度ごとに Fredholm 作用素の指数として書く：$\Hom_G(V_\rho,\cdot)$ への制限が Fredholm で、指数の安定性）。性質：$G$ の閉部分群への制限、$G$ 不変な束でのねじり、随伴で符号、直和で和、**積**（$G\times H$ が $F\times F'$ に作用するとき $\ind_{G\times H}(\tilde D)=\ind_GQ\otimes\ind_HQ'$。B:thm:mult の証明が同変にそのまま通ること）、**同変な切除**（A:thm:excision の証明が同変に通る：$\varphi,\varphi'$ を $G$ 不変にとれる）。
  - B:thm:twistmult（ねじれ積の乗法性。Atiyah–Singer I の (C) の要）：$P\to X$ を主 $G$ 束、$F$ を $G$ が作用する閉多様体、$Y:=P\times_GF$（$X$ 上の $F$ 束）。$G$ 不変な 1 階楕円型 $Q$ on $F$（$G$ 束 $E'_0,E'_1$）と $a\in\Kc(T^*X)$ について
    $\inda^Y(a\cdot b)=\inda^X\bigl(a\cdot([P\times_G\Ker Q]-[P\times_G\Ker Q^*])\bigr)$。
    ここで $a\cdot b\in\Kc(T^*Y)$ は、$P$ の接続で $T^*Y\cong\pi^*T^*X\oplus T^*_{\mathrm{vert}}Y$ と分け、$a$ と $Q$ の主シンボル（縦方向。$G$ 不変なので $Y$ 上で定まる）の三つ組の積としたもの（分け方によらないこと：縦方向の部分空間は標準的で、横方向の取り替えは線形ホモトピー）。証明：縦方向の作用素 $Q_V$（局所自明化 $Y|_{U_i}\cong U_i\times F$ で $1\otimes Q$。$G$ 不変性で貼り合う）と、$A$ の横方向の持ち上げ $A_H:=\sum_i\varphi_i(A\otimes1)_i\psi_i$（$\{\varphi_i\}$ は 1 の分割、$\psi_i=1$ on $\supp\varphi_i$、$\varphi_i,\psi_i$ は $X$ 上の関数の引き戻し）を作ると、$A_H$ と $Q_V$ は**正確に可換**（自明化の中で $x$ と $y$ の変数が分かれ、変換関数は $G$ の元で $Q$ と可換）。$\tilde D$ を B:thm:mult と同じ形に作り、$\Ker\tilde D$ を $Q_V$ の縦方向の核の束 $W_\pm=P\times_G\Ker Q^{(*)}$ の切断に制限した $A$ のねじり（A:prop:twist）の核として計算。主シンボルが $a\cdot b$ になること。
  - B:cor:Gfree（担当 D が使う形）：$G=O(k)$、$F=S^k$、$Y=S(V\oplus\R)$（$V$ は階数 $k$ の実ベクトル束、$P$ は直交枠束）のとき、$\ind_{O(k)}Q=1$ なら $\inda^Y(a\cdot b)=\inda^X(a)$。
- 問題 4〜5 問（★2）。例：$\tilde D^*\tilde D$ の交差項の計算、$T^2=S^1\times S^1$ 上の積の Toeplitz 作用素の指数、$S^1$ への回転作用での同変指数（$\Ker$ の指標）、$\mathbb Z/2$ 作用の同変指数、$(A\otimes1)\Lambda^{-1}$ が $\Psi^0$ に入らないこと。

### 担当 C：§4（partC.tex、先頭 `\setcounter{section}{3}`）、solC.tex
- **§4 Bott 類の指数**：
  - C:thm:bott1 非同変：$\R\subset S^1$（$S^1=\R\cup\{\infty\}$、あるいは $S^1=\R/2\pi\Z$ の中の開区間）について $\ind_{\R}(\beta)=1$（$\beta=[\C,\C,x+i\xi]\in\Kc(T^*\R)=\Kc(\C)$）。証明：指数定理3 例 7.11 の $P_f$（$f=e^{i\theta}$、$\ind=-1$）のシンボル類が $-j_*\beta$ に等しいことを示す（$\xi>0$ で $e^{i\theta}$、$\xi<0$ で $1$ の切断を、$\theta=\pi$ の近くに局在させる線形補間で変形し、指数定理2 の三つ組の関係で $\beta$ と比べる。**向きと符号は指数定理1 §7.3 の計算（$\int\ch_1=\wind f$、$\int_\C\ch\beta=-1$）と照合**する）。
  - C:thm:bottn $\ind_{\R^k}(\lambda_{\C^k})=1$（$T^*\R^k=\C^k$、$\lambda_{\C^k}=\beta^{\boxtimes k}$）：C:thm:bott1 と B:thm:mult（$\R^k\subset(S^1)^k$ と切除）から。
  - C:def:bk $O(k)$ 同変な Bott 類：$O(k)$ は $T^*\R^k=\R^k\times\R^k=\C^k$ に対角に（複素線形に）作用し、$\lambda_{\C^k}$ は $O(k)$ 同変な三つ組。$S^k=\R^k\cup\{\infty\}$（$O(k)$ は $S^k\subset\R^{k+1}$ に最初の $k$ 座標で作用、$\infty$ と $0$ は固定点）に同変に延ばした $G$ 不変な作用素 $Q_k$（$\mathcal A$ の元、あるいは 1 階楕円型）を作り、$b_k$ と書く。$x_k:=\ind_{O(k)}Q_k\in R(O(k))$ は延ばし方によらない（同変な切除）。
  - C:thm:Gbott **$x_k=1$（自明な 1 次元表現）**。証明の道筋：
    1. C:lem:normal 正規形：$g\in O(k)$ は $SO(2)^m\times O(1)^{k-2m}$（$\R^k=(\R^2)^m\oplus\R^{k-2m}$ のブロック対角）の元と共役（初等的に証明）。指標は共役不変なので、$x_k$ の指標はこれらの部分群 $H$ への制限で決まる。$H$ に制限すると $b_k$ は $b_2^{\boxtimes m}\boxtimes b_1^{\boxtimes(k-2m)}$（$\lambda$ の乗法性、指数定理2 命題 6.4(c)）で、同変な乗法性と切除により $x_k|_H=x_2^{\otimes m}\otimes x_1^{\otimes(k-2m)}$。よって $x_1=1$（$O(1)$）、$x_2=1$（$SO(2)$）を示せば足りる（指標が 1、仮想表現は指標で決まる \tC）。
    2. C:prop:x1 $G=O(1)=\{\pm1\}$ が $S^1$ に鏡映で作用する場合。$R(O(1))=\Z\oplus\Z\,\mathrm{sgn}$。$S^1$ 上の $d+d^*$（0 形式 → 1 形式、あるいは $\Omega^{\mathrm{ev}}\to\Omega^{\mathrm{odd}}$）の同変指数は Hodge（基礎4 系 6.4）で $H^0-H^1=1-\mathrm{sgn}$（$\dd\theta$ に鏡映は $-1$）。一方、$d+d^*$ に固定点の近くに局在させる 0 階の変形（ベクトル場 $W=\sin\theta\,\partial_\theta$ による $d+d^*+$ 縮約などで、シンボルを二つの固定点の近くの Bott 型に変形）を同変ホモトピーで行い、シンボル類が「$0$ での $b_1$」と「$\infty$ での $\lambda^-$（向きの逆の Bott 類。$\lambda^-=-\mathrm{sgn}\otimes\lambda$ となることを示す）」の和になることから $1-\mathrm{sgn}=x_1(1-\mathrm{sgn})$。$x_1(e)=1$（C:thm:bott1）と合わせて $x_1=1$。
    3. C:prop:x2 $G=SO(2)$ が $S^2$ に回転で作用する場合。$R(SO(2))=\Z[t,t^{-1}]$（零因子なし）。$d+d^*$ の同変指数は $H^0+H^2=2$（自明表現 2 つ）。同様に北極・南極に局在させ、南極の類は極の入れ替え $\tau$（$SO(2)$ 同変な向きを逆にする等長）で北極の類に移り、さらに $SO(2)$ が可換なので回転のホモトピー $R_t$ で $\lambda^-\simeq\lambda$（同変に）とできて $2=2x_2$、よって $x_2=1$。
    **この 2・3 は Atiyah–Singer I の §… の方針**（出典の節番号は確認して \tQ 可）。シンボルの変形と三つ組の同一視は、指数定理2 の三つ組の関係（同型・ホモトピー・初等的）だけで書くこと。もし 2・3 の局在化の道筋が別の形の方が短く完全に書けるなら、主張（$x_1=x_2=1$）を変えずに道筋を変えてよい（integ_notes に理由を書く）。
  - C:cor:Gbott（担当 D が使う形）：$Q_k$ は $O(k)$ 不変で $\ind_{O(k)}Q_k=1$。$S^k$ 上の $Q_k$ のシンボル類は、$\R^k\subset S^k$ の上で $\lambda_{\C^k}$ の零延長と同変に等しい。
- 問題 4 問（★2）。例：$S^1$ の $d+d^*$ の同変指数（$\pm1$ の作用）、$SO(2)$ の指標の計算、$O(2)$ の正規形、$\beta$ と $P_f$ の類の比較、$\lambda^-$ と $\lambda$ の関係。

### 担当 D：§5〜§6（partD.tex、先頭 `\setcounter{section}{4}`）、solD.tex、back.tex
- **§5 Thom 同型との整合と $\inda=\indt$**：
  - D:lem:TV 実ベクトル束 $p:V\to X$（計量と計量接続つき、階数 $k$）について $T^*V\cong p_{T^*X}^*(V\otimes\C)$（$T^*X$ 上の複素ベクトル束 $\pi^*(V\otimes\C)$ の全空間として。接続で縦と横に分け、縦の $(v,w)\in V_x\oplus V_x^*\cong V_x\otimes\C$ を $v+iw$）。この同一視は接続・計量のとり方によらずホモトピー（$\Kc$ の写像としては一意）。$T^*V$ の複素構造・向きとの整合（指数定理1 §7.2 の規約と符号が合うこと）。
  - D:def:thomV Thom 写像 $\theta_V:\Kc(T^*X)\to\Kc(T^*V)$、$a\mapsto a\cdot\lambda_{\pi^*(V\otimes\C)}$（指数定理2 の積と $\lambda$。底 $T^*X$ は非コンパクトなので同型とは言わない。写像として定義だけ）。
  - D:thm:thomcomp（Thom 同型との整合。指数定理1 の公理 (C)）：$\ind_V(\theta_V(a))=\inda^X(a)$。証明：$Y:=S(V\oplus\R)=P\times_{O(k)}S^k$（$P$ は直交枠束）、$V\subset Y$（ファイバーごとの立体射影）、$b=b_k$（C:cor:Gbott）。B:thm:twistmult の $a\cdot b$ が $\theta_V(a)$ の零延長に等しいこと（D:lem:TV と B の分け方の比較）、B:cor:Gfree と C:cor:Gbott から。
  - D:def:indt 位相的指数：$X\subset\R^N$（Whitney、基礎1 定理 2.26）、法束 $\nu$、管状近傍 $U\cong\nu$、$\indt(a):=$ $\Kc(T^*\R^N)=\Kc(\C^N)=\Z\lambda_{\C^N}$（指数定理2 系 6.6）での $j_*\theta_\nu(a)$ の係数。
  - D:thm:main $\inda=\indt$（埋め込みごとに）。証明：$\ind_{\R^N}(\lambda_{\C^N})=1$（D:thm:thomcomp を $X=\mathrm{pt}$、$V=\R^N$ に、あるいは C:thm:bottn）、切除（A:cor:excision、$\R^N\subset S^N$）、D:thm:thomcomp。D:cor:indep $\indt$ は埋め込みによらない。
  - D:cor:axioms 指数定理1 の公理 (A)(B)(C) と、それをみたす準同型が一意なこと（指数定理1 §7.2 の「公理的な証明の筋」の完全版）。
- **§6 コホモロジー形と例**：
  - D:thm:coh $\inda(a)=(-1)^n\int_{T^*X}\ch(a)\,\pi^*\Td(T_\C X)$（$a\in\Kc(T^*X)$、$\ch=\ch_c$ は指数定理2 定理 7.10、$T^*X$ の向きは §7.2 の規約）。証明：指数定理1 §7.2 の (a)〜(d) を、指数定理2 定理 7.10・系 7.19・命題 7.20（【文献】部分は明記）と Todd 類の乗法性で厳密に。$\int_{\C^N}\ch(\lambda_{\C^N})=(-1)^N$、Thom 類の Chern 指標とファイバー積分、$c_1(\nu\otimes\C)=0$（有理係数）、$\Td(\nu\otimes\C)^{-1}=\Td(T_\C X)$（$T_\C X\oplus\nu\otimes\C$ 自明）、向きの分解 $\int_{\C^N}=\int_{T^*X}\circ\int_{\text{fiber}}$ の符号。
  - 例：D:ex:toeplitz（$S^1$ の Toeplitz：$\ind P_f=-\wind f$ を D:thm:coh で再確認。指数定理1 §7.3 と一致）、D:ex:euler（$d+d^*:\Omega^{\mathrm{ev}}\to\Omega^{\mathrm{odd}}$ の指数＝Euler 標数。D:thm:coh の右辺の計算は出典で可だが、左辺は Hodge で）、D:ex:odd（奇数次元の閉多様体の微分作用素の指数は 0：シンボルの対称性 $\sigma(x,-\xi)=(-1)^m\sigma(x,\xi)$ と $T^*X$ の対蹠写像の向き。Atiyah–Singer III の議論を $\inda$ の性質で完全に）、D:ex:dirac（指数定理1 定理 4.1 への接続：ファイバー積分で $\hat A$ が出ることは指数定理1 §7.2 の計算を参照し、主張の形を整える。ここは【文献】を残してよいが、どこが証明済みでどこが引用かを明記）、D:ex:RR（Riemann–Roch：$\bar\partial+\bar\partial^*$ の指数が $\int\Td\,\ch$。符号の確認）。
- 問題 5〜6 問（★2〜3）。例：$S^2$ の $d+d^*$ の指数を D:thm:coh で、$T^*X$ の向きの符号、$\R^N$ の Bott 類の指数、Toeplitz の再計算、奇数次元での消滅の例。
- **back.tex**：次に読む巻（指数定理5・6・7、一般化幾何でどこを使うか）、参考文献（Atiyah–Singer I（Ann. Math. 87, 1968）・III、Lawson–Michelsohn『Spin Geometry』第III章 §§8–13、Atiyah『K-theory』、Bröcker–tom Dieck、Higson–Roe『Analytic K-Homology』（本質的ノルム）、Hörmander III 第19章、Shubin、Palais 編『Seminar on the Atiyah–Singer Index Theorem』）、記号表、この巻で引用したもの（【文献】）の一覧。章番号に確信がなければ \tQ。

## 担当間の接続（ラベル）
- 他担当の結果は、まだ書かれていなくても上のラベル名で書いた主張を使ってよい。参照は「§3 の定理（ねじれ積の乗法性）」のように書き、`% REF-B: B:thm:twistmult` のコメントを付ける（統合時に \ref に直す）。自分の担当の新しいラベルは接頭辞 A:/B:/C:/D:、問題キーは A_/B_/C_/D_。
- 依存の向き：A ← B ← C ← D（C は B の同変な乗法性・切除、D は A・B・C を使う）。**担当 B・C・D は、使う他担当の主張を自分の integ_notes に「使った形」で書き写す**（統合時に主張の食い違いを見つけるため）。主張を少し変えたい場合は自分の担当範囲で補題として補い、integ_notes に書く。
- 追加マクロは担当ファイル冒頭で \providecommand し、統合時に pre_shisu04.tex に集約。既存マクロ（pre_shisu04.tex：\inda、\indt、\ext、\Kc、\Op、\jp、\dslash、\triv、\Mat、\supp、\wind、\sgn、\Coker、\Tr など）を優先して使う。

## 体裁・ビルド
- 作業ディレクトリ：/home/claude/hylt-math.github.io/_archive/course/shisu04/（正本）。プリアンブル pre_shisu04.tex（指数定理1〜3 と同じ設定）。ヘッダは「教材：指数定理」。
- 自分専用のビルド：`main_X.tex`（pre と自分のファイルだけを \input。担当 A は front も）を作り、`build_X/` で xelatex 2 回（`xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_X main_X.tex`）。エラー 0・Overfull 0・自分の範囲の未定義参照 0。メインの main.tex・build.sh は触らない（統合は統括が行う）。
- 問題：`\begin{probl}{★基本}{A_xx} ... \end{probl}`（★なしは `{基本}` や `{発展}`。指数定理3 の partA.tex と同じ書式）、解答 `\begin{soll}{A_xx} ... \end{soll}`。
- 検算：計算を含む命題・例・解答は Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で検算し、スクリプトを check_X.py に置く（本文にスクリプト名を書かない）。例：Toeplitz の指数の有限切り捨て、$\tilde D^*\tilde D$ の交差項（行列で）、$O(1)$・$SO(2)$ の指標、$\int\ch$ の数値、Todd 類の展開係数。
- 出典は書名と章まで。確信のない章番号は \tQ。定理番号を作らない。タグ \tC（文献）\tP（証明あり）\tQ（要確認）。
- git、_posts、assets には触れない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。作業メモ integ_notes_X.md に：ファイル一覧、節ごとのページ数・問題数（★）・図の数、他担当への参照（REF コメント）の一覧、使った他担当の主張（書き写し）、引用（【文献】）の一覧と使い場所、検算した項目、自信のない箇所。**利用上限に当たりそうなら、途中でも integ_notes を先に書いておく**。
