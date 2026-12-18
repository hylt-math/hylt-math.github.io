# 担当 C 統合メモ（§5 Riemann–Roch と Serre 双対、§6 種数と応用、solC）

ファイル：partC.tex、solC.tex、check_C.py（`python3 check_C.py` → ALL OK）。
ビルド（wC、他担当のファイルもコピー）：エラー 0、Overfull 0、多重定義 0、未定義は D のラベルだけ（D:sec7, D:thm:abel, canonical, embed, genus0, genus1, jacobi, tori）。
C だけの頁数（front・partA・partB・solA・solB を空にした wC2 のビルド）：26 頁（§5 約 14 頁、§6 約 8 頁、解答 約 4 頁）。図 1 枚（Riemann–Hurwitz の分岐被覆）。

## 1. ラベル一覧
固定ラベル（brief の表）：C:sec5, C:sec6, C:thm:RR, C:thm:serre, C:cor:RR, C:cor:degK, C:cor:meromsec, C:thm:RRvb, C:thm:hodge1, C:thm:RH, C:prop:planegenus。すべて定義済み。

表にないもの：
- 式：C:eq:skyles（摩天楼層の長完全列）、C:eq:ML（HML(D) ≅ H^1(O(D))）、C:eq:mult、C:eq:multpair、C:eq:largedeg（deg D ≥ 2g−1 なら ℓ=deg+1−g、h^1=0）
- 小節：C:ss:RR, C:ss:pair, C:ss:serre, C:ss:pic, C:ss:vb, C:ss:hodge, C:ss:RH, C:ss:genus, C:ss:exist
- 例：C:ex:RRcp1, C:ex:RRtorus, C:ex:MLdim, C:ex:canon（標準因子の例）, C:ex:serrecp1（CP^1 の留数の対＝基礎3 注意 3.16 の 3・5）, C:ex:genus2, C:ex:pic（g≥1 で q ↦ O(q−p) が単射、滑らかには自明）, C:ex:RRvbcp1, C:ex:atiyah（種数 1 の分解しない階数 2 の束）, C:ex:hodgetorus, C:ex:RHpower（z^n と ℘ の分岐 4 点）, C:ex:fermat
- 補題・系・命題：C:cor:RRineq（ℓ(D)≥deg D+1−g、定数でない関数、0 でない有理型 1 形式の存在）, C:lem:OmegaK（O(D+K)≅Ω(D)）, C:def:ML（記号 r_D, HML, π_{D',D}, i_{D',D}）, C:lem:pair, C:lem:inj, C:lem:extend, C:cor:MLcrit（Mittag-Leffler の判定）, C:lem:orders, C:prop:clifford, C:lem:skyE（ベクトル束の摩天楼列）, C:def:degL（直線束・ベクトル束の次数）, C:lem:linesub（直線部分束）, C:cor:RHgenus, C:prop:exist（値・局所座標・主要部・極の位数の指定）, C:prop:algrel（2 つの有理型関数の代数的関係）
- 注意：C:rem:dolb（Čech/留数の対と Dolbeault の対の一致：基礎4 の約束）, C:rem:harm（調和 1 形式 = H^0(Ω)⊕conj）, C:rem:real（H^1_dR(X;R) ≅ H^0(Ω)（Re）、H^1_dR(X;R) → H^1(X,O) は R 同型）, C:rem:GB（Gauss–Bonnet との整合）, C:rem:topRH, C:rem:polar
- 図：C:fig:RH
- 問題（6 問、★2）：pr:C_ellcurve（★基本）, pr:C_MLpoint, pr:C_vb, pr:C_RH（★標準）, pr:C_planeforms, pr:C_gaps

## 2. 引いた前の巻の番号（すべて /home/claude/ref の txt で確認）
- 基礎1：定理 2.40（コンパクト曲面の分類、【文献】）、系 5.30（Σ_g の Betti 数 (1,2g,1)、χ=2−2g）、§10.4・定理 10.10（Gauss–Bonnet）、問 60（調和 1 形式＝正則 1 形式の実部、「Σ_g で dim H^1=2g、正則 1 形式は g 次元（三種の神器1）」の約束）
- 基礎2：命題 3.7（陰関数）、例 3.8、命題 4.15（トーラスの dz̄）、§4.4（「h^{0,1} が種数（三種の神器1）」の約束がある節）、注意 5.2（滑らかには自明だが正則には非同型な直線束）、例 5.7（K_CP1≅O(−2)）、命題 5.8（K_CPn≅O(−n−1)）、命題 5.11（添加公式）、例 5.12（射影超曲面、「平面 d 次曲線の種数は三種の神器1」の約束）、定義 5.22、例 5.23（O(Y)≅O(d)、1 次式の切断）、命題 5.24、§5.7（因子/線形同値 → Pic の全単射を【文献】としていた）
- 基礎3：例 2.6（摩天楼層）、§1（Mittag-Leffler 問題）、§3（Čech）、定理 3.15・注意 3.16（2・3・4・5）、定理 4.1、定理 5.1（de Rham）、定理 5.10（Dolbeault）、命題 5.12（次数 1 の Dolbeault 同型、c_ij=u_j−u_i）、命題 5.15、注意 6.1（滑らかな直線束は c1 で分類）、定理 6.10（Pic(CP^1)）、定義 6.12、命題 6.16、系 6.17、命題 6.18（楕円曲線の ML 問題。「一般には留数のペアリングで判定、Serre 双対 H^1(O)^*≅H^0(K)（三種の神器1）」の約束）
- 基礎4（前提ではなく注意でだけ）：系 6.4（Hodge の定理）、系 6.8（有限性）、定理 6.10（Serre 双対）、例 6.17（CP^1 の Serre 双対の表と「Čech 側の対と Dolbeault 側の対の一致は三種の神器1」の約束）
- 文献（\tC）：Hartshorne IV 定理 5.4（Clifford の等号の場合）、Fulton『Algebraic Curves』第 5 章（Bézout）、Atiyah 1957「Vector bundles over an elliptic curve」（Atiyah の束の名前だけ）

前の巻の約束で C の分として果たしたもの：基礎3 注意 3.16 の 3・5（例 C:ex:serrecp1、系 C:cor:degK の H^1(Ω)≅C）、基礎3 命題 6.18 付近（系 C:cor:MLcrit）、基礎4 例 6.17 の Čech/Dolbeault の対の一致（注意 C:rem:dolb）、基礎1 問 60 の注（定理 C:thm:hodge1、注意 C:rem:harm）、基礎2 §4.4 の h^{0,1}=種数（定理 C:thm:hodge1(b)）、基礎2 例 5.12 の平面曲線の種数（命題 C:prop:planegenus(a)）、基礎2 §5.7 の Div/∼ → Pic の全単射（系 C:cor:meromsec(c)）、基礎2 注意 5.2 の「少なくとも X と同じだけ」の部分（例 C:ex:pic。全部であることは D）。

## 3. A・B の主張をどう使ったか（使った形）
- B:lem:sky(b)：0→L(D)→L(D+p)→C→H^1(O(D))→H^1(O(D+p))→0、H^1(X,C_p)=0。(d) は使わず自分で交代和をとった（RR の証明）。
- B:prop:ellbound：deg D<0 ⇒ ℓ=0、ℓ(D)≤deg D+1（有限性）。
- B:thm:finite：(a) H^0(X,E)、(b) H^1(X,E) 有限次元、(c) H^q=0（q≥2）。ベクトル束 E⊗O(D) にも使う。
- B:def:ML、B:lem:MLdesc(b)（ML(D)=⊕M_p/O(D)_p）、B:lem:MLexact（∂ の核 = r_D(M(X))、∂ は c_{p*}=−π_p のコサイクル B:eq:dpi）、B:prop:ML(b)（∂ は全射）。⇒ 式 (C:eq:ML) HML(D):=ML(D)/r_D(M(X)) ≅ H^1(X,O(D))。Serre 双対の証明で使うのは次元の一致と「H^1 の元＝主要部の類」だけ（∂ の符号は使わない）。注意 C:rem:dolb(c) で ∂μ ↔ −[α_μ] と符号を明記。
- B:def:div（標準因子の定義 (4)）、B:def:OD（Ω(D) の定義、L(D)、ℓ(D)）、B:prop:ODline（(b) 層 O(D)＝直線束の切断の層、Ω(D)↔K_X⊗O(D)；(c) O(D)≅O(D')⟺D∼D'、O(D)⊗O(D')≅O(D+D')）、B:thm:residue、B:cor:degprin、B:lem:nonconst（定数でない関数）、B:def:genus。B:rem:respair と同じ対 ⟨π,ω⟩（主要部を先、1 形式を後）の順にそろえた。
- A：A:thm:normal、A:thm:degree（ファイバーの e の和 = 次数）、A:prop:merommap、A:cor:nonconst（次数 ≤g+1 の写像。C では再証明せず引用）、A:prop:riemineq、A:lem:pullback（Riemann–Hurwitz の局所式）、A:ex:forms（CP^1 の (dz)）、A:ex:plane（(a) アフィンでの滑らかさ、(c) 連結性）、A:ex:proj（射影は次数 d、e＝根の重複度）、A:ex:fermat、A:ex:hyperell（(b) ファイバーと分岐、(c) 分岐値 2g+2 個、u=1/x, v=y/x^{g+1} の貼り合わせ）、A:ex:hyperforms（x^k dx/y の位数 g−1−k / 2(g−1−k)）、A:ex:torus。
- 超楕円曲線の正則 1 形式の基底は A:ex:hyperforms が独立性まで示しているので、C では「h^0(Ω)=g によって基底になる」と一言で結んだ（当初 ★問題にする予定だったが A と重なるので、★問題は C_RH に替えた）。

## 4. 記号の決定（統合でそろえる）
- 主要部：\ML は B と同じ \providecommand{\ML}{\mathcal{M\!L}}。ML(D)（B と同じ。X は書かない）。
- \HML = H^1_{ML}：HML(D):=ML(D)/r_D(M(X))。r_D(f)=f の D 主要部。π_{D',D}: ML(D)→ML(D')、i_{D',D}: HML(D)→HML(D')（D≤D'）。
- 留数の対 ⟨μ,ω⟩:=Σ_p Res_p(μ_p ω)（B と同じ順）。ι_D: H^0(Ω(−D)) → HML(D)^*。m_f：f を掛ける同型 ML(D)→ML(D−(f))。
- Dolbeault：\Hdol = H_{\dbar}（\Hdol^{0,1}(X,E)）。B は H^{0,1}_{\dbar} と書いているので統合でどちらかにそろえてよい（C は \Hdol だけ置き換えればよい）。Dolbeault の対 ⟨[α],ω⟩_Dol := ∫ ω∧α、ベクトル束では Φ_E(s)([α]) = ∫ s∧α。
- E(D)：ベクトル束 E の、成分が O(D) の有理型切断の層（= E⊗O(D)）。直線束 L のときは L(D)=H^0(O(D)) と紛れるので L⊗O(np) と書いた。
- deg L := 有理型切断の因子の次数（= ∫c1）、deg E := deg det E（定義 C:def:degL）。
- 射影：A に合わせて ϖ（Fermat の例だけ π と書いた。統合で ϖ にしてもよい）。
- マクロ（partC.tex・solC.tex 冒頭の \providecommand）：\ML（B と同一定義）、\HML、\Hdol。

## 5. D に伝えること
- 系 C:cor:degK は h^0(K)=g、deg K=2g−2 に加えて「留数の和が H^1(X,Ω)≅C を与える」も含む。
- 注意 C:rem:real：実数値の閉 1 形式の類はちょうど [2Re ω]、H^1_dR(X;R) → H^{0,1} ≅ H^1(X,O) は R 線形同型。Pic^0 = H^1(O)/H^1(Z) の格子の議論に使える（D の §7 の ρ の同型の証明と同じ内容なので、引用しても自前でもよい）。
- 問 C_MLpoint(b)：g≥1 なら全ての p で ℓ(K−p)=g−1（K は基点をもたない）。D:thm:canonical の前半と同じ。問 C_vb(c)：deg L≥2g なら L は各点で 0 にならない切断をもつ。
- 命題 C:prop:exist（値・局所座標・主要部・2g 以上の極の位数）、C:prop:algrel（代数的関係）、C:prop:clifford（Clifford の不等式）、例 C:ex:pic（g≥1 で X→Pic, q↦O(q−p) は単射で、像は滑らかに自明）。
- C は「g=0 なら X≅CP^1」「超楕円 ⟺ 次数 2 の写像」「射影埋め込み」は D の定理として前方参照している（D:thm:genus0, D:thm:canonical, D:thm:embed, D:thm:genus1）。
- 例 C:ex:RHpower(2)：℘ は偶関数で、次数 2 の写像の分岐点は 0 と 3 つの半周期（RH から）。

## 6. 他担当のファイルについて（記録だけ、直していない）
- 最初のビルド時に partB.tex で Overfull 2 件（33 行目、494 行目付近）があったが、最終ビルドでは 0（B が直したと思われる）。
- A の §1 は主要部の空間を \cP(D)、障害を \ob と書き、B は ML(D)、∂ と書いている。統合で記号をそろえる必要があるかもしれない（C は B の記号に合わせた）。
- A:ex:hyperforms と A:cor:nonconst が C の内容（超楕円曲線の正則 1 形式、次数 ≤g+1 の写像）を先に証明しているので、C は引用に切り替えた。

## 7. 自信のない箇所
- 注意 C:rem:dolb の符号：Stokes の向き（∂(X∖∪Δ_p) = −∪∂Δ_p）と d(Fω)=∂̄F∧ω=−ω∧∂̄F から ∫ω∧α_μ = +2πi⟨μ,ω⟩。基礎3 命題 5.12 の c_ij=u_j−u_i と B の c_{p*}=−π_p で ∂μ ↔ −[α_μ]。手で 2 回確かめたが、基礎4 定理 6.10 の対の順序（α∧β か β∧α か）とは確かめていない（符号だけの問題）。
- 定理 C:thm:RRvb(b) の Φ_E の well-definedness の符号（s∧∂̄u = −d⟨s,u⟩）は積分が 0 になることにしか使わないので影響なし。
- 定理 C:thm:hodge1(d) は「X は向きづけられた閉曲面なので Σ_h と微分同相」に基礎1 定理 2.40（【文献】、brief で引用可）を使う。
- 例 C:ex:atiyah の「H^1 は被覆についての極限なので、ある被覆のコサイクルで表せる」は基礎3 §3 の定義による（基礎3 命題 3.7 は細分写像の単射性）。δ(1)=±ξ の符号は規約によるので ± と書いた。
- 命題 C:prop:planegenus(a) の連結性は A:ex:plane(c)（A:prop:planeconn）に依存。
- 頁数は C 単独で 26 頁（目標約 30 頁より少し少ない）。内容は brief の項目をすべて含む。
