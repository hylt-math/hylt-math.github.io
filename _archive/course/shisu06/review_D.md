# 査読 R-D の記録（partD5・solD・partD7・solD7・back）

## 範囲と方法
- review_brief.md、brief.md、integ_notes_A〜D.md を読み、partD5.tex（486 行）・partD7.tex（314 行）・solD.tex・solD7.tex・back.tex を一行ずつ検査した。
- 引いている他担当のラベルの主張を grep で確認：A:def:product、A:lem:cconst、A:prop:bdryop(c)(e)、A:thm:spec(c)、A:prop:sobY(c)、A:prop:sign(a)〜(d)、A:prop:halfcyl(b)(c)、A:def:hatX、A:lem:weak、A:rem:twoend、A:ex:dbar・cigar・cyl、B:def:double・B:lem:double、B:prop:Delta(a)〜(e)、B:cor:MS、B:prop:adj(d)、B:thm:reg、B:thm:fred(c)、B:thm:L2(a)(b)(d)、B:prop:deform、C:rem:data(a)、C:thm:BF(a)、C:cor:etareg、C:def:family、C:def:sf、C:prop:varloc（証明の第 1・2 段）、C:thm:sf、C:ex:S1sf、問 C_erfc。いずれも使い方は主張の範囲内。
- 前の巻の番号を /home/claude/ref で確認：指数定理1 定義 2.9、命題 3.16、3.20(b)(c)、定義 3.21、定理 3.22、命題 3.25(c)、3.27(c)(d)、命題 4.2(b)、補題 5.3(b)、5.15、定理 5.23、5.24、5.25、定理 6.1(c)；基礎1 定理 4.22、5.5、定義 5.22、定理 5.24（【文献】）、命題 6.8；基礎2 定理 6.2；基礎4 命題 2.2、定理 4.15、系 6.4。すべて主張と一致。
- 循環の確認：§5 の $t\to0$ の比較で使う C:cor:etareg・C:thm:BF は §4 の内容で、主定理を使っていない（主定理を使うのは §6 の C:prop:varloc だけで、§5 はそれを使わない）。半直線の一意性（命題 D:prop:halfline(e)）は証明に使わず、$e^{-t\Delta_i}$ との比較は Duhamel（固有展開で定義した半群）で行っている。循環なし。
- 検算 rv_D.py（numpy・math のみ）：補題 D:lem:W(a)(b)(d)、Robin 核の熱方程式と境界条件 $\partial_up^\kappa=\kappa p^\kappa$、$|m|\le4G_t$、$\sqrt{2\pi/e}\le2$、跡 $\int_0^\infty d_\lambda=-\frac12\sgn\lambda\,\erfc(|\lambda|\sqrt t)$（$\lambda=0$ で $-\frac12$）、D:lem:etaerfc の置換積分、$S^1$ で $\sum\sgn\erfc\to1-2a$、円柱の核・余核の数え上げ（$a_0\lessgtr a_1$、整数端点）、円板の例の両辺（$-\lfloor b\rfloor$）。ALL OK。
- ビルド（rvD_build、main.tex 全体）：errors 0、Overfull 0、未定義参照 0、multiply 0、103 頁。

## 重点項目の確認結果（問題なし）
- 半直線の熱核：方程式（補題 D:lem:W(b) と $\partial_t(e^{\kappa^2t}W)=\partial_s^2(e^{\kappa^2t}W)$）、境界条件、初期条件（Fourier と Schur 評価、Robin 項は作用素ノルム $\kappa\sqrt{\pi t}$）、一意性（エネルギー法、Robin の境界項 $-2\kappa|w(0)|^2\le0$）。$\kappa=|\lambda|\ge0$ になることを B:prop:Delta(a) の条件から確認。
- 跡：$\lambda\ge0$ で $\Delta_1$ Dirichlet・$\Delta_2$ Robin（$\lambda=0$ で Neumann）、$\lambda<0$ で逆。$-\frac12\sum\sgn\erfc-\frac h2$ の符号・定数とも正しい。$P_{>0}$ で $+\frac h2$ になり B:thm:fred(c) と整合。
- 二重の Clifford 加群（D:lem:dblcliff）：継ぎ目での $\tilde c(\partial_u)$、$\tilde c(v)$ の 4 通りを手で再計算し一致。向きの議論も正しい。襟の上で局所指数密度が $0$（D:lem:kM(d)）。
- 貼り合わせ：切り落とし関数の台の距離 $\frac18$、$\tilde u$ の 1-Lipschitz 性、$Q_tf\in\operatorname{Dom}\Delta_i$、Duhamel の公式（$h'(s)=(R_sf,e^{-(t-s)\Delta}w)$、端点の極限）、核のレベルの sup 評価（補題 D:lem:Kt(b)(c) と B:prop:Delta(e)）。誤差は $Ct^{N+1}$、定数は $t$ によらない。
- McKean--Singer（B:cor:MS）→ 主定理：内部 $O(t)$、境界 $O(e^{-1/64t})$、$\erfc$ の和は D:lem:etaerfc で $\eta_A(0)+O(t)$。
- 円柱：$\xi_{-A}=h-\xi_A$、C:prop:varloc の第 1・2 段は $\rho$ の単調性を使わない（置換積分）ので任意の端点順で $\ind=\sfl_{r_0\to r_1}-h(A_{r_1})$。円周の余核の直接計算（$u=1$ 側で $\sigma'=-\sigma$、境界作用素 $-A_{a_1}$）も正しい。
- 符号数：$\Phi(\phi)=2^{-1/2}(\phi-\dd u\wedge J\phi)$、$\sigma\Phi(\phi)=2^{-1/2}(J\phi+\dd u\wedge\phi)$ を再計算して一致。$L^2$ 調和形式が閉・余閉（境界項の評価）、Rad $Q$ への分解（Poincaré 双対を使わない）、$q$ の非退化性、$\mathcal I$ の等方性と $\dim\le h/2$、$V_+=\Phi(\mathcal I)$、$V_-=\Phi(\star_Y\mathcal I)$、$h_\infty=h/2$、$\Gamma=\star$（$2l$ 次）。$\sgnX=\int L-\eta_{B^{\mathrm{ev}}}(0)$ の導出に飛躍なし。
- 円板の例：$(\dd\theta)^{0,1}=\frac i2\dd\bar w/\bar w$、$D^\pm$ の式（部分積分で再導出）、$\dd\bar w=-\sqrt2\bar w\sigma(1)$、固有値 $b-m-1$、核 $\max(0,-\lfloor b\rfloor)$、余核 $\max(0,\lfloor b\rfloor)$、右辺 $(\frac12-b)-(\frac12-\{b\})=-\lfloor b\rfloor$。

## 見つけた問題と修正
1. 【欠落】partD5 命題 D:prop:halfline(c) の評価は $0<t\le1$ でしか示されていないのに、命題 D:prop:model(a) の証明は「$t>1$ でも同じ」と $t\ge t_0$（上限なし）の一様収束に使っていた（§5 の (e) の後の注意でも $T$ は任意）。→ (c) に「$t\ge1$ では $t^{-(a+b+1)}$ を $1$ に替えた評価が成り立つ」を加え、証明末尾に理由（\eqref{D:eq:Gder} の $t^{-(i+1)/2}\le1$）を追記。D:prop:model(a) の証明の該当文を $t_0\le t\le1$ と $t\ge1$ に分けて書き直した。主張の意味は強めただけ。
2. 【不明瞭（小さな飛躍）】partD7 命題 D:prop:hodge(b) 第 2 段：入れ子の切り落とし関数で $\psi_0\omega^+\in H^N$ を得た後、「同じ定理（基礎4 定理 4.15）の『とくに』の部分により滑らか」としていたが、『とくに』は $P(\psi_0\omega^+)$ が滑らかなことを要し、これは未知。→「$N$ は任意（$N$ ごとに $\psi_i$ をとり直す）で $\psi_0=1$ on $U_2$ なので、基礎4 定理 2.14(3) により $U_2$ で $C^l$ 級」に直し、§7 冒頭の番号一覧に基礎4 定理 2.14(3) を追加。
3. 【軽微】partD5 §5.4 の「第1巻 §5 の $\chi$」を「指数定理1 §5 の $\chi$」に（基礎 第1巻と紛れる）。
4. 【軽微（一覧の漏れ）】back.tex の前提の巻の一覧に、partC.tex 20 行が引いている指数定理1 定理 5.24（熱核の一意性）と基礎4 命題 2.2 を追加。

## 統括の判断が要る点・担当外
- back.tex の前提の巻の一覧は、統合時点の本文（C を含む）の引用に合わせてある。R-C が partC の冒頭の番号一覧を変えたら（とくに指数定理1 定理 5.24、基礎4 命題 2.2、指数定理5 の番号）、back.tex も合わせること。
- 定理 D:thm:cylsf は C:prop:varloc の証明の第 1・2 段を「$\rho$ の単調性・値域を使わない」として流用している。第 1 段は「$\rho:[0,1]\to[r_0,r_1]$、$r_0<r_1$」と書かれているので、R-C がその証明を書き換える場合は、第 1・2 段が $\rho:[0,1]\to I$ の任意の滑らかな関数（端の近くで一定）で通ることが保たれているか確認してほしい（現状は通る）。
- Underfull 56 はビルドの警告で、エラーではない（多くは A/B/C 由来）。
