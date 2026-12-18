# integ_notes_B.md — 三種の神器 第1巻 担当 B（§3〜§4、solB）

## ファイル
- partB.tex（§3 因子・直線束・留数 / §4 有限性定理）、solB.tex（解答 5 問）、check_B.py（sympy の検算、全 OK）。
- ビルド：wB/ で build_B.sh。A の front・partA・solA（既存）と一緒に 51 頁、エラー 0、Overfull 0、B・A のラベルの未定義 0・多重定義 0（未定義は C・D のラベルだけ）。
- B の分量：本文 §3〜§4 が約 21 頁（35〜45 頁目は §4）、解答 約 3.5 頁。合計 約 24.5 頁。

## 自分のラベル
固定ラベル（brief の表）：B:sec3, B:sec4, B:def:div, B:def:OD, B:prop:ODline, B:thm:residue, B:cor:degprin, B:lem:sky, B:prop:ellbound, B:prop:ML, B:thm:finite, B:def:genus。
表にないもの：
- 小節：B:ss:div, B:ss:OD, B:ss:res, B:ss:sky, B:ss:ML, B:ss:finplan, B:ss:L2, B:ss:schwarz, B:ss:dbar, B:ss:key, B:ss:finproof, B:ss:genus, B:ss:MLH1
- 例・注意：B:ex:div（CP^1 の (P)、(dz)=-2∞、トーラスの (dz)=0）、B:rem:cartier（Weil 因子＝Cartier 因子、局所定義関数）、B:ex:Lcp1（ℓ(n∞)=n+1）、B:ex:rescp1、B:ex:ellbound（トーラスの ℓ(p)=1、ℓ(2p)=2）、B:ex:MLcp1（部分分数）、B:rem:respair（留数の対、C への予告）、B:rem:kiso4、B:ex:genus（g(CP^1)=0、g(C/Λ)=1）、B:ex:MLtorus
- 定義・補題：B:def:res（留数）、B:lem:resinv（留数は座標によらない、Stokes）、B:def:ML（主要部の空間）、B:lem:MLdesc（主要部の具体形）、B:lem:MLexact（0→L(D)→M(X)→ML(D)→H^1(O(D))→H^1(M) と ∂ の公式）、B:lem:comp, B:lem:L2, B:lem:discnorm, B:lem:schwarz, B:lem:dbar, B:lem:key, B:lem:nonconst（ℓ(np)≥n+1−g、定数でない有理型関数）
- 式：B:eq:MLseq（0→O(D)→M→M/O(D)→0）、B:eq:dpi（∂π のコサイクル c_{p*}=−π_p）
- 図：B:fig:cover（被覆 U^(1)⊂⊂U^(2)）
- 問題キー：pr:B_cp1（★基本）、pr:B_torus（標準）、pr:B_sky（★標準）、pr:B_L2（標準）、pr:B_MLcp1（標準）。★は B_cp1 と B_sky の 2 問（front.tex の★一覧の統合に）。

## 引いた前の巻の番号（ref テキストで確認済み）
- 基礎1：定理 2.29（1 の分割）、定理 4.22（Stokes）、定理 7.19（ファイバー計量の存在）。
- 基礎2：系 2.5（冪級数・Cauchy の評価）、系 2.6（Weierstrass）、例 3.9（Riemann 面）、定理 3.13（コンパクト連結→正則関数は定数）、定理 4.10（1 変数 ∂̄-Poincaré：u=(1/2πi)∫g/(ζ−z)dζ∧dζ̄、∂_z̄u=g）、系 4.11（カットオフ χ）、例 5.7（K_{CP^1}≅O(−2)）、命題 5.13（∂̄_E の局所表示）、定理 5.18、定義 5.22（因子と O(D)、g_{αβ}=f_α/f_β、s_D=e_α f_α）、命題 5.24（CP^1 の O(D)≅O(deg D)）。
- 基礎3：例 2.6（摩天楼層）、補題 2.9、命題 2.14（茎で完全性）、定義 3.1（交代的 Čech 余鎖、δ(s)_{ij}=s_j−s_i）、例 3.6（O(k) の枠 e1=e0 z^k）、定義 3.8（Čech コホモロジー＝細分の極限）、命題 3.7(2)、定理 3.11・命題 3.12（Leray。「使っていない」と注意で言及）、補題 3.13、定理 3.15（H^q(CP^1,O(k))）、注意 3.16(3)、定理 4.1（長完全列）と (14)（連結準同型「持ち上げ、δ、引き戻し」、符号なし）、定義 4.5・定理 4.7（細層は非輪状）、定理 5.10（Dolbeault）、系 5.11（q>n で 0）、命題 5.12（次数 1 の Dolbeault 同型の具体形：∂̄_E u_i=α、c_{ij}=u_j−u_i）、命題 5.15 と問 19（トーラスの H^{0,1}=C[dz̄]）、§1 の (b)（c_{p*}=f_*−f_p=−π_p）、§6.5 の ob(π)、定義 6.12、注意 6.13、命題 6.14、命題 6.16、系 6.17、命題 6.18、問 2。
- 基礎4：系 6.8（注意 B:rem:kiso4 で関係を述べるだけ。証明には使わない）。
- 文献：Forster『Lectures on Riemann Surfaces』§14（有限性の方法）。brief の指示どおり。

## 記号の決定
- 主要部の空間：\ML(D) := H^0(X, M/O(D))（\providecommand{\ML}{\mathcal{M\!L}}）、\ML := \ML(0)。補題 B:lem:MLdesc で ⊕_p M_p/O(D)_p（各点の有限 Laurent 主要部 Σ_{k<−D(p)} a_k z_p^k）と同一視。f∈M(X) の像を「f の D 主要部」とよぶ。
  - 注意：A は §1 で \cP(D)（有効因子 D の点 p_i に固定した有限次元の主要部の空間 ≅ C^{deg D}）と \ob を使っている。B の \ML(D) は全点の主要部の（無限次元の）空間で別物。統合時に名前の衝突はないが、A の (A:eq:MLseq) と B の B:lem:MLexact の関係（A の列は B の列の部分）を一言つなぐとよい。
- 連結準同型 ∂: ML(D) → H^1(X,O(D))：基礎3 (14) の規約（符号なし）。被覆 {U_*=X∖P}∪{U_p} で c_{p*} = −π_p（B:eq:dpi）。D=0 で基礎3 の ob(π) と一致。
- Čech/Dolbeault の扱い：H^q は基礎3 の Čech（定義 3.8）。有限性の証明では Dolbeault（定理 5.10）と命題 5.12(a) で「すべての類が被覆 U^(1) 上の L^2 コサイクルで代表される」ことだけを使い、Leray は使わない。
- L^2 の記号：\LO(V,E)（\providecommand{\LO}{L^2\cO}）、‖s‖_V^2=∫_V |s|_h^2 μ（μ は 1 の分割で作った面積形式、h はファイバー計量）。Čech 余鎖：\check C^0_{L^2}(\cU^{(t)})、\check Z^1_{L^2}(\cU^{(t)})。被覆 U_i^{(t)} = z_i^{-1}(D(t))、D(R)={|z|<R}、V'⋐V（\Subset）。
- 他に \providecommand：\Cp（=\C_p 摩天楼層）。
- 層 O(D) と直線束 O(D) は命題 B:prop:ODline(b) で同一視、記号は O(D) に統一。Ω(D) ≅ O(K_X⊗O(D))（ω↦ω⊗s_D）。0 でない有理型 1 形式 ω_0 があれば Ω(D) ≅ O(K+D)、K=(ω_0)。
- h^q(E)、χ(O(D)) は brief の規約どおり。

## C・D に伝えること
- C（Serre 双対）：命題 B:prop:ML(b) が「∂: ML(D)→H^1(X,O(D)) は全射、核は M(X) の D 主要部」で、H^1(X,O(D)) ≅ ML(D)/(M(X) の像)。∂ は (B:eq:dpi) で具体的。さらに (a)「任意の ξ に有効因子 E があって ξ は H^1(O(D+E)) で 0、ξ は supp E にだけ主要部をもつ π の ∂π」。(c) H^1(O(D))→H^1(M) は 0。
- C：注意 B:rem:respair で留数の対 ⟨π,ω⟩ = Σ_p Res_p(π_p ω)（ω ∈ H^0(X,Ω(−D))）が well-defined で M(X) の像で消えることまで示した（非退化性は C の仕事）。例 B:ex:MLtorus（トーラス、D=0）と問 B_MLcp1（CP^1、D=−2∞）が具体例。
- C（RR）：補題 B:lem:sky(d) に χ(O(D+p)) = χ(O(D))+1 と D≤D' での χ(O(D')) = χ(O(D))+deg(D'−D)、h^1 の単調性、(c) H^1 の全射性を入れた。RR は χ(O)=1−g を代入するだけ。補題 B:lem:nonconst（ℓ(np) ≥ n+1−g、定数でない有理型関数の存在）は A の命題 A:prop:riemineq・系 A:cor:nonconst と同内容（相互参照を % REF で入れた）。
- C：標準因子・(ω)・Ω(D) の定義は §3（定義 B:def:div(4)、定義 B:def:OD）。「有理型 1 形式の存在は §6 で示す」と書いた（C §6 の有理型関数の存在、または A の系 A:cor:nonconst の df で）。§6 で触れてほしい。
- C：留数の座標不変性は補題 B:lem:resinv（Stokes）、(R1)〜(R3)（Res df=0、Res df/f=ord、Res h df/f = h(p) ord）。
- C（ベクトル束の RR・Serre）：定理 B:thm:finite はベクトル束で (a)(b)(c) すべて。H^0 の有限性も (a) で示した（V'=V=X の Schwarz 型補題）。
- D：問 B_torus(c) で p−q（p≠q）が主因子でない（p↦[p−q] が単射）ことを示した（Abel–Jacobi の最初の形として予告）。例 B:ex:ellbound で「ℓ(D)=deg D+1（deg D≥1）なら X≅CP^1」を D:thm:genus0 に前方参照した。D の主張にそれが含まれるか確認してほしい（含まれなければ文を直す）。
- 前方参照した C・D のラベル：C:sec5, C:sec6, C:thm:RR, C:thm:serre, C:cor:RR（使用は 0 箇所に減らした可能性あり）, C:cor:degK, C:thm:hodge1, D:sec7, D:thm:genus0。

## A のファイルについて（記録だけ、直していない）
- A は ord を定義 A:def:ord で定義済み。B §3.1 の冒頭は「念のため要点を繰り返す」として A:def:ord を % REF で引いた（重複が気になるなら統合で短縮可）。
- A の front.tex の★一覧は % REF で B・C・D の★を後で列挙する形。B の★は pr:B_cp1、pr:B_sky。

## 自信のない箇所
- 補題 B:lem:resinv・定理 B:thm:residue で、領域 A = {|z|≤r}∖{|w|<s} が境界つき多様体であること、境界の向き（内側の円が時計回り）は基礎1 定理 4.22 の規約（外向き法線を先頭）に合わせたつもりだが、基礎1 の向きの規約の文言は直接は確認していない。
- 有限性の証明（補題 B:lem:key）の定数は明示したが、C_0 が「座標 z_i・枠 e^{(i)} で K_i=z_i^{-1}(閉円板 D(3)) 上の比較定数」であること、∂ψ_k/∂z̄_i の上界 M を K_i 上でとることなど、細部の読み直しを統合でお願いしたい。
- 命題 B:prop:ML(a) の「φ の多項式で割る」議論は Forster の本の §17 の議論（そこは Serre 双対の後で H^1(X,O_D)=0 for deg D>2g−2 を使う）とは違う、自前の論法。正しいと考えているが、査読で確認してほしい（要点：m_{Q*} = Σ c_j m_{j*} は Čech 余鎖レベルで成り立つ。Q≢0。E := NP+(Q) ≥ 0。1/Q 倍が O(D+NP) ≅ O(D+E)）。
- 例 B:ex:genus(2) の g(C/Λ)=1 は基礎3 命題 5.15 と問 19（解答は基礎3 巻末）を引いた。問を引くのが体裁上気になるなら、例 B:ex:MLtorus と基礎3 命題 6.18 からは「dim H^1 = 1」が（6.18 の証明自体が問 19 を使っているので）循環になる点に注意。
- 例 B:ex:rescp1(1) で基礎3 注意 3.16 を「[dz/z] は H^1(CP^1,Ω)≅C の生成元」と要約した（基礎3 例 5.13 の記述に基づく）。注意 3.16 の項番号 (3) は解答 B_sky(c) で引いた。
