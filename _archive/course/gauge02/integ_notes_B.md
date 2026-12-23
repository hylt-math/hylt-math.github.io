# 担当 B（§3〜§4、partB.tex・solB.tex）統合メモ

## 進捗（利用上限で止まったときの引き継ぎ用）
- [x] brief・ref（指数定理1 §3.4・§3.5・§3.7・§4.1〜§4.4・§2.3・§2.4・§7.6 命題 7.14、ゲージ1 §2.4〜§2.6・§3.5・§7.5〜§7.7・問 20、基礎4 §5.3・§5.5・注意 3.20、基礎3 注意 4.8）を確認
- [x] check_B.py（[1]〜[11]、73 項目、`python3 -I check_B.py` で ALL OK、約 12 秒。[11] は解答の検算）
- [x] §3 本文（前の担当が執筆。2026-12-23 再開時に通読：引用番号を修正、定理 B:thm:cone の主張を (M3) の形に明示し、錐点の外の微分同相を第 6 段として証明）
- [x] §4 本文（§4.1〜§4.5、要点・つまずき・問題まで前の担当が執筆済み。再開時に通読・修正）
- [x] 問題 6 問（★2：B_index、B_sigma）がそろっていることを確認
- [x] solB.tex（全 6 問、途中式つき）
- [x] ビルド（wB/、2026-12-23）：エラー 0、Overfull 0、Underfull 8（日本語の行分割のみ）、自分のラベルの未定義・多重定義 0、28 頁（front は空、§3〜§4 本文 24 頁＋解答 4 頁）。未定義は A・C・D のラベル（A:def:regular、A:prop:elliptic、A:prop:hilbertlie、A:prop:regularity、A:sec1、A:sec2、A:thm:kuranishi、A:thm:slice、C:sec5、C:sec6、C:thm:collar、D:def:invariant、D:prop:pathred、D:rem:smoothg、D:rem:wall、D:sec7）だけ。
- [x] partD §7.3 の (M0)〜(M6) との照合（下）
- [x] 通読（錐の頁・解答の頁は PDF を目視。図 B:fig:cone のラベルの重なりを直した）

## ビルドの方法
`bash wB/setup.sh && bash wB/build_B.sh`。setup.sh は pre・main_B・build_B・partB・solB をコピーし、他担当の front・partA（A2・A3）・partC・partD・solA/C/D・back を**空ファイル**にする（2026-12-23 に変更。以前は他担当のファイルをそのままコピーしていた）。

## ラベル一覧
- 節・小節：B:sec3、B:ss:grading、B:ss:twist、B:ss:index、B:ss:red、B:ss:redcx、B:ss:cone、B:sec4、B:ss:sard、B:ss:metric、B:ss:universal、B:ss:avoid、B:ss:redreg
- 式・表・図：B:eq:chisigma、B:eq:adsplit、B:tab:dims、B:fig:cone
- 固定ラベル（brief の表）：B:thm:index、B:ex:dims、B:prop:reducible、B:prop:redcx、B:thm:cone、B:thm:generic、B:prop:redreg、B:prop:strata
- 表にないもの：B:lem:four、B:lem:twist、B:lem:twistch、B:prop:twistind、B:prop:split、B:cor:indV、B:rem:shisu、B:rem:redb1、B:lem:bochner、B:lem:conecp、B:rem:bplusred、B:rem:Cr、B:def:fredmap、B:thm:sardsmale、B:lem:proj、B:lem:rho、B:prop:sigma、B:lem:uc、B:lem:alg、B:lem:rank1、B:prop:surj、B:lem:period、B:prop:avoid、B:rem:codim、B:rem:other
- 問題：pr:B_index（★基本）、pr:B_halves、pr:B_redcx（§3）、pr:B_sigma（★基本）、pr:B_walls、pr:B_nondeg（発展）（§4）
- マクロ（partB.tex 冒頭で \providecommand。統合時に pre_gauge02.tex へ）：\cC、\fM、\cZ、\cW、\cN、\Sym、\dvol

## 他担当のラベルの使用
- A：A:sec1、A:sec2、A:prop:hilbertlie、A:thm:slice（(b) の単射性と同相、Γ_A 不変ノルム ‖·‖_{A,l}、証明の第 1 段の局所微分同相も使う）、A:prop:elliptic、A:thm:kuranishi、A:prop:regularity、A:def:regular。いずれも brief の主張の範囲。
- C：C:sec5、C:sec6、C:thm:collar（命題 B:prop:strata(c) の等号にだけ使う）。
- D：D:sec7、D:def:invariant、D:prop:pathred、D:rem:smoothg、D:rem:wall（注意で参照するだけ）。

## partD §7.3 の (M0)〜(M6) との照合（2026-12-23）
- (M1)：定理 B:thm:generic(a)＋B:thm:index と一致（b_1=b_+=0、k=1 で d(1)=5）。
- (M2)：命題 B:prop:reducible(c)(d)（b_1=0、b_+=0）と一致。X 単連結なのでねじれはない。
- (M3)：D は「同相 Φ_i: B(ε_i)/U(1)→N_i、Φ_i(0)=[A_i]、原点の外で N_i∖{[A_i]}⊂M_1^* への微分同相、像が基本近傍系」を使う。以前の B:thm:cone は「N≅B/U(1)≅c(CP²)」と「N∖[A] は CP²×(0,δ) と微分同相」を別々に述べ、同じ写像であることと微分同相性の証明（旧第 5 段の「構造が一致する」）が弱かった。→ 主張を (M3) の形に書き直し、証明に第 6 段（射影 A_l^*→B_l^* の微分の核が Ran d_B であることから商写像がはめ込みになり、同じ次元なので微分同相）を加えた。基本近傍系も主張に入れた。仮定 H²_A=0 は命題 B:prop:redreg（\tC）で一般の計量で成り立つ。
- (M4)：命題 B:prop:strata(b)(c) と一致。ただし (c) の等号 M̄_1=M_1⊔({θ}×X) は C:thm:collar を使うので、主張を「b_+=0 で、計量が C:thm:collar の一般の計量でもあれば」に限定した（D の使う場面はこれをみたす）。
- (M0)、(M5)、(M6) は A・C の結果で、B とは関係しない。
- 食い違いは残っていない。

## 統合への申し送り
- front.tex 76 行の表（「可約点の正則性（b_+=0）、Uhlenbeck のコンパクト化の層の次元 & 証明（細部の一部は要点と引用）」）：B の扱いは「可約点の正則性＝要点＋引用（命題 B:prop:redreg は \tC）」「層の次元＝証明（B:prop:strata は \tP。(c) の等号だけ C:thm:collar を使う）」。front の行をこれに合わせて分けるとよい（front は A の担当なので B からは書き換えていない）。
- front 51 行の★問題の数：B は★ 2 問（B_index、B_sigma）。
- partD 532 行の `% REF: B の問題 pr:B_index (b)` は \ref{pr:B_index} にしてよい。
- ゲージ1 問 20(a) の主張は命題 B:prop:strata で完全になった（本文にそう書いた）。
- 前提の巻の番号一覧（back）に入れるもの：下の「確かめた前の巻の番号」。

## 確かめた前の巻の番号（/home/claude/ref で確認、2026-12-23 に再点検）
- 指数定理1：命題 2.8、定義 2.7、§2.4（Pontryagin 根、L=1+p_1/3）、命題 3.9(b)、式 (14)、定義 3.15、命題 3.16(a)(b)、補題 3.17(c)（str_{E/S}=2^{-m}tr(ε_EΓ·)）、命題 3.20(b)、定義 3.21、命題 3.25(a)(b)(c)（Γ=i^{p(p-1)+m}⋆）、定理 4.1、命題 4.2(a)(b)、定理 4.3、例 4.4、命題 4.5（τ=Γ は基礎4 §6.5 の τ）、定理 4.6、例 4.7、命題 7.14。
- ゲージ1：補題 2.11(b)（c_2(ad P⊗C)=4c_2(E)、p_1(ad P)=−4c_2）、命題 2.7(a)(b)(c)、注意 2.8、定理 2.21(a)、定理 2.23(d)（一般の X の SU(2) 束の分類、【文献】）、補題 3.3、命題 3.7(a)(c)、定理 3.9、命題 3.13(a)(b)(c)、注意 3.14、表 3（ω_m^±）、問 6(c)（向きの反転）、補題 4.1・4.3（標準 instanton の曲率）、定理 4.4、注意 4.11、系 5.4、定義 7.20、定理 7.21、例 7.23(1)(2)、問 20、§4.3（'t Hooft の 5k 径数）。
- 基礎1：命題 6.5(iii)（⋆⋆=(−1)^{p(n−p)}）、例 6.7、式 (17)、式 (26)、定理 6.13、例 5.31、命題 8.26、命題 10.12、定理 A.5（Sard）。
- 基礎3：注意 4.8。
- 基礎4：定理 2.14(4)（Rellich）、補題 3.18（Koszul）、補題 5.2、定理 5.8(a)(b)、定理 5.13(b)、系 5.14(a)、定理 6.2、定理 6.5（Poincaré 双対）、§6.5、系 6.12(a)。
- 2026-12-23 の修正：Poincaré 双対を「基礎4 系 6.6」→「定理 6.5」（系 6.6 は H^n≅ℝ と奇数次元の χ=0）、Rellich を「基礎4 §2.4」→「定理 2.14(4)」（閉多様体版）、錐の証明の可解性を「系 5.14(b)・定理 4.15」→「定理 5.13(b)」（系 5.14(b) は滑らかな右辺の場合）。各節冒頭の「この節で使う前の巻の番号」も実際の使用に合わせた。

## 設計判断（数学）
- 次元公式：Λ⊗C を ε と τ の 2 通りに次数づけ、E_{st} の 4 つの部分（各階数 4）に分ける。τ は指数定理1 の規約で Λ^0・Λ^1・Λ^4 上 −⋆、Λ^2・Λ^3 上 +⋆（E_{++}={f−f vol}⊕Λ^+）。E_{--}→E_{++} の部分は等長な同一視で d^*⊕√2 d^+（√2 は等長性から）。ind(d^*⊕d^+)=−½(ind D_ε+ind D_τ)。ねじれの相対 Chern 指標は ch(Λ/S)·ch(V)（指数定理1 補題 3.17(c) の定義から）。これで指数定理1 命題 7.14 の【文献】部分 (i)(ii) を証明に置き換えた（注意 B:rem:shisu）。
- 可約点の錐：Bochner の線形化（Haar 平均）で Γ_A の作用を線形化し、ℂ^3/U(1)=c(CP²)。Γ_A は重さ 2、Γ_A/±1 は重さ 1。錐点の外の滑らかさは第 6 段で直接示す。
- 横断性：C^r 計量の空間（可分 Banach）。Λ^-_g は σ_g: Λ^-_0→Λ^+_0（縮小）のグラフ、変分は σ̇=½ρ(H_0)|Λ^-、⋆̇=ρ(H_0)⋆、S²_0→Hom(Λ^-,Λ^+) は同型（9 次元）。全射性は点ごとの代数（M(ω,F)=0 ⟺ V_ω⊥V_F）→ 階数 1 → 局所的に平行な ξ（Koszul）→ 一意接続性（\tC）で可約、の順。
- b_+≥1 の可約接続の回避：W_c={g: h_g(c) が ASD} が閉（調和代表の L² 連続性）で内点をもたない（変分の計算と Aronszajn）。可算個の e で Baire。余次元 b_+ は注意で。
- 可約点の正則性（b_+=0）は要点＋\tC（brief で許可された形）。

## 引用（【文献】）にしたものと出典
- Atiyah–Hitchin–Singer（1978、Proc. Roy. Soc. London Ser. A 362）：次元公式の原典として名前だけ（証明は本文）。
- 注意 B:rem:redb1：b_1>0 の可約接続の空間はトーラス T^{b_1}（DK 第 4 章\tQ）。
- 定理 B:thm:cone の第 3 段、§4.1：Banach 空間の陰関数定理（§2 で引用したもの）。
- 注意 B:rem:Cr：係数が C^r の楕円型作用素の正則性（DK 第 4 章\tQ、FU）。
- 定理 B:thm:sardsmale：Sard–Smale（Smale, Amer. J. Math. 87 (1965)；DK §4.3\tQ；McDuff–Salamon 付録 A\tQ）。
- 補題 B:lem:uc：(a) Aronszajn の一意接続性（J. Math. Pures Appl. 36 (1957)）、(b) ASD 接続の局所的な可約性から大域的な可約性（DK §4.3\tQ、FU の横断性の章\tQ）。
- 命題 B:prop:redreg：b_1=b_+=0 の可約点の正則性（FU の可約点の章\tQ、DK §4.3\tQ、Donaldson 1983 J. Differential Geom. 18）。
- 注意 B:rem:other：ホロノミー摂動（Donaldson、Floer、Kronheimer–Mrowka\tQ）。

## 気になる点（統合で見てほしい）
- DK・FU の節番号はすべて \tQ のまま（手元で確かめられない）。
- 命題 B:prop:redreg の要点 (ii)〜(iii)（余核の次元 c の層は実余次元 2c(c+ν)、計量の変分の Hom(Ker,Coker) 成分が全射）は文献の議論の要約で、本文では証明していない。
- 単独ビルドでは節番号が 1・2 になる（A の §1・§2 が空のため）。統合版では §3・§4。
