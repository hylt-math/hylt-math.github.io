# 担当 B（§3〜§4、partB.tex・solB.tex）統合メモ

## 進捗（途中で止まったときの引き継ぎ用）
- [x] brief・前の巻の番号・ゲージ2 §2・§4・§5 の証明を確認
- [x] check_B.py（[1]〜[11]、`python3 -I check_B.py` で ALL OK）
- [x] partB.tex §3（§3.1〜§3.8、要点・つまずき・問題 2 問）
- [x] partB.tex §4（§4.1〜§4.3、要点・つまずき・問題 4 問）
- [x] solB.tex（全 6 問、途中式つき）
- [x] ビルド（`bash wB/setup.sh && bash wB/build_B.sh`。setup.sh は正本から pre・main_B・build_B・partB・solB だけを写し、他担当と front は空ファイルにする）。結果は末尾。
- [x] PDF を画像にして通読、A・C・D・E の本文での使われ方と照合（2026-12-24 時点のファイル）

## ラベル一覧
- 節・小節：B:sec3、B:ss:config、B:ss:energy、B:ss:complex、B:ss:local、B:ss:red、B:ss:trans、B:ss:path、B:ss:orient、B:sec4、B:ss:apriori、B:ss:compact、B:ss:finite
- 固定ラベル（brief の表）：B:prop:gauge、B:prop:energy、B:thm:local、B:thm:trans、B:prop:reducible、B:prop:orient、B:prop:apriori、B:thm:compact、B:prop:finite、B:cor:psc
- 表にないもの：B:prop:reg（正則性）、B:lem:adj（随伴の公式）、B:prop:index（変形複体の楕円性と指数）、B:def:regular（正則な解）、B:rem:torsion、B:prop:redmodel（可約解の近くの Kuranishi の模型、錐）、B:lem:univ（径数つきの全射性）、B:lem:wallfn（壁関数 w(t)）、B:thm:path（道の横断性）、B:prop:l2（L² 評価と位相の式）、B:lem:norm（正規化と一様な楕円評価）、B:rem:bubble、B:rem:lebrun
- 式：B:eq:dim、B:eq:SW、B:eq:action、B:eq:coul、B:eq:energy1、B:eq:energy2、B:eq:topF、B:eq:pairing、B:eq:GP、B:eq:complex、B:eq:slicelin、B:eq:quad、B:eq:wall、B:eq:famSW、B:eq:pathreg、B:eq:bochner、B:eq:maxp、B:eq:norm、B:eq:cp2bound、B:eq:cp2int。表・図：B:tab:dims、B:tab:compare、B:fig:path
- 問題：pr:B_lin（★基本）、pr:B_coul（§3）、pr:B_l2（★基本）、pr:B_cp2、pr:B_torus、pr:B_R4（発展）（§4）
- マクロ（partB.tex 冒頭で \providecommand。統合時に pre_gauge03.tex へ）：\cP、\Gh、\sG、\sP、\sD、\sL、\SWF、\cT

## brief から変えた点・補った点（統括の計算の検討結果）
- 係数はすべて導き直した。先験的評価・横断性（統括の計算 1・2）は brief のとおり正しい。
- エネルギー恒等式の係数は ∫(|D_Aφ|²+|F_A^+−σ(φ)|²)=∫(|∇_Aφ|²+|F_A^+|²+s/4|φ|²+⅛|φ|⁴)。|F_A^+−σ|² の係数は 1（brief の ½ ではない）。位相項は ∫|F_A^+|²=½∫|F_A|²+2π²c_1(L)²。
- 横断性に使う一意接続性は χ の側だけ（φ≢0 なら φ≠0 の開集合が空でないことだけで足りる）。brief の表の「Dirac 方程式の一意接続性」はこの意味。
- 可約解のトーラスは A_1+4πiβ と書くと H¹(X;ℝ)/H¹(X;ℤ)（a=2πiβ と書くと 2H¹(X;ℤ) で割ることになる。ゲージ変換が 2u^{-1}du だから）。
- スライスはゲージ2 の証明を写さず、大域的な Coulomb ゲージ Z_l=K_l×L²_l(S^+) と残る群 𝒢_h≅U(1)×H¹(X;ℤ) の商として証明した（可換なので完全かつ短い）。
- 「一般の η」は C^∞ 位相の第 2 類集合（b_+≥1 で「可約解なし＋正則」なら稠密な開集合）。Sard–Smale は L²_m（m≥max(l,4)）で使い、コンパクト性（§4）で滑らかな η へ移す。§4 は横断性を使わないので循環しない。ゲージ2 で【文献】だった C^r→C^∞ の移行はここでは証明つき。
- 計量の道：スピノル束を固定し c_g(v)=c_0(h_g v)、方程式を i𝔰𝔲(S^+)⊕S^- に値をとる形 \eqref{B:eq:famSW} に書く。ゲージ固定は参照計量だけで行う。
- 道の横断性は表のラベル B:thm:trans(c) から定理 B:thm:path へ、可約解を避ける道は B:prop:reducible(d) から補題 B:lem:wallfn へ送った。b_+=1 で壁関数の零点が単純になることも B:lem:wallfn（C の壁越えで使える）。
- 向き：φ→sφ の変形そのものが 𝐃_x の変形になる。ゲージ群の連結成分の議論は不要。∂ℳ_I=ℳ_1⊔(−ℳ_0)（I を先に並べ、外向き法線を先に並べる規約）。
- 問題 B_cp2：CP²、Fubini–Study、η=rω、c_1=3H で ℳ が r>−6π で空、r=−6π で可約解 1 点、r<−6π で 1 点になることを具体的に示した（壁越え N=1 の実例）。問題 B_torus：T⁴ の自明な 𝔰 と定数 η≠0 で ℳ は正則な 1 点（SW=±1、D の Taubes の最も簡単な例）。

## 他担当の主張の使い方
- A：A:prop:spinc（有限性の 2 捩れ）、A:prop:clifford2（ノルム、同型）、A:lem:sigma、A:lem:cliffiso、A:prop:lich（S^- 側の公式も問 B_torus(d) で使用。partA の (b) にある）、A:prop:index、A:prop:acx（問 B_l2(c)・B_cp2）。partA の本文と照合ずみ。
- C：C:sec5、C:sec7、C:thm:inv、C:thm:props、C:thm:wall、C:thm:adj、C:thm:diag（行き先として参照するだけ）。D：D:sec6（同じ）。

## 確かめた前の巻の番号（/home/claude/ref）
- ゲージ2：補題 2.1、補題 2.3、命題 2.5、定理 2.8、命題 2.12(a)(b)(c)、定理 2.14、命題 2.18、補題 3.14、定義 4.2、定理 4.3、補題 4.4、補題 4.8(a)、補題 4.12、命題 5.8、系 5.10、補題 5.11、補題 5.12、定理 5.17、命題 5.19(b)、注意 5.20(1)、注意 7.10。
- ゲージ1：命題 3.7、定理 3.9、定義 5.1、命題 5.3、命題 5.6、定理 6.3、定理 7.16、定理 7.17、定理 7.21。
- 指数定理1：命題 3.16、定理 3.22、命題 7.14（の証明）。基礎1：§6.6 式 (17)、定理 6.13、系 6.15、定理 6.17。
- 基礎4：定理 2.14、定理 4.14、定理 4.15、補題 5.2、定理 5.8、定理 5.13、系 5.14、定理 6.2、定理 6.5、定理 6.11。

## 引用（【文献】）にしたものと出典
- L^p の楕円評価・正則性と L^p の Sobolev（(E1)(E2)）：Gilbarg–Trudinger 第 9 章、ゲージ1 命題 5.3。
- 陰関数定理（Banach）、Sard–Smale（ゲージ2 定理 4.3）、有限次元の Sard。Aronszajn（ゲージ2 補題 4.8(a)）。
- LeBrun（Math. Res. Lett. 2 (1995)、【要確認】、注意 B:rem:lebrun で名前だけ）。

## 統合への申し送り
- partE の補題 C:lem:l2（L² 評価）は B:prop:l2 と、partC の補題 C:lem:cone は B:prop:redmodel と内容が重なる。どちらかを他方への参照にできる。
- partC l.117 の「定理 B:thm:trans の径数つきの形」は \ref{B:thm:path}、l.113 の「命題 B:prop:reducible」は (d) または \ref{B:lem:wallfn} にすると正確。
- back.tex の文献に LeBrun 1995 を足す（不要なら注意 B:rem:lebrun の最後の文を削る）。
- ★は 2 問（B_lin、B_l2）。
- 単独ビルドでは節番号が 1・2 になる（統合版では §3・§4）。

## 最終ビルド（2026-12-24、wB/）
エラー 0、Overfull 0、Underfull 5、多重定義 0、自分のラベルの未定義 0、26 頁（front は空、本文 22 頁＋解答 4 頁）。未定義は A:lem:cliffiso、A:lem:sigma、A:prop:acx・clifford2・index・lich・spinc、A:sec2、C:sec5、C:sec7、C:thm:adj・diag・inv・props・wall、D:sec6 だけ。
