# 教材「指数定理 第5巻　族の指数定理」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：指数定理」（全7巻、計画は ../PLAN_v3.md）の第5巻。1 熱核による証明（公開済み）→ 2 K 理論と Bott 周期性 → 3 擬微分作用素 → 4 K 理論による証明（12/15 公開）→ **5 族の指数定理** → 6 APS → 7 b 計算。
- この巻の目標：パラメータ空間 $B$ 上の楕円型作用素の族について、次を前提の巻から**完全に証明する**。
  1. 指数束 $\Ind(P)\in K(B)$ の定義（核の次元が跳んでも well-defined）とホモトピー不変性。
  2. 族の解析的指数 $\inda:K(T^*_vZ)\to K(B)$（$Z\to B$ はファイバー束、$T_vZ$ は縦接束）と、位相的指数 $\indt$、Atiyah–Singer IV の族の指数定理 $\inda=\indt$（第4巻の証明を $B$ 上に延ばす）。
  3. コホモロジー形 $\ch\Ind(P)=(-1)^n\int_{Z/B}\ch[\sigma_P]\,\pi^*\Td(T_vZ\otimes\C)$ と、その系としての Grothendieck–Riemann–Roch（de Rham 形、射影 $Z=B\times X$ と正則な族の場合）。
  4. 超接続と Bismut の局所族指数定理：Dirac 型作用素の族の Bismut 超接続 $\mathbb B_t$ について、$\ch(\mathbb B_t)$ は $\ch\Ind$ を代表する閉形式で、$t\to0$ の極限が $\int_{Z/B}\hat A(T_vZ)\ch(E/S)$（第1巻の Getzler の再スケーリングの族版）、核が一定階数なら $t\to\infty$ の極限が $\ch(\Ker D)$、両者の差は超越形式 $\int\tilde\eta$ の微分。
- 前提：基礎1・3・4、指数定理1（熱核・Clifford 加群・Getzler：§3・§5・§6）、指数定理2（K 理論、Thom 同型 定理 6.5、Bott 周期性 系 4.36、$\ch$ §7）、指数定理3（擬微分作用素）、指数定理4（解析的指数・切除・乗法性・位相的指数）。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja=基礎1、kiso-02/03/04-v2-ja、shisu-01-v1-1-ja=指数定理1、shisu-02-v1-ja、shisu-03-v1-ja、**shisu-04-v1-ja=指数定理4**）。ソースは ../shisu01〜../shisu04。
- 読者は森（元博士課程）。**証明はすべて完全な形で書く**。
- この巻の後に使う場所：指数定理6（APS）の η 不変量と超越形式、一般化幾何5（twisted K 理論）の指数束。

## 「完全な証明」の基準
- 本文の主張は、この巻と前提の巻で証明済みの結果と、下の「引用してよいもの」だけから、省略なく証明する。「パラメータについても同様」で済ませず、連続性・滑らかさのパラメータ依存は毎回確かめる。
- 引用してよいもの（\tC と出典、使う場所を明記）：Banach 空間値の連続関数・滑らかな関数の基本（一様収束、微分と積分の交換）；Kuiper の定理は**使わない**（指数束は有限次元の安定化で定義する）；第4巻で \tC にしたもの（Haar 測度・表現論の基本、Kobayashi–Nomizu の随伴束）；ファイバーにそった積分（fiber integration）の基本性質（Stokes、射影公式）は基礎2・3 にあればその番号、なければ Bott–Tu §6 を \tC。
- それ以外（指数束、族の $\mathcal A$、族の切除・乗法性、族の Thom 同型との整合、$\inda=\indt$、Chern 指標の公式、超接続の Chern 指標の閉性と超越公式、族の熱核の存在とパラメータの滑らかさ、Bismut の局所指数定理）はすべて証明する。

## 記号・規約
- $B$：コンパクト Hausdorff 空間（§2〜§4）、§5 以降は閉多様体。$\pi:Z\to B$：閉多様体 $X$（$n=\dim X$）をファイバーとする局所自明なファイバー束（構造群は $\mathrm{Diff}(X)$ の連続族、§5 以降は滑らかな束）。$Z_b:=\pi^{-1}(b)$。$T_vZ:=\Ker\dd\pi$、$T^*_vZ$ はその双対。
- 族 $P=(P_b)_{b\in B}$：各 $P_b\in\Psi^m_{\mathrm{cl}}(Z_b;E_0,E_1)$ で、局所自明化で連続な族（定義は §2 で与える）。
- 指数束 $\Ind P\in K(B)$（マクロ \Ind）。族の解析的指数 $\inda^{Z/B}$、位相的指数 $\indt^{Z/B}$。第4巻の \inda・\indt をそのまま使う。
- K 理論・Chern 指標・Todd 類・$\hat A$ の規約は指数定理1・2 に合わせる（$\int_\C\ch\beta=-1$、$T^*X$ の向きは $x+i\xi$）。ファイバー積分 $\int_{Z/B}$ の向きの規約は §5 冒頭で固定し、$B=\mathrm{pt}$ で第4巻 §6 の公式に戻ることを確かめる。
- 超接続：Quillen の規約。$\ch(\mathbb A):=\mathrm{str}\exp(-\mathbb A^2)$ に $(2\pi i)^{-k/2}$ の正規化（偶数次 $k$ 成分）をかける $\varphi$ を使い、第1巻の $\ch$（$\exp(\frac{i}{2\pi}F)$ 型）と一致させる。この一致を §6 の最初の命題で確かめる。
- 演算子名は \operatorname。添字・図の規則は ../vol01_v2/typo_brief.md。第4巻の点検で直した記号（切り落とし関数は $\ell=\min(|\xi|,1)$、部分群は $G'$、手順の見出しは \emph{第 N 段：…。}）にそろえる。

## 分量の基準
- 全体 130〜150 ページ。問題は全体で 18〜20 問、★必須 8 問。全問に途中式つきの解答。図は必要なところだけ（指数束の安定化、族の埋め込み、$t\to0$ と $t\to\infty$ の図式）。
- 各節の末尾に「つまずきやすい点」と「問題」。front.tex に「この巻で分かるようになること」「前提と読み方」「最短で読むなら」「★問題の一覧」。

## 構成（全7節）と担当

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex
- **§1 主定理と地図**（5〜7 頁）：族の指数定理を K 理論形（A:thm:main）、コホモロジー形（A:thm:maincoh）、局所形（A:thm:bismut）で述べ、証明の地図。動機の例：$S^1$ 上の $\dd/\dd\theta+$ 定数の族（スペクトル流）、トーラスの Dolbeault の族（Poincaré 束、$\Ind=-[\mathcal P]$ 型の計算は §5 の問題に回す）、Toeplitz 作用素の族（$f_b:S^1\to\C^\times$、$B=S^1$ 上の $\Ind$ と回転数の族）。
- **§2 Fredholm 作用素の族と指数束**：
  - A:lem:stab（安定化）：$H_0,H_1$ を Hilbert 空間、$T:B\to\mathrm{Fred}(H_0,H_1)$ を作用素ノルムで連続とする（$B$ はコンパクト）。有限次元部分空間 $W\subset H_1$ で、すべての $b$ で $\operatorname{im}T_b+W=H_1$ となるものがある。$T_b^{-1}(W)$ は $B$ 上のベクトル束。
  - A:def:Ind 指数束 $\Ind T:=[T^{-1}(W)]-[B\times W]\in K(B)$。$W$ のとり方によらない（$W\subset W'$ の比較）。
  - A:prop:Ind 基本性質：(a) ホモトピー不変、(b) 引き戻し、(c) 直和・合成（$\Ind(ST)=\Ind S+\Ind T$）、(d) コンパクト摂動で不変、(e) $\dim\Ker T_b$ が一定なら $\Ind T=[\Ker T]-[\Coker T]$（$\Ker T$ が束になること）、(f) $B=\mathrm{pt}$ で通常の指数。
  - A:def:family 族の擬微分作用素：局所自明化 $\pi^{-1}(U)\cong U\times X$ で、$P_b$ が $X$ 上の作用素の族として、全シンボルのセミノルムについて $b$ に連続（第3巻のシンボル類のセミノルム）。主シンボルは $S^*_vZ$ 上の連続な切断。
  - A:prop:famL2 族の $L^2$ と Sobolev：局所自明化と 1 の分割で $\mathcal H^s:=\bigsqcup_bH^s(Z_b;E)$ を Hilbert 束（局所自明）として扱う。族の作用素 $P_b:H^s\to H^{s-m}$ は自明化で作用素ノルムで連続。第4巻 §2 の $\mathcal A$ を族に延ばす：族の $\mathcal A(Z/B)$（連続族の作用素ノルム閉包）、主シンボル写像の族版、族の本質的ノルムの公式（第4巻 A:thm:essnorm を $b$ ごとに使い、$\sup_b$ をとる）。
  - A:thm:famind 楕円型の族は Fredholm 作用素の連続族で、$\Ind P\in K(B)$ は主シンボル類 $[\sigma_P]\in K(T^*_vZ)$（$K_c$、$B$ コンパクトなので $T^*_vZ$ の 1 点コンパクト化に対する相対 K 群）だけで決まる。族の解析的指数 $\inda^{Z/B}:K(T^*_vZ)\to K(B)$ は well-defined な $K(B)$ 加群準同型。
  - 問題（5 問、★2）：安定化の具体例、$S^1$ 上の $\dd/\dd\theta+a$（$a\in\R$ の族）のスペクトル流と $\Ind$、Toeplitz の族、合成公式、$K(B)$ 加群性。

### 担当 B：§3〜§4（partB.tex）、solB.tex
- **§3 族の切除と乗法性**：第4巻 §2 の切除（A:thm:excision）と §3 の乗法性（B:thm:mult、B:thm:twistmult）を $B$ 上の族に延ばす。開埋め込み $U\subset Z$（$B$ 上のファイバーごとの開部分束）について $\inda^{Z/B}\circ j_*$ が $Z$ によらない。積：$Z\to B$ と $F$ をファイバーとする $Y\to Z$（構造群コンパクト Lie）でのねじれ積の乗法性。第4巻の証明のどこにパラメータが入るかを一つずつ確かめる（安定化の部分空間を $B$ 上一様にとる）。
- **§4 位相的指数と Atiyah–Singer IV**：
  - B:lem:embed $Z$ は $B\times\R^N$ にファイバーを保って埋め込める（$B$ コンパクト、局所自明化と 1 の分割。$B$ が位相空間のときの連続族としての埋め込み）。縦法束 $\nu$。
  - 族の Thom 同型（指数定理2 定理 6.5 を $B$ 上の束 $\nu_\C\to T^*_vZ$ に使う）と、第4巻 §5 の $T^*V\cong\pi^*(V\otimes\C)$ の族版。
  - B:def:indt 位相的指数 $\indt^{Z/B}:K(T^*_vZ)\to K(T^*_v(B\times\R^N))=K(B\times\C^N)\cong K(B)$（Bott 周期性 指数定理2 系 4.36 と系 6.6）。埋め込みによらないこと。
  - B:thm:main 族の指数定理 $\inda^{Z/B}=\indt^{Z/B}$。証明：第4巻の Thom 同型との整合（D:thm:thomcomp）の族版と、$B\times\R^N$ 上の規格化（Bott 類の族は $B$ に依らない作用素で、$\Ind$ は $1\in K(B)$。乗法性と $K(B)$ 加群性）。
  - 問題（5 問、★2）。

### 担当 C：§5（partC.tex）、solC.tex
- **§5 Chern 指標と Grothendieck–Riemann–Roch**：
  - ファイバー積分 $\int_{Z/B}$（滑らかな束、向きつきとは限らないので $T^*_vZ$ の向きで積分する規約）、射影公式、Stokes。
  - C:thm:coh $\ch\Ind P=(-1)^n\int_{T^*_vZ/B}\ch_c[\sigma_P]\,\pi^*\Td(T_vZ\otimes\C)$（$H^{\mathrm{ev}}(B;\Q)$ で）。証明は第4巻 D:thm:coh と同じ道（$\inda=\indt$ と Thom 同型の Chern 指標の公式 指数定理2 命題 7.20）を $B$ 上で。$\ch:K(B)\to H^{\mathrm{ev}}(B;\Q)$ の自然性。
  - C:cor:dirac Dirac 型の族：$\ch\Ind D=\int_{Z/B}\hat A(T_vZ)\ch(E/S)$（$T_vZ$ にスピンでなくても Clifford 加群の形）。
  - C:thm:GRR Grothendieck–Riemann–Roch（de Rham 形）：$Z\to B$ がコンパクト複素多様体の正則な族で $V\to Z$ が正則束、$H^q(Z_b;V)$ の次元が一定なら、$\ch(\sum(-1)^q[R^q\pi_*V])=\int_{Z/B}\ch(V)\Td(T_vZ)$。$\bar\partial+\bar\partial^*$ の族の $\Ind$ と Hodge 理論（基礎4 系 6.4 の族版：調和形式の束）で。
  - 例：トーラスの族（Poincaré 束）、$\CP^1$ 束。
  - 問題（4 問、★2）。

### 担当 D：§6〜§7（partD.tex）、solD.tex、back.tex
- **§6 超接続と族の熱核**：
  - Quillen の超接続 $\mathbb A$（$\Z/2$ 次数つき束 $E\to B$ 上）、$\ch(\mathbb A)$ は閉形式で類は $\mathbb A$ によらない（超越公式 $\frac{\dd}{\dd t}\ch(\mathbb A_t)=-\dd\,\varphi\,\mathrm{str}(\dot{\mathbb A}_te^{-\mathbb A_t^2})$）。有限次元での $\ch(\mathbb A)=\ch E^+-\ch E^-$。
  - 無限次元への延長：ファイバーの $L^2$ 切断の束 $\mathcal E\to B$（滑らかな Fréchet 束として扱う範囲を限定）、Bismut 超接続 $\mathbb B_t=\sqrt tD+\nabla^{\mathcal E,u}-\frac{c(T)}{4\sqrt t}$（$T$ は水平分布の曲率）。$\mathbb B_t^2$ はファイバー方向に一般化 Laplace 型で、係数は $\Lambda T^*B$ に値をとる。族の熱核 $e^{-\mathbb B_t^2}$ の存在と、$b$ についての滑らかさ（指数定理1 §5 の構成（命題 5.18 の Duhamel、定理 5.20・5.23・5.24）を $\Lambda T^*B$ 係数・パラメータつきで繰り返す。係数がべき零なので Volterra 級数が有限で止まることを使う）。
  - D:thm:transg $\ch(\mathbb B_t)$ は閉形式で、類は $t$ によらない。超越形式 $\tilde\eta_t:=\varphi\,\mathrm{str}(\frac{\dd\mathbb B_t}{\dd t}e^{-\mathbb B_t^2})$。
- **§7 Bismut の局所族指数定理**：
  - D:thm:tzero $t\to0$ で $\ch(\mathbb B_t)\to\int_{Z/B}\hat A(T_vZ)\ch(E/S)$（形式として、$B$ 上一様に）。証明は指数定理1 §6 の Getzler の再スケーリング（定義 6.4・6.9、命題 6.11・6.12、定理 6.13・6.14・6.16）を、$\Lambda T^*B$ の次数も再スケーリングに入れて（$\dd b$ に重み 1）繰り返す。Bismut 超接続の 2 乗の Lichnerowicz 型公式（指数定理1 定理 3.22 の族版）を先に証明する。
  - D:thm:tinf $\dim\Ker D_b$ が一定なら $t\to\infty$ で $\ch(\mathbb B_t)\to\ch(\Ker D,\nabla^{\Ker})$（射影接続）。スペクトルギャップと熱核の評価。
  - D:cor:local 局所族指数定理：$\ch(\Ker D)-\int_{Z/B}\hat A\ch(E/S)=-\dd\int_0^\infty\tilde\eta_t\,\dd t$（収束の証明つき）。C:cor:dirac と一致すること（核が一定階数の場合のコホモロジーでの確認）。
  - 問題（4〜5 問、★2）。back.tex：参考文献（Atiyah–Singer IV、Bismut 1986、Berline–Getzler–Vergne 第9・10章、Freed の解説）と前提の巻の番号一覧。

## 担当間の接続
- A は §2 の族の $\mathcal A$、指数束、族の解析的指数のラベルを integ_notes_A.md に書き出す。B・C はそれを使う。D は §5 の C:cor:dirac と §2 の A:prop:Ind(e) を使う。
- 第4巻・第1巻の番号は ref テキストで確かめてから引く。

## 体裁・ビルド
- 第4巻と同じ（pre_course.tex、pre_shisu05.tex、main.tex、build.sh、problem 環境 probl/soll、\kisoprobtotal）。出力 build/shisu05.pdf。エラー 0・Overfull 0・未定義参照 0。
