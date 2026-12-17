# 教材「指数定理 第7巻　b 計算と非コンパクト多様体の指数」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：指数定理」（全7巻、計画は ../PLAN_v3.md）の最終巻。1 熱核 → 2 K 理論 → 3 擬微分作用素 → 4 K 理論による証明 → 5 族 → 6 APS 指数定理（12/17 公開）→ **7 b 計算と非コンパクト多様体の指数**。
- PLAN_v3 の記述：「Melrose の b 計算、Mellin 変換、指数根、重みつき空間での Fredholm 性と指数の跳び、統合論文の指数予想の舞台。前提：3・6。一般化幾何4 の前提。」
- 読者は森（元博士課程）。**本文の主張はすべて完全な形で証明する**（PLAN_v3 追記 2026-12-06）。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja=基礎1、kiso-02/03/04-v2-ja、shisu-01-v1-1-ja、shisu-02〜06）。ソースは ../shisu01〜../shisu06。**引く番号は必ず ref テキストで確かめる。**
- 統合論文：../../2026-11-22/paper_cond_ja/（sec10.tex の §「指数予想」、予想 conj:index (I1)〜(I4)、sec01・sec12 にも言及）。§7 で予想を正確に紹介する（主張は必ず【予想】と明記し、論文の文言と一致させる）。

## この巻の方針（どこまで証明するか）
Melrose の b 計算（b 二重空間への爆発、小さい計算・完全な計算、多斉次な核）を全部構成するのは一巻を超える。この巻では次の方法をとる。
- **主定理はすべて、Mellin 変換と「円柱端での平行移動不変な模型の逆」と貼り合わせのパラメトリクス（Lockhart–McOwen・Melrose の方法）で完全に証明する。** 内部の楕円型理論は基礎4・指数定理3 の閉多様体の結果を引く。
- Melrose の b 二重空間・b 擬微分作用素の代数は、§4 末の「概観」で\tC として述べるだけにし、本文の証明には使わない（使わないことを明記）。
- 扱う作用素：境界つきコンパクト多様体 $X$（境界 $Y$、境界定義関数 $x$）上の **b 楕円型 b 微分作用素** $P\in\mathrm{Diff}^m_b(X;E,F)$。境界の近くで $P=I(P)+xQ$（$I(P)$ は $x\partial_x$ と $Y$ 方向の作用素の多項式で $x$ によらない、$Q\in\mathrm{Diff}^m_b$）。一般の b 微分作用素はこの形に書けること（指標作用素の定義）を §2 で示す。

## 主定理（この巻で証明する）
1. **指標族と b スペクトル**：$I(P,\lambda)$（Mellin 変換で $x\partial_x\mapsto i\lambda$ などの規約は A が決める）は $Y$ 上の楕円型の正則な族で、$\mathrm{spec}_b(P)=\{\lambda: I(P,\lambda)\text{ 可逆でない}\}$ は離散、各水平帯 $|\Im\lambda|<C$ に有限個、逆は有限階の極をもつ有理型（解析的 Fredholm 理論。証明する）。大きい $|\Re\lambda|$ での可逆性は**パラメータつきの楕円評価**（Agmon の方法：$Y\times S^1$ 上の楕円評価に帰着）で示す。
2. **Fredholm 性（B:thm:fred）**：$P:x^\alpha H^{k+m}_b\to x^\alpha H^k_b$ は、$\alpha$ が指標根の虚部の集合（符号は規約による）に入らないとき、かつそのときに限り Fredholm（必要性も Weyl 列で証明）。核は $\alpha$ と $k$ によらず滑らか（内部）で境界で減衰。
3. **漸近展開（C:thm:asym）**：$Pu=f$、$u\in x^\alpha H^\infty_b$、$f\in x^\beta H^\infty_b$（$\beta>\alpha$）なら $u=\sum x^{i\lambda}(\log x)^k a_{\lambda,k}(y)+x^\beta H^\infty_b$ の形（和は指標根で帯 $\alpha<\cdot<\beta$ に入るもの、有限和）。Mellin 変換の積分路を動かして留数で証明する。
4. **相対指数定理（C:thm:relind）**：$\alpha<\beta$ がともに指標根の位置でないとき $\mathrm{ind}_\alpha P-\mathrm{ind}_\beta P=\sum_{\lambda}\dim\mathcal F(P,\lambda)$（$\mathcal F(P,\lambda)$ は $\lambda$ での形式解（$x^{i\lambda}(\log x)^k$ 型）の空間、または $I(P,\cdot)^{-1}$ の留数の階数で定義）。和は帯に入る指標根全体。
5. **Dirac 型での b 指数定理（D:thm:bAPS）**：完全な b 計量（境界の近くで $\frac{\dd x^2}{x^2}+g_Y$。$t=-\log x$ で円柱端）の Dirac 型作用素では、指標根は $A$ の固有値で決まり、小さい $\epsilon>0$ について $\mathrm{ind}_{\epsilon}D^+=\mathrm{ind}\,D^+_{\mathrm{APS}}$（指数定理6 の APS 指数。指数定理6 定理 B:thm:L2 と結ぶ）、$\mathrm{ind}_{-\epsilon}-\mathrm{ind}_{\epsilon}=h$。したがって $\mathrm{ind}_{\pm\epsilon}$ を $\int\Ahat\ch-\frac{\eta\pm h}{2}$ で表す。b 跡と Melrose の b 指数定理の証明の概観は\tC。
6. **複素 b 幾何の例（§7）**：滑らかな因子 $D\subset X$（複素多様体）の対数接束 $T_X(-\log D)$ と、実の向きつき爆発による b 多様体（境界は $D$ の円周束）。局所模型 $\nabla z^k=(k-r)z^k\,\dd z/z$ の指標根、穴あき円板とコンパクト Riemann 面（点つき）での対数 $\bar\partial$ の重みつき Fredholm 性と、相対指数定理による指数の跳び（重み・留数と Riemann–Roch）。最後に統合論文の指数予想 (I1)〜(I4) を正確に紹介し、この巻の結果が何を与え何が足りないか（角・高い余次元、複素 Lie 亜代数、次数つき版）を整理する（主張は\tK/【予想】）。

## 記号・規約（A が §2 冒頭で確定し integ_notes_A.md に書く）
- $X$：$n$ 次元コンパクト多様体（境界 $Y=\partial X$、閉、連結とは限らない）。境界定義関数 $x\ge0$、$Y=\{x=0\}$、$\dd x\ne0$ on $Y$。襟 $[0,1)_x\times Y$。$t=-\log x\in(0,\infty]$ で円柱端の座標（指数定理6 の $u$ との関係：指数定理6 では襟 $[0,1)_u$ で $u$ は内向き、円柱端 $Z_-=(-\infty,0]_u\times Y$。対応を表で示す）。
- b ベクトル場 $\mathcal V_b$（境界に接するベクトル場）、b 接束 ${}^bTX$（局所枠 $x\partial_x,\partial_{y_j}$）、b 余接束、b 密度 $\frac{\dd x}{x}\dd y$、b 計量（完全な b 計量 $\frac{\dd x^2}{x^2}+g_Y$）、b 微分作用素 $\mathrm{Diff}^m_b$、b 主シンボル、b 楕円性。
- b Sobolev 空間 $H^k_b$（$\mathcal V_b$ で $k$ 回微分して b 密度で $L^2$）、重みつき $x^\alpha H^k_b$。円柱では $e^{-\alpha t}H^k(\text{円柱})$ と一致することを示す。
- Mellin 変換 $\mathcal M u(\lambda)=\int_0^\infty x^{-i\lambda}u(x)\frac{\dd x}{x}$（規約は A が固定。Fourier 変換 $t=-\log x$ との対応、Plancherel、Paley–Wiener は §3 で証明）。
- 指標作用素 $I(P)$、指標族 $I(P,\lambda)$、b スペクトル $\mathrm{spec}_b(P)$、指標根。重み $\alpha$ が「許される」条件 $\alpha\notin-\Im\,\mathrm{spec}_b(P)$（符号は規約から決める）。
- マクロ：pre_shisu07.tex に必要なものを各担当が \providecommand で足し、統合で集める（\Diffb、\Vb、\bT、\Mel、\specb、\ind 等）。演算子名は \operatorname。体裁は第6巻と同じ（\emph{第 N 段：…。}、写像の文中の式は `{}` で括る、問題の小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}）。

## 分量の基準
- 全体 100〜120 ページ。問題は全体で 20〜24 問、★必須 8〜10 問。全問に途中式つきの解答。図は必要なところだけ（b 多様体と円柱端、Mellin 平面の指標根と積分路の移動、重みと指数の跳び、実爆発）。
- 各節の末尾に「つまずきやすい点」と「問題」。front.tex に「この巻で分かるようになること」「前提と読み方」「最短で読むなら」「★問題の一覧」「規約の表」。

## 構成（全7節）と担当
執筆は A→B→C→D の順に一人ずつ。各担当は integ_notes_X.md にラベル・確かめた前の巻の番号・設計判断を書き、後の担当はそれを読んでから書く。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 28 頁、問題 6 問・★2）
- **§1 主題と地図**：
  - 最も簡単な例から：半直線 $[0,\infty)_t$（または $(0,1]_x$）上の $\partial_t+a$、$\R_t$ 上の $\partial_t+a$ を重み $e^{\alpha t}$ の $L^2$ で：$\alpha=-a$ で Fredholm でなく、それを越えると指数が 1 跳ぶ（具体的に核・余核を計算）。円柱 $\R\times Y$ の $\partial_t+A$（指数定理6 の円柱の例と結ぶ）。$x=e^{-t}$ で $x\partial_x$。Euler 作用素と Mellin 変換。
  - なぜ b 計算か：境界の近くで退化する作用素（$x\partial_x$）の典型例（円錐・円柱端・対数極をもつ複素構造）。統合論文の指数予想の動機（対数接束）を一段落で紹介（詳細は §7）。
  - 主定理の主張（Fredholm 性、漸近展開、相対指数定理、Dirac 型での b 指数定理）と証明の地図（§2〜§6 の依存の図）。
- **§2 b 幾何と b 微分作用素**：
  - 境界定義関数、襟、b ベクトル場 $\mathcal V_b$ が Lie 代数で $C^\infty(X)$ 加群として局所自由であること、b 接束 ${}^bTX$ と錨写像 ${}^bTX\to TX$、b 余接束、b 密度・b 計量（完全な b 計量と、$t=-\log x$ で円柱端計量になること）。境界定義関数の取り替えでの変化。
  - b 微分作用素 $\mathrm{Diff}^m_b(X;E,F)$、b 主シンボル（${}^bT^*X$ 上）、b 楕円性。例：b 計量の Laplacian、Dirac 型作用素、$x\partial_x$ を含む作用素、円錐計量の Laplacian の $x^2$ 倍。
  - 指標作用素 $I(P)$：$P$ の係数を $Y$ に制限して $x$ によらない作用素を $[0,\infty)_x\times Y$（または ${}^+N Y$）上に作る。well-defined 性（境界定義関数・襟の取り方を変えたときの変化：$I(P)$ は $x\mapsto cx$ の拡大で不変、$P-I(P)\in x\mathrm{Diff}^m_b$ 近くで）。$I(PQ)=I(P)I(Q)$。指標族 $I(P,\lambda)$：$I(P)(x^{i\lambda}v)=x^{i\lambda}I(P,\lambda)v$（規約は A が決める）。
  - 例の指標族と指標根：Dirac 型（$I(D^+,\lambda)=\sigma(i\lambda+A)$ の類で、指標根は $A$ の固有値の $i$ 倍）、b Laplacian（$\lambda^2+\Delta_Y$ 型）、穴あき円板の $\bar\partial$（$z\partial_z$、$x=|z|$）と留数つきの接続（§7 の予告）。
  - 問題（6 問、★2）：例の指標族、境界定義関数の取り替え、円柱との対応、半直線の重みつき指数の計算など。

### 担当 B：§3〜§4（partB.tex）、solB.tex（約 30 頁、問題 6 問・★3）
- **§3 Mellin 変換と重みつき b Sobolev 空間**：
  - Mellin 変換：$t=-\log x$ で Fourier 変換に帰着し、Plancherel（重みつき：$x^\alpha L^2_b$ は直線 $\Im\lambda=-\alpha$（規約次第）上の $L^2$ に移る）、Paley–Wiener 型（台が $x\le1$ なら半平面で正則、など。使う形だけ証明。指数定理3 §2 の Fourier 解析を引く）。$Y$ 方向は $A$ や $\Delta_Y$ の固有展開（指数定理6 §2 の結果）または $L^2(Y)$ 値の関数として扱う。
  - b Sobolev 空間 $H^k_b(X;E)$、$x^\alpha H^k_b$：定義、襟での Mellin・固有展開による同値なノルム、円柱の $e^{-\alpha t}H^k$ との一致、双対（$x^\alpha L^2_b$ と $x^{-\alpha}L^2_b$ の対）、$\mathrm{Diff}^m_b$ の有界性、**コンパクト埋め込み**：$\alpha'>\alpha$、$k'>k$ なら $x^{\alpha'}H^{k'}_b\hookrightarrow x^\alpha H^k_b$ はコンパクト（Rellich を内部と端の減衰で）。
- **§4 Fredholm 性**：
  - 指標族の性質：$I(P,\lambda)$ は $\lambda$ について整型な $Y$ 上の楕円型作用素の族、パラメータつきの楕円評価 $\|v\|_{H^m(Y)}+|\lambda|^m\|v\|\le C\|I(P,\lambda)v\|$（$|\Re\lambda|$ 大、$|\Im\lambda|$ 有界）を Agmon の方法で証明。解析的 Fredholm 理論（\tC でもよいが、有限次元への帰着で証明できるなら証明）で $I(P,\lambda)^{-1}$ は有理型、極は有限階、$\mathrm{spec}_b$ は各帯で有限。
  - 模型：$[0,\infty)_x\times Y$（両側無限の円柱 $\R_t\times Y$ の方が扱いやすければそちら）上の $I(P)$ の逆を、直線 $\Im\lambda=$ 一定 上の Mellin 逆変換 $I(P,\lambda)^{-1}$ で作り、$x^\alpha H^k_b\to x^\alpha H^{k+m}_b$ で有界なことを示す（パラメータつき評価から）。
  - 内部パラメトリクス（指数定理3 §6 または基礎4 の閉多様体の結果を、$X$ の二重などに埋めて使う。指数定理6 §3 の方法を参照してよい）と模型の逆の貼り合わせ。誤差 $=$（コンパクト）$+$（$xQ$ 由来で、重みを 1 上げ微分を失わない項）であることを示し、§3 のコンパクト埋め込みで Fredholm 性。
  - B:thm:fred（Fredholm 性：十分性と必要性）、B:prop:reg（b 楕円正則性：$Pu\in x^\alpha H^k_b$、$u\in x^\alpha H^{-N}_b$ なら $u\in x^\alpha H^{k+m}_b$）、B:cor:const（指数は許される区間の中で $\alpha$ によらず、$k$ によらない）。随伴：$P^*$ と双対で余核を $x^{-\alpha}$ 側の核と同定。
  - Melrose の b 計算の概観（\tC、証明には使わない）：b 二重空間、小さい計算、指標族・正規作用素、完全な計算と多斉次核。この巻の方法との関係。
  - 問題（6 問、★3）。

### 担当 C：§5（partC.tex）、solC.tex（約 22 頁、問題 5 問・★2）
- **§5 漸近展開と相対指数定理**：
  - C:thm:asym（漸近展開）：Mellin 変換の積分路を指標根を越えて動かし、留数から $x^{i\lambda}(\log x)^k$ 項が出ることを証明。極の位数と対数の次数、係数が滑らかなこと。$P$ が完全に $I(P)$ でない（$xQ$ がある）場合は反復で（$\beta-\alpha$ が 1 を越えるときの扱いまで）。
  - 形式解の空間 $\mathcal F(P,\lambda)$ の定義と、$I(P,\cdot)^{-1}$ の主部（Laurent 係数）との関係。$\dim\mathcal F(P,\lambda)$ の計算（単純な極で核が半単純なら $\dim\Ker I(P,\lambda)$）。
  - C:thm:relind（相対指数定理）：$\alpha<\beta$ について $\mathrm{ind}_\alpha-\mathrm{ind}_\beta=\sum\dim\mathcal F(P,\lambda)$。証明：一つの指標根を越える場合に帰着し、$\Ker_\alpha/\Ker_\beta$ と余核側を漸近展開の主係数への写像と Green の公式（境界対）で比べる。
  - 例：円柱の $\partial_t+A$（跳びは固有空間の次元）、b Laplacian（$\lambda=\pm i\sqrt\mu$ の対と $\lambda=0$ での $\log$ 項、跳び 2 など）、$\Delta_Y$ の核と $\log x$ 項。
  - 問題（5 問、★2）。

### 担当 D：§6〜§7（partD.tex）、solD.tex、back.tex（約 30 頁、問題 6 問・★2〜3）
- **§6 Dirac 型作用素と b 指数定理**：
  - 完全な b 計量の上の Dirac 型作用素は、$t=-\log x$ で指数定理6 の円柱端の作用素そのもの（向き・$\sigma$・$A$ の対応を、指数定理6 の規約表（表 A:tab:conv）と照らして明示）。指標根と $A$ の固有値の対応、$\mathcal F$ の次元（$A$ の固有空間の次元）。
  - D:thm:bAPS：$0<\epsilon<$（$A$ の 0 でない固有値の最小の絶対値）について、$\mathrm{ind}_\epsilon D^+=\mathrm{ind}\,D^+_{\mathrm{APS}}$、$\mathrm{ind}_{-\epsilon}D^+=\mathrm{ind}\,D^+_{\mathrm{APS}}+h$（または指数定理6 の $h_\infty$ を使った形）。証明は指数定理6 の定理（B:thm:L2 など、番号を ref で確かめる）と §5 の相対指数定理・漸近展開から。系として $\mathrm{ind}_{\pm\epsilon}D^+=\int_X\Ahat\ch(E/S)-\frac{\eta_A(0)\pm h}{2}$（符号は確かめる）、$L^2$ 指数（重み 0 は許されない場合がある：$h>0$ のとき）の扱い。
  - 重みを大きく動かしたときの指数（相対指数定理で $A$ の固有値を数える）と、スペクトル流との関係（指数定理6 §6・§7 と整合することを確かめる）。
  - Melrose の b 跡と b 指数定理の証明の概観（\tC、証明には使わない）。
- **§7 対数接束と複素 b 幾何、指数予想の舞台**：
  - 複素多様体 $X$ と滑らかな因子 $D$、対数接束 $T_X(-\log D)$（局所枠 $z_1\partial_{z_1},\partial_{z_2},\dots$）。実の向きつき爆発 $[X;D]$ は境界 $\partial=$（$D$ の法円周束）をもつ多様体で、$T_X(-\log D)$ の実部が b 接束（の部分）と対応することを示す（$z=re^{i\theta}$、$z\partial_z=\frac12(r\partial_r-i\partial_\theta)$）。
  - 局所模型：穴あき円板の上の留数 $r$ の対数接続 $\nabla=\dd+r\frac{\dd z}{z}$ をもつ直線束と $\bar\partial$（または $\nabla^{0,1}$ と $\nabla^{1,0}$ の組）の b 作用素としての指標族と指標根（$\nabla z^k=(k-r)z^k\frac{\dd z}{z}$ が指標根 $k=r$ の現れ方）。コンパクト Riemann 面 $\Sigma$ と有限個の点で、重みつきの $\bar\partial$ の指数を Riemann–Roch と相対指数定理で計算し、重みを動かしたときの指数の跳びを確かめる（すべて証明。Riemann–Roch は基礎2・3 の番号を引く）。
  - 統合論文の指数予想（paper_cond_ja/sec10.tex の予想 conj:index (I1)〜(I4)）を、論文の記号と文言に忠実に紹介する（【予想】と明記）。この巻で証明した結果との対応（(I1) の Fredholm 性の判定は、滑らかな $D$ で係数が実の場合・Dirac 型や $\bar\partial$ 型の局所模型ではこの巻の B:thm:fred で何が言えるか、(I3) の壁越えと相対指数定理の関係、角（$D$ の交点）や複素 Lie 亜代数で足りないもの）を整理する。論文に書かれていない主張を新たに「証明済み」とは書かない。
  - 問題（§6・§7 で 6 問、★2〜3）。
- back.tex：参考文献（Melrose *The Atiyah–Patodi–Singer Index Theorem*、Lockhart–McOwen、Mazzeo、Schulze、Grieser の b 計算の入門、APS I、Gualtieri–Li など統合論文が引くもの）と前提の巻の番号一覧。

## 担当間の接続
- A は §2 の規約（Mellin の符号、指標族の定義、重みの符号）を integ_notes_A.md に書き出す。B・C・D はそれに従う。**Mellin 変換と重みの符号は全巻を通して一つに固定し、規約表に書く。**
- B の B:thm:fred・B:prop:reg・コンパクト埋め込みを C・D が使う。C の C:thm:asym・C:thm:relind を D が使う。
- 前の巻の番号は ref テキストで確かめてから引く。後の担当のラベルへの参照は `% REF` コメントつきで文章で書き、統合で直す。

## 体裁・ビルド
- 第6巻と同じ（pre_course.tex、pre_shisu07.tex、probl/soll、\kisoprobtotal）。各担当は main_X.tex（front と自分までの part、自分までの sol）で build_X/ にビルドする（build.sh を cp して出力先を変える）。最終は main.tex で build/shisu07.pdf。エラー 0・Overfull 0・未定義参照 0。
- 各担当は計算を Python（numpy・sympy があれば sympy、なければ fractions）で検算し、check_X.py に残す。
