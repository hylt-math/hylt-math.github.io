# 教材「ゲージ理論 第2巻　Donaldson 理論」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：ゲージ理論」（全4巻、_data/course.yml の key: gauge）の第2巻。1 主束・Yang–Mills・instanton（公開済み）→ **2 Donaldson 理論** → 3 Seiberg–Witten 理論 → 4 Morse 理論から Floer 理論へ。
- 読者は森（元博士課程）。手元に Freed–Uhlenbeck『Instantons and Four-Manifolds』（以下 FU）と Donaldson–Kronheimer『The Geometry of Four-Manifolds』（以下 DK）があり、第1・2巻でこの 2 冊の重要部分が理解できることを期待している。方針：**柱（下の表の\tP の定理）は完全に証明する**。張り合わせ（Taubes の構成の一様評価）、ADHM、Kähler 曲面での計算、Donaldson 不変量の well-definedness のような長い部分は、要点と流れを示し、2 冊の該当箇所（章のレベル。番号に確信がなければ\tQ）を挙げる。証明しないのは「引用してよい範囲」に挙げたものだけで、\tC と出典（書名と章）を付ける。章ごとの対応表は作らない（森の指示）。
- **前提：ゲージ1、指数定理1**（と、それらの前提の基礎1・2・4）。表紙と前提欄にはこう書く。
- 前の巻の本文テキスト（**番号は必ずここで確かめる**）：/home/claude/ref/gauge-01-v1-ja.txt＝ゲージ1、shisu-01-v1-1-ja.txt＝指数定理1、course-01-v3-ja.txt＝基礎1、kiso-02-v2-ja.txt＝基礎2、kiso-04-v2-ja.txt＝基礎4、kiso-03-v2-ja.txt＝基礎3。ソースは ../gauge01、../shisu01、../kiso04 など。引用の形は「ゲージ1 定理 7.16」「指数定理1 命題 7.14」「基礎4 定理 6.2」。
- 体裁と作り方の見本は ../gauge01（front.tex、partA〜D、solA〜D、back.tex、integ_notes_X.md）。この巻の前文は pre_gauge02.tex（ゲージ1 と同じマクロ。すでに用意）。

## 前の巻の約束（ref テキストで文脈を確かめてから果たす）
- ゲージ1 §1.6・§7 末「第 2 巻への予告」（D:ss:preview、gauge-01 テキストで「第 2 巻」を検索）：変形複体と Fredholm 性、次元公式、可約接続、横断性、Taubes の構成と端、対角化定理。**全部この巻で果たす**。
- ゲージ1 §2.3 末（ℬ の Banach 多様体の構造は第 2 巻）、§2.5 の枠つき接続と μ 写像の予告、§5 の命題 5.8 のあと（ゲージ群を L²_{l+1}（l≥2）で完備化して Hilbert Lie 群）、注意 3.14（b_+ の役割）、命題 3.13（可約な ASD 接続）、定理 3.17（DUY）と Kobayashi–Hitchin の段落（Kähler 曲面の例は第 2 巻）、§4 の「次元 8k−3 は第 2 巻で指数定理から」、§7 の理想 instanton の層の次元（問 D_strata）。
- 指数定理1 命題 7.14（ind(d_A^*+d_A^+)=8κ−3(1−b_1+b_+)）は、ねじれ符号数作用素の指数公式と主シンボルの同一視を【文献】にしていた。**この巻では §3 でこれを指数定理1 の主定理（Clifford 加群の形）から完全に導く**。
- 基礎4 注意 3.20・§7.4（変形複体の予告）→ A §2 で楕円複体であることを証明し、Hodge 理論（基礎4 定理 6.2）を使う。

## 規約（全担当共通。A が front の規約表に書く。ゲージ1 の規約表（表 2）をそのまま引き継ぐ）
- ゲージ1 の規約：ゲージ作用 u·A=u^{-1}Au+u^{-1}du（右作用）、F_{u·A}=u^{-1}F_A u、無限小作用 d_A ξ=dξ+[A,ξ]、内積 ⟨a,b⟩=−tr(ab)、YM(A)=∫|F_A|²、8π²k=∫|F⁻|²−∫|F⁺|²（k=c_2(P)）、ASD＝F⁺_A=0、instanton＝ASD 接続、Γ_A（安定化部分群）、既約＝Γ_A=±1（SU(2)）。ℳ_k={[A]∈ℬ_P : F_A^+=0}。
- **Sobolev 完備化**：l≥2 を固定する。接続の空間 𝒜_l=A_0+L²_l(Λ¹⊗ad P)、ゲージ群 𝒢_{l+1}=L²_{l+1}(Ad P)（4 次元で l+1≥3>2 なので L²_{l+1}⊂C⁰ で乗法的、Hilbert Lie 群）、ℬ_l=𝒜_l/𝒢_{l+1}、既約な部分 ℬ*_l。ℳ_k はこの完備化によらない（A が §2 で示す）。
- **変形複体**：0→Ω⁰(ad P)→^{d_A}Ω¹(ad P)→^{d_A^+}Ω⁺(ad P)→0（A が ASD なら d_A^+d_A=[F_A^+,·]=0 で複体）。コホモロジー H⁰_A、H¹_A、H²_A。H⁰_A=Lie Γ_A。作用素 D_A:=d_A^*⊕d_A^+ : Ω¹(ad P)→Ω⁰(ad P)⊕Ω⁺(ad P)、ind D_A=h¹−h⁰−h²。
- **次元公式**：d(k):=8k−3(1−b_1+b_+)（SU(2)、k=c_2(P)）。指数定理1 命題 7.14 の κ は k と同じ。b_± は交叉形式の正・負の固有空間の次元（ゲージ1 注意 3.14 の記号 ℋ^±）。
- **交叉形式**：Q_X : H²(X;ℤ)/tors × H²(X;ℤ)/tors → ℤ、Q_X(a,b)=⟨a∪b,[X]⟩。負定値＝b_+=0。
- **可約接続**：P=L⊕L^{-1}（E=L⊕L^*）への簡約、e=c_1(L)、k=−e²、ad P=ℝ⊕L^{⊗2}（ℝ は iℝ の対角成分、L^{⊗2} は実階数 2 として。ゲージ1 注意 2.8 の記号に合わせる）。Γ_A=U(1)（e≠0）。
- **向き**：X は向きづけられた閉 4 次元多様体。ℳ の向きは行列式直線束 det D_A の自明化で与え、自明係数の部分の向き（H¹(X;ℝ)⊕ℋ⁺ の向き＝「ホモロジーの向き」）を選ぶ。
- 「一般の計量」＝ C^r 計量の空間（r は大きく固定）の第 2 類集合（Baire の意味で residual）。「一般の」は generic の訳として使う。
- マクロは pre_gauge02.tex のもの（\cA \cG \cB \cM \HH \su \g \ad \YM \CS \Stab \Hol \Map \tr \Ad \star \ind \Ker \Coker \Fred など）。足りなければ自分のファイルの冒頭で \providecommand し integ_notes に書く。

## 主定理と固定ラベル（並行執筆のため、ラベル名はここで固定する。他担当のラベルはこの表の名前で \ref してよい。表にないラベルを他担当が使うときは `% REF` コメントをつけて文章で書く）
| ラベル | 担当 | 主張 |
|---|---|---|
| A:sec1 / A:sec2 | A | §1 主題と地図 / §2 配置空間と変形複体 |
| A:ss:main | A | §1 の主定理の一覧の小節 |
| A:thm:donaldson | A | **Donaldson の対角化定理**（主張だけ。証明は D:thm:diag）：単連結な（より一般に b_1=0 でよいならそう書く。証明が使う仮定に合わせる）向きづけられた閉 4 次元滑らかな多様体の交叉形式が負定値なら、ℤ 上で −I に対角化できる |
| A:prop:hilbertlie | A | 𝒢_{l+1} は Hilbert Lie 群で、𝒜_l に滑らかに作用する。安定化部分群はゲージ1 命題 2.7 と同じ（Sobolev の場合も Γ_A はコンパクト Lie 群で、ホロノミーの中心化群） |
| A:thm:slice | A | **スライス定理**：A∈𝒜_l、T_{A,ε}={A+a : d_A^*a=0, ‖a‖_{L²_l}<ε}。ε が小さければ T_{A,ε}/Γ_A → ℬ_l は [A] の近傍への同相。A 既約なら ℬ*_l は Hilbert 多様体で T_{A,ε} が局所座標。ℬ_l は Hausdorff |
| A:prop:elliptic | A | 変形複体は楕円複体（主シンボルの完全性。基礎4 注意 3.20 の計算を完成させる）。D_A は Fredholm で、ker D_A≅H¹_A、coker D_A≅H⁰_A⊕H²_A（Hodge 理論、基礎4 定理 6.2・系 5.9 を引く） |
| A:thm:kuranishi | A | **Kuranishi の局所模型**：ASD 接続 A の近くで、Γ_A 同変な滑らかな写像 ψ: H¹_A⊃U→H²_A（ψ(0)=0、dψ(0)=0）があり、[A] の ℳ_k での近傍は ψ^{-1}(0)/Γ_A と同相。とくに A 既約で H²_A=0 なら ℳ_k は [A] の近くで次元 ind D_A の滑らかな多様体 |
| A:prop:regularity | A | スライスの中の ASD 接続（L²_l）は滑らか（ゲージ変換で）。ℳ_k は l によらない。ゲージ1 定理 6.10・命題 7.4 の楕円評価を引いてよい |
| A:def:regular | A | 正則な点（H²_A=0）、正則な計量（すべての既約な ASD 接続が正則）、ℳ*_k（既約な部分） |
| B:sec3 / B:sec4 | B | §3 次元公式と可約接続 / §4 横断性 |
| B:thm:index | B | **次元公式**：ind D_A=8k−3(1−b_1+b_+)。指数定理1 の主定理（Clifford 加群の形）と §4.3・§4.4 の計算から完全に証明（Euler の作用素と符号数作用素の Clifford 加群 Λ*⊗ℂ を ε（偶奇）と τ（符号数の対合）の二通りに次数づけ、ετ=±1 の部分に分けて D_A の随伴と同一視する。ねじれの相対 Chern 指標は ch(V) 倍になることを指数定理1 の定義から示す） |
| B:ex:dims | B | 例：S⁴（d(k)=8k−3）、CP²、\overline{CP}²、K3、S²×S²、負定値の場合 d(1)=5 |
| B:prop:reducible | B | 可約な ASD 接続の分類：SU(2) 束で c_2=k の可約 ASD 接続のゲージ同値類 ⟷ {±e : e∈H²(X;ℤ)、e²=−k、e の調和代表が ASD}（b_1=0 のとき。一般には H¹(X)/H¹(X;ℤ) の平坦接続の分の自由度がある、と注意）。b_+=0 なら条件は e²=−k だけ。ゲージ1 命題 3.13 を引いて完成させる |
| B:prop:redcx | B | 可約点 A での変形複体の分解：ℝ 成分の H⁰=ℝ、H¹=H¹(X;ℝ)、H²=ℋ⁺。L^{⊗2} 成分の複素指数 4k−(1−b_1+b_+)。b_1=b_+=0、k=1 で H¹_A≅ℂ³（H²_A=0 のとき）、Γ_A/±1≅U(1) が重さ 1 で作用 |
| B:thm:cone | B | **可約点の近傍は CP² 上の錐**：b_1=b_+=0、k=1、可約点 A で H²_A=0 なら、[A] の ℳ_1 での近傍は ℂ³/U(1)（原点の近傍）、すなわち CP² 上の開錐と同相で、錐点を除くと滑らか |
| B:thm:generic | B | **Freed–Uhlenbeck の一般の計量の定理**：一般の計量について、k>0 の既約な ASD 接続はすべて正則で ℳ*_k は次元 d(k) の滑らかな多様体。b_+≥1 なら一般の計量で可約な ASD 接続（k>0）は現れない。証明は Sard–Smale（\tC）と、計量の変分による線形化の全射性（一意接続性は\tC：Aronszajn） |
| B:prop:redreg | B | b_+=0 のとき、一般の計量で可約点でも H²_A=0（完全な証明が長ければ要点＋\tC：FU、DK §4.3。そのときは B:thm:cone が使う仮定として明示） |
| B:prop:strata | B | 一般の計量で Uhlenbeck のコンパクト化の層 ℳ*_{k−l}×Sym^l X の次元は d(k)−4l（ゲージ1 問 D_strata を完成）。とくに b_1=0、π_1=1 なら ℳ_0={θ}（自明接続だけ）で、$\overline{\cM}_1=\cM_1\sqcup(\{\theta\}\times X)$ |
| C:sec5 / C:sec6 | C | §5 向きづけ / §6 Taubes の構成と端 |
| C:def:det | C | Fredholm 作用素の族の行列式直線束 det(ind)（局所自明化を安定化で構成。\tP で完全に） |
| C:prop:detorient | C | 正則な既約点で det D_A≅Λ^{top}T_{[A]}ℳ⊗（自明係数の部分の det）。det の自明化とホモロジーの向きの選択から ℳ*_k の向きが決まる |
| C:thm:orient | C | **向きづけ可能性**：X 単連結なら（一般の X でも、と言えるなら\tC つきで）det D_A → ℬ*_l は自明、とくに ℳ*_k は向きづけ可能。証明：SU(2)→SU(3)（E⊕ℂ）の安定化と、π_0(𝒢_0^{SU(3)})=[X,SU(3)]_*=0（π_3=ℤ、π_4(SU(3))=0、H³(X;ℤ)=0。障害理論は\tC）、複素線形な部分の det の標準的な向き、SO(3) が連結であること |
| C:lem:contraction | C | 2 次の方程式の補題：Banach 空間で x=L(x+q(x))…の形の不動点（DK §7.2 の形）。完全に証明 |
| C:prop:approx | C | 近似解：x∈X、小さい λ に S⁴ の標準 instanton を貼り付けた接続 A'_{x,λ}（共形平坦な座標、カットオフ）。‖F⁺_{A'}‖_{L²}≤Cλ（または DK の形の評価。指数を計算して確定）、ゲージ1 定義 4.2 の 5 径数族を使う |
| C:thm:taubes | C | **Taubes の存在定理**（b_+=0、k=1 の形を中心に）：λ_0>0 があり、0<λ<λ_0 で A'_{x,λ} の近くに ASD 接続 A_{x,λ} がある。右逆写像の一様評価は要点＋\tC（DK 第 7 章、FU、Taubes 1982）。縮小写像の部分（C:lem:contraction）と誤差評価（C:prop:approx）は完全に |
| C:thm:collar | C | **端の記述**：一般の計量で、ℳ_1 の Uhlenbeck のコンパクト化の境界 {θ}×X の近傍は X×(0,λ_0) と微分同相で、λ→0 が境界に対応する（中心と尺度の写像。全射性はゲージ1 定理 7.16・7.17 の泡の議論から、単射性・微分同相は要点＋\tC：DK §7.2〜§7.3、FU） |
| D:sec7 | D | §7 Donaldson の定理と多項式不変量 |
| D:lem:lattice | D | 格子の補題：負定値ユニモジュラー格子（階数 n）で、e²=−1 となる元の組 ±e の数を m とすると m≤n、等号 ⟺ 格子 ≅ −I_n（完全に） |
| D:thm:diag | D | **対角化定理の証明**：b_1=0（単連結）・b_+=0 の X、一般の計量で ℳ_1 から錐の近傍と端を取り除いた向きづけられたコンパクト 5 次元多様体 W が、X と ±CP² の m 個の非交和の間の向きづけられたコボルディズムになり、符号数の比較で n≤m、D:lem:lattice で結論（A:thm:donaldson の証明） |
| D:cor:nonsmooth | D | 系：E₈⊕E₈（や −E₈）を交叉形式にもつ単連結な閉位相多様体（Freedman、\tC）は滑らかな構造をもたない。ℝ⁴ のエキゾチックな構造の存在（\tC、要点だけ） |
| D:def:mu | D | μ 写像：基点つきの普遍束（枠つき接続、ゲージ1 §2.5）から SO(3) 束 ℙ→ℬ*×X、μ(Σ)=−¼p_1(ℙ)/[Σ]∈H²(ℬ*)、点類 ν∈H⁴(ℬ*) |
| D:def:invariant | D | Donaldson 多項式不変量 q_{k,X}：b_1=0、b_+≥3 奇数（一般の場合の条件は注意で）、d(k)=2d、q(Σ_1,…,Σ_d)=#(ℳ_k∩V_{Σ_1}∩…∩V_{Σ_d})（符号つき個数） |
| D:thm:wd | D | well-definedness（計量によらない、b_+≥2 で 1 径数族が可約接続を避ける部分は B:thm:generic の延長で示し、ℳ の端（泡）を避ける次元の議論と V_Σ の構成は要点＋\tC：DK 第 9 章） |
| D:thm:vanish | D | 性質：X=X_1#X_2 で b_+(X_i)>0 なら q=0（要点＋\tC：DK 第 9 章）。Kähler 曲面（代数曲面）で b_+≥3 なら q≠0（Donaldson、要点＋\tC：DK 第 10 章、Kobayashi–Hitchin＝ゲージ1 定理 3.17 の周辺）。系：K3 と 3CP²#19\overline{CP}² は同相だが微分同相でない |

## 構成（全7節）と担当
4 担当は**並行に**書く。上の表のラベル名と規約を守り、他担当の結果は表の主張の範囲でだけ使う。各担当は integ_notes_X.md に、自分のラベル一覧（表にないものも）、確かめた前の巻の番号、設計判断、他担当の主張をどう使ったか、引用（\tC）にしたものと出典、を書く。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 28 頁、問題 5 問・★2）
- front.tex：../gauge01/front.tex と同じ体裁。表紙は「教材：ゲージ理論」「第 2 巻」「Donaldson 理論」「全 7 節／全問に途中式つきの解答」「執筆：Claude ／ 企画：森」「2026 年 12 月 23 日（v1）」と注意の枠、表紙下の要約段落（前提はゲージ1、指数定理1）。「この巻で分かるようになること」（5 項目）、「前提と読み方」（使う前の巻の番号、最短で読むなら、★問題の一覧は統合時に直すので仮でよい、タグ、問題のレベル）、「この巻で証明する範囲」（証明するもの／引用するもの／第3巻以降に送るもの、の表 A:tab:scope と、DK・FU のどこが読めるようになるかの短い段落。章ごとの詳しい対応表は作らない）、全 7 節の地図、目次、「規約の表」（A:tab:conv。上の規約。DK・FU との違いの注意）。
- §1 主題と地図：交叉形式と 4 次元多様体（ユニモジュラー格子、例 CP²、S²×S²、K3、E₈、分類：Serre の不定値の分類と Freedman の定理は\tC で主張）、Donaldson の対角化定理の主張（A:thm:donaldson）と衝撃（滑らかな 4 次元と位相的な 4 次元の違い）、証明のアイデア（ℳ_1 の絵：5 次元、可約点で CP² 上の錐、端は X×(0,λ_0)、tikz の図 1 枚）、主定理の一覧（A:ss:main：A:thm:kuranishi、B:thm:index、B:thm:cone、B:thm:generic、C:thm:orient、C:thm:taubes、C:thm:collar、D:thm:diag、D:def:invariant）、証明の地図（§2〜§7 の依存の図、tikz 1 枚）、この巻のあと（第3巻 SW、第4巻 Floer）。
- §2 配置空間と変形複体：Sobolev 完備化（ゲージ1 §5 の命題 5.3・系 5.4・命題 5.8 を引く）と Hilbert Lie 群（A:prop:hilbertlie）、ゲージ群の作用の滑らかさ、安定化部分群（ゲージ1 命題 2.7・2.9 を Sobolev の場合へ）、スライス定理（A:thm:slice：d_A^* d_A の可逆性（既約で H⁰=0）と陰関数定理で完全に。Hausdorff 性も示す）、ℬ*_l の Hilbert 多様体の構造、枠つきの空間 ℬ̃=𝒜/𝒢_0 は可約点を含めて多様体（ゲージ1 命題 2.9）、変形複体と楕円性（A:prop:elliptic）、Hodge 分解と Fredholm 性、Kuranishi の局所模型（A:thm:kuranishi：スライスの上で F⁺ を考え、Fredholm 写像の局所表示（陰関数定理）で完全に）、正則性と l によらないこと（A:prop:regularity）、正則な点・正則な計量（A:def:regular）。DK 第 4 章 §4.2 の流れ（\tQ）。
- 問題 5 問（★2）。

### 担当 B：§3〜§4（partB.tex）、solB.tex（約 28 頁、問題 6 問・★2）
- §3 次元公式と可約接続：外積代数の Clifford 加群（指数定理1 §3.7）と二つの次数づけ ε、τ（指数定理1 §4.3・§4.4 の規約を ref で確かめる）、ετ の固有空間への分解と D_A の同一視（√2 などの係数に注意して主シンボルの同一視を完全に）、ねじれの相対 Chern 指標（指数定理1 の定義から ch(V) 倍）、次元公式 B:thm:index の証明（指数定理1 命題 7.14 の【文献】部分をここで証明に変えたことを注意で）、例 B:ex:dims、Atiyah–Hitchin–Singer の名前、可約接続の分類（B:prop:reducible）、可約点での変形複体の分解（B:prop:redcx）、錐の構造（B:thm:cone：Kuranishi の模型 A:thm:kuranishi で ψ=0 になること（H²=0）、U(1) の作用の重さ、ℂ³/U(1) が CP² 上の錐であることを完全に）、b_+≥1 のときの可約点の非一般性の予告。
- §4 横断性：Fredholm 写像と Sard–Smale（\tC）、径数つきモジュライ空間（計量の空間 𝒞 の上）、計量の変分と Λ⁺ の動き（共形構造の変分 σ∈Hom(Λ⁻,Λ⁺)、点ごとの線形代数を完全に）、線形化の全射性（一意接続性は\tC）、B:thm:generic の証明（Sard–Smale で一般の計量）、b_+≥1 で可約接続を避けること（周期写像、余次元 b_+ の議論を完全に、または要点＋\tC）、可約点の正則性（B:prop:redreg）、層の次元（B:prop:strata）、DK 第 4 章 §4.3・FU の該当章（\tQ）、ホロノミー摂動などの別の方法は注意で短く。
- 計算は sympy で検算し check_B.py に残す（Λ⁺・Λ⁻ の基底と ε・τ の固有空間の次元、指数の数値、錐の作用の重さ、例の数値）。
- 問題 6 問（★2）。

### 担当 C：§5〜§6（partC.tex）、solC.tex（約 26 頁、問題 5 問・★2）
- §5 向きづけ：Fredholm 作用素の行列式直線束（C:def:det：有限次元の場合の det(V)⊗det(W)^*、安定化による局所自明化と遷移の整合、連続性を完全に）、det D_A → 𝒜_l とゲージ群の作用、ℬ*_l への降下、正則な点での接空間の向き（C:prop:detorient）、ホモロジーの向き、向きづけ可能性（C:thm:orient：上の SU(3) の安定化の証明を完全に。障害理論の計算 [X,SU(3)]_*=0 は\tC。一般の X は Donaldson 1987・DK §5.4 を\tC で）、錐の近傍と端での向きの両立（D の符号の議論に要らない範囲で、注意として）。DK §5.4、FU の向きの章（\tQ）。
- §6 Taubes の構成と端：S⁴ の標準 instanton を点 x に尺度 λ で貼り付ける近似解（C:prop:approx：測地正規座標、計量の誤差 O(|x|²)、カットオフ、誤差 ‖F⁺_{A'}‖ の評価を計算で完全に）、線形化 d_{A'}^+ の右逆写像 P=d^{+*}(d^+d^{+*})^{-1} と Weitzenböck の公式 2d^+d^{+*}=∇^*∇+s/3−2W⁺（+曲率項）（係数は ref と文献で確かめる）、b_+=0 での一様評価（要点＋\tC）、縮小写像の補題（C:lem:contraction）、Taubes の定理（C:thm:taubes）、中心と尺度の写像と端の記述（C:thm:collar：ゲージ1 の泡の議論で全射性の要点）、k≥2 の張り合わせ・DK 第 7 章の excision の一言。
- 計算（誤差評価の指数、Weitzenböck の係数の確かめ方）は sympy で検算し check_C.py に残す。
- 問題 5 問（★2）。

### 担当 D：§7（partD.tex）、solD.tex、back.tex（約 24 頁、問題 5 問・★2）
- §7 Donaldson の定理と多項式不変量：格子の補題（D:lem:lattice）、対角化定理の証明（D:thm:diag：B:thm:generic・B:prop:redreg・B:thm:cone・B:prop:strata・C:thm:orient・C:thm:taubes・C:thm:collar とゲージ1 定理 7.21 を組み立てる。コボルディズムと符号数の不変性は基礎の番号か\tC。b_1=0 で π_1≠1 の場合に何が要るかは注意）、系（D:cor:nonsmooth）、Donaldson のその後の定理（b_+≥1 の場合の結果、定理 B、C の名前）は注意で短く、μ 写像（D:def:mu）、多項式不変量の定義（D:def:invariant：V_Σ の構成の要点、次元の数え方）、well-definedness（D:thm:wd）、連結和での消滅と Kähler 曲面での非消滅（D:thm:vanish）、例と応用（K3、Dolgachev 曲面は名前だけ）、単純型の予想と Kronheimer–Mrowka の構造定理は名前だけ、Witten の予想と第 3 巻（SW）への橋渡し。最後に「第3巻への予告」（1 頁程度）。
- back.tex：参考文献（DK、FU、Atiyah–Hitchin–Singer 1978、Donaldson 1983（J. Differential Geom. 18）、Donaldson 1987（orientation）、Donaldson 1990（polynomial invariants, Topology 29）、Taubes 1982、Freedman 1982、Lawson、Kronheimer–Mrowka、Morgan の SW の本 など）、前提の巻の番号一覧（全担当が引いた番号を統合時にまとめる）、次の巻（ゲージ理論3・4）への橋渡しの表（../gauge01/back.tex の体裁）。
- 問題 5 問（★2）。

## 引用してよい範囲（これ以外は証明する）
- ゲージ1・指数定理1・基礎1〜4 の主張（番号を引く）。
- 関数解析：Banach 空間の陰関数定理・逆写像定理、Fredholm 作用素の基本性質（基礎4 §5 にないもの）、Sard–Smale の定理、Baire の定理、Hilbert Lie 群の一般論の初歩。
- 一意接続性（Aronszajn）、楕円型の正則性で基礎4・ゲージ1 にないもの（L^p_k の場合など）。
- 位相：障害理論（[X,SU(3)]_*、π_4(SU(3))=0、π_3=ℤ）、コボルディズムによる符号数の不変性（Thom）、Freedman の分類、Serre の不定値形式の分類、ℝ⁴ のエキゾチック構造。
- 張り合わせの右逆写像の一様評価、端の記述の単射性・微分同相性、Donaldson 不変量の well-definedness の詳細、連結和での消滅、Kähler 曲面での非消滅の計算、ADHM の完全性（ゲージ1 注意 4.11）。

## 分量・体裁
- 全体 95〜110 ページ。問題は全体で 21 問、★必須 8 問。全問に途中式つきの解答（solX.tex）。図は必要なところだけ（ℳ_1 の絵、依存の図、錐、端の首輪、Kuranishi の模型）。
- 各節の冒頭に「この節で使う前の巻の番号」、各節の末尾に「要点」（keybox）、「つまずきやすい点」、「問題」。
- 体裁は ../gauge01 と同じ：probl/soll（\begin{probl}{★基本}{A_key} … \end{probl}、\begin{soll}{A_key}）、\hint、\tC/\tP/\tQ、手順の見出しは \emph{第 N 段：…。}、文中の写像の式 ${f:X\to Y}$ は `{}` で括る、問題の小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}。定理には\tP か\tC を付ける。節は \section{…}\label{X:secN}、小節は \subsection{…}\label{X:ss:…}。
- 文体：常体（である調）、日本語。人名・定理名は英字（Donaldson、Uhlenbeck、Kuranishi、Taubes）。全角の括弧・句読点は「、。（）」。
- ビルド：各担当は自分専用のディレクトリ wX/ に gauge02 の全 .tex と pre ファイルをコピーし、他担当の part・sol が無ければ空ファイルを置き、main_X.tex（front と自分の part・sol）を build_X.sh と同じ手順でビルドする（他担当の未定義参照は数えない。自分のラベルの未定義・多重定義は 0）。担当 A 以外は front.tex が無ければ空の front.tex を置く。最終のビルドは統合（Claude）が main.tex で行う。エラー 0・Overfull 0 を目標。
- 各担当は計算を Python（fractions / sympy）で検算し、check_X.py に残す。
