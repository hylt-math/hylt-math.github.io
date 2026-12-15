# integ_notes_A.md（担当 A：front.tex、§1〜§2、solA.tex）

## 進み具合
- [1] brief.md と前の巻の番号を ref テキストで確かめた（下の「確認した引用番号」）。
- [2] check_A.py（検算 9 節、numpy・Fraction・math だけ。`python3 check_A.py` で約 2 秒、最後に ALL OK）。
- [3] partA.tex §1（主定理と地図）・§2（襟・円柱と境界作用素）を書いた。図 3 枚（地図・襟と円柱端・固有値ごとの解）。
- [4] front.tex（表紙、ゴール、前提と読み方、最短で読むなら、★一覧、目次、規約表 A:tab:conv）。
- [5] solA.tex（6 問の解答、すべて途中式つき）。
- [6] build_A.sh → build_A/main_A.pdf、30 頁。エラー 0・Overfull 0・未定義参照 0（Underfull 11）。図は pdftoppm -r 150 で目視確認済み。
- pre_shisu06.tex・pre_course.tex は変更していない（新しいマクロは不要だった。`\operatorname{erfc}`、`\operatorname{sign}` は本文で直接書いた。C・D が `\erfc` `\SF` などを足すなら「指数定理6 で加えるマクロ」の区画を作って足すこと。`\sf` は定義しないこと）。

## 確認した引用番号（ref テキストで確認）
- 指数定理1（shisu-01）：定義 2.9（$\Ahat$）、定義 3.8（$\Gamma=i^mc_1\cdots c_n$）、§3.1 の式 (10)（$c$ と $\hat c$ の反可換）、定義 3.15（Clifford 加群・式 (14) の Clifford 接続）、命題 3.16(a)(b)(c)、補題 3.17(a)、例 3.18（スピノル）、例 3.19（$\R^2$：$c_1=\begin{pmatrix}0&-1\\1&0\end{pmatrix}$、$c_2=\begin{pmatrix}0&i\\i&0\end{pmatrix}$、$D^+=2\partial_{\bar z}$）、定義 3.21、定理 3.22、命題 3.25(a)(b)(c)（(b) $\dd=\sum e^i\wedge\nabla_i$、$\dd^*=-\sum\iota_i\nabla_i$、(c) $\Gamma=i^{p(p-1)+m}\star$）、命題 3.27(a)〜(d)、定理 4.1（閉多様体の指数定理）、命題 4.5、§5（一般の次元。定理 5.23(a)〜(d)、定理 5.25、定理 5.26 McKean--Singer）、定理 6.1、例 7.13（$S^1$ の $\eta$、Hurwitz は【文献】）、§7.5（APS の予告）。
- 基礎4（kiso-04）：定理 2.14(1)〜(6)（整数階の Sobolev）、定理 4.14（楕円評価）、系 6.4（Hodge）、付録の補題 A.8、定理 A.13（固有値分解）、補題 A.15（du Bois-Reymond。区間でも同じ証明）。
- 基礎2（kiso-02）：定理 6.2（Chern 接続）、§6.3 の式 (11) $c_1(L,h)=\frac i{2\pi}\dbar\partial\log h$。
- 基礎1（course-01）：命題 6.8（$k$ 次の形式の上で $\delta=(-1)^{n(k+1)+1}\star\dd\star$）。
- \tQ にしたもの：Atiyah--Bott の局所境界条件の障害の出典（Booß-Bavnbek--Wojciechowski 第 18 章）、奇数次元 Clifford 代数の既約表現（Lawson--Michelsohn 第 I 章 §5）。

## 規約（B・C・D はこの節だけ見れば揃う）
- **襟**：$[0,1)_u\times Y\subset X$、計量 $\dd u^2+g_Y$。$u$ は境界からの距離で**内向きに増える**。$\partial_u$ は内向きの単位法線。
- **$Y$ の向き**：外向きの法線 $\nu=-\partial_u$ を先に置く（$(\nu,f_1,\dots,f_{n-1})$ が正）。$[0,1]\times Y_0$ の二つの境界成分は向きが逆。
- **半円柱**：模型 $Z_+=[0,\infty)_u\times Y$（APS 条件は $u=0$。B の §3、D の §5 はこれを使う）。円柱端 $Z_-=(-\infty,0]_u\times Y$（外向きの座標 $r=-u\ge0$）。$\hat X=X\cup_YZ_-$ の上で $u\in(-\infty,1)$ が座標で、どこでも $D^+=\sigma(\partial_u+A)$。
- **$\sigma$ と $A$**（命題 2.3 = A:prop:bdryop）：
  - $\sigma=c(\partial_u)$：$E^\pm_Y\to E^\mp_Y$、$\sigma^2=-1$、$\sigma^*=-\sigma=\sigma^{-1}$、襟の上で平行（補題 2.2 = A:lem:cconst）。
  - $\gamma(v)=c(v)\sigma=-\sigma c(v)$（$v\in TY$）は $E^+_Y$ を保ち、$\gamma(v)^2=-|v|^2$、$\gamma^*=-\gamma$、$\nabla^{E_Y}$ は $\gamma$ について Clifford 接続。
  - $A=\sum_j\gamma(e_j)\nabla_{e_j}=-\sigma\sum_jc(e_j)\nabla_{e_j}$：$E^+_Y$ の上の形式的に自己随伴な Dirac 型作用素、主シンボル $i\gamma(\xi)$、$A^2=\nabla^*\nabla+\mathcal F$（一般化 Laplacian）。$u$ によらない。
  - 襟の上で $D^+=\sigma(\partial_u+A)$、$D^-=(-\partial_u+A)\sigma^{-1}=\sigma(\partial_u-A^-)$（$A^-=\sigma A\sigma^{-1}$）、すなわち $D^-(\sigma h)=(-\partial_u+A)h$。
  - $D^-D^+=-\partial_u^2+A^2$、$D^+D^-=\sigma(-\partial_u^2+A^2)\sigma^{-1}$。
- **Green の公式**（補題 2.5 = A:lem:green）：$f,g$ が境界まで滑らかなら $(D^+f,g)_X-(f,D^-g)_X=-(\sigma f|_Y,g|_Y)_Y=(f|_Y,\sigma g|_Y)_Y$。
- **体積元**（補題 2.4 = A:lem:vol）：$E^+_Y$ の上で $\gamma(f_1)\cdots\gamma(f_{n-1})=i^{-m}\Gamma$。スピノルなら $i^m\gamma(f_1)\cdots\gamma(f_{n-1})=1$。
- **両端の円柱**（注意 2.6 = A:rem:twoend）：$X=[0,1]\times Y_0$、$D^+=\sigma(\partial_u+A_u)$ なら、$u=1$ の成分では $u'=1-u$、$\sigma'=-\sigma$、境界作用素 $A'=-A_1$。
- **スペクトル**（定理 2.10 = A:thm:spec）：$A\phi_j=\lambda_j\phi_j$ の正規直交基底、$|\lambda_1|\le|\lambda_2|\le\cdots$。$N(\Lambda)=\#\{|\lambda_j|\le\Lambda\}\le C(1+\Lambda)^{n-1}$、$\sum_je^{-t\lambda_j^2}\le Ct^{-(n-1)/2}$（$0<t\le1$）、$\sum_{\lambda\ne0}|\lambda_j|^{-s}<\infty$（$s>n-1$）、$\sum\jp{\lambda_j}^{-2N}<\infty$（$2N>n-1$）。$\eta_A$（$\Re s>n-1$）、$\zeta_{A^2}$（$\Re s>\frac{n-1}2$）は正則。$h=\dim\Ker A$。
- **係数と射影**：$f_j=(f,\phi_j)$、$\jp\lambda=(1+\lambda^2)^{1/2}$。$P_I$（定義 2.13 = A:def:proj）、$P_{\ge0}$、$P_{>0}$、$P_{<0}$、$P_{\le0}$、$P_0$。すべての $H^s$ の直交射影で、$A$ と可換、滑らかさを保つ。
- **Sobolev ノルムの同値**（命題 2.11 = A:prop:sobY）：整数 $k$（負も可）で $C_k^{-1}N_k(f)\le\|f\|_{H^k(Y)}\le C_kN_k(f)$、$N_s(f)^2=\sum_j\jp{\lambda_j}^{2s}|f_j|^2$。滑らか $\iff$ すべての $N_k<\infty$、そのとき固有展開はすべての $C^l$ で収束。$\|\phi_j\|_{C^l}\le C_l\jp{\lambda_j}^{k_l}$（$k_l>l+\frac{n-1}2$）。
- **実数階 $H^s(Y)$**（定義 2.12 = A:def:Hs）：$\|f\|_{(s)}:=N_s(f)$ による完備化。$A$ を固定して使う（$A$ によらないことは使わない）。
- **固有展開の滑らかさ**（補題 2.14 = A:lem:series）：$\sup_j\sup_{u\in K}\jp{\lambda_j}^M|g_j^{(a)}(u)|<\infty$（すべての $K,a,M$）なら $\sum_jg_j(u)\phi_j$ は滑らかで項別微分可。
- **$H^k(X)$**（定義 2.15 = A:def:HkX）：$\Cinf(X)$（境界まで滑らか）の $\sum_{i\le k}\|\nabla^if\|^2$ による完備化。$L^2(X)$ の部分空間。
- **襟の上の $H^1$**（補題 2.16 = A:lem:H1collar）：台が $[0,1-\delta]\times Y$ なら $\|f\|^2_{H^1(X)}\simeq\sum_j\int_0^1(|f_j'|^2+\jp{\lambda_j}^2|f_j|^2)\dd u$（定数は $\delta$ によらない）。$E^-$ は $g=\sigma h$ の $h$ の係数で。
- **跡**（補題 2.17 = A:lem:trace1d：$\mu|g(0)|^2\le\int_0^\infty(|g'|^2+\mu^2|g|^2)$、$e^{-\mu u}$ で等号。命題 2.18 = A:prop:trace）：(a) $\|f|_Y\|_{(1/2)}\le C\|f\|_{H^1(X)}$、(b) 右逆 $Rh=\chi(u)\sum_je^{-\jp{\lambda_j}u}h_j\phi_j$（$\chi$ は $[0,\frac13]$ で 1、$[\frac23,1)$ で 0）、$\|Rh\|_{H^1}\le C\|h\|_{(1/2)}$、(c) $f\mapsto P_I(f|_Y)$ は有界、$H^1_{\mathrm{APS}}$ は閉。
- **APS 問題**（定義 1.2 = A:def:APS）：$H^1_{\mathrm{APS}}=\{f\in H^1(X;E^+):P_{\ge0}(f|_Y)=0\}$、$D^+_{\mathrm{APS}}:H^1_{\mathrm{APS}}\to L^2(X;E^-)$。
- **$\eta$、$\xi$**（定義 1.3 = A:def:eta）：$\eta_A(s)=\sum_{\lambda\ne0}\sgn\lambda|\lambda|^{-s}$、$\xi_A=\frac{h+\eta_A(0)}2$、$\xi_{-A}=h-\xi_A$。
- **主定理**（定理 1.4 = A:thm:main）：(a) $D^+_{\mathrm{APS}}$ は Fredholm で核は境界まで滑らか、(b) $\ind D^+_{\mathrm{APS}}=\int_X[\Ahat(X)\ch(E/S)]_{(n)}-\frac{h+\eta_A(0)}2$。
- **弱解**（§2.5 の冒頭）：$f\in L^2_{\mathrm{loc}}(J\times Y)$ が $(\partial_u+B)f=0$ の弱解 $\iff\int_J(f,(-\partial_u+B)\Psi)_Y\dd u=0$（$\Psi\in\Cinf_c$）。$D^+f=0$ の弱解は $(\partial_u+A)f=0$ の弱解、$D^-g=0$ の弱解は $g=\sigma h$ で $(\partial_u-A)h=0$ の弱解。
- **弱解の固有展開**（補題 2.19 = A:lem:weak）：$f=\sum_jc_je^{-\lambda_ju}\phi_j$、滑らか。$(\partial_u-A)h=0$ では $e^{+\lambda_ju}$。
- **半円柱の解**（命題 2.20 = A:prop:halfcyl）：
  - $Z_+$：$L^2\iff$（$\lambda_j\le0\Rightarrow c_j=0$）かつ $\sum_{\lambda>0}|c_j|^2/\lambda_j<\infty$、$\|f\|^2=\sum|c_j|^2/(2\lambda_j)$。有界 $\iff$（$\lambda_j<0\Rightarrow c_j=0$）。
  - $Z_-$：$L^2\iff$（$\lambda_j\ge0\Rightarrow c_j=0$）、$\|f\|^2=\sum|c_j|^2/(2|\lambda_j|)$。有界 $\iff$（$\lambda_j>0\Rightarrow c_j=0$）、そのとき $f\to f_\infty=\sum_{\lambda_j=0}c_j\phi_j$ が $C^l$ で指数的、$f-f_\infty\in L^2$。
  - $D^-$（$h=\sum c_je^{\lambda_ju}\phi_j$）では符号を入れ替える。$Z_-$ で $L^2\iff$（$\lambda_j\le0\Rightarrow c_j=0$）、有界 $\iff$（$\lambda_j<0\Rightarrow c_j=0$）。
- **$\hat X$ と拡張 $L^2$ 解**（定義 2.21 = A:def:hatX）：$h_{L^2}(\hat D^\pm)$、$h_\infty(\hat D^\pm)$（極限値の空間の次元）。$\hat D^-$ の極限値は $g_\infty=\sigma h_\infty$。
- **APS 条件と $L^2$ 延長**（系 2.22 = A:cor:ext）：$D^+f=0$ の滑らかな $f$ が $L^2$ 解に延びる $\iff P_{\ge0}(f|_Y)=0$、拡張 $L^2$ 解に延びる $\iff P_{>0}(f|_Y)=0$（極限値 $P_0(f|_Y)$）。$D^-g=0$ では $L^2\iff P_{\le0}(\sigma^{-1}g|_Y)=0$、拡張 $\iff P_{<0}(\sigma^{-1}g|_Y)=0$（極限値 $\sigma P_0(\sigma^{-1}g|_Y)$）。延長は一意で、制限は同型。
- **予告**（注意 2.23 = A:rem:preview）：随伴の境界条件は $P_{<0}(\sigma^{-1}g|_Y)=0$（境界項 $(f|_Y,\sigma g|_Y)=-(f|_Y,\sigma^{-1}g|_Y)$ から）、$\ind D^+_{\mathrm{APS}}=h_{L^2}(\hat D^+)-h_{L^2}(\hat D^-)-h_\infty(\hat D^-)$。**B はこれを B:prop:adj・B:thm:L2 で証明すること。**

## 例の結果（他の担当が引ける）
- 例 2.7（A:ex:dbar）：2 次元、$z=\rho+i\theta$、$\rho=-u$（外向き）、$E=\Lambda^{0,\bullet}\otimes L$、$\nabla^L=\dd+ia\,\dd\theta$、$\varepsilon=\dd\bar z/\sqrt2$。$c(\partial_\rho)1=\varepsilon$、$c(\partial_\theta)1=i\varepsilon$、$c(\partial_\rho)\varepsilon=-1$、$c(\partial_\theta)\varepsilon=i$、$\sigma1=-\varepsilon$、$\gamma(\partial_\theta)=-i$、$A=-i\partial_\theta+a$。$Y$ の向きは $\partial_\theta$、$X$ の向きは $\dd\rho\wedge\dd\theta=\dd\theta\wedge\dd u$。
- 例 1.7（A:ex:cyl）：$X=[0,1]\times S^1$、$\nabla^L=\dd+ia(u)\dd\theta$（両端の近くで $a_0$、$a_1$）。境界作用素は $A_{a_0}$ と $-A_{a_1}$。$\int_X=a_1-a_0$。右辺 $=\lfloor a_1\rfloor-\lfloor a_0\rfloor-h(a_1)$（$h(a)=[a\in\Z]$）。核の次元 $=\#\{j\in\Z:a_0<j<a_1\}$（$a_0<a_1$ のとき右辺と一致）。$\xi_{A_a}=\frac12-\{a\}$。**余核が 0 であること（$a_0<a_1$）は D の §7 で確かめると本文に書いた（% REF）。** 一定の $a$ の場合は問 A_cyl で核 0・余核 $h(a)$・指数 $-h(a)$ を直接示した。
- 例 1.6（A:ex:cigar）：葉巻形の円板、$e^{\varphi}=r^{-1}$（$e^{-1}\le r\le1$）、$u=-\log r$、$A=-i\partial_\theta$、$h=1$、$\eta=0$、$\xi=\frac12$、$\int_X\frac12c_1=\frac12$、右辺 $0$。核 $=0$ は本文で直接示した。**余核 $=0$ は「§3 の問題で確かめる」と書いた（% REF）。B は §3 にこの問題（円板の $\dbar$ の APS 余核：$D^-$ の解 $\bar w^k\varepsilon$ の型が随伴条件で消えること）を置くか、置かないなら文を直すこと。**
- 例 1.1（A:ex:disc）：単位円板、条件なしで核は $w^k$、Dirichlet で余核に $\bar w^k\varepsilon$。
- 命題 2.9（A:prop:sign）：$n=4l$ の符号数作用素。$\Phi(\phi)=(\phi+\Gamma\phi)/\sqrt2$、$J=(-1)^l\star_Y\tau=\Phi^{-1}\hat c(\nu)\Phi$（$\tau=(-1)^{q(q+1)/2}$）、$\Phi^{-1}A\Phi=J(\dd_Y+\dd_Y^*)$、$J^2=1$、$J$ は $A_Y$ と可換で偶奇を入れ替える。$\Omega^{2p}(Y)$ の上で $B^{\mathrm{ev}}=(-1)^{l+p+1}(\star\dd-\dd\star)$（APS と同じ）。$\eta_A=2\eta_{B^{\mathrm{ev}}}$、$\dim\Ker A=2\dim\Ker B^{\mathrm{ev}}=\sum_qb_q(Y)$、$A_Y^2=\Delta_Y$。**D は §7 の符号数定理でこれを引くこと（$-\xi_A=-\frac{h+2\eta_{B^{\mathrm{ev}}}(0)}2$）。**

## 設計メモ（担当 A の判断）
- 主定理の右辺の被積分形式は $[\Ahat(X)\ch(E/S)]_{(n)}$（指数定理1 定理 4.1 の形）。
- $H^1(X)$ は境界まで滑らかな切断の完備化で定義した（内部の局所的な Sobolev からは定義しない）。B が「$H^1$ の元の局所正則性」を使うなら、内部では基礎4 の局所理論、襟では補題 2.16 の固有展開で扱える。
- $H^{1/2}(Y)$ は $A$ の固有展開で定義した。整数でない $s$ の $H^s$ が $A$ によらないことは示していない（本文で「使わない」と明記）。
- $P_{\ge0}$ と $P_{<0}$ の像が無限次元であることは「使わない」と明記して証明していない（問 A_count(c) は $S^1$ の場合）。
- Atiyah--Bott の障害は\tC（局所境界条件の例は円板で直接示した）。
- 系 2.22 の名前は brief の計画（A:cor:APS、A:prop:Xhat）から A:cor:ext、A:def:hatX に変えた。Green の公式は式ラベルでなく補題 A:lem:green。

## 他の担当への % REF（統合時に \ref に直す）
- partA.tex：C:cor:etareg（定義 1.3 の後）、B:thm:fred・B:thm:reg・D:thm:main（定理 1.4 の後）、C:thm:var・C:thm:sf と §7 の円柱（系 1.5 の後）、§3 の円板の問題（例 1.6 の末尾）、§4 の $S^1$ の $\eta$ の証明（例 1.7）、§7 の円柱の余核（例 1.7）、§7 の符号数定理（命題 2.9 の後）、B:prop:adj・B:thm:L2（注意 2.23）。
- front.tex：§3〜§7 の冒頭の番号の一覧、最短で読むなら（B:thm:fred、B:thm:L2、C:cor:etareg、D:thm:main）、★問題の一覧（§3〜§7 の★を統合時に列挙。全体 8 問、A は 2 問）。

## 成果物
- front.tex、partA.tex（§1〜§2、約 780 行）、solA.tex（6 問）、check_A.py、build_A.sh、build_A/main_A.pdf（30 頁）。
- 問題：§1 が A_jump（基本）。§2 が A_count（基本）、A_halfcyl（★標準）、A_cyl（★標準）、A_bdry2（標準）、A_sign（標準）。計 6 問で★は 2 問。

## 主なラベル（番号は担当 A 単独ビルドでのもの）
- §1：A:sec1、A:ss:closed（1.1）、A:ex:disc（例 1.1）、A:ss:main（1.2）、A:def:APS（1.2）、A:def:eta（1.3）、A:thm:main（1.4）、A:cor:modZ（1.5）、A:ex:cigar（1.6）、A:ex:cyl（1.7）、A:ss:map（1.3）、A:fig:map（図 1）。
- §2：A:sec2、A:ss:collar（2.1）、A:def:product（2.1）、A:lem:cconst（2.2）、A:fig:collar（図 2）、A:prop:bdryop（2.3）、A:lem:vol（2.4）、A:lem:green（2.5）、A:rem:twoend（2.6）、A:ss:examples（2.2）、A:ex:dbar（2.7）、A:ex:spin（2.8）、A:prop:sign（2.9）、A:ss:spec（2.3）、A:thm:spec（2.10）、A:prop:sobY（2.11）、A:def:Hs（2.12）、A:def:proj（2.13）、A:lem:series（2.14）、A:ss:trace（2.4）、A:def:HkX（2.15）、A:lem:H1collar（2.16）、A:lem:trace1d（2.17）、A:prop:trace（2.18）、A:ss:halfcyl（2.5）、A:lem:weak（2.19）、A:prop:halfcyl（2.20）、A:fig:modes（図 3）、A:ss:hatX（2.6）、A:def:hatX（2.21）、A:cor:ext（2.22）、A:rem:preview（2.23）。
- front：A:tab:conv。
- 問題キー：pr:A_jump、pr:A_count、pr:A_halfcyl、pr:A_cyl、pr:A_bdry2、pr:A_sign。
