# integ_notes_C.md（担当 C：§4 Bott 類の指数）

## 進み具合
- [1] brief.md・integ_notes_A/B・partA/partB の必要部分・前提の巻（/home/claude/ref）を読み、§4 の設計を決めた。
- [2] partC.tex に §4 冒頭と §4.1（C:lem:comp、C:lem:bdry、C:thm:bott1、C:rem:bottsign、C:thm:bottn）を書いた。
- [3] partC.tex に §4.2（C:lem:Gcomp、C:lem:Gsum、C:def:Rktriple、C:def:ext、C:lem:Rk (a)〜(j)、C:lem:loc）を書いた。
- [4] partC.tex に §4.3（C:def:kappa、C:lem:kappa、C:def:bk）と §4.4（C:lem:normal、C:prop:reduce）を書いた。
- [5] partC.tex に §4.5（図 C:fig:sphere、C:prop:Sk、C:prop:x1、C:prop:x2）と §4.6（C:thm:Gbott、C:cor:Gbott、C:rem:route）を書いた。
- [6] partC.tex に §4 のつまずきやすい点と問題 4 問（★2：C_pair、C_S1。C_O2、C_minus）を書いた。
- [7] solC.tex に 4 問の解答を書いた。
- [8] check_C.py（87 項目すべて OK）、main_C.tex で build_C/ に 2 回ビルド：エラー 0、Overfull 0、未定義参照 0。

## ファイル
- partC.tex（§4 本文。先頭 \setcounter{section}{3}。\providecommand で \cP、\cH、\Lev、\Lodd、\sgnrep を追加）
- solC.tex（§4 の解答。先頭 \subsection*{§4 の解答}）
- check_C.py（検算。numpy・fractions のみ）
- main_C.tex（自分用。pre・front・partA・partB・partC・solA・solB・solC）、build_C/

## ページ数・問題・図
- main_C.pdf（74 ページ）で §4 本文は pp.53–68（約 16 ページ）、§4 の解答は pp.72–74（約 2.5 ページ）。
- 問題 4 問（★2）：C_pair（★基本）、C_S1（★基本）、C_O2（基本）、C_minus（標準）。
- 図 1：C:fig:sphere（球面、極 N・S、G の作用、grad h、極ごとの局所モデル κ_k / κ_k^-）。

## §4 の構成とラベル
- §4.1 C:ss:bott：C:lem:comp（三つ組の合成。(a) 局所コンパクト、(b) 斉次）、C:lem:bdry（∂U でのホモトピー）、C:thm:bott1（(a) ind_R(β)=ind_I(β_I)=1、(b) [σ_{P_f}]=-j_{I*}β_I、f=e^{iθ}）、C:rem:bottsign（指数定理1 §7.3・例 7.5 との符号照合）、C:thm:bottn（ind_{R^k}(λ_{C^k})=1）。式 C:eq:bform。
- §4.2 C:ss:Rk：C:lem:Gcomp（閉多様体で ind_G の合成則）、C:lem:Gsum（非連結）、C:def:Rktriple（R^k 上の G 三つ組 (V_0,V_1,s)：同変・Z(s) コンパクト・s(x,0) 滑らか）、C:def:ext（延長 (X,t̂,W)）、C:lem:Rk（(a) 標準的な延長、(b) well-defined → ind_{R^k,G}、(c) ホモトピー、(d) 同型・直和、(e) dim=ind_{R^k}[t]、(f) 制限、(g) 積、(h) 表現によるねじり、(i) いたるところ同型なら 0、(j) 合成）、C:lem:loc（局在化）。
- §4.3 C:ss:bk：C:def:kappa（κ_k、κ_k^-）、C:lem:kappa（同変性・[κ_k]=λ_{C^k}、積 κ_{k1}⊠κ_{k2}≅κ_k、k=1 の形）、C:def:bk（b_k=(E^k_0,E^k_1,β_k)、x_k）。
- §4.4 C:ss:normal：C:lem:normal、C:prop:reduce（O(1)・SO(2) の場合から x_k=1）。
- §4.5 C:ss:sphere：C:prop:Sk（ind(κ_k)+ind(κ_k^-)=1+(-1)^k det）、C:prop:x1、C:prop:x2。
- §4.6 C:ss:main：C:thm:Gbott（x_k=1）、C:cor:Gbott（D が使う形）、C:rem:route。

## D に渡す形（C:cor:Gbott）
- S^k=R^k∪{N}（北極からの立体射影 φ_N^{-1}、0↦S、O(k) は最初の k 座標）、j:R^k→S^k。
- (a) E^k_0|_{R^k}=R^k×Λ^ev C^k、E^k_1|_{R^k}=R^k×Λ^odd C^k（O(k) は Λg）、T^*B_1 の上で β_k=s_k=ext_{x+iξ}+ι_{x+iξ}。β_k は滑らかで原点の零ベクトルでだけ同型でない。
- (b) ind^{S^k}_{O(k)}(b_k)=1。
- (c) [π^*E^k_0,π^*E^k_1,β_k]=j_*λ_{C^k}、inda^{S^k}=1。
- (d) O(k) 不変な楕円型 Q_k∈𝒫^1(S^k;E^k_0,E^k_1)、σ_1(Q_k)=|ξ|(β_k)_1、ind_{O(k)}Q_k=1。
- B:cor:Gfree(b) に F=S^k、G=O(k)、s'=β_k または Q=Q_k としてそのまま入る。
- T^*R^k=C^k は x+iξ（指数定理1 §7.2 の規約）、O(k) の T^*R^k への作用は g(x,ξ)=(gx,gξ)（B の ξ∘dg^{-1} を Euclid 内積で同一視）。

## REF コメント（D への参照）
- partC.tex 冒頭 goalbox 第 4 項：% REF-D: D:thm:thomcomp
- C:rem:bottsign の末尾：% REF-D: D:thm:coh（Chern 指標と零延長の関係は §6）
- §4.6 冒頭（C:cor:Gbott の前）：% REF-D: D:thm:thomcomp

## 使った A・B の主張（実際の形の書き写し）
- A:def:homtriple：[E_0,E_1,σ]_hom=[π^*E_0,π^*E_1,mσ]、m=min(|ξ|,1)。
- A:lem:homclass：(b) S^*X 上の可逆切断のホモトピーで不変、(e) 楕円型 P について [σ_P]=[E_0,E_1,|ξ|^{-m}σ_m(P)]_hom。
- A:thm:inda(b)：楕円型 P∈Ψ^m_cl について inda[σ_P]=ind P。
- A:lem:zeroext：Y 上の三つ組の同型でない点が開集合 W のコンパクト集合に入れば j_![T̂|_W]=[T̂]。
- A:def:jstar：j_♮(x,ξ)=(j(x),ξ∘dj^{-1})、j_*=零延長∘(j_♮^{-1})^*、開部分多様体の包含なら j_*=j_!。
- A:lem:homog：λ が −1 次斉次で λ≤1 で σ が同型なら [π^*E_0,π^*E_1,σ]=[E_0,E_1,σ_λ]_hom。
- A:def:indU：ind_U=inda^X∘j_*（j,X によらない）。A:cor:excision：ind_V∘i_*=ind_U。
- A:prop:indabasic(c) の証明：X=X_1⊔X_2 で P_1⊕P_2∈Ψ^0_cl(X)（C:lem:Gsum で使用）。
- A:prop:calA：(a) 合成・直和で閉じる、(b) σ の連続性・乗法性・全射、(d) Fredholm ⟺ σ 可逆。
- 注意（A:cor:excision の後）：ind_{R^N}=inda^{S^N}∘j_*（立体射影）。
- B:G3：R(G) は \hat G を基底とする自由 Abel 群、元は指標で決まる。
- B:def:P1・B:def:Gind（ind_G T=[Ker T]−[(im T)^⊥]）。
- B:lem:Gindbasic：(b) 直和、(c) G と可換な全単射を前後に掛けても不変、(e) ind_G(T⊗1_V)=ind_G T·[V]。
- B:prop:Ghtpy：G と可換な Fredholm 作用素のノルム連続な族で ind_G は一定。
- B:prop:Gav：A∈𝒜 の平均 ∫gAg^{-1}dg は G 不変で σ は ∫g·σ(A)dg。
- B:lem:Gsymb：(b) 同変な可逆切断の族で不変、(c) 閉部分群への制限、(d) G 不変な楕円型 Q∈𝒫^1 で ind_G Q=ind_G(σ_1(Q)|_{S^*M})、(e) 同変な束同型で不変、直和、ind_G(id)=0。
- B:def:Gtriple：dim X≥1、G 三つ組 (E_0,E_1,s)（コンパクト集合の外で同型、同変、連続）、ind^X_G(s)=ind_G(s_c)、s_c(x,ξ)=s(x,cξ/|ξ|)。
- B:lem:Gtriple：(a) c・計量によらない、(b) r によらないコンパクト集合の外で同型な族で一定、(c) dim ind^X_G=inda^X[π^*E_0,π^*E_1,s]。
- B:lem:Gquant(b)：同変な可逆切断 p について G 不変な楕円型 Q∈𝒫^1、p 滑らかなら σ_1(Q)=|ξ|p。
- B:thm:mult(c)：inda^{X×F}(a⊠b)=inda^X(a)inda^F(b)。
- B:thm:Gmult(b)：H 三つ組 T、G 三つ組 T' について T⊠T'=(G_0,G_1,μ(s,s'))、ind^Z_{H×G}(T⊠T')=ind^X_H(T)⊗ind^F_G(T')。
- B:thm:Gexc：閉 G 多様体 X,X'（n≥1）、G 不変開集合 U と同変開埋め込み、U 上で束と s=s' が一致し、T^*U のコンパクト集合 K の外で両方同型なら ind^X_G=ind^{X'}_G。
- B:cor:Gfree(b)：系 C:cor:Gbott の後で名前だけ参照（D が使う）。

## 引用（前の巻・【文献】）と使い場所
- 指数定理1：§7.2 の規約（T^*R^k=C^k、x+iξ）（§4 冒頭）、例 7.4（β）（§4 冒頭）、例 7.5（∫ch β=−1）と §7.3（Toeplitz、∫ch_1=wind f）（C:rem:bottsign）。
- 指数定理2：§3 の局所コンパクトな空間の三つ組の定義、系 3.26(a)(c)、系 3.27(a)(c)（C:lem:comp、C:lem:bdry、C:thm:bott1）、補題 5.7(a)・定義 5.6（C:lem:Rk(g)）、補題 5.14(a)・補題 5.17(a)(c)(d)（C:lem:kappa、C:prop:Sk）、定義 6.3・命題 6.4(b)(c)（§4 冒頭、C:lem:kappa、C:thm:bottn）、命題 6.1(a)(b)(c)（C:thm:bottn、C:lem:Rk(e)、C:prop:Sk の後の注意）、系 6.6（C:prop:Sk の後の注意）。
- 指数定理3：例 7.11(1)(3)（C:thm:bott1、問 C_pair）。
- 基礎4：定理 5.7（Atkinson、C:lem:Gcomp）、例 3.11（d+d^* のシンボル、C:prop:Sk）、定理 5.13(a)(b)（核の滑らかさと余核、C:prop:Sk）、定理 6.2(a)・系 6.4（Hodge、C:prop:Sk）。
- 基礎1：例 5.13（H^*(S^k)、C:prop:Sk）、定理 7.8（貼り合わせ定理、C:lem:Rk(a)）。
- 【文献】の新たな引用はなし（表現論は B の (G3) を経由）。
- 番号はすべて /home/claude/ref/*.txt と ../shisu03/partD.tex で grep して確認した。

## 道筋を brief から変えた点（理由）
- brief は O(1) の局在化を「W=sinθ ∂_θ による縮約などの 0 階の変形」、SO(2) を「極の入れ替え τ」で書く案だったが、主張は変えずに次の形にした。
  - 球面 S^k（G⊂O(k)）の d+d^* のシンボル i(ext_ξ−ι_ξ)=ext_{iξ}+ι_{iξ} を ext_{r dh+iξ}+ι_{r dh+iξ}（h=y_{k+1}）に変形すると、極の近くでちょうど Koszul 三つ組の形になり、立体射影の座標で計量の因子を除くホモトピー 1 本で κ_k（南極）と −κ_k^-（北極）に結べる。O(1) と SO(2) を一つの命題 C:prop:Sk で同時に扱え、Lefschetz 公式も極の入れ替えも要らない。
  - O(1)：κ_1^- と κ_1 の関係は三つ組の合成 (1,ε,z̄)∘(ε,1,z)=(1,1,|z|^2) と表現によるねじりで ind(κ_1^-)=−ε x_1 を出し、1−ε=(1−ε)x_1 と dim x_1=1 から x_1=1。
  - SO(2)：ξ の回転 R_{πr} が SO(2) と可換なことで κ_2^- と κ_2 を同変に結び、2=2x_2|_{SO(2)}、R(SO(2)) が自由 Abel 群なので x_2|_{SO(2)}=1。
- R^k 上の同変指数 ind_{R^k,G} を延長で定義し（C:lem:Rk）、局在化 C:lem:loc は同変な切除 B:thm:Gexc を S^k の非連結和に使う形にした。

## 検算（check_C.py、87 項目すべて OK）
- Toeplitz P_{z^a,z^b} の核・余核を有限の窓で数えて ind=b−a（−3≤a,b≤3）。
- b(x,ξ) の値（|x|≥1/2 または ξ≥1/4 で 1、ξ≤−1/4 で e^{2πiκ}）、零点が原点付近だけ、|z|=3/4 での巻き数 1、H_t が 0 にならず閉じていること、c_- の巻き数 1 と c^t が閉じていること。
- Λ C^k（k≤4）の行列で (ext_w+aι_w)^2=a|w|^2、ι の共役線形性、Λg の同変性、i(ext_ξ−ι_ξ)=ext_{iξ}+ι_{iξ}。
- Φ が積の D=D⊗1+ε⊗D' を s_{k1+k2} に移すこと、O(k1)×O(k2) 同変、次数を保つこと。
- 立体射影：計量 φ^2|dx|^2、dh=±φ^2 x·dx、同変性、半球への像。
- 局所モデルのホモトピー q_u、q'_u の非退化性と q'_1=−s_k^-。
- 正規形（k≤6 のランダムな直交行列）。
- R(O(1)) での x_1 の決定、ind κ_1+ind κ_1^-=1−ε、det の O(1)×O(1) への制限。
- 調和形式への作用：S^1 の鏡映で dθ↦−dθ、diag(g,1) が S^k の向きを保つ ⟺ det g=1。
- SO(2) の回転の可換性、鏡映での共役 R_a↦R_{−a}、s^r の SO(2) 同変性と O(2) 非同変性、s_2(0,η)1=iη。
- C:lem:Gcomp の有限次元版（T_{π/2} の形、ind(BA)=ind A+ind B）。問 C_S1、C_pair。

## A・B に直してほしい点・困った点
- 特になし。B:def:Gtriple・B:thm:Gexc は束・三つ組の形がそのまま使えた。
- 小さな注意：B の G 束は滑らかな作用を仮定するので、R^k 上の三つ組の定義に「s(x,0) が滑らか」を入れた（延長の束を s(x,0) で貼るため）。
- B:lem:Gsymb(a) の証明中の「そのような A は命題 B:prop:Gav によりあり」を C:lem:Gcomp でも同じ形で使った（σ の全射性 A:prop:calA(b) と平均）。

## 自信のない箇所
- C:lem:Gsum：𝒜(X_1)⊕𝒜(X_2)⊂𝒜(X) を A:prop:indabasic(c) の証明の Ψ^0_cl の場合から極限で出した（短い）。
- C:prop:Sk 第 1 段：vol が調和であること（d^*vol=0）を Stokes で示したが、複素内積の規約（第 2 成分の共役）に依存する 1 行。
- C:lem:Rk(e)：束の同型で三つ組を同一視したうえで A:lem:zeroext を使っている（同型な三つ組は同じ類、という暗黙の一歩）。
- C:rem:bottsign の照合は ch と零延長・向きの関係（§6 の担当 D）を前提にした説明で、証明には使っていない。
- underfull の警告が §4 からも十数個出ている（Overfull は 0）。
