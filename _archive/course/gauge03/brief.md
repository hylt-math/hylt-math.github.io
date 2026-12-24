# 教材「ゲージ理論 第3巻　Seiberg–Witten 理論」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：ゲージ理論」（全4巻、_data/course.yml の key: gauge）の第3巻。1 主束・Yang–Mills・instanton、2 Donaldson 理論（どちらも公開済み）→ **3 Seiberg–Witten 理論** → 4 Morse 理論から Floer 理論へ。
- 読者は森（元博士課程）。方針：**柱（下の表の\tP の定理）は完全に証明する**。長い部分（連結和での消滅、blow-up 公式、SW⇒Gr、Kazdan–Warner の存在）は要点と流れを示し、文献の該当箇所を挙げる（章のレベル。番号に確信がなければ\tQ）。証明しないのは「引用してよい範囲」に挙げたものだけで、\tC と出典を付ける。章ごとの対応表は作らない（森の指示）。
- **前提：ゲージ1・2、指数定理1**（と、それらの前提の基礎1・2・4）。§6 の一部で三種の神器2 系 5.10（曲面の Hodge 指数定理）を引く。表紙と前提欄にはこう書く。
- 前の巻の本文テキスト（**番号は必ずここで確かめる**）：/home/claude/ref/gauge-01-v1-ja.txt＝ゲージ1、gauge-02-v1-ja.txt＝ゲージ2、shisu-01-v1-1-ja.txt＝指数定理1、course-01-v3-ja.txt＝基礎1、kiso-02-v2-ja.txt＝基礎2、kiso-03-v2-ja.txt＝基礎3、kiso-04-v2-ja.txt＝基礎4、sanshu-02-v1-ja.txt＝三種の神器2。ソースは ../gauge01、../gauge02、../shisu01、../kiso04、../sanshu02 など。引用の形は「ゲージ2 定理 2.8」「指数定理1 定理 3.22」「基礎4 定理 6.2」。
- 体裁と作り方の見本は ../gauge02（front.tex、partA〜D、solA〜D、back.tex、integ_notes_X.md）。前文は pre_gauge03.tex（ゲージ2 と同じマクロに \fs＝𝔰、\SW、\PD、\can を追加。用意ずみ）。記号・用語は ../gauge02/typo_decisions.md に従う（\varepsilon、\dd、「貼り合わせ」「一般の計量」「Lie 環」、人名の連結は `--`、作業メモを本文に出さない、検算は「（計算機の記号計算で確かめた）」）。

## 前の巻の約束（ref で文脈を確かめてから果たす）
- ゲージ2 §7.8・§7.9「第 3 巻への予告」（方程式、次元、|φ|²≤max(0,−s)、b_+≥2 での不変量、Kähler 曲面での非消滅、psc で消滅、対角化定理の別証明、Thom 予想、シンプレクティック多様体（Taubes）、Witten の予想）。**10/8 定理だけは別シリーズ「Seiberg–Witten 理論とホモトピー論」（全3巻、予定）で扱うことにした**ので、この巻では §7 の最後で予告にとどめる（主張と、Pin(2) 対称性・有限次元近似という証明の鍵を 1 段落）。front か §7 で「ゲージ2 の予告から変えた点」を一言ことわる。
- 指数定理1 §7 の「Seiberg–Witten 方程式（ゲージ理論3 への予告）」：ind_ℂ D_A=(c_1(L)²−σ)/8、d(𝔰)=(c_1(L)²−2χ−3σ)/4。
- 基礎1 の Λ⁺ の節の予告（「Seiberg–」を検索）。

## 規約（全担当共通。A が front の規約表に書く。すべて統括が計算機でも確かめた）
- X：向きづけられた連結な閉 4 次元 Riemann 多様体、s（=scal）はスカラー曲率、χ、σ=b_+−b_−、b_1、b_±。Clifford 規約は指数定理1（v·v=−|v|²、c(v)=ext_v−ext_v^*、Γ=−e_1e_2e_3e_4、S^±={Γ=±1}）。2 形式は c(e^i∧e^j)=c_ic_j（i≠j）で作用。S^+ の上で c_1c_2=c_3c_4、よって Λ⁻ は S^+ に 0 で作用し、**c: iΛ⁺ ≅ {S^+ のトレース 0 の Hermite 変換}**。ノルムは |e^i∧e^j|=1 で **|c(η)|²_{End S^+}=4|η|²**、作用素ノルム |c(η)|_{op}=√2|η|（η∈iΛ⁺）。
- spin^c 構造 𝔰：スピノル束 S=S^+⊕S^-（指数定理1 定義 3.28）、行列式直線束 L=det S^+=det S^-、c_1(𝔰):=c_1(L)。L のユニタリ接続 A（**接続はつねに L の上の接続**。F_A∈iΩ²、c_1(L)=[i/(2π) F_A]）、spin^c 接続 ∇_A、Dirac 作用素 D_A=D_A^+⊕D_A^-。A'=A+a（a∈iΩ¹）なら ∇_{A'}=∇_A+½a、D_{A'}=D_A+½c(a)。F^{E/S}=½F_A。
- **Lichnerowicz（Weitzenböck）**：D_A^2=∇_A^*∇_A+s/4+½c(F_A)、S^+ の上では c(F_A)=c(F_A^+)。
- 2 次写像 **σ(φ)∈iΩ⁺**：c(σ(φ))=φ⊗φ^*−½|φ|²（(φ⊗φ^*)ψ=φ⟨ψ,φ⟩、⟨,⟩ は第 1 変数について複素線形）。|σ(φ)|²=|φ|⁴/8、⟨c(σ(φ))φ,φ⟩=½|φ|⁴。（符号数 σ と紛れるところでは σ(X) と書く。）
- **方程式**（𝔰、計量 g、摂動 η∈Ω⁺(X;ℝ)）：D_A^+φ=0、**F_A^+=σ(φ)+iη**。η=0 が元の SW 方程式。
- ゲージ群 𝒢=Map(X,U(1))、作用は右から **u·(A,φ)=(A+2u^{-1}du, u^{-1}φ)**（ゲージ1 の u·A=u^{-1}Au+u^{-1}du を S の上の接続に使った形）。無限小作用 ξ=if ↦ (2dξ, −ξφ)。既約＝φ≢0（安定化部分群は自明）、可約＝φ≡0（安定化部分群 U(1)）。可約解：F_A^+=iη。
- 配置空間 𝒞=𝒜×Γ(S^+)、𝒞^*（φ≢0）、ℬ=𝒞/𝒢、ℬ^*、モジュライ空間 ℳ(𝔰,g,η)⊂ℬ、既約な部分 ℳ^*。Sobolev 完備化はゲージ2 と同じ（l≥2、𝒞_l、𝒢_{l+1}⊂C⁰）。ゲージ1・2 の計量の空間 𝒞（cC）と記号が衝突するので、配置空間は \cC、計量の空間は \mathrm{Met} と書く。
- 線形化の複体：0→iΩ⁰→iΩ¹⊕Γ(S^+)→iΩ⁺⊕Γ(S^-)→0、第 2 の写像 (a,ψ)↦(d^+a−dσ_φ(ψ), D_Aψ+½c(a)φ)。
- **次元** d(𝔰)=2N−(1−b_1+b_+)=(c_1(L)²−2χ−3σ)/4、N:=ind_ℂ D_A^+=(c_1(L)²−σ)/8。
- **摂動つきの評価**：|φ|² ≤ max(0, max_X(−s+2√2|η|))。η=0 で |φ|²≤max(0,−s_min)。L² 評価（η=0）：‖F_A^+‖² ≤ ⅛∫ s_-²（s_-=max(0,−s)）、位相の式 ‖F_A^+‖²−‖F_A^-‖²=4π² c_1(L)²。
- **壁**：b_+=1 のとき、向きを決めた単位（または [ω_g]·H>0 で正規化した）自己双対調和形式 ω_g について、可約解がある ⟺ 2πc_1(L)·[ω_g]+∫η∧ω_g=0。
- **ホモロジーの向き**：H¹(X;ℝ)⊕ℋ⁺ の向き（ゲージ2 §5 と同じ）。D_A の部分は複素の向き。
- **概複素の公式**：X に g と両立する概複素構造 J、ω(u,v)=g(Ju,v)（ω=e^{12}+e^{34}、e_2=Je_1、e_4=Je_3、|ω|=√2、vol=ω²/2、Λω=2）。標準 spin^c 構造 𝔰_can：S^+=Λ^{0,0}⊕Λ^{0,2}、S^-=Λ^{0,1}、L=K^{-1}。c(ω)=−2i（Λ^{0,0} 上）、+2i（Λ^{0,2} 上）。(0,1) 形式 θ について c(θ)·1=√2θ、(0,2) 形式 μ について c(μ)·1=2μ。𝔰_E:=𝔰_can⊗E：S^+=E⊕(E⊗K^{-1})、L=K^{-1}⊗E²、d(𝔰_E)=E·E−K·E。φ=(α,β) について **σ(φ)=(i/4)(|α|²−|β|²)ω+(σ(φ)^{0,2}−その複素共役)、σ(φ)^{0,2}=½\bar αβ**。したがって F_A^+ の ω 成分は (i/4)(|α|²−|β|²)ω、F_A^{0,2}=½\bar αβ（η=0）。
- マクロは pre_gauge03.tex のもの。足りなければ自分のファイルの冒頭で \providecommand し integ_notes に書く。

## 主定理と固定ラベル（並行執筆のため固定。他担当のラベルはこの表の名前で \ref してよい。表にないラベルを他担当が使うときは `% REF` コメントをつけて文章で書く）
| ラベル | 担当 | 主張 |
|---|---|---|
| A:sec1 / A:sec2 | A | §1 主題と地図 / §2 spin^c 構造と Dirac 作用素 |
| A:ss:main | A | §1 の主定理の一覧の小節 |
| A:prop:spinc | A | spin^c 構造の存在と分類：閉な向きづけられた 4 次元多様体は spin^c 構造をもつ（w_2 が整数類に持ち上がることは\tC）、同型類は H²(X;ℤ) の作用（𝔰⊗E、L↦L⊗E²）で torsor。c_1(L) は特性元（c_1(L)·x≡x·x）で、2 捩れがなければ 𝔰 は c_1(L) で決まり、すべての特性元が現れる |
| A:prop:clifford2 | A | 2 形式の作用：Λ^± と S^±、c: iΛ⁺≅isu(S^+)、ノルムの公式（上の規約） |
| A:lem:sigma | A | σ(φ) の性質：|σ(φ)|²=|φ|⁴/8、⟨c(σ(φ))φ,φ⟩=½|φ|⁴、dσ_φ の公式、固有性 |
| A:lem:cliffiso | A | φ≠0 の点で T^*_xX→S^-_x、a↦c(a)φ は実線形同型（|c(a)φ|=|a||φ|） |
| A:prop:lich | A | D_A²=∇_A^*∇_A+s/4+½c(F_A)、D_{A+a}=D_A+½c(a) |
| A:prop:index | A | N=ind_ℂ D_A^+=(c_1(L)²−σ(X))/8（指数定理1 定理 4.1 から） |
| A:prop:conj | A | 電荷共役：反線形同型 J: S(𝔰)→S(\bar𝔰)、L↦L^{-1}、c と可換、σ(Jφ)=−σ(φ)。スピン構造での四元数構造（Pin(2) の予告） |
| A:prop:acx | A | 概複素の公式（上の規約の c(ω)、√2、2、σ(φ) の成分）。Kähler なら D_A=√2(\bar∂_B+\bar∂_B^*)（A=A_can⊗B²、指数定理1 命題 3.27 から） |
| B:sec3 / B:sec4 | B | §3 方程式とモジュライ空間の局所構造 / §4 コンパクト性 |
| B:prop:gauge | B | 方程式のゲージ不変性、安定化部分群、Coulomb ゲージ：各 [A] に d^*(A−A_0)=0 の代表があり、残るゲージ変換は U(1)×H¹(X;ℤ)（調和的な u）。可換なので大域的なゲージ固定ができる |
| B:prop:energy | B | エネルギー恒等式：∫(|D_Aφ|²+½|F_A^+−σ(φ)|²·(適切な係数))=∫(|∇_Aφ|²+s/4|φ|²+⅛|φ|⁴·(係数)+…)+位相項（係数は計算して確定） |
| B:thm:local | B | スライスと局所模型：ℬ^*_l は Hausdorff な Hilbert 多様体、解での複体は楕円型で指数 d(𝔰)、Kuranishi の模型。正則（H²=0）な既約解の近くで ℳ は d(𝔰) 次元の滑らかな多様体（ゲージ2 定理 2.8・2.14 の証明を U(1)＋スピノルの場合に直して完全に） |
| B:thm:trans | B | **横断性**：g を固定。一般の（第 2 類の）η について ℳ^*(𝔰,g,η) は d(𝔰) 次元の滑らかな多様体（空かもしれない）。証明：径数つき写像の全射性は A:lem:cliffiso と Dirac 方程式の一意接続性（\tC：Aronszajn）、Sard–Smale（ゲージ2 定理 4.3）。道 (g_t,η_t) についての径数つきの形も |
| B:prop:reducible | B | 可約解がある (g,η) は、c_1(L) と g で決まる余次元 b_+ のアフィン部分空間 {η : η の調和部分=−2πc_1(L)_g^+}。b_+≥1 なら一般の η で可約解なし。b_+≥2 なら一般の道 (g_t,η_t) も可約解を避ける。b_+=0 ならつねに H¹(X;ℝ)/H¹(X;ℤ)（b_1=0 なら 1 点、捩れを除く説明つき）だけ可約解がある |
| B:prop:orient | B | 向き：行列式直線束（ゲージ2 §5）の自明化はホモロジーの向きで決まる（作用素を (d^*+d^+)⊕D_A に 0 階の摂動で変形し、D_A は複素線形なので標準的な向き） |
| B:prop:apriori | B | **先験的評価**：上の規約の評価（最大値原理。完全に） |
| B:thm:compact | B | **コンパクト性**：ℳ(𝔰,g,η) はコンパクト。g_t、η_t がコンパクトな径数集合を動く合併もコンパクト。証明は Coulomb ゲージ・調和部分の格子での正規化・楕円型のブートストラップ（L^p の楕円評価だけ\tC） |
| B:prop:finite | B | 有限性：g、η を固定して ℳ(𝔰,g,η)≠∅ かつ d(𝔰)≥0 となる 𝔰 は有限個 |
| B:cor:psc | B | s>0 の計量なら η=0（と十分小さい η）で解は可約解だけ。b_+≥1 で小さい一般の η なら ℳ=∅ |
| C:sec5 | C | §5 Seiberg–Witten 不変量 |
| C:def:sw | C | b_+≥2、ホモロジーの向きを固定。U(1) 束 \tildeℳ=（解）/𝒢⁰→ℳ（𝒢⁰ は基点つきゲージ群）、h=その c_1。SW_X(𝔰)=∫_ℳ h^{d/2}（d(𝔰)≥0 偶数）、それ以外は 0。基本類（SW≠0 の c_1(L)）、単純型（SW≠0⇒d=0） |
| C:thm:inv | C | **不変性**：SW_X(𝔰) は一般の (g,η) によらず、向きとホモロジーの向きを保つ微分同相で不変。SW≠0 なら**すべての** (g,η) で ℳ(𝔰,g,η)≠∅ |
| C:thm:props | C | 性質：基本類は有限個、SW(\bar𝔰)=(−1)^{(χ+σ)/4}SW(𝔰)（符号の内訳：N、h^{d/2}、H⁰、H¹⊕H⁺）、psc の計量があれば SW≡0（b_+≥2） |
| C:thm:wall | C | **壁越え公式**：b_+=1、b_1=0、N≥1（d=2N−2≥0）。二つの部屋の不変量 SW^± の差は ±1。証明：1 径数族の中の可約解の近くを Kuranishi の模型で調べ、壁を横切る合併モジュライは CP^{N−1} 上の錐、∫_{CP^{N−1}}h^{N−1}=±1（完全に。可約点で D_A が全射になるよう一般の道を選ぶことも示す） |
| C:thm:consum | C | 連結和：X=X_1#X_2、b_+(X_i)≥1 なら SW≡0（要点＋\tC） |
| C:thm:blowup | C | blow-up 公式：X#\overline{CP}² で SW(𝔰̃_{±})=±SW(𝔰)、c_1=c_1(𝔰)±E（一般には c_1(𝔰)+(2k+1)E の形も）（要点＋\tC：Fintushel–Stern） |
| D:sec6 | D | §6 シンプレクティック多様体と Kähler 曲面 |
| D:prop:symdirac | D | シンプレクティック多様体（概 Kähler）：u_0=1∈Λ^{0,0} について ∇_{A_0}u_0∈Λ^1⊗Λ^{0,2} となる K^{-1} の接続 A_0 が一意にあり、dω=0 から D_{A_0}u_0=0。D_A(α,β)=√2(\bar∂_Bα+\bar∂_B^*β)（完全に） |
| D:lem:symid | D | **基本恒等式**：摂動 iη=F_{A_0}^+−(ir/4)ω、φ=√r(α,β) の解について ‖∇_Bα‖²+(r/4)∫((1−|α|²)²+|β|²+|α|²|β|²)=2πE·[ω]+2Re∫⟨N(∂_Bα),β⟩（下の「統括の計算」参照。係数は再計算して確かめる） |
| D:thm:taubes | D | **Taubes の定理（1994）**：X を b_+≥2 の閉シンプレクティック 4 次元多様体（向きは ω²）とする。SW(𝔰_can)=±1。SW(𝔰_E)≠0 なら 0≤E·[ω]≤K·[ω] で、左の等号は E 自明、右の等号は E=K のときに限る。証明は D:lem:symid から完全に（r が大きいとき解は一意・非退化） |
| D:cor:symp | D | 系：b_+≥2 のシンプレクティック多様体は psc の計量をもたない、3CP² はシンプレクティック構造をもたない（3CP² の psc は\tC：Gromov–Lawson・Schoen–Yau。概複素構造はもつ：c²=2χ+3σ=19=9+9+1）、K·[ω]≥0 |
| D:thm:swgr | D | SW⇒Gr（Taubes）：主張と要点（\tC） |
| D:prop:kahlersol | D | **Kähler 曲面の解（η=0）**：𝔰_E の既約解では α≡0 か β≡0 で、c_1(L)·[ω]<0 なら β=0・α は E の正則切断（\bar∂_B²=0）、>0 なら α=0・\barβ は K⊗E^{-1} の正則切断。とくに ℳ(𝔰_E,g,0) が空でなければ E か K−E は有効因子を含む（E、K−E の正則構造つき）。c_1(L)·[ω]>0 かつ (K−E)·[ω]<0 なら ℳ=∅（C の Thom 予想で使う：c_1(L)=−K、K·[ω]<0 のとき ℳ(𝔰_can,g,0)=∅） |
| D:thm:vortex | D | c_1(L)·[ω]<0 のとき ℳ(𝔰_E,g,0)≅{E を類にもつ有効因子}（b_1=0 での形が簡単。一意性は最大値原理で証明、存在は\tC：Kazdan–Warner、Bradlow） |
| D:thm:gentype | D | **極小一般型曲面**（K nef、K²>0、b_+≥2）の基本類は ±K だけ（Hodge 指数定理＝三種の神器2 系 5.10。完全に）。系：K_X は符号を除いて微分同相不変。K3 の基本類は 0 だけで SW=±1 |
| C:sec7 | C | §7 トポロジーへの応用（ファイルは partE.tex・solE.tex、担当 C） |
| C:thm:adj | C | **随伴不等式**：b_+≥2、SW(𝔰)≠0、Σ⊂X は種数 g≥1 の連結な埋め込み曲面、Σ·Σ≥0 ⇒ 2g−2≥Σ·Σ+|c_1(L)·Σ|。Σ·Σ=0 は首を伸ばす L² 評価で完全に、Σ·Σ=n>0 は blow-up（C:thm:blowup）で帰着 |
| C:thm:thom | C | **Thom 予想（Kronheimer–Mrowka）**：CP² の中の次数 d≥1 の滑らかな曲線と同じホモロジー類の連結な埋め込み曲面の種数は (d−1)(d−2)/2 以上。壁越え公式と D:prop:kahlersol から完全に（下の「統括の計算」） |
| C:thm:diag | C | **対角化定理の別証明**：b_1=0 で交叉形式が負定値なら、すべての特性元 c で c²≤−b_2。Elkies の定理（\tC）で Q_X≅−I（完全に。b_1=0 でよく、ゲージ2 定理 7.8 の単連結の仮定より広い） |
| C:cor:exotic | C | K3#\overline{CP}² と 3CP²#20\overline{CP}² は同相だが微分同相でない（SW による証明）、Kähler 曲面の微分同相型 |
| C:ss:preview | C | Witten の予想（\tK、式を書く）、10/8 定理と「SW 理論とホモトピー論」シリーズへの予告、第4巻（SW Floer・Monopole Floer）への予告 |

## 統括の計算（担当はこれを出発点に、各行を自分で導き直してから本文に書く。誤りがあれば直して integ_notes に記録）
1. 先験的評価：D_Aφ=0 と Lichnerowicz、F_A^+=σ(φ)+iη から ∇_A^*∇_Aφ+s/4φ+¼|φ|²φ+(i/2)c(η)φ=0。½Δ|φ|²=Re⟨∇^*∇φ,φ⟩−|∇φ|²（Δ=d^*d≥0）。最大点で ¼|φ|²≤−s/4+(√2/2)|η|。
2. 横断性：(a,ψ,η')↦(d^+a−dσ_φψ−iη', D_Aψ+½c(a)φ) の余核 (ζ,χ)：η' を動かして ζ=0。a を動かして φ≠0 の点で χ=0。ψ を動かして D_A^-χ=0。φ≢0 は開集合で 0 でないので一意接続性で χ=0。
3. 壁越え：b_+=1、b_1=0。壁を横切る道 t で可約解 A_0（t=0）、ker D_{A_0}=ℂ^N、coker=0、H⁺=ℝ。t 方向が H⁺ を張るので、合併モジュライの既約な部分は [A_0] の近くで t=q(ψ)+O(3)、ψ∈ℂ^N∖0 を U(1) で割ったもの＝CP^{N−1}×(0,ε)。t の符号は一定とは限らないが、合併モジュライ（1 次元高いコンパクトな多様体から錐の近傍を切り取ったもの）の境界を数えればよい。
4. 対角化：b_1=b_+=0。N=(c²+n)/8（n=b_2=b_−）、d=2N−1。N≥1 とすると、可約解は 1 点（捩れの説明つき）、一般の η で D_A は可約解で全射（A は η で決まり、a を coclosed に動かすと D_Aψ の全射性が 2. と同じ議論で出る）、ℳ は境界の近くが CP^{N−1}×(0,ε) のコンパクト多様体になり、∫_{CP^{N−1}}h^{N−1}=±1≠0 が Stokes に矛盾。よって c²≤−n。
5. Taubes：F_A=F_{A_0}+2F_B。解の方程式は iΛF_B=(r/4)(1−|α|²+|β|²)、F_B^{0,2}=(r/4)\bar αβ、\bar∂_Bα=−\bar∂_B^*β。(i) ‖∇_Bα‖²=2‖\bar∂_Bα‖²+∫iΛF_B|α|²（概 Kähler で成り立つ）、(ii) ∫iΛF_B=2πE·[ω]、(iii) 2‖\bar∂_Bα‖²=−2Re∫⟨\bar∂_B\bar∂_Bα,β⟩、\bar∂_B\bar∂_Bα=F_B^{0,2}α−N(∂_Bα)。まとめて D:lem:symid。|2N(∂_Bα)·β|≤½|∇_Bα|²+C|β|²、r>4C で吸収 ⇒ E·[ω]≥0、=0 なら ∇_Bα=0、|α|=1、β=0。とくに可約解（α=β=0）は r が大きければ 𝔰_can では起きない。E·[ω]≤K·[ω] は電荷共役（\bar{𝔰_E}=𝔰_{K−E}、C:thm:props）から。非退化は同じ計算を線形化に行う（核の元 (b,(a,β)) が 0）。
6. Kähler（η=0）：\bar∂_B\bar∂_Bα+\bar∂_B\bar∂_B^*β=0、F_B^{0,2}=¼\bar αβ、β と内積をとって ¼∫|α|²|β|²+‖\bar∂_B^*β‖²=0。c_1(L)·[ω]=−(1/(8π))∫(|α|²−|β|²)ω∧ω。
7. 極小一般型：K+εω_0 は Kähler 類（ε>0）。基本類 𝔰_E について、各 ε で E か K−E が有効因子の類で ω_ε 次数が K の半分以下。ε→0 で D∈{E,K−E}、0≤K·D≤½K²。d(𝔰_E)=D²−K·D≥0。Hodge 指数 D²K²≤(K·D)² から K·D=0 か K·D≥K²、後者は矛盾、よって D²≥0・K·D=0 から D は数値的に自明、有効なので D=0。
8. 随伴不等式（Σ²=0）：Σ の近傍の境界 Σ×S¹ のところに首 [0,R]×S¹×Σ（Σ は面積 1・定曲率、s=4π(2−2g)、S¹ の長さ 1）を入れた計量 g_R。SW≠0 なので η=0 で解がある（可約でもよい）。2‖F^+‖²≤¼∫s_-²≤4π²(2g−2)²R+C、‖F_A‖²=2‖F^+‖²−4π²c_1² 、‖F_A‖²≥∫_首|F_A|²≥R(2πc_1(L)·Σ)²。R→∞。
9. Thom 予想：d≥4 とする（d≤3 は g≥0・d=3 は別に扱う：種数 0 だと…；d=3 の場合の議論も与える。必要なら\tC：Kervaire–Milnor）。X̃=CP²#n\overline{CP}²、n=d²、Σ̃=Σ−ΣE_i（種数同じ、Σ̃²=0）。c=c_1(K^{-1})=3H−ΣE_i、c²=9−n、d(𝔰)=0、N=1、b_+=1。c·Σ̃=3d−d²<0。(i) Kähler 計量（類 H−εΣE_i、c·[ω]>0）で D:prop:kahlersol により ℳ(η=0)=∅、この部屋の不変量は 0。(ii) g_R の [ω_R]（[ω_R]·H=1 で正規化）は ‖ω_R‖²=[ω_R]²≤1 なので ([ω_R]·Σ̃)²≤1/R→0、極限の類は光錐の上で PD[Σ̃] の正の倍数、よって R が大きいと c·[ω_R]<0。(iii) 壁越えで SW=±1 の部屋、解があり、8. の評価で 2g−2≥|3d−d²|。g=0 のときの扱いは 8. で g≥1 をどこで使ったか確かめて書く。

## 構成（全7節）と担当
4 担当は**並行に**書く。上の表のラベル名と規約を守り、他担当の結果は表の主張の範囲でだけ使う。各担当は integ_notes_X.md に、進捗欄（区切りごとに更新。途中で止まっても後任が再開できるように）、自分のラベル一覧（表にないものも）、確かめた前の巻の番号、設計判断、他担当の主張をどう使ったか、引用（\tC）にしたものと出典、を書く。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 28 頁、問題 5 問・★2）
- front.tex：../gauge02/front.tex と同じ体裁。表紙は「教材：ゲージ理論」「第 3 巻」「Seiberg–Witten 理論」「全 7 節／全問に途中式つきの解答」「執筆：Claude ／ 企画：森」「2026 年 12 月 25 日（v1）」と注意の枠、要約段落（前提はゲージ1・2、指数定理1）。「この巻で分かるようになること」（5〜6 項目）、「前提と読み方」、「この巻で証明する範囲」（表 A:tab:scope と、読めるようになる教科書（Morgan の SW の本、Nicolaescu、Kronheimer–Mrowka の序盤）の短い段落。章ごとの対応表は作らない）、全 7 節の地図、目次、「規約の表」（A:tab:conv。上の規約。他書との違い：接続を S^+ の行列式の平方根で書く流儀、F_A^+=σ(φ) の係数の違い、Morgan・Witten・Kronheimer–Mrowka）。★問題の一覧は統合時に直すので仮でよい。
- §1 主題と地図：Donaldson 理論の何が重かったか（泡、SU(2)、端）と SW がどう軽くするか（表）、1994 年の経緯、方程式を一目で（ℝ⁴ での具体形を成分で書く）、a priori 評価の意味、主定理の一覧（A:ss:main）、証明の地図（依存の図、tikz 1 枚）、Donaldson 理論との比較表、この巻のあと（第4巻、「SW 理論とホモトピー論」シリーズ）。
- §2 spin^c 構造と Dirac 作用素：Spin^c(4) と U(2)×U(2) の記述、スピノル束としての定義（指数定理1 定義 3.28）との関係、存在と分類（A:prop:spinc）、例（CP²、K3、S⁴、概複素多様体、スピン多様体）、2 形式の作用（A:prop:clifford2）、σ(φ)（A:lem:sigma）、A:lem:cliffiso、spin^c 接続と D_A、Lichnerowicz（A:prop:lich）、指数（A:prop:index）と例の数値、電荷共役（A:prop:conj）、概複素の公式（A:prop:acx）。
- 計算は sympy で検算し check_A.py に残す。

### 担当 B：§3〜§4（partB.tex）、solB.tex（約 28 頁、問題 6 問・★2）
- §3 方程式とモジュライ空間の局所構造：配置空間とゲージ群（B:prop:gauge）、方程式の変分的な意味（B:prop:energy）、線形化の複体と楕円性・指数、スライスと局所模型（B:thm:local）、可約解（B:prop:reducible）、横断性（B:thm:trans）、向き（B:prop:orient）、可約解の近くの模型（一般論だけ。壁越えは C）。
- §4 コンパクト性：先験的評価（B:prop:apriori）、L² 評価と位相の式、コンパクト性（B:thm:compact）、instanton の場合に何が違うか（泡が立たない理由：共形不変性の比較）、有限性（B:prop:finite）、psc（B:cor:psc）、平坦な ℝ⁴ の有限エネルギー解は自明（注意か問題）、径数つきのコンパクト性。
- 問題 6 問（★2）。check_B.py。

### 担当 C：§5（partC.tex・solC.tex、約 16 頁、問題 3 問・★1）、§7（partE.tex・solE.tex、約 17 頁、問題 3 問・★1）
- §5：U(1) 束と h、ℬ^* のホモトピー型（CP^∞×T^{b_1}、短く）、定義（C:def:sw）、不変性（C:thm:inv）、例（psc で 0、S²×S² など b_+=1 の注意）、性質（C:thm:props）、b_+=1 と部屋・壁越え（C:thm:wall）、連結和（C:thm:consum）と blow-up（C:thm:blowup）。b_1>0 の場合は注意で短く。
- §7：対角化定理の別証明（C:thm:diag）、随伴不等式（C:thm:adj）、Thom 予想（C:thm:thom）、エキゾチックな構造（C:cor:exotic）、Kronheimer–Mrowka・Ozsváth–Szabó のシンプレクティック Thom 予想（主張だけ\tC）、Witten の予想、予告（C:ss:preview）。図：首を伸ばす図、b_+=1 の光錐と壁の図。
- check_C.py。

### 担当 D：§6（partD.tex）、solD.tex、back.tex（約 26 頁、問題 4 問・★2）
- §6：概 Kähler 構造と標準 spin^c 構造（A:prop:acx を使う）、D:prop:symdirac、摂動した方程式と D:lem:symid、Taubes の定理（D:thm:taubes）の完全な証明（解の存在・一意・非退化、±1、等号）、系（D:cor:symp）、SW⇒Gr（D:thm:swgr）、Kähler 曲面（D:prop:kahlersol、D:thm:vortex）、極小一般型（D:thm:gentype）と K3、楕円曲面 E(n) の基本類は主張だけ（\tC、SW の生成関数 (t−t^{-1})^{n−2}）、微分同相不変性の系。E(n) の後の結び目手術（Fintushel–Stern）は名前だけ。
- back.tex：参考文献、前提の巻の番号一覧（自分の分を書き、他担当分は統合時にまとめる）、【文献】の一覧、次の巻への橋渡しの表（../gauge02/back.tex の体裁）。文献の候補：Seiberg–Witten 1994（Nucl. Phys. B 426）、Witten 1994（Math. Res. Lett. 1）、Kronheimer–Mrowka 1994（The genus of embedded surfaces in the projective plane, Math. Res. Lett. 1）、Taubes 1994（The Seiberg–Witten invariants and symplectic forms, Math. Res. Lett. 1）、Taubes 1995（More constraints on symplectic forms from Seiberg–Witten invariants, Math. Res. Lett. 2）、Taubes 1996（SW⇒Gr, J. Amer. Math. Soc. 9）、Morgan–Szabó–Taubes 1996（J. Differential Geom. 44）、Ozsváth–Szabó 2000（The symplectic Thom conjecture, Ann. of Math. 151）、Fintushel–Stern 1995（Immersed spheres in 4-manifolds and the immersed Thom conjecture, Turkish J. Math. 19）、Li–Liu 1995（General wall crossing formula, Math. Res. Lett. 2）、Elkies 1995（A characterization of the ℤⁿ lattice, Math. Res. Lett. 2）、Friedman–Morgan 1997（Algebraic surfaces and Seiberg–Witten invariants, J. Algebraic Geom. 6）、Hutchings–Taubes（An introduction to the Seiberg–Witten equations on symplectic manifolds, 1999, IAS/Park City 7）、Kazdan–Warner 1974、Bradlow 1990、Gromov–Lawson 1980、Schoen–Yau 1979、Aronszajn 1957、Furuta 2001、Donaldson 1996（The Seiberg–Witten equations and 4-manifold topology, Bull. AMS 33）、教科書 Morgan 1996、Nicolaescu 2000（Notes on Seiberg–Witten Theory）、Moore（Lectures on Seiberg–Witten Invariants）、Kronheimer–Mrowka 2007（Monopoles and Three-Manifolds）、Gompf–Stipsicz、Lawson–Michelsohn。確かでない書誌には\tQ。
- check_D.py。

## 引用してよい範囲（これ以外は証明する）
- ゲージ1・2、指数定理1、基礎1〜4、三種の神器2 の主張（番号を引く）。
- 関数解析：Banach 空間の陰関数定理、Sard–Smale（ゲージ2 定理 4.3）、Baire。楕円型 L^p 評価、Sobolev 埋め込み（L^p）、Rellich。一意接続性（Aronszajn）。
- 位相：w_2 の整数持ち上げ（Hirzebruch–Hopf、Whitney）、Wu の公式（w_2 と交叉形式）、Freedman の分類、Elkies の定理、psc の連結和（Gromov–Lawson、Schoen–Yau）、曲面・代数曲面の初等事実（CP² の blow-up の Kähler 類の存在、K3 の Hodge 数、極小曲面の K の nef 性の定義）、Kervaire–Milnor。
- 連結和での消滅、blow-up 公式、一般の壁越え公式（b_1>0）、SW⇒Gr、Kazdan–Warner の存在、E(n) の不変量、Witten の予想の状況、シンプレクティック Thom 予想、10/8 定理。

## 分量・体裁
- 全体 100〜115 ページ。問題は全体で 21 問、★必須 8 問（A 5・★2、B 6・★2、C 3+3・★1+1、D 4・★2）。全問に途中式つきの解答。図は必要なところだけ。
- 各節の冒頭に「この節で使う前の巻の番号」、各節の末尾に「要点」（keybox）、「つまずきやすい点」、「問題」。
- 体裁は ../gauge02 と同じ：probl/soll（\begin{probl}{★基本}{A_key} … \end{probl}、\begin{soll}{A_key}）、§7 の問題キーは E_…。\hint、\tC/\tP/\tQ/\tK、手順の見出しは \emph{第 N 段：…。}、文中の写像の式 ${f:X\to Y}$ は `{}` で括る、小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}。定理には\tP か\tC を付ける。節は \section{…}\label{X:secN}（§7 は \label{C:sec7}）、小節は \subsection{…}\label{X:ss:…}。
- 文体：常体（である調）、日本語。人名・定理名は英字。全角の括弧・句読点は「、。（）」。
- ビルド：各担当は自分専用のディレクトリ wX/ に gauge03 の全 .tex と pre ファイル、build_X.sh をコピーし、無い part・sol・front は空ファイルを置き、main_X.tex を build_X.sh でビルドする（他担当の未定義参照は数えない。自分のラベルの未定義・多重定義は 0）。正本のディレクトリではコンパイルしない。エラー 0・Overfull 0 を目標。最終のビルドは統合（統括）が main.tex で行う。
- git、_posts、assets、_data は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。パッケージのインストールはしない（xelatex、python3 の sympy・numpy は使える）。ref のファイルは大きいので grep と範囲を区切った読み方をする。
