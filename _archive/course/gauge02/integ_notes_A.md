# 担当 A（front・§1〜§2・solA）統合メモ（ゲージ理論 第2巻）

## 進捗（途中で止まったらここから再開）
- [x] brief.md・見本（../gauge01 の front・partA・solA・integ_notes_A・check_A）・ref テキストの番号確認
- [x] check_A.py（`python3 -I check_A.py`、数秒、最後に「N 項目、すべて OK」）
- [x] front.tex（ほぼ完成。最後に前提の番号リストと★問題の記述を確認）
- [x] partA.tex §1（問 A_forms★、A_definite）
- [x] partA.tex §2.1〜§2.3（Sobolev、Hilbert Lie 群、スライス定理、枠つき空間）。partA2.tex は partA.tex に統合して削除済み（2026-12-23）
- [x] partA.tex §2.4 変形複体と楕円性（A:ss:complex、A:prop:elliptic）
- [x] partA.tex §2.5 Kuranishi（A:ss:kuranishi、A:thm:kuranishi）
- [x] partA.tex §2.6 正則性（A:ss:regular、A:lem:sqrt、A:prop:regularity）
- [x] partA.tex §2.7 正則な点（A:ss:regpt、A:def:regular、A:cor:regmfd）、要点・つまずき・問題（A_weitz、A_toy★、A_quot）
- [x] solA.tex（5 問すべて途中式つき）
- [x] ビルド（wA/、/home/claude/wAscripts/buildA.sh）：エラー 0・Overfull 0、A のラベルの未定義・多重定義 0、33 頁（front＋§1〜§2＋solA）。§2.4 以降と解答は PNG で目視済み

## 設計判断（数学）
- （2026-12-23 追記）§2.4 以降：変形複体は滑らかな ASD 接続で述べ、Fredholm 性は基礎4 定理 6.11（d+d^* の随伴が D_A）と定理 5.13 から。Sobolev の分解（命題 A:prop:elliptic(d)）は「(0,ω)⊥ℋ⁰⊕ℋ² なら D_A a=(0,ω) が解ける」で d_A^+(K_A)=ℋ²^⊥ を一行で出した。基礎4 は複素の束で述べているので、実の束は複素化して実部をとると注意。
- Kuranishi は Lyapunov–Schmidt：G(h,c)=ΠF(h+c)（Π は ℋ² の L² 直交補空間への射影）を IFT で解いて b、ψ=(1−Π)F(h+b(h))。ノルムは ∇_A で測って Γ_A 不変にした（B も同じ扱い）。
- 正則性 (c) は既約・dim H⁰=1・dim H⁰=3 の 3 通り。既約は Φ(ξ,A')=d_{A'}^*(exp ξ·B−A') の IFT（基点は滑らかでない B、∂_ξΦ=d_B^*d_B は H⁰_B=0 で同型）と (a)。dim 1 は「平行な h を滑らかにするゲージ変換 u=½g(1+z)^{-1/2}、g=1−hh_1」（補題 A:lem:quat(b)、Banach 環の二項級数 A:lem:sqrt）のあと、h_1 を平行にする A_1=A_0−½h_1 d h_1 に対しアーベルな方程式 d^+β_1=−φ^+ に帰着し、関数の Laplacian で Coulomb ゲージ→ d^*⊕d^+ の正則性（陰関数定理は使わない。前の担当のメモの「IFT」より簡単にした）。dim 3 は g=1−Σh_a h'_a（=4c_0 c̄）で平行な枠を滑らかにし、β=−¼Σh'_a d_{A_0}h'_a で接続そのものが滑らか（ASD は使わない）。
- (d) l によらないことは、(a) の評価 ‖a‖_{m+1}≤2C‖a‖_m（‖a‖_m 小）で、L²_l のスライスの小さい ASD 解が L²_{l'} でも小さいこと→自然な写像が開写像、で示した。
- 系 A:cor:regmfd（正則な既約点は開集合で多様体）は C:prop:detorient(a) と重なるが、こちらは基礎4 定理 5.8(a) の半連続性で短く示した。
- l≥2 の Sobolev 完備化。積の補題（A:lem:mult）は「m1,m2≥m≥0、m1+m2≥m+3 なら L²_{m1}×L²_{m2}→L²_m」（ゲージ1 命題 5.3(a)(b) だけから証明）。
- 安定化部分群（A:prop:hilbertlie(c)）は Sobolev の A ではホロノミーを使わず、H⁰_A の次元（0,1,3）で分類した（u∈Γ_A の跡のない部分 u−½tr u が H⁰_A に入ることから）。滑らかな A ではゲージ1 命題 2.7 の中心化群と一致。
- スライスのノルムは Γ_A 不変なノルム ‖a‖_{A,l}:=max_{γ∈Γ_A}‖γ^{-1}aγ‖_{L²_l}（同値なノルム）。指示書の T_{A,ε} はこのノルムで定義（既約なら普通のノルムと同じ）。
- スライス定理の「Γ_A を法とした単射性」は、ゲージ変換の一様評価（A:lem:gaugebound）＋Rellich＋「固定した α∈L²_l を掛ける写像 L²_{l+1}→L²_l はコンパクト」（A:lem:cpt）で、l=2 でも L² の理論だけで示した。
- 変形複体・Kuranishi は滑らかな ASD 接続で述べ、正則性（A:prop:regularity(c)）で各点に滑らかな代表があることを示す。
- （前の担当の当初案。(c)(d) の実際の証明は上の 2026-12-23 追記のとおりに変えた）正則性：(a) Coulomb ゲージ（滑らかな A₀ に対し d_{A₀}^*a=0）の L²_l 解は滑らか。l≥3 はブートストラップで完全、l=2 の最初の 1 段（L²_2→L²_3）だけ L^p の楕円評価を【文献】。(c) 任意の L²_l の ASD 接続が滑らかな接続にゲージ同値：既約なら陰関数定理、可約（H⁰ の次元 1）は平行な h を滑らかにするゲージ変換 u=g(g^*g)^{-1/2}、g=1−h₁h を作ってから、h₁ を平行にする滑らかな A₀ の族の中で陰関数定理。次元 3 は F=0 で、同じ形の g=1−Σh'_a h_a で滑らかな接続そのものになる。(d) 位相が l によらないことは Kuranishi の写像 b が l によらないことから。

## ラベル一覧
- 表・図：A:tab:scope（front、証明する範囲）、A:tab:conv（front、規約）、A:fig:moduli（ℳ_1 の絵）、A:fig:map（証明の地図）、A:fig:kuranishi（Kuranishi の模型）
- §1：A:sec1、A:ss:forms、A:def:intform、A:ex:forms、A:thm:serre（\tC）、A:thm:freedman（\tC）、A:ss:thm、A:thm:donaldson（主張、証明は D:thm:diag）、A:rem:meaning、A:ss:idea、A:ss:main、A:ss:map、A:ss:after
- §2：A:sec2、A:ss:sobolev、A:lem:mult、A:lem:ellest、A:lem:cpt、A:ss:gauge、A:def:config、A:prop:hilbertlie、A:lem:gaugebound、A:ss:slice、A:lem:coulomb、A:thm:slice、A:rem:slice、A:prop:framed、A:ss:complex、A:def:defcx、A:prop:elliptic、A:rem:complex、A:ss:kuranishi、A:thm:kuranishi、A:rem:kuranishi、A:ss:regular、A:lem:quat、A:lem:sqrt、A:prop:regularity、A:rem:regularity、A:ss:regpt、A:def:regular、A:cor:regmfd、A:rem:regular
- 問題：pr:A_forms（★基本）、pr:A_definite（標準）、pr:A_weitz（標準）、pr:A_toy（★標準）、pr:A_quot（発展）。5 問・★2
- 指示書の固定ラベルはすべて定義済み（A:sec1/2、A:ss:main、A:thm:donaldson、A:prop:hilbertlie、A:thm:slice、A:prop:elliptic、A:thm:kuranishi、A:prop:regularity、A:def:regular）

## 確かめた前の巻の番号（/home/claude/ref で確認）
- ゲージ1：表 2（規約）、命題 2.3（アフィン、F_{A+a}）、定義 2.4、補題 2.5（(b)(c)(d)(e)）、命題 2.7、注意 2.8、命題 2.9、補題 2.10、命題 3.13、注意 3.14、定理 3.9、定理 3.17（DUY、【文献】）、定義 4.2、注意 4.11、定義 5.1、命題 5.3（(a)(b)(c)）、系 5.4（(a)(b)(c)、Ω に閉 4 次元多様体を含む）、命題 5.8（L²_2 のゲージ群）、注意 5.9（第 2 巻で L²_{k+1}）、補題 6.8・注意 6.9（d^*⊕d^+ の評価・シンボル）、定理 6.3、定理 6.10、命題 7.4、定理 7.16、定理 7.17、定義 7.20、定理 7.21、例 7.23（M_1(S⁴)≅B⁵）、§7.7（第 2 巻への予告）、問 20（層の次元）。
- 基礎4：定理 2.14（(2) L²_k=H^k、(3) 埋め込み、(4) Rellich、(6) 微分作用素の有界性）、定義 3.15、命題 3.16、補題 3.18、注意 3.20、問 8(c)、定理 4.14・4.15、定義 5.1、補題 5.2、定理 5.8、系 5.9、定理 5.13、系 5.14、定理 6.2、定理 6.5（Poincaré 双対）、定理 6.11、§7.4。
- 基礎1：定理 1.14・1.15（逆関数・陰関数定理）、§6.6 式 (17)、問 59（b_± = dim ℋ^±）、命題 6.8。
- 基礎2：問 24（∫_{CP²} ω_FS² = 1）。
- 指数定理1：定理 4.1（主定理）、定理 4.6（符号数定理）、定理 4.14（Rokhlin、【文献】）、命題 7.14。

## 引用（【文献】）にしたものと出典（統合時に back.tex の「% A〜C:」の場所へ）
- 整数係数の Poincaré 双対性によるユニモジュラー性、連結和の交叉形式、ホモトピー型が交叉形式で決まること：Milnor–Husemoller『Symmetric Bilinear Forms』第 V 章、Hatcher『Algebraic Topology』§3.3（§1）
- K3 の交叉形式：DK 第 1 章\tQ。Serre の分類・偶な形式の σ≡0 mod 8・定値形式の個数：Serre『数論講義』第 V 章、Milnor–Husemoller 第 II 章。Freedman の定理：Freedman 1982、Freedman–Quinn。Wu の公式：Milnor–Stasheff\tQ。Rokhlin：指数定理1 定理 4.14。古田の 10/8：Furuta 2001。π_1 なしの対角化：Donaldson 1987、DK 第 8 章\tQ。エキゾチック R^4：Gompf（§1）
- Banach 空間の逆関数定理・陰関数定理：Lang『Fundamentals of Differential Geometry』第 I 章（§2 全体）
- 閉部分群による商の局所切断：Warner『Foundations of Differentiable Manifolds and Lie Groups』第 3 章（命題 A:prop:framed）
- SU(2)→SO(3) が全射（Im H の回転は単位四元数の共役）：Bröcker–tom Dieck『Representations of Compact Lie Groups』第 I 章（補題 A:lem:quat(c)）
- L^p の楕円評価（Calderón–Zygmund）と Sobolev の埋め込み L^3_2⊂L^{12}_1⊂C^0：Gilbarg–Trudinger 第 9 章、DK 第 4 章 §4.2\tQ、ゲージ1 命題 5.3(b) の出典（命題 A:prop:regularity(a) の l=2 の最初の 1 段だけ）
- 実解析的な陰関数定理（注意 A:rem:kuranishi(3)、使わない）。DK 第 4 章 §4.2・FU の配置空間の章（\tQ）
- W^+=0、s>0 の計量で H^2_A=0（Weitzenböck）：Atiyah–Hitchin–Singer 1978（注意 A:rem:regular(2)）。Sard–Smale・一般の計量は §4（B）に委ねた

## 統合への申し送り
- back.tex の「前提の巻」に A の分を追記：ゲージ1 表 2、補題 2.1、命題 2.3(c)、定義 2.4、補題 2.5(b)(d)(e)、命題 2.7、注意 2.8、命題 2.9、命題 3.13、注意 3.14、定義 4.2、定義 5.1(b)、命題 5.3、注意 5.5、命題 5.8、注意 5.9、補題 6.8・注意 6.9、命題 7.4、定理 7.16・7.21、例 7.23、§7.7。基礎4 定理 2.14(2)(3)(6)、定義 3.15、注意 3.20、問 8(c)、定理 4.14・4.15、定理 5.8(a)(b)、定理 5.13、系 5.14(a)(c)、定理 6.2、定理 6.5、定理 6.11、§7.4。基礎1 定理 1.14・1.15、§6.6 式 (17)、定理 6.13、問 59。基礎2 問 24。指数定理1 定理 4.14、命題 7.14。
- front の★問題の文に C の★問題（2 問目）を入れる（% 統合時 のコメントの場所）。
- front は main_A でのビルドで、B〜D のラベル（B:thm:index など）と pr:B_index・pr:B_sigma・pr:D_lattice・pr:D_signs を参照している。
