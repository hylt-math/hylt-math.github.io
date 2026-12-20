# 担当 C 統合メモ（ゲージ理論 第1巻 §5〜§6、solC）

## 進捗
- [x] 構成の設計
- [x] check_C.py（sympy・numpy、80 項目 OK。実行約 5〜10 分）
- [x] §5.1 Sobolev 空間（C:ss:sobolev）
- [x] §5.2 埋め込みと乗法（C:ss:embed）
- [x] §5.3 共形不変なノルム（C:ss:conf）
- [x] §5.4 L²_2 のゲージ群（C:ss:gauge2）
- [x] §5.5 Coulomb ゲージ・Neumann 問題（C:ss:coulomb）
- [x] §5.6 Gaffney（C:ss:gaffney）
- [x] §5 要点・つまずき・問題（C_scaling★、C_sobolev、C_gaffney）
- [x] §6.1 動径ゲージと拡大の族（C:ss:radial）
- [x] §6.2 主張と定数・a priori 評価（C:ss:uhlstate）
- [x] §6.3 連続法（開・正則性・閉、C:ss:cont）
- [x] §6.4 ε 正則性（C:ss:epsreg）
- [x] §6.5 曲がった計量・S⁴・閉多様体（C:ss:curved）
- [x] §6 要点・つまずき・問題（C_bpst★、C_gap）
- [x] solC（全 5 問、途中式つき）
- [x] ビルド点検（wC/、front は担当 A のもの、partA/B/D・solA/B/D は空）：エラー 0、Overfull 0、自分の未定義 0（未定義は A:・B:・D:・pr:A_ だけ）、多重定義 0。担当 C 分は約 27 頁（§5 が 7〜16 頁、§6 が 16〜28 頁、解答 28〜33 頁。front 込みで 33 頁）
- [x] 見直し（数学・表記・ページの目視、Overfull の修正、引用の\tQ の付け直し）

## ラベル一覧
固定ラベル：C:sec5、C:sec6、C:prop:sob、C:prop:confnorm、C:lem:gaffney、C:thm:uhlenbeck、C:thm:epsreg、C:cor:curvbound。

その他（§5）：C:eq:wedge（|a∧b|≤√2|a||b|）、C:ss:sobolev、C:def:sobolev、C:rem:H（L²_k=H^k）、C:ss:embed、C:cor:mult（乗法、\tP）、C:rem:sharp、C:ss:conf、C:eq:scaling、C:rem:critical、C:ss:gauge2、C:prop:gaugegp（L²_2 のゲージ群）、C:rem:discont、C:ss:coulomb、C:lem:green、C:prop:slice、C:eq:greenA、C:eq:coulomb、C:prop:neumann（\tC＋一意性\tP）、C:cor:neumannreg、C:prop:absest（\tC）、C:ss:gaffney、C:eq:bochner、C:eq:euler、C:rem:gaffney。
その他（§6）：C:eq:delta、C:eq:deltacond、C:ss:radial、C:lem:radial、C:lem:family、C:ss:uhlstate、C:eq:Sset、C:prop:apriori、C:eq:du、C:eq:dF、C:ss:cont、C:lem:reg、C:eq:Deltau、C:lem:open、C:eq:gap、C:rem:uhlenbeck、C:ss:epsreg、C:eq:asdcoulomb、C:lem:dplus、C:rem:dplus、C:rem:YMeps、C:ss:curved、C:def:nearflat、C:thm:curved、C:cor:manifold、C:rem:S4。
問題キー：pr:C_scaling（★基本）、pr:C_sobolev（標準）、pr:C_gaffney（標準）、pr:C_bpst（★標準）、pr:C_gap（標準）。

## 担当 D が使う主張の正確な形
- **C:thm:uhlenbeck**：G⊂U(n) 閉部分群。A は B̄（閉単位球）を含む開集合の上の滑らかな g 値 1 形式（自明束の接続）で ‖F_A‖_{L²(B)} < ε_U。このとき u∈C^∞(B̄;G)（境界まで滑らか）で Ã=u·A=u⁻¹du+u⁻¹Au が (i) d*Ã=0（B で）、(ii) Ã(ν)=0（∂B で）、(iii) ‖Ã‖_{L²_1(B)} ≤ C_U‖F_A‖_{L²(B)}、C_U=4。ε_U=δ/8、δ=1/(8S²(1+C^a_1+C^a_2+P))（(C:eq:delta)）、n と G によらない。
- **C:thm:epsreg**：ε_R=min{ε_U, 1/(32SS_0), 1}。A は B̄ の近傍で滑らかな接続で B 上 ASD、‖F_A‖_{L²(B)}<ε_R。定理 C:thm:uhlenbeck の Ã について (a) ‖Ã‖_{L²_l(B_{1/2})} ≤ C_l‖F_A‖_{L²(B)}（l≥1、C_1=4）、(b) sup_{B_{1/2}}|∇_A^l F_A| ≤ C'_l‖F_A‖_{L²(B)}（l≥0、∇_A は g 値形式の共変微分、ゲージ不変）。
- **C:cor:curvbound**：A が B̄_r(x_0) の近傍で滑らかな ASD 接続で ‖F_A‖_{L²(B_r(x_0))}<ε_R（⟺ ∫|F|²<ε_R²）なら sup_{B_{r/2}(x_0)}|∇_A^lF_A| ≤ C'_l r^{−2−l}‖F_A‖_{L²(B_r(x_0))}。
- **C:thm:curved**（D の閉多様体の議論用）：計量の族 𝔐(η,Γ)（定義 C:def:nearflat：Σ_j g_ij x_j = x_i、‖g−δ‖_{C³(B̄)}≤η、‖g‖_{C^k}≤Γ_k）。普遍定数 η_0、ε'_U、C'_U(=32)、ε'_R と、Γ による C''_l があって、g∈𝔐(η_0,Γ) について (a) ‖F_A‖_{L²_g(B)}<ε'_U なら d*_gÃ=0、Ã(ν)=0、‖Ã‖_{L²_1}≤C'_U‖F_A‖_{L²_g} のゲージがある、(b) g について ASD で ‖F_A‖_{L²_g}<ε'_R なら sup_{B_{1/2}}|∇_A^lF_A|_g ≤ C''_l‖F_A‖_{L²_g}。証明は定理 C:thm:uhlenbeck・C:thm:epsreg の証明の変更点を (1)〜(5) で列挙する形。
- **C:cor:manifold**（D の主な入力）：(X,g) 閉 4 次元、P→X 主 G 束。r_X>0 があり、x∈X、0<r≤r_X で g_{x,r}:=r⁻²Ψ*_{x,r}g∈𝔐(η_0,Γ(X))（Ψ_{x,r}(y)=exp_x(ry)）。(a) ‖F_A‖_{L²(B_r(x))}<ε'_U なら P|_{B_r(x)} の自明化で、引き戻した Ã が d*_{g_{x,r}}Ã=0、Ã(ν)=0、‖Ã‖_{L²_1(B)}≤C'_U‖F_A‖_{L²(B_r(x))}。(b) ASD で ‖F_A‖_{L²(B_r(x))}<ε'_R なら sup_{B_{r/2}(x)}|∇_A^lF_A| ≤ C''_l r^{−2−l}‖F_A‖_{L²(B_r(x))}（C''_l は l、n、X による）。
- **C:prop:gaugegp**：G=U(n)、SU(n)、SO(n)、Ω=B_r または T⁴。𝒢_2 は群、𝒜_1 に作用、F_{u·A}=u⁻¹F_Au、(d) A,Ã∈L²_1 と a.e. G 値の u∈L²_1 が du=uÃ−Au をみたせば u∈L²_2（D のパッチの議論で使える）。注意 C:rem:discont：A,Ã が滑らかならくり返して u も滑らか。
- **C:rem:S4**：S⁴ の測地球は立体射影で原点中心の球に共形なので、平坦な定理がそのまま使える（D:ex:s4 用）。
- **C:lem:dplus**：コンパクト台の 1 形式で ‖∇^{k+1}a‖² = ‖∇^k d*a‖² + 2‖∇^k d⁺a‖²（D が除去可能特異点で使うなら引ける）。

## 確かめた前の巻の番号（ref テキストで確認済み）
- 基礎1（course-01-v3-ja.txt）：定理 1.15（陰関数定理）、定理 1.16（ODE、(4) 脱出補題）、付録 A.2（逆関数定理の証明）、定理 4.14（Cartan の公式）、定理 4.22（Stokes）、§6.2（形式の内積）、命題 6.5、例 6.7（R⁴ の Hodge 星の表）、命題 6.8（δ）、例 6.9 の式 (15)（δ=−Σι∂_j ∂_j、1 形式で −div）、§6.6 の式 (17)（α∧α=(|α⁺|²−|α⁻|²)vol、Λ± の基底）、命題 8.4（ゲージ変換則）、定理 8.10（平行移動）、定理 8.13(c)（F′=g⁻¹Fg）、定義 9.12（ゲージ群）、§9.1（行列 Lie 群）。
- 基礎4（kiso-04-v2-ja.txt）：定義 2.3 と式 (5)（H^k のノルム）、定理 2.8（トーラスの埋め込み s>k+n/2）、定理 2.11（Rellich）、定理 2.14(2)(3)(4)（閉多様体：H^k=L²_k、埋め込み、Rellich）、補題 4.1・定理 4.2(1)（定数係数の楕円評価。注意 C:rem:dplus で d*⊕d⁺ に当てはめ c=2^{−1/2}）、例 4.10（閉多様体の Gaffney）、系 5.9（Fredholm の択一定理、Hilbert 空間）。
- 指数定理1 は使っていない（正規座標・Gauss の補題は\tC「Riemann 幾何の初歩」とした。brief の方針どおり）。基礎2 は §5〜§6 では使っていない。

## 他担当の主張の使い方（表の範囲で）
- A:def:gaugegroup：作用 u·A=u⁻¹du+u⁻¹Au、F_{u·A}=u⁻¹F_Au（規約表と同じ）。A:sec2 は「使うこと」の段落の参照だけ。
- B:prop:conf：4 次元での ⋆ と YM の共形不変性（注意 C:rem:critical、§6 冒頭）。相似写像の場合は C:prop:confnorm で自前で証明している。
- B:def:bpst：問 C_bpst・C_gap と注意で使用。問題文に A^{(λ)}=Im(x̄dx/(λ²+|x|²))、F=λ²dx̄∧dx/(λ²+|x|²)² を明記（中心 0、尺度 λ）。B の族の径数の付け方が違えば、問題文の「定義~\ref{B:def:bpst} の族で中心 0、尺度 λ のもの」の言い回しだけ直せばよい。|F|²=48λ⁴/(λ²+|x|²)⁴ と ⟨a,b⟩=2Re(a b̄) は brief の値と check_C.py で一致（λ=1 で ∫|F|²=8π²）。
- B:sec3・B:sec4・D:sec7：節の参照だけ。表にないラベルは使っていない（% REF なし）。

## 引用（\tC）にしたものと出典
- 命題 C:prop:sob：L²_1⊂L⁴（臨界）、L²_2⊂L^p、L^p_1⊂C⁰（p>4）、球の上の埋め込み・Rellich、Poincaré–Wirtinger。トーラス・閉多様体の L² 型の主張（C^j 埋め込み、Rellich）は基礎4 の番号。出典：Evans『Partial Differential Equations』第5章、Gilbarg–Trudinger 第7章、Adams–Fournier『Sobolev Spaces』（章は\tQ）。
- 完備化と弱導関数の同一視（Meyers–Serrin）：Evans 第5章、Adams–Fournier 第3章\tQ。
- 命題 C:prop:neumann（存在と評価、k≥3。一意性は証明）：Wehrheim『Uhlenbeck Compactness』第 I 部、Taylor『PDE I』第5章、Gilbarg–Trudinger の斜微分境界条件の節（\tQ）。計量 g の版も\tC。
- 命題 C:prop:absest（1 形式の境界評価、k≥1。k=0 は Gaffney で証明）：Wehrheim 第 I 部、G. Schwarz『Hodge Decomposition—A Method for Solving Boundary Value Problems』LNM 1607 第2章（\tQ）。計量 g の版も\tC。
- Banach 空間の陰関数定理（基礎1 定理 1.15 と同じ主張・証明）：Lang『Real and Functional Analysis』（\tQ）。開写像定理は名前だけ。
- 閉部分群定理（G は部分多様体）：Lie 群の初歩として\tC。
- 正規座標・Gauss の補題：Riemann 幾何の初歩として\tC。
- Uhlenbeck の原論文（Connections with L^p bounds on curvature, CMP 83 (1982)）、Yang–Mills の ε 正則性（Removable singularities in Yang–Mills fields, CMP 83 (1982)）、L²_1 接続への拡張（Wehrheim、DK 第2章 §2.3\tQ）、Weitzenböck と Moser の別証明（DK 第2章・第4章、FU\tQ）。DK の連続法の箇所は brief に従い「DK 第2章 §2.3\tQ」（定理番号は書いていない）。

## マクロ（partC.tex 冒頭で \providecommand）
- \nrm{·}（ノルム ‖·‖）、\dplus（d⁺。本文では d^+ を直接書いたので未使用、統合時に削ってよい）、\mean（平均 m）、\Bb（閉単位球 B̄）、\cX、\cY、\cS。pre_gauge01.tex の \cA \cG \Lie \tr \dd \star \HH \su \g などを使用。

## 設計判断
- 連続法の関数空間：𝒮 は「境界まで滑らかな u で ∂_νu=0、d*(u·A_t)=0、‖u·A_t‖_{L²_1}≤δ」。開：𝒳={ξ∈L²_5: ∂_νξ=0}、𝒴=L²_3（L²_5⊂C²(B̄)、L²_4⊂C¹ なので境界条件と Green の公式は古典的）。Φ(t,ξ)=d*(e^ξ·B_t)+m(ξ) と平均を足すことで、平均 0 の部分空間を使わずに Neumann 問題の核と余核を同時に処理（Φ=0 から m(ξ)=0 が出る）。線形化 L=Δ+m+K、K=−Σ[Ã_i,∂_i·] はコンパクト、基礎4 系 5.9 で指数 0、単射性は ‖Ã‖_{L²_1}<δ/2 と Poincaré–Wirtinger。IFT の解 u_t∈L²_5 は補題 C:lem:reg（Δu の式＋関数の Neumann 問題の正則性）で滑らか。閉：a priori 評価 (b)（k=1,2 は吸収、k≥3 は環の性質）で u_j の全 L²_k ノルムが一様、Rellich＋対角線論法で C^∞ 収束。
- 動径ゲージ（線分に沿う平行移動）を最初にとるので、A_t(ν)=0 が全 t で成り立ち、境界条件がゲージ変換の Neumann 条件 ∂_νu=0 になる。t∈J=(−1,ρ) まで延ばせるので、端点 t_0=1 でも IFT が使える。
- Gaffney：恒等式 ‖∇a‖²+∫_{∂B}|a|²=‖da‖²+‖d*a‖²（各点の発散の式＋境界で D_{a♯}(a(E))=0）と Euler 場の式 ∇_Ea+a=df+ι_Eda から ‖a‖≤((1+√3)/2)(‖da‖+‖d*a‖)。C_G=(2+√3/2)^{1/2}<2。Poincaré 型も Rellich の背理法でなく具体的な定数で示した。
- ε 正則性：基礎4 定理 4.2 の d*⊕d⁺ 版を、コンパクト台での恒等式 ‖∇^{k+1}a‖²=‖∇^kd*a‖²+2‖∇^kd⁺a‖²（Gaffney の境界なし版と ∫da∧da=0）で証明（注意 C:rem:dplus でトーラスの評価との関係、主シンボルの定数 c=2^{−1/2} を説明）。吸収条件 16SS_0‖F‖≤1/2 は k によらない。
- 曲がった計量：D が閉多様体で使うため、定義 C:def:nearflat の族で定理 C:thm:curved を述べ、証明は (1)〜(5) の変更点（ノルム比較、d*_g の摂動、Gaffney と境界評価 k=1,2 は摂動で普遍定数、k≥3 と Neumann 問題は計量 g の版を引用、ε 正則性の最高階の係数だけが η で小さい）を具体的に書いた。系 C:cor:manifold で正規座標と拡大により適用。
- 問題：C_scaling★（拡大の指数と臨界次元、Sobolev 指数 4 の一意性、r^{-2} の由来）、C_sobolev（L²_1→L⁴ の非コンパクト性、log log、不連続な L²_2 ゲージ変換）、C_gaffney（具体例、境界条件なしの反例、半径 R の境界項 1/R）、C_bpst★（標準 instanton が Coulomb ゲージにあること、B 上のエネルギー 8π²(1+3λ²)/(1+λ²)³、λ→∞ で比 √(7/12)、λ→0 で ‖∇A‖²≥3π²log(1/λ)）、C_gap（小エネルギー ASD は平坦、C'_0≥√2/π、非 ASD の反例）。

## 統合で気をつけること・未解決
- check_C.py の計算は sympy で 5〜10 分かかる（instanton の |∇A|² の積分など）。
- 定理 C:thm:curved の証明は「定理 C:thm:uhlenbeck・C:thm:epsreg の証明の変更点」の形で、変更の内容は各段で具体的に書いたが、元の証明ほど細部まで書き下してはいない。査読で詳しさが足りないと判断されたら、(4) の「開」の単射性の段を 1 段落ふやす程度で足りるはず。
- 引用の章番号：Adams–Fournier、Wehrheim、Schwarz、Taylor、Lang、DK §2.3 の細かい位置はすべて\tQ。
- Underfull の警告は数個（目標外）。
