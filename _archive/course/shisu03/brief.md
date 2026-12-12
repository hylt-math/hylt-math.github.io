# 教材「指数定理 第3巻　擬微分作用素」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：指数定理」（全7巻、計画は ../PLAN_v3.md の末尾）の第3巻。1 Atiyah–Singer（熱核、公開済み）→ 2 K 理論と Bott 周期性（完成、../shisu02/）→ **3 擬微分作用素（この巻）** → 4 指数定理の K 理論による証明 → 5 族の指数定理 → 6 APS → 7 b 計算と非コンパクト。
- 前提：基礎1（多様体、ベクトル束 §7、計量）、基礎4（§2 トーラスと閉多様体の Sobolev 空間（整数 $s$）、§3 微分作用素と主シンボル、§4 楕円評価、§5 Fredholm 作用素（Atkinson の定理 5.7、指数の安定性 5.8、Toeplitz 作用素 5.11・5.12、系 5.14）、付録 A）。指数定理1・2 は例と展望でだけ使う（Dirac 作用素、$\Kc(T^*M)$ のシンボル類）。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja=基礎1、kiso-02/03/04-v2-ja、shisu-01-v1-1-ja=指数定理1）。PDF は /home/claude/hylt-math.github.io/assets/pdf/。指数定理2 のソースは ../shisu02/（PDF は ../shisu02/build/shisu02.pdf）。**参照する番号は必ず本文テキストで確認**して「基礎4 定理 5.8」「指数定理2 定理 6.x」のように書く（指数定理2 は \label の番号を PDF で確かめる）。
- 読者は森（元博士課程。一般化複素幾何を学んだが解析の基礎は復習中）。**証明はすべて完全な形で書く**（PLAN_v3.md 2026-12-05/06 の追記）。
- この巻の後に使う場所：
  - 指数定理4（K 理論による証明）：閉多様体上の古典的擬微分作用素 $\Psi^m_{\mathrm{cl}}(M;E,F)$、主シンボル $\sigma_m(A)\in\Cinf(S^*M;\Hom(\pi^*E,\pi^*F))$、量子化（任意の斉次シンボルを主シンボルにもつ作用素の存在）、楕円型の Fredholm 性、**指数が主シンボルのホモトピー類だけで決まること**、階数の引き下げ（0 階に帰着）、随伴・合成・直和での指数の振る舞い、作用素ノルムがシンボルの有限個のセミノルムで抑えられること（族への応用）。
  - 指数定理5（族）：パラメータに連続に依存するシンボルの族 → 作用素ノルムで連続な族。
  - 指数定理7（b 計算）：シンボル類 $S^m$、振動積分、Schwartz 核の特異台、漸近和、合成公式の証明の型。
  - したがって **主張を正確に、使いやすい形で**。とくに §5〜§7 の主張は指数定理4 がそのまま引用する。

## 「完全な証明」の基準
- 本文の定理・命題・補題は、この巻と前提の巻で証明済みの結果、および下の「引用してよいもの」だけから、省略なく証明する（「同様に」「標準的な議論で」で飛ばさない。積分の収束、微分と積分の交換、極限の交換、定数が何によるか、well-defined 性まで書く）。
- 引用してよいもの（【文献】タグ \tC と出典、どこで使うかを明記）：
  - Lebesgue 積分の基本（優収束定理、Fubini–Tonelli、積分記号下の微分、$L^p$ の完備性、$\Cinf_c(\R^n)$ が $L^2(\R^n)$ で稠密、Hölder・Minkowski）。出典：Folland『Real Analysis』第2・6・8章など（章番号に確信がなければ \tQ）。
  - 関数解析の基本（Hilbert 空間、Riesz の表現定理、有界作用素・随伴・コンパクト作用素の基本性質、一様有界性原理は使うなら引用）。Fredholm 作用素の事実は基礎4 §5 で証明済みのものを番号つきで引用する。
  - 多様体の基本（1 の分割など）は基礎1 を番号で引用。
  - 上記以外（Fourier 変換の反転公式と Plancherel、Schwartz 空間、緩増加超関数の必要な部分、Sobolev 空間 $H^s(\R^n)$（実数 $s$）、Peetre の不等式、Borel の補題、振動積分、合成・随伴の公式、$L^2$ 有界性、座標変換、パラメトリクス、Rellich の補題（台を固定した場合）など）は**すべて証明する**。
- 超関数の理論は最小限：$\Sch(\R^n)$ とその双対 $\Sch'(\R^n)$（連続線形汎関数、Fourier 変換と微分と掛け算を双対で定義）だけ。$\mathcal D'$ の一般論・Schwartz の核定理は使わない（Schwartz 核は、この巻で出てくる作用素については直接に積分核として与える）。
- 主張に要る仮定（$m\in\R$、閉多様体、適切台（properly supported）、コンパクト台、$x$ について一様な評価など）を毎回はっきり書く。

## 記号・規約（最初から守る。担当間で共通）
- $D_j=-i\partial_j$、$D^\alpha=D_1^{\alpha_1}\cdots D_n^{\alpha_n}$、$\partial^\alpha$。微分作用素 $\sum_{|\alpha|\le k}a_\alpha(x)D^\alpha$ の全シンボルは $\sum a_\alpha(x)\xi^\alpha$、主シンボルは $\sum_{|\alpha|=k}a_\alpha(x)\xi^\alpha$（基礎4 定義 3.3 と同じ。$\sigma(\partial_j)=i\xi_j$）。
- $\jp\xi:=(1+|\xi|^2)^{1/2}$（マクロ \jp{\xi}）。$\dslash\xi:=(2\pi)^{-n}\dd\xi$（マクロ \dslash）。
- Fourier 変換 $\hat u(\xi)=\mathcal Fu(\xi)=\int e^{-ix\cdot\xi}u(x)\,\dd x$、反転 $u(x)=\int e^{ix\cdot\xi}\hat u(\xi)\,\dslash\xi$、Plancherel $\|u\|_{L^2}^2=\int|\hat u|^2\dslash\xi$。$\widehat{D^\alpha u}=\xi^\alpha\hat u$。
- Sobolev：$H^s(\R^n)=\{u\in\Sch':\jp\xi^s\hat u\in L^2\}$、$\|u\|_s^2=\int\jp\xi^{2s}|\hat u|^2\dslash\xi$。基礎4 のトーラス上の $H^s(T^n)$（Fourier 係数）と閉多様体上の $H^s(M;E)$（整数 $s$、基礎4 §2.6）と**同じ空間・同値なノルム**になることを §5 で示す。
- シンボル類：$S^m=S^m(\R^n\times\R^n)$（Hörmander の $S^m_{1,0}$、$x$ について一様）：$a\in\Cinf(\R^n\times\R^n)$ で、すべての $\alpha,\beta$ について $|\partial_x^\beta\partial_\xi^\alpha a(x,\xi)|\le C_{\alpha\beta}\jp\xi^{m-|\alpha|}$。セミノルム $|a|^{(m)}_{k}:=\max_{|\alpha|+|\beta|\le k}\sup\jp\xi^{-m+|\alpha|}|\partial_x^\beta\partial_\xi^\alpha a|$。$S^{-\infty}=\bigcap_mS^m$。行列値（$\Mat_{N'\times N}(\C)$ 値）も同じ。
- 量子化（左量子化）：$\Op(a)u(x)=\int e^{ix\cdot\xi}a(x,\xi)\hat u(\xi)\,\dslash\xi$。$\Psi^m(\R^n):=\{\Op(a):a\in S^m\}$。振幅（amplitude）$a(x,y,\xi)$ の作用素 $\iint e^{i(x-y)\cdot\xi}a(x,y,\xi)u(y)\,\dd y\,\dslash\xi$ も扱う（振動積分として）。
- 合成のシンボル $a\#b$、随伴のシンボル $a^*$：漸近展開 $a\#b\sim\sum_\alpha\frac1{\alpha!}\partial_\xi^\alpha a\,D_x^\alpha b$、$a^*\sim\sum_\alpha\frac1{\alpha!}\partial_\xi^\alpha D_x^\alpha\bar a^{\mathsf T}$（$D_x=-i\partial_x$。符号と係数を担当 B が確定し、微分作用素の場合に Leibniz 則と一致することを確かめる）。
- 漸近和：$a\sim\sum_ja_j$（$a_j\in S^{m_j}$、$m_j\searrow-\infty$）とは、すべての $N$ で $a-\sum_{j<N}a_j\in S^{m_N}$。
- 古典的（polyhomogeneous）シンボル：$a\sim\sum_{j\ge0}a_{m-j}$、$a_{m-j}$ は $|\xi|\ge1$ で $\xi$ について $m-j$ 次斉次。$S^m_{\mathrm{cl}}$。主シンボル $\sigma_m(A)$ は斉次部分 $a_m$ を $T^*M\setminus0$（あるいは $S^*M$）上の関数とみたもの。
- 多様体：$M$ は**閉多様体**（コンパクト・境界なし）、$E,F$ は Hermite 計量つきの滑らかな複素ベクトル束、$M$ には滑らかな正の密度（Riemann 計量の体積）を固定。$\Psi^m(M;E,F)$、$\Psi^m_{\mathrm{cl}}(M;E,F)$、平滑化作用素 $\Psi^{-\infty}(M;E,F)$（核が $\Cinf(M\times M;F\boxtimes E^*)$）。余接束 $\pi:T^*M\to M$、球面束 $S^*M$。
- 楕円型：$a\in S^m$ が楕円型 $\iff$ ある $C,R$ で $|\xi|\ge R$ のとき $a(x,\xi)$ が可逆で $|a(x,\xi)^{-1}|\le C\jp\xi^{-m}$。古典的なら $\sigma_m(A)(x,\xi)$ が $\xi\ne0$ で可逆なことと同値。
- 指数：$\ind A=\dim\Ker A-\dim\Coker A$（基礎4 §5 の記法 \ind）。
- 演算子名は \operatorname（\Op、\supp、\singsupp、\ind、\Ker、\Coker、\tr、\End、\Hom、\id）。$\Sch$ はマクロ \Sch（$\mathcal S$）。
- 添字・図の規則：../vol01_v2/typo_brief.md の「添字の規則」「図・見た目の規則」を全部守る。指数定理1・2 の点検記録（../shisu01/typo_2.md の §0〜§1、../shisu02/typo_1.md・typo_2.md）の指摘を先回りして防ぐ（作業メモ・スクリプト名・担当名・REF を本文に書かない、文中の式の不自然な分割を避ける、記号の衝突を避ける、全角/半角、見出しの孤立、`\S\ref` でなく `§\ref`）。

## 分量の基準
- 全体 100〜130 ページ（証明の完全さを優先。冗長にはしない）。問題は全体で **14〜17 問、★必須 6〜7 問**（`\begin{probl}{★基本}{A_xx}`）。全問に途中式つきの解答。図は必要なところだけ（1 節 1 枚が目安：巻の地図、シンボル類の領域 $|\xi|\ge R$ と斉次性、局所化と座標の図、パラメトリクスの構成の流れなど）。
- 各節の末尾に「つまずきやすい点」と「問題」（指数定理2 と同じ節末の体裁）。冒頭（front.tex）に「この巻で分かるようになること」（3〜5 項目）、「前提と読み方」（巻と節の番号）、「最短で読むなら」（小節単位）、★問題の番号一覧（\ref）、目次、規約表（\label{A:tab:conv}）。

## 構成（全7節）と担当

### 担当 A：front.tex、§1〜§2（partA.tex、先頭 `\setcounter{section}{0}`）、solA.tex
- **§1 動機と地図**（短い、4〜6 頁）：基礎4 §4 で楕円正則性を「係数の凍結」と付録 A の評価で示したが、逆作用素（パラメトリクス）は微分作用素にならない（例：$\Delta+1$ の逆は Fourier 乗数 $\jp\xi^{-2}$）。シンボルの代数（合成 ≈ シンボルの積）で逆を作るのが擬微分作用素。$S^1$ の Szegő 射影 $\Pi_+$（$\hat u(k)$ を $k\ge0$ に制限）が 0 階の擬微分作用素で、Toeplitz 作用素 $T_f=\Pi_+f\Pi_+$ も擬微分作用素の言葉で書けること（基礎4 §5.4 との接続。証明は §7）。指数は主シンボルのホモトピー類で決まる（基礎4 系 5.14 を擬微分作用素に広げる）→ 指数定理4 で $\Kc(T^*M)$ の元とみる。巻の地図（図 1 枚）、指数定理4・5・7 で使う形。
- **§2 $\R^n$ 上の Fourier 解析と Sobolev 空間**：
  - A:def:schwartz Schwartz 空間 $\Sch(\R^n)$ とセミノルム、位相（セミノルムによる収束）、$\Cinf_c$ の稠密性、掛け算・微分で閉じる。
  - A:thm:fourier Fourier 変換は $\Sch\to\Sch$ の連続な全単射で反転公式（Gauss 関数の計算を含めて証明）、A:thm:plancherel Plancherel と $L^2$ への拡張（ユニタリ）。畳み込みとの関係。
  - A:def:tempered $\Sch'$（連続線形汎関数）、微分・掛け算（多項式増大の滑らかな関数）・Fourier 変換を双対で定義、$L^p\subset\Sch'$、$\delta$ と定数の Fourier 変換（例）。必要最小限。
  - A:def:sobolev $H^s(\R^n)$（実数 $s$）、Hilbert 空間、$\Sch$ が稠密、$D^\alpha:H^s\to H^{s-|\alpha|}$、A:lem:peetre Peetre の不等式 $\jp{\xi+\eta}^s\le2^{|s|}\jp\xi^s\jp\eta^{|s|}$、A:prop:multsob $\Sch$ の関数（あるいは $\Cinf_b$）の掛け算は $H^s\to H^s$ 有界（$s\in\R$、Peetre を使って）、A:prop:dualsob $H^{-s}$ は $H^s$ の双対（$L^2$ ペアリング）、A:thm:sobemb Sobolev の埋め込み $s>k+n/2\Rightarrow H^s\subset C^k_b$、A:thm:rellich Rellich：$K$ コンパクト、$s>t$ なら $\{u\in H^s:\supp u\subset K\}\to H^t$ はコンパクト（証明は Fourier 側で $\jp\xi$ の大小に分ける。Arzelà–Ascoli を使うなら引用でなく初等的に、または切り捨て作用素のノルム極限で）、A:prop:interp 補間の不等式 $\|u\|_t\le\|u\|_r^{\theta}\|u\|_s^{1-\theta}$。
  - A:prop:fourierseries 参考：基礎4 のトーラス上の Fourier 係数との関係（周期関数の $\R^n$ での切り落とし）は §5 で使うので主張を明確に（担当 C が使う形：$\chi\in\Cinf_c((-\pi,\pi)^n)$ について $\|\chi u\|_{H^s(\R^n)}$ と $\|\chi u\|_{H^s(T^n)}$ の同値）。
- §1〜§2 の問題 4〜5 問（★2）。例：Gauss 関数の Fourier 変換、Heaviside／符号関数の Fourier 変換の主値（簡単な形で）、$\delta\in H^s\iff s<-n/2$、Peetre の不等式の最良性、Rellich が台を固定しないと成り立たない例。

### 担当 B：§3〜§4（partB.tex、先頭 `\setcounter{section}{2}`）、solB.tex
- **§3 シンボルと振動積分**：
  - B:def:symbol $S^m$ とセミノルム、例（$\jp\xi^m$、多項式シンボル＝微分作用素、$\chi(\xi)$ の斉次関数）、B:lem:symbolalg 積・微分で閉じる、$S^m\subset S^{m'}$（$m\le m'$）、$a\in S^m$ と $|\xi|\ge1$ で斉次な関数。
  - B:prop:borel 漸近和の存在（Borel の補題の形：切り捨て関数 $1-\chi(\xi/t_j)$ で）と一意性（$S^{-\infty}$ を法として）。B:lem:asymptest 漸近展開の判定法（剰余の評価と各階の評価から）。
  - B:def:op $\Op(a):\Sch\to\Sch$ 連続（証明）、$\Op(a)$ の $\Sch'\to\Sch'$ への拡張（形式的随伴を使って双対で。随伴が擬微分作用素になることは §4 で示すので、ここでは振幅の形で直接 $\Sch\to\Sch$ を示して双対をとる、など循環しない順で）。
  - B:def:osc 振動積分：$\iint e^{-iy\cdot\eta}a(y,\eta)\,\dd y\,\dslash\eta$（$a$ は $(y,\eta)$ について $|\partial_y^\beta\partial_\eta^\alpha a|\le C\jp y^{l}\jp\eta^{m}$ 型）を、$\chi(\varepsilon y,\varepsilon\eta)$ を掛けた極限で定義し、部分積分作用素 $L=\jp y^{-2}(1+y\cdot D_\eta)$ などで well-defined 性・切り捨て関数によらないこと・微分と極限の交換・Fubini を証明（Kumano-go『擬微分作用素』、Abels『Pseudodifferential and Singular Integral Operators』第3章の方針、Shubin『Pseudodifferential Operators and Spectral Theory』§1 も可）。
  - B:thm:amplitude 振幅 $a(x,y,\xi)$（$|\partial^\gamma_x\partial^\delta_y\partial^\alpha_\xi a|\le C\jp{x-y}^{l}\jp\xi^{m-|\alpha|}$ 型、あるいは $x,y$ について有界な $S^m$ 型）の作用素は $\Op(p)$、$p(x,\xi)=\text{Os-}\iint e^{-iy\cdot\eta}a(x,x+y,\xi+\eta)\,\dd y\,\dslash\eta\sim\sum_\alpha\frac1{\alpha!}\partial_\xi^\alpha D_y^\alpha a(x,y,\xi)|_{y=x}$、$p\in S^m$。**これが合成・随伴・座標変換の共通の道具**なので、剰余項の評価まで完全に。
  - B:prop:kernel Schwartz 核：$\Op(a)u(x)=\int K(x,y)u(y)\,\dd y$ と書くと、$K$ は対角線の外で滑らか、$|\partial^\gamma_x\partial^\delta_y K(x,y)|\le C_N|x-y|^{-N}$（$|x-y|\ge1$）など。$a\in S^{-\infty}$ なら $K$ は滑らかで急減少。擬局所性 $\singsupp\Op(a)u\subset\singsupp u$（$u\in\Sch'$ のうち必要な範囲、または $\Cinf$ 性だけの主張でよい：$u$ が開集合 $U$ で滑らかなら $\Op(a)u$ も $U$ で滑らか）。
- **§4 記号計算と有界性**：
  - B:thm:comp 合成：$a\in S^{m_1}$、$b\in S^{m_2}$ なら $\Op(a)\Op(b)=\Op(a\#b)$、$a\#b\in S^{m_1+m_2}$、$a\#b\sim\sum_\alpha\frac1{\alpha!}\partial_\xi^\alpha a\,D_x^\alpha b$。主シンボルは積。交換子 $[\Op(a),\Op(b)]\in\Psi^{m_1+m_2-1}$。
  - B:thm:adj 形式的随伴：$(\Op(a)u,v)_{L^2}=(u,\Op(a^*)v)_{L^2}$、$a^*\sim\sum\frac1{\alpha!}\partial_\xi^\alpha D_x^\alpha a^\dagger$（$a^\dagger$ は共役転置）。
  - B:thm:L2 $L^2$ 有界性（Calderón–Vaillancourt の $S^0_{1,0}$ 版）：$a\in S^0$ なら $\Op(a):L^2\to L^2$ 有界で、$\|\Op(a)\|\le C\,|a|^{(0)}_{k}$（$k=k(n)$ は具体的に。定数とセミノルムの依存を明示する。指数定理5 で使う）。証明は (i) $m<-n$ で核の評価と Schur の判定法、(ii) $S^{-k}$ から $S^{-k/2}$ へ $\Op(a)^*\Op(a)$ で下げる帰納、(iii) $S^0$ は Hörmander の平方根の方法 $M^2-|a|^2=|b|^2$、$b\in S^0$。各段の定数を追う。
  - B:cor:Hs $a\in S^m$ なら $\Op(a):H^{s}\to H^{s-m}$ 有界（すべての $s$）、ノルムは $|a|^{(m)}_{k(s,m,n)}$ で抑えられる。$a\in S^{-\infty}$ なら $H^s\to H^t$ すべて有界。
  - B:prop:elliptic-param（$\R^n$ 版の準備。担当 D が使う）$a\in S^m$ が楕円型なら $b\in S^{-m}$ で $b\#a-1,\ a\#b-1\in S^{-\infty}$（漸近和で構成）。
  - B:prop:garding（任意）Gårding の不等式（弱い形）：$\Re a\ge c\jp\xi^{m}$（$|\xi|$ 大）なら $\Re(\Op(a)u,u)\ge c'\|u\|^2_{m/2}-C\|u\|^2_{m/2-1/2}$。指数定理6 で使う可能性があるので、余裕があれば。
- §3〜§4 の問題 4〜5 問（★2）。例：$\jp\xi^m\#\jp\xi^{-m}$ の計算、微分作用素どうしの合成公式が Leibniz 則と一致すること、$a\in S^0$ で $\Op(a)$ の $L^2$ ノルムが $\sup|a|$ より大きくなる例（あるいは $\limsup$ の評価）、交換子 $[\Op(a),x_j]$ のシンボル。

### 担当 C：§5（partC.tex、先頭 `\setcounter{section}{4}`）、solC.tex
- **§5 座標変換と多様体上の擬微分作用素**：
  - C:thm:coord 座標変換：$\kappa:U\to V$（$\R^n$ の開集合の微分同相）、$a\in S^m$ で $x$ について台が $U$ のコンパクト集合 $K$ に入り、$\chi\in\Cinf_c(U)$ を $K$ の近くで 1 とすると、$\kappa_*(\Op(a)\chi)=\Op(b)+R$（$R\in\Psi^{-\infty}$）、$b(\kappa(x),\eta)\sim\sum_\alpha\frac1{\alpha!}\partial_\xi^\alpha a(x,{}^t\kappa'(x)\eta)\,D_y^\alpha e^{i\rho_x(y)\cdot\eta}|_{y=x}$（Kuranishi の方法：$\kappa(x)-\kappa(y)=\Phi(x,y)(x-y)$ で位相を書き換え、B:thm:amplitude を使う）。主シンボルは $a(x,{}^t\kappa'(x)\eta)$、すなわち余接束上の関数として不変。$S^m_{\mathrm{cl}}$ も保たれる。
  - C:def:psidoM 閉多様体 $M$ 上の $\Psi^m(M;E,F)$：$A:\Cinf(M;E)\to\Cinf(M;F)$ 線形で、(i) 台が交わらない $\varphi,\psi\in\Cinf(M)$ について $\varphi A\psi$ は平滑化作用素（滑らかな核）、(ii) 座標近傍と自明化のもとで $\varphi A\psi$ は $\Op(a)$（$a\in S^m$ 行列値、$x$ についてコンパクト台）＋平滑化。C:thm:coord により座標によらない。C:prop:psidoMalg 合成・随伴（$M$ の密度と $E,F$ の計量に関して）で閉じる、微分作用素は $\Psi^k$ に入る。古典的なものを $\Psi^m_{\mathrm{cl}}$。
  - C:def:prsymb 主シンボル：$\sigma_m:\Psi^m_{\mathrm{cl}}(M;E,F)\to S^{(m)}(T^*M\setminus0;\Hom(\pi^*E,\pi^*F))$（$m$ 次斉次の滑らかな切断）で、C:thm:symbexact 完全列 $0\to\Psi^{m-1}_{\mathrm{cl}}\to\Psi^m_{\mathrm{cl}}\xrightarrow{\sigma_m}S^{(m)}\to0$（全射＝量子化：1 の分割で局所に $\Op$ を貼る）。$\sigma_{m_1+m_2}(AB)=\sigma_{m_1}(A)\sigma_{m_2}(B)$、$\sigma_m(A^*)=\sigma_m(A)^*$。微分作用素では基礎4 定義 3.3 の主シンボルと一致（$|\xi|\ge1$ での斉次部分）。基礎4 命題 3.4 の振動の公式の擬微分作用素版（$e^{-it\phi}A(e^{it\phi}u)(x_0)=t^m\sigma_m(A)(x_0,\dd\phi)u(x_0)+O(t^{m-1})$）も証明すると座標不変性が見やすい（任意だが推奨）。
  - C:def:sobM $H^s(M;E)$（実数 $s$）：1 の分割と局所座標で定義、座標・自明化・分割のとり方によらない（C:thm:coord と B:cor:Hs、A:prop:multsob を使う）。**整数 $s$ では基礎4 §2.6 の $H^s(M;E)$ と同じ空間・同値なノルム**（基礎4 は $T^n$ に埋め込む定義なので、A:prop:fourierseries 系の比較で示す）。C:thm:sobM 性質：$\Cinf$ が稠密、$H^{-s}$ は双対、$s>t$ で $H^s\hookrightarrow H^t$ はコンパクト（Rellich、A:thm:rellich から）、Sobolev の埋め込み。
  - C:thm:bddM $A\in\Psi^m(M;E,F)$ は $H^s\to H^{s-m}$ 有界、平滑化作用素は $H^s\to H^t$ 有界かつコンパクト（$s,t$ 任意）、$A\in\Psi^m$（$m<0$）は $H^s\to H^s$ コンパクト。作用素ノルムは局所シンボルの有限個のセミノルムで抑えられる（C:prop:normdep：シンボルが連続なパラメータに依存すれば作用素ノルムで連続）。
  - C:prop:kernelM $\Psi^{-\infty}(M;E,F)$ は滑らかな核をもつ作用素全体と一致（両方向。$\Psi^m$ の作用素の核は対角線の外で滑らか）。
- 問題 3〜4 問（★1〜2）。例：$S^1$ 上で $\Op$ の座標変換を具体的に、$\Psi^m_{\mathrm{cl}}$ の主シンボルが座標によらないことの確認、$\sigma$ の完全列の具体例、$H^s(S^1)$ と Fourier 係数。

### 担当 D：§6〜§7（partD.tex、先頭 `\setcounter{section}{5}`）、solD.tex、back.tex
- **§6 楕円性・パラメトリクス・Fredholm 性**：
  - D:def:ellM 楕円型（$\Psi^m_{\mathrm{cl}}$ では $\sigma_m(A)$ が $T^*M\setminus0$ で可逆）。D:thm:param パラメトリクス：$A\in\Psi^m_{(\mathrm{cl})}(M;E,F)$ が楕円型なら $B\in\Psi^{-m}_{(\mathrm{cl})}(M;F,E)$ で $AB-I\in\Psi^{-\infty}$、$BA-I\in\Psi^{-\infty}$（局所の B:prop:elliptic-param を 1 の分割で貼る。左右のパラメトリクスの一致）。
  - D:cor:reg 楕円正則性 $Au\in H^{s-m}\Rightarrow u\in H^s$（$u\in H^t$ のどれかに入れば）、楕円評価 $\|u\|_s\le C(\|Au\|_{s-m}+\|u\|_{t})$。基礎4 §4・付録 A の結果を（微分作用素の場合に）別証明で再現していることを注意。
  - D:thm:fred $A:H^s\to H^{s-m}$ は Fredholm（基礎4 定理 5.7 Atkinson）、$\Ker A\subset\Cinf$ で $s$ によらない、$\Coker A\cong\Ker A^*$（$A^*$ も楕円型）、したがって $\ind A=\dim\Ker A-\dim\Ker A^*$ は $s$ によらない。
  - D:prop:indprop 指数の性質：$\ind A^*=-\ind A$、$\ind(AB)=\ind A+\ind B$、直和、$A-A'\in\Psi^{m-1}$（あるいは $\sigma_m$ が等しい）なら指数は等しい、平滑化作用素を足しても不変。
- **§7 指数とシンボル**：
  - D:thm:htpy ホモトピー不変性：$\sigma_t$（$t\in[0,1]$）が $m$ 次斉次の楕円型シンボルの連続な族（$S^*M$ 上で一様連続）なら $\ind$ は一定。証明：量子化を連続に選び（C:thm:symbexact の構成がシンボルについて線形・連続であることを使う）、C:prop:normdep で作用素ノルムの連続性、基礎4 定理 5.8 の安定性。0 階に帰着してから示すと楽（下）。
  - D:prop:orderred 階数の引き下げ：楕円型で可逆な $\Lambda_s\in\Psi^s_{\mathrm{cl}}(M;E,E)$（$\sigma_s(\Lambda_s)=|\xi|^s\cdot\id$、自己随伴、正、$\ind=0$。例えば $\Op$ で量子化した $\jp\xi^{s/2}$ を $Q$ として $Q^*Q+$ 平滑化の調整、あるいは Laplacian の関数を使わない構成）。$\ind A=\ind(A\Lambda_{-m})$。結論 D:cor:indsym：楕円型 $A\in\Psi^m_{\mathrm{cl}}(M;E,F)$ の指数は、$S^*M$ 上の可逆な切断 $\sigma_m(A)|_{S^*M}\in\Cinf(S^*M;\mathrm{Iso}(\pi^*E,\pi^*F))$ の（可逆性を保つ）ホモトピー類だけで決まる。連続なシンボルへの拡張（連続な可逆切断は滑らかなもので近似でき、近いものはホモトピック）→ $\ind:\{$連続な可逆切断のホモトピー類$\}\to\Z$ が定まる。指数定理4 がこれを $\Kc(T^*M)$ 上の準同型に延ばすことを予告（$[\pi^*E,\pi^*F,\sigma]$、指数定理2 の三つ組。ここでは主張だけ、K 理論の議論は指数定理4）。
  - D:ex:toeplitz $S^1$ 上の例：Szegő 射影 $\Pi_+\in\Psi^0_{\mathrm{cl}}(S^1)$（シンボルは $\xi>0$ で 1、$\xi<0$ で 0 の斉次関数）、$f\in\Cinf(S^1;\C^\times)$ に対し $P_f=\Pi_+f\Pi_++(1-\Pi_+)$ は楕円型で主シンボルは $\xi>0$ で $f$、$\xi<0$ で 1。$\ind P_f=\ind T_f=-\wind f$（基礎4 定理 5.12）。$S^*S^1=S^1\sqcup S^1$ 上のシンボルのホモトピー類（回転数）と指数の対応を例として示す。
  - D:ex:dirac 例：指数定理1 の Dirac 型作用素、$\bar\partial+\bar\partial^*$、符号数作用素の主シンボル（$c(\xi)$ の形）。0 階化 $D\Lambda_{-1}$ のシンボル $c(\xi)/|\xi|$。
  - （任意）D:prop:compactop $\Psi^{0}_{\mathrm{cl}}$ の作用素の本質的ノルム $\le\sup_{S^*M}|\sigma_0|$（指数定理4 で使うなら）。余裕がなければ主張と注意だけにせず省く。
- 問題 4〜5 問（★2）。例：$S^1$ 上の $\Pi_+f\Pi_++(1-\Pi_+)$ の指数、楕円正則性の具体例、$\ind$ が低階項によらないことの確認、$T^2$ 上の作用素 $D_1+iD_2$ と $\jp\xi$ による 0 階化、指数 0 にならない 0 階の例。
- **back.tex**：次に読む巻（指数定理4・5・7、一般化幾何でどこを使うか）、参考文献（Hörmander『The Analysis of Linear Partial Differential Operators III』第18章、Shubin『Pseudodifferential Operators and Spectral Theory』第I章、Taylor『Pseudodifferential Operators』／『PDE II』第7章、Grigis–Sjöstrand『Microlocal Analysis for Differential Operators』、Abels『Pseudodifferential and Singular Integral Operators』、Kumano-go『Pseudo-Differential Operators』、Lawson–Michelsohn『Spin Geometry』第III章 §3、Folland『Real Analysis』『Introduction to Partial Differential Equations』、Atiyah–Singer I（Ann. Math. 1968））、記号表、この巻で引用したもの（【文献】）の一覧。章番号に確信がなければ \tQ。

## 担当間の接続（ラベル）
- 他担当の結果は、まだ書かれていなくても上のラベル名で書いた主張を使ってよい。参照は「§4 の定理（合成）」のように書き、`% REF-B: B:thm:comp` のコメントを付ける（統合時に \ref に直す）。自分の担当の新しいラベルは接頭辞 A:/B:/C:/D:、問題キーは A_/B_/C_/D_。
- 担当 C・D は、作業開始時に先行担当のファイルが（あれば）読んで記号と主張を合わせる（全部を読み通さず、grep で該当の定理と規約を拾う）。主張を少し変えたい場合は自分の担当範囲で補題として補い、integ_notes に書く。
- 追加マクロは担当ファイル冒頭で \providecommand し、統合時に pre_shisu03.tex に集約。既存マクロ（pre_shisu03.tex 末尾：\dslash、\jp、\Op、\Sch、\supp、\singsupp、\Mat、\triv、\Kc）を優先して使う。

## 体裁・ビルド
- 作業ディレクトリ：/home/claude/hylt-math.github.io/_archive/course/shisu03/（正本）。プリアンブル pre_shisu03.tex（指数定理1・2 と同じ設定）。ヘッダは「教材：指数定理」。
- 自分専用のビルド：`main_X.tex`（pre と自分のファイルだけを \input。担当 A は front も）を作り、`build_X/` で xelatex 2 回（`xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_X main_X.tex`）。エラー 0・Overfull 0・自分の範囲の未定義参照 0。メインの main.tex・build.sh は触らない（統合は統括が行う）。
- 問題：`\begin{probl}{★基本}{A_xx} ... \end{probl}`（★なしは `{基本}` や `{発展}`、指数定理2 の partA.tex を見て同じ書式で）、解答 `\begin{soll}{A_xx} ... \end{soll}`。
- 検算：計算を含む命題・例・解答は Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で検算し、スクリプトを check_X.py に置く（本文にスクリプト名を書かない）。例：Fourier 変換の数値確認、合成公式の漸近展開の係数（多項式シンボルで厳密に）、座標変換の公式、Toeplitz の指数の数値（有限切り捨て）。
- 出典は書名と章まで。確信のない章番号は \tQ。定理番号を作らない。タグ \tC（文献）\tP（証明あり）\tQ（要確認）。
- git、_posts、assets には触れない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。作業メモ integ_notes_X.md に：ファイル一覧、節ごとのページ数・問題数（★）・図の数、他担当への参照（REF コメント）の一覧、引用（【文献】）の一覧と使い場所、検算した項目、自信のない箇所。**利用上限に当たりそうなら、途中でも integ_notes を先に書いておく**（前の巻で、上限で止まった担当の記録が残らなかった）。
