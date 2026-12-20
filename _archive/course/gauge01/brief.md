# 教材「ゲージ理論 第1巻　主束・Yang–Mills・instanton」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：ゲージ理論」（全4巻、_data/course.yml の key: gauge）の第1巻。1 主束・Yang–Mills・instanton → 2 Donaldson 理論 → 3 Seiberg–Witten 理論 → 4 Morse 理論から Floer 理論へ。
- 読者は森（元博士課程）。手元に Freed–Uhlenbeck『Instantons and Four-Manifolds』（以下 FU）と Donaldson–Kronheimer『The Geometry of Four-Manifolds』（以下 DK）があり、第1・2巻でこの 2 冊の重要部分が理解できることを期待している。方針：**柱（下の表の \tP の定理）は完全に証明する**（../PLAN_v3.md 追記 2026-12-06）。長い部分・この巻の範囲を越える部分は、要点と流れを示し、2 冊の該当箇所（章・節のレベル。番号に確信がなければ章まで、または\tQ）を挙げる。証明しないのは「引用してよい範囲」に挙げたものだけで、\tC と出典（書名と章）を付ける。
- **前提は基礎1・2・4**（course.yml は「基礎1・2」だが、§5〜§7 の解析で基礎4 の Sobolev 空間・楕円評価を使うので、表紙と前提欄は基礎1・2・4 と書く。公開時に course.yml を直す）。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja＝基礎1、kiso-02-v2-ja＝基礎2、kiso-04-v2-ja＝基礎4、shisu-01-v1-1-ja＝指数定理1、ほか）。ソースは ../vol01_v2、../kiso02、../kiso04。**引く番号は必ず ref テキストで確かめる**（森は基礎の番号に合わせることを望んでいる）。
- 体裁と作り方の見本は既刊の ../sanshu03（front.tex、partA〜D、solA〜D、back.tex、pre_sanshu03.tex）と ../shisu07。この巻の前文は pre_gauge01.tex（すでに用意）。

## 前の巻の約束（ref テキストで文脈を確かめてから果たす）
- 基礎1 §6.6「ゲージ理論への伏線」（4865 行付近）：Bianchi から F=±⋆F ⇒ Yang–Mills、∫|F|² ≥ |∫ tr(F∧F) の定数倍|、等号は（反）自己双対、Λ^± は共形類だけで決まる → B §3 で完全に。
- 基礎1 §9（ゲージ群、A/G、「ゲージ理論1への橋渡し」6890〜6915 行付近）→ A §2。
- 基礎1 §10 の c_2＝インスタントン数（7468 行付近）、Chern–Simons 形式と「(1/24π²)∫_{S³} tr(g^{-1}dg)^3 が g の写像度で整数」【文献】（7518 行付近）→ A §2 で**証明する**（符号まで基礎1 の規約で）。
- 基礎2 の Donaldson–Uhlenbeck–Yau（3265 行付近「ゲージ理論シリーズで扱う」）→ B §3 で Kähler 曲面上の ASD ⟺ 正則構造＋Hermite–Einstein（Λ⁺⊗C の分解の線形代数）を証明し、DUY は\tC で主張を述べ、第2巻の Kähler 曲面の扱いへ送る。
- 基礎4 注意 3.20・§7.4（ゲージ理論の変形複体の予告）→ この巻では §1 の地図と D の back で「第2巻で扱う」と書くだけ（変形複体・次元公式・横断性は第2巻）。

## 規約（全担当共通。A が front の規約表に書く）
- 基礎1 §1.1 の規約表に従う（ref で確かめる）。接続 ∇=d+A、ゲージ変換 A ↦ g^{-1}Ag+g^{-1}dg、曲率 F_A=dA+A∧A、F ↦ g^{-1}Fg、Chern 形式 c(E)=det(I+(i/2π)F)、SU(2) 束で c_2(P)=(1/8π²)∫tr(F∧F)。Hodge 星 ⋆ は基礎1 §6 のもの（マクロ \star）。
- 主に G=SU(2)（ときに SO(3)、U(n)）。随伴束 ad P=P×_{Ad}𝔤、内積 ⟨a,b⟩=−tr(ab)（𝔰𝔲(n) 上、正定値）。|F_A|² はこの内積と計量から。**Yang–Mills 汎関数 YM(A)=∫_X |F_A|² dvol**（1/2 を付けない）。
- 4 次元で Λ²=Λ⁺⊕Λ⁻、F=F⁺+F⁻。tr(F⁺∧F⁺)=−|F⁺|²dvol、tr(F⁻∧F⁻)=|F⁻|²dvol なので **8π²k=∫|F⁻|²−∫|F⁺|²**（k=c_2(P)）。よって YM(A) ≥ 8π²|k|、反自己双対（ASD）F⁺_A=0 なら k ≥ 0 で YM=8π²k。**ASD を主に扱い、instanton＝ASD 接続**とする（DK と同じ。FU の規約との違いは A が規約表の注意で一言）。
- 四元数 x=x_1+x_2 i+x_3 j+x_4 k、向き dx_1∧dx_2∧dx_3∧dx_4、𝔰𝔲(2)≅Im ℍ（Sp(1)=SU(2)）。**標準 instanton は A=Im( x̄ dx /(1+|x|²) )、F_A = dx̄∧dx/(1+|x|²)² で ASD、∫|F|²=8π²、k=1**（統括が sympy で確認済み。⟨a,b⟩=−tr(ab) は Im ℍ 上で 2Re(a b̄)）。B が定義として固定し、A は §1 でこの式を引いてよい。
- ゲージ群 𝒢=Γ(Ad P)（Aut P）、接続の空間 𝒜_P（Ω¹(ad P) 上のアフィン空間）、ℬ=𝒜/𝒢、モジュライ空間 ℳ_k（ASD 接続の同値類）。安定化部分群 Γ_A、既約（SU(2) で Γ_A=±1）。
- Sobolev 空間 L^p_k（DK と同じ記号）。L²_k も L^p_k の特別な場合として書く。基礎4 の H^s との対応（L²_k=H^k）は C が一言。
- マクロは pre_gauge01.tex にあるもの（\cA \cG \cB \cM \HH \su \g \ad \YM \CS \Stab \Hol \Map \tr \Ad \star など）を使う。足りなければ自分のファイルの冒頭で \providecommand し integ_notes に書く。

## 主定理と固定ラベル（並行執筆のため、ラベル名はここで固定する。他担当のラベルはこの表の名前で \ref してよい。表にないラベルを他担当が使うときは `% REF` コメントをつけて文章で書く）
| ラベル | 担当 | 主張 |
|---|---|---|
| A:sec1 / A:sec2 | A | §1 主題と地図 / §2 主束・接続・ゲージ群・instanton 数 |
| A:ss:main | A | §1 の主定理の一覧の小節 |
| A:def:gaugegroup | A | ゲージ群 𝒢、作用、ℬ=𝒜/𝒢 |
| A:prop:stab | A | Γ_A ≅ 平行な Ad P の切断 ≅ ホロノミーの中心化群。SU(2) で既約 ⟺ Γ_A=±1。可約なら U(1) か SU(2) への簡約 |
| A:prop:free | A | 𝒢/±1 は既約接続の空間に自由に作用（固定点のない作用）。基点つきゲージ群 𝒢_0 は 𝒜 に自由に作用 |
| A:thm:cw | A | k=c_2(P)=(1/8π²)∫tr(F∧F) は整数で接続によらない（基礎1 の Chern–Weil を引き、SU(2)・SO(3)・U(2) の場合を具体化） |
| A:def:cs | A | Chern–Simons 形式 CS(A)=tr(A∧dA+(2/3)A∧A∧A)、d CS(A)=tr(F_A∧F_A) |
| A:prop:csgauge | A | CS(g·A)−CS(A)=(1/3)tr((g^{-1}dg)^3) − d tr(...)（正確な形は A が計算し sympy で検算） |
| A:thm:degree | A | g:S³→SU(2) に対し (1/24π²)∫_{S³}tr((g^{-1}dg)^3)=±deg g（符号は規約で確定）。とくに整数 |
| A:thm:clutch | A | S⁴ 上の SU(2) 束は貼り合わせ写像 S³→SU(2) の写像度で分類され c_2=（その写像度、符号込み）。一般の閉 4 次元多様体では c_2 で分類されること（\tC：DK・FU の該当章、障害理論） |
| B:sec3 / B:sec4 | B | §3 Yang–Mills 汎関数と ASD 方程式 / §4 instanton の例 |
| B:prop:EL | B | YM の第1変分、Yang–Mills 方程式 d_A^*F_A=0、ゲージ不変性 |
| B:prop:conf | B | 4 次元で ⋆:Λ²→Λ² と YM は共形不変 |
| B:thm:energy | B | YM(A)=8π²k+2∫|F⁺|²（または同値な式）、YM ≥ 8π²|k|、等号 ⟺ ASD（k≥0）または SD |
| B:cor:asdYM | B | ASD ⇒ Yang–Mills、YM の絶対最小 |
| B:prop:kahler | B | Kähler 曲面上で Λ⁺⊗C=Λ^{2,0}⊕Λ^{0,2}⊕Cω、ASD ⟺ F^{0,2}=0 かつ Λ F=0（Hermite–Einstein で次数 0）。DUY は\tC |
| B:def:bpst | B | 標準 instanton（上の式）と、平行移動・拡大による 5 径数族 A_{a,λ} |
| B:thm:bpst | B | A_{a,λ} は ASD、∫|F|²=8π²、S⁴=ℝ⁴∪{∞} の k=1 の SU(2) 束（A:thm:clutch の写像度 1 の束）に滑らかに延びる |
| B:prop:thooft | B | 't Hooft の仮設：φ=1+Σλ_i²/|x−a_i|² から k 個の instanton（ℝ⁴ 上の特異ゲージ、S⁴ 上で k） |
| B:thm:adhm | B | ADHM 構成：ADHM データ ⇒ ASD 接続（この向きは証明）。すべての instanton がこう得られること（S⁴ 上）と ℳ_1(S⁴)≅ 開球 B⁵ は\tC（DK 第3章） |
| C:sec5 / C:sec6 | C | §5 Sobolev 空間と Coulomb ゲージ / §6 Uhlenbeck のゲージ固定と ε 正則性 |
| C:prop:sob | C | 4 次元で使う Sobolev の埋め込み・乗法の一覧（L²_1⊂L⁴、L²_2⊂L^p（p<∞）、L^p_1⊂C^0（p>4）、L²_1×L²_1→L² など。閉多様体・トーラスは基礎4 を引き、球・境界つきは\tC） |
| C:prop:confnorm | C | 1 形式の L⁴ ノルムと 2 形式の L² ノルムは 4 次元で共形不変（拡大 x↦λx で不変） |
| C:lem:gaffney | C | 単位球 B⁴ 上、A(ν)=0（境界で法成分 0）の 1 形式で ‖∇A‖²_{L²} ≤ ‖dA‖²+‖d^*A‖²（凸性による境界項の符号）、および ‖A‖_{L²_1} ≤ C(‖dA‖+‖d^*A‖)（Poincaré 型。証明する） |
| C:thm:uhlenbeck | C | Uhlenbeck のゲージ固定：ε,C>0 があり、B̄⁴ 上の自明束の滑らかな接続 A で ‖F_A‖_{L²(B⁴)}<ε なら、ゲージ変換 u で Ã=u·A が d^*Ã=0、境界で Ã(ν)=0、‖Ã‖_{L²_1} ≤ C‖F_A‖_{L²} をみたすものがある（連続法で完全に証明） |
| C:thm:epsreg | C | ε 正則性：ASD 接続 A が B⁴ 上で ‖F_A‖_{L²}<ε なら、Coulomb ゲージで ‖Ã‖_{L²_l(B_{1/2})} ≤ C_l‖F_A‖_{L²(B)}、とくに sup_{B_{1/2}}|∇^l F_A| ≤ C'_l‖F_A‖_{L²(B)}（内部評価は基礎4 のトーラス上の定数係数評価にカットオフで帰着して証明） |
| C:cor:curvbound | C | 拡大で言い換えた形：半径 r の球で ∫|F|²<ε なら sup_{B_{r/2}}|F| ≤ C r^{-2}(∫_{B_r}|F|²)^{1/2} |
| D:sec7 | D | §7 Uhlenbeck のコンパクト性 |
| D:thm:removable | D | 除去可能特異点：B⁴∖{0} 上の有限エネルギーの ASD 接続は、ゲージ変換で B⁴ 上の滑らかな ASD 接続に延びる（ASD の場合を完全に証明。Yang–Mills 一般は\tC） |
| D:lem:patch | D | 被覆上の局所ゲージで収束する列から、大域的なゲージ変換で収束する部分列を作る（DK のパッチの議論） |
| D:thm:compact | D | Uhlenbeck のコンパクト性：閉 4 次元 Riemann 多様体上の k の SU(2) 束の ASD 接続の列は、部分列・ゲージ変換・有限個の点 x_1,…,x_l（l≤k）を除いて、X∖{x_i} 上 C^∞ 収束し、極限は k' ≤ k−l の束上の ASD 接続に延び、|F_{A_n}|²dvol → |F_∞|²dvol + 8π²Σ n_i δ_{x_i}（n_i 正の整数、Σn_i=k−k'） |
| D:thm:quant | D | エネルギーの量子化：失われるエネルギーは 8π² の正の整数倍（拡大した列の極限が ℝ⁴ 上の有限エネルギー ASD 接続になり、D:thm:removable で S⁴ に延びる） |
| D:def:ideal | D | 理想 instanton、Uhlenbeck の位相、コンパクト化 ℳ̄_k ⊂ ⊔_{l} ℳ_{k−l}×Sym^l X |
| D:thm:compactif | D | ℳ̄_k はコンパクト（D:thm:compact から） |
| D:ex:s4 | D | S⁴ の k=1：ℳ_1≅B⁵（B:thm:adhm の\tC）、λ→0 で泡が立ち、ℳ̄_1=B̄⁵ で境界 S⁴（自明接続と 1 点） |

## 構成（全7節）と担当
4 担当は**並行に**書く。上の表のラベル名と規約を守り、他担当の結果は表の主張の範囲でだけ使う。各担当は integ_notes_X.md に、自分のラベル一覧（表にないものも）、確かめた前の巻の番号、設計判断、他担当の主張をどう使ったか、引用（\tC）にしたものと出典、を書く。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 26 頁、問題 5 問・★2）
- front.tex：../sanshu03/front.tex と同じ体裁。表紙は「教材：ゲージ理論」「第 1 巻」「主束・Yang–Mills・instanton」「全 7 節／全問に途中式つきの解答」「執筆：Claude ／ 企画：森」「2026 年 12 月 21 日（v1）」と注意の枠、表紙下の要約段落（前提は基礎1・2・4）。「この巻で分かるようになること」（5 項目）、「前提と読み方」（使う前の巻の番号の一覧、最短で読むなら、★問題の一覧は統合時に直すので仮でよい、4 つのタグ、問題のレベル）、「この巻で証明する範囲」（証明するもの／引用するもの／第2巻以降に送るもの、の表 A:tab:scope）、目次、「規約の表」（上の規約、DK・FU との符号・係数の違いの注意を含む）。DK と FU のどこがこの巻で読めるようになるかは、「この巻で証明する範囲」の中で短く（章ごとの詳しい対応表は作らない。森の指示）。
- §1 主題と地図：Maxwell 方程式（基礎1 §10.8）から非可換の Yang–Mills へ、エネルギー下限 YM ≥ 8π²|k| と ASD、標準 instanton の式（B:def:bpst を引く）、主定理（B:thm:energy、B:thm:bpst、C:thm:uhlenbeck、C:thm:epsreg、D:thm:compact、D:thm:removable）の主張と証明の地図（§2〜§7 の依存の図、tikz、1 枚）、この巻のあと：第2巻（変形複体と次元 8k−3(1−b_1+b_+)、横断性、対角化定理）・第3巻・第4巻への流れを 1 段落。
- §2 主束・接続・ゲージ群・instanton 数：基礎1 §9 の復習（主束、同伴束、ad P、Ad P、接続 1 形式と局所表示、曲率）を短く番号を引いて。接続の空間 𝒜 とゲージ群 𝒢（A:def:gaugegroup）、作用の局所式、ゲージ変換の微分 d_A ξ（無限小作用）、安定化部分群と可約性（A:prop:stab、ホロノミーを使って完全に）、自由な作用（A:prop:free）、基点つきゲージ群と framed 接続。SU(2)・SO(3)・U(2) 束と特性類（c_2、p_1、w_2 は名前だけ）、instanton 数（A:thm:cw）、Chern–Simons 形式とゲージ変換（A:def:cs、A:prop:csgauge）、写像度の公式（A:thm:degree：S³=SU(2) の Haar 測度・体積 2π² で完全に証明）、S⁴ 上の束の貼り合わせによる分類と c_2＝写像度（A:thm:clutch：S⁴ の場合は証明、一般の X は\tC）。基礎1 §10 の【文献】をここで証明に変えたことを注意で書く。
- 問題 5 問（★2）。

### 担当 B：§3〜§4（partB.tex）、solB.tex（約 26 頁、問題 6 問・★2）
- §3 Yang–Mills 汎関数と反自己双対方程式：YM の定義、第1変分と Yang–Mills 方程式（B:prop:EL）、d_A^*＝−⋆d_A⋆（次数と次元での符号を基礎1 の δ の規約で確定）、Bianchi、4 次元の ⋆ と Λ^± の基底（ℝ⁴ の標準基底で明示、基礎1 §6.6 を引く）、共形不変性（B:prop:conf）、エネルギー等式と下限（B:thm:energy）、ASD は YM の絶対最小（B:cor:asdYM）、k<0 では ASD 解がないこと、可約な ASD 接続と調和形式（U(1) への簡約で F が反自己双対調和 2 形式になり、b_+ との関係：H⁺ の役割を予告として）、Kähler 曲面（B:prop:kahler）と DUY の主張（\tC、第2巻へ）、次元簡約の注意（ℝ³ のモノポール・ℝ² の渦）は短く。
- §4 instanton の例：四元数と SU(2)=Sp(1)、標準 instanton（B:def:bpst）の曲率の計算と ASD 性、エネルギー、S⁴ への延長（無限遠でのゲージ x/|x| を使い、A:thm:clutch の写像度 1 の束になること）（B:thm:bpst）、5 径数族と共形群の作用（中心・尺度、SO(5,1) の作用は注意）、'tHooft の仮設（B:prop:thooft：調和関数 φ から ASD 接続、特異ゲージの除去は延長の議論を示す、エネルギー 8π²k を計算）、ADHM（B:thm:adhm：データの定義、ASD であることの証明、完全性と ℳ_1(S⁴)≅B⁵ は\tC で DK 第3章・Atiyah の講義を挙げる）、次元 8k−3 は第2巻で指数定理から（予告）。
- 計算は sympy で検算し check_B.py に残す（曲率、ASD、エネルギー積分、'tHooft の k=2 の確認など）。
- 問題 6 問（★2）。

### 担当 C：§5〜§6（partC.tex）、solC.tex（約 26 頁、問題 5 問・★2）
- §5 Sobolev 空間と Coulomb ゲージ：L^p_k の定義（ℝ⁴ の領域、閉多様体、境界つき）、基礎4 の H^s との関係、4 次元で使う埋め込み・乗法の一覧（C:prop:sob：閉多様体・トーラスは基礎4 を番号で引き、球・境界つきは延長作用素で帰着して\tC）、Rellich、共形不変なノルム（C:prop:confnorm：拡大での振る舞いを計算）、臨界次元 4 の意味（L²_1⊂L⁴ が拡大で不変、だから曲率が小さいという条件が自然）、ゲージ変換の Sobolev 空間 L²_2 のゲージ群（4 次元で群になる理由、L²_2⊂L^p と L²_2 の積の評価）、Coulomb ゲージ条件 d^*A=0 の意味（𝒢 軌道への横断スライス）、球上の Neumann 問題（関数）の可解性と L^p_k 評価（\tC：Gilbarg–Trudinger・Wehrheim『Uhlenbeck Compactness』の該当章）、C:lem:gaffney の完全な証明（境界項を単位球の第2基本形式で計算）。
- §6 Uhlenbeck のゲージ固定と ε 正則性：C:thm:uhlenbeck（DK §2.3 の連続法：拡大の族 A_t(x)=tA(tx)、開であること＝陰関数定理（Banach 空間、L^p_k の設定、線形化は Neumann 問題）、閉であること＝a priori 評価 ‖Ã‖_{L²_1} ≤ C‖F‖ を C:lem:gaffney と ‖dÃ‖ ≤ ‖F‖+‖Ã∧Ã‖ ≤ ‖F‖+c‖Ã‖²_{L²_1} から、弱極限とゲージ変換の収束、を完全に）。系として球面 S⁴ 上・小さい測地球上の形。ε 正則性 C:thm:epsreg（Coulomb ゲージの ASD 方程式 d^*Ã=0、d⁺Ã+(Ã∧Ã)⁺=0 は楕円系 d^*⊕d⁺ の非線形版で、内部評価とブートストラップ。d^*⊕d⁺ の楕円性・内部評価は基礎4 のトーラス上の定数係数評価にカットオフで帰着）、C:cor:curvbound。Yang–Mills 一般の ε 正則性は注意（\tC）。
- 計算（拡大の指数、Gaffney の境界項、定数）は sympy で検算し check_C.py に残す。
- 問題 5 問（★2）。

### 担当 D：§7（partD.tex）、solD.tex、back.tex（約 24 頁、問題 5 問・★2）
- §7 Uhlenbeck のコンパクト性：エネルギーの集中する点の有限性（曲率の測度の議論、l ≤ k）、局所の Coulomb ゲージ（C:thm:uhlenbeck）と ε 正則性（C:thm:epsreg）で集中しない点の近くでの収束、パッチ（D:lem:patch：可算被覆・対角線論法、L²_2 有界なゲージ変換の部分列の収束、貼り合わせ関数の収束から大域ゲージを作る）、除去可能特異点（D:thm:removable：ASD の場合、ℝ×S³ への共形写像、円柱上の時間方向のゲージ、Chern–Simons 汎関数と等周不等式（S³ 上の小さい平坦に近い接続で |CS| ≤ C‖F‖²）による指数的減衰、極座標ゲージ。DK 第4章の方針。使う解析の事実は C の結果と\tC の範囲で）、コンパクト性定理 D:thm:compact と量子化 D:thm:quant（泡の取り出し：拡大の中心と尺度の選び方）、理想 instanton と Uhlenbeck のコンパクト化（D:def:ideal、D:thm:compactif）、S⁴ の k=1 の例（D:ex:s4）、Yang–Mills 一般・高次元（余次元 4 の特異集合、Tian）・FU の扱い方の違い（FU は除去可能特異点とコンパクト性を FU のどの章で扱うか）を注意で。最後に「第2巻への予告」（変形複体、Fredholm 性、次元 8k−3(1−b_1+b_+)、可約接続、FU の generic metrics の横断性、Taubes の存在定理と張り合わせ、Donaldson の対角化定理の証明の筋書き。1 頁程度）。
- back.tex：参考文献（DK、FU、Wehrheim『Uhlenbeck Compactness』、Lawson『The Theory of Gauge Fields in Four Dimensions』、Atiyah『Geometry of Yang–Mills Fields』、Uhlenbeck の 2 論文（Removable singularities in Yang–Mills fields; Connections with L^p bounds on curvature, Comm. Math. Phys. 1982）、Taubes、Gilbarg–Trudinger、Freed–Uhlenbeck など）、前提の巻の番号一覧（全担当が引いた番号を統合時にまとめる）、次の巻（ゲージ理論2〜4）への橋渡しの表（../sanshu03/back.tex の体裁）。
- 問題 5 問（★2）。

## 引用してよい範囲（これ以外は証明する）
- 基礎1・2・4 の主張（番号を引く）。指数定理1 は使わない（必要なら第2巻）。
- Lie 群の初歩（基礎1 §3.8・§9.1 にないもの：SU(2)≅S³、Haar 測度の存在、π_3(SU(2))≅ℤ は写像度で）、写像度の基本性質（基礎1 §5.4）、ホモトピー論の初歩（ホモトピー類と写像度、障害理論）は\tC。
- 解析：Sobolev の埋め込み・乗法・Rellich（有界な滑らかな領域、境界つきコンパクト多様体での形。閉多様体・トーラスは基礎4）、延長作用素、Neumann 問題・Dirichlet 問題の可解性と L^p_k の境界正則性（Gilbarg–Trudinger、Wehrheim）、Banach 空間の陰関数定理、弱コンパクト性（Hilbert 空間の有界列は弱収束部分列をもつ）。Calderón–Zygmund の L^p 評価が要るなら\tC。
- 一般の閉 4 次元多様体上の SU(2) 束の c_2 による分類、ADHM の完全性と ℳ_1(S⁴)≅B⁵、Yang–Mills（非 ASD）の除去可能特異点と ε 正則性、DUY の定理、高次元のコンパクト性。

## 分量・体裁
- 全体 95〜110 ページ。問題は全体で 21 問、★必須 8 問。全問に途中式つきの解答（solX.tex）。図は必要なところだけ（依存の図、Λ^± の基底の表、instanton の尺度と泡、被覆とパッチ、円柱 ℝ×S³）。
- 各節の冒頭に「この節で使う前の巻の番号」、各節の末尾に「要点」（keybox）、「つまずきやすい点」、「問題」。
- 体裁は ../sanshu03 と同じ：probl/soll（\begin{probl}{★基本}{A_key} … \end{probl}、\begin{soll}{A_key}）、\hint、\tC/\tP/\tQ、手順の見出しは \emph{第 N 段：…。}、文中の写像の式 ${f:X\to Y}$ は `{}` で括る、問題の小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}。定理には\tP か\tC を付ける。節は \section{…}\label{X:secN}、小節は \subsection{…}\label{X:ss:…}。
- 文体：常体（である調）、日本語。人名・定理名は英字（Uhlenbeck、Yang–Mills、Chern–Simons）。全角の括弧・句読点は「、。（）」。
- ビルド：各担当は自分専用のディレクトリ wX/ に gauge01 の全 .tex をコピーし、他担当の part・sol が無ければ空ファイルを置き、main_X.tex（front と自分の part・sol）を build_X.sh と同じ手順でビルドする（他担当の未定義参照は数えない。自分のラベルの未定義・多重定義は 0）。担当 A 以外は front.tex が無ければ空の front.tex を置く。最終のビルドは統合（Claude）が main.tex で行う。エラー 0・Overfull 0 を目標。
- 各担当は計算を Python（fractions / sympy）で検算し、check_X.py に残す。
