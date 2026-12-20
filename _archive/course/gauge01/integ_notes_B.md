# 担当 B（§3〜§4、partB.tex・solB.tex）統合メモ

## 進捗（利用上限で止まったときの引き継ぎ用）
- [x] brief・ref（基礎1 §1.1 規約表、§4.7、§5.4、§6.2〜6.6、§7、§8.5〜8.8、§9.4〜9.5、§10.1〜10.8、基礎2 §1.2〜1.4・§5.4・§6.2・§6.4・§6.5 末、基礎4 例 3.7・注意 3.20・系 6.4）を確認
- [x] check_B.py：`python3 -W ignore check_B.py` で 73 項目 ALL OK（約 1.5 分）
- [x] §3 本文（3.1〜3.6、要点・つまずき・問題 3 問）
- [x] §4 本文（4.1〜4.4、図 B:fig:scale、要点・つまずき・問題 3 問）
- [x] solB.tex（全 6 問、途中式つき）
- [x] A の partA.tex（作業中に届いた）と突き合わせ、重複していた四元数の補題と tr(F∧F) の補題を A の補題の引用に置き換えた。貼り合わせの規約を A に合わせ、c_2 の確認を確定形にした
- [x] ビルド（wB/、`bash wB/build_B.sh`。front は A のもの、partA/C/D・solA/C/D は空）：エラー 0、Overfull 0、B の未定義 0、多重定義 0、全 31 頁（うち front 6 頁、B は §3〜§4 と解答で約 25 頁）。Underfull 11（日本語の行と式が混ざる段落の行間。目視で実害なし）
- [x] wB/main_ABC.tex（front＋A＋B＋C＋解答）でも確認：エラー 0、Overfull 0、多重定義 0、未定義は D: の 5 個だけ、79 頁（2026-12-20 時点の A・C の原稿で）
- [x] 全ページを縮小画像で目視（図の軸を 1 度修正）

## 分量
- §3 約 10 頁、§4 約 10 頁、解答 約 4.5 頁。合計 約 25 頁（指示 26 頁）。
- 問題 6 問：pr:B_asd（★基本）、pr:B_cp2（標準）、pr:B_kahler（標準）、pr:B_scale（★基本）、pr:B_quat（標準）、pr:B_adhm（発展）。★は 2 問（B_asd、B_scale）。

## ラベル一覧（番号は wB/main_ABC のビルド）
- 固定表のラベル：B:sec3（§3）、B:sec4（§4）、B:prop:EL（命題 3.5）、B:prop:conf（命題 3.7）、B:thm:energy（定理 3.9）、B:cor:asdYM（系 3.10）、B:prop:kahler（命題 3.16）、B:def:bpst（定義 4.2）、B:thm:bpst（定理 4.4）、B:prop:thooft（命題 4.7）、B:thm:adhm（定理 4.10）
- 表にない追加（他担当が使ってよい）：
  - 小節：B:ss:inner（3.1 ad P 値形式の内積と d_A^*）、B:ss:YM（3.2）、B:ss:conf（3.3 Λ^± と共形不変性）、B:ss:energy（3.4）、B:ss:red（3.5 可約な ASD 接続と調和形式）、B:ss:kahler（3.6）、B:ss:quat（4.1 四元数値の形式）、B:ss:bpst（4.2）、B:ss:thooft（4.3）、B:ss:adhm（4.4）
  - 定義：B:def:inner（3.1 ⟨α,β⟩vol = −tr(α∧⋆β)）、B:def:YM（3.4）、B:def:asd（3.6 ASD・SD・instanton）、B:def:adhm（4.9 ADHM データ）
  - 補題：B:lem:inner（3.2 内積の性質、(d) tr(α∧β) = −⟨α,⋆β⟩vol）、B:lem:dAstar（3.3 d_A^* = (−1)^{n(k+1)+1}⋆d_A⋆、4 次元で −⋆d_A⋆）、B:lem:stereo（3.8 立体射影、S^4 の 2 枚の座標 x, y = x^{-1}、向き）、B:lem:lambda（3.15 Hermite 曲面の Λ^± の型分解）、B:lem:dxdx（4.1 dx̄∧dx は ASD、dx∧dx̄ は SD）、B:lem:bpstcurv（4.3 曲率・エネルギー）、B:lem:thooftasd（4.6 ⟨F_{A_φ},ω_m^+⟩ = (□φ/2φ)u_m）
  - 命題・定理：B:prop:red（3.13 可約 ASD ⟺ c_1(L) の調和代表元が ASD、k = −c_1(L)^2）、B:thm:duy（3.17 DUY、【文献】）
  - 注意：B:rem:nonmin（3.11 最小でない YM 接続、【文献】）、B:rem:noncompact（3.12 R^4 上の有限エネルギーと整数性 → D:thm:removable）、B:rem:bplus（3.14 b_+ の役割、第 2 巻への予告）、B:rem:dimred（3.18 Bogomolny・渦）、B:rem:conformal（4.5 SO(5,1) の作用、M_1(S^4) ≅ B^5【文献】、D:ex:s4 への言及）、B:rem:kappa（4.8 ∫_{S^3}tr((h^{-1}dh)^3) = 24π² の直接計算）、B:rem:adhmall（4.11 ADHM の完全性【文献】、次元 8k−3）
  - 式：B:eq:dA（d_A の局所式）、B:eq:Fvar（F_{A+a} = F_A + d_A a + a∧a）、B:eq:asdcomp（F^+ = 0 の成分表示）、B:eq:trFF（tr(F∧F) = (|F^-|²−|F^+|²)vol）、B:eq:puregauge（g^{-1}dg = Im(x̄dx)/|x|²）、B:eq:eta（η 行列の関係）、B:eq:removal（特異点の除去の恒等式）、B:eq:proj（Π = 1 − ΔfΔ^*）
  - 図表：B:tab:lambda（表 3 Λ^± の基底）、B:fig:scale（図 2 エネルギーの動径分布と λ → 0 の集中）
  - 問題：pr:B_asd、pr:B_cp2、pr:B_kahler、pr:B_scale、pr:B_quat、pr:B_adhm
- マクロ（partB 冒頭で \providecommand、統合時に pre へ）：\qe（\mathsf e、四元数の実基底 e_1..e_4 = 1,i,j,k）、\qu（\mathsf u、純虚な単位 u_1..u_3 = i,j,k）。

## 主張の正確な形（他担当が使う分）
- **B:thm:energy**：X は向きづけられた閉 4 次元 Riemann 多様体、P は主 SU(2) 束、k = c_2(P) = (1/8π²)∫tr(F∧F)。YM(A) = 8π²k + 2∫|F^+|² = −8π²k + 2∫|F^-|²。YM ≥ 8π²|k|。(a) k>0 で等号 ⟺ ASD、(b) k<0 で ⟺ SD、(c) k=0 で ⟺ 平坦。ASD は k ≥ 0 の束にしかなく、k=0 の ASD は平坦。
- **B:prop:conf**：(a) g̃ = e^{2u}g で Λ² 上の ⋆ は不変、(b) |F|²dvol は不変、(c) 向きを保つ共形微分同相 φ で φ^*A が ASD ⟺ A が ASD、YM も不変。本文の後で「R^4 の平行移動・拡大は ASD と YM を保つ。n 次元では拡大で |F|²dvol は λ^{4−n} 倍」と書いた（C の臨界次元の話の動機として §C:sec5・§C:sec6 を参照）。
- **B:thm:bpst**：S^4 = R^4 ∪ {∞}、座標 x（U_0）と y = x^{-1}（U_∞）、向きは x 座標。P_1：s_∞ = s_0 h、h = x̄/|x|（基礎1 の規約で g_{0∞} = h）、すなわち **s_0 = s_∞ u、u = x/|x|** で、A の定理 A:thm:clutch の P_u。(a) すべての (a,λ) で A_{a,λ}（s_0 での形）は P_1 の滑らかな ASD 接続に延び、s_∞ での形は y 座標で Im((cȳ − a)dy)/(λ²|y|² + |1 − ya|²)（c = λ² + |a|²）。(b) c_2(P_1) = 1、YM = 8π²（エネルギーからと、A:thm:clutch(a) の deg(u) = 1 からの 2 通りで一致）。(c) (a,λ) が違えばゲージ同値でない（|F|² の最大点と最大値）。
- **B:prop:thooft**：φ = 1 + Σλ_i²/|x−a_i|²、A_φ = ½Im(dx \overline{∇log φ})。(a) ASD、(b) k=1 で A_φ = gA_{a,λ}g^{-1} + g d(g^{-1})（g = (x−a)/|x−a|）、(c) S^4 上の束 P_k に延びる（a_i の近くで g_i = (x−a_i)/|x−a_i| によるゲージ変換、∞ ではゲージ変換なしで滑らか）、(d) ∫|F|² = 8π²k、c_2(P_k) = k。エネルギーは各極での Chern–Simons の寄与 κ = (1/3)∫_{S^3}tr((h^{-1}dh)^3) = 8π²（h = ȳ/|y|）の和。
- **B:thm:adhm**：Δ(x) = M − N x̄（(k+1)×k の四元数行列）、(A1) Δ^*Δ は実、(A2) 単射、(A3) N^*N は実で正定値。(a) E = Ker Δ^* の射影接続は ASD で F = v^*N f dx̄∧dx N^*v、(b) S^4 に延び c_2 = k（y = x^{-1} で (M,N) ↦ (−N,−M)、Ê^⊥ ≅ L^{⊕k}）、(c) k=1 で A_{a,λ}。
- **B:prop:kahler**：(X,J,g) は Hermite 曲面（複素向き）。Λ_ωβ := ⟨β,ω⟩（β∧ω = (Λ_ωβ)vol、Λ_ωω = 2）。(a) F^+ = 0 ⟺ F^{0,2} = 0 かつ Λ_ωF = 0、(b) F^{0,2} = 0 なら ∂̄_A が正則構造を定め ∇_A はその Chern 接続、(c) Kähler なら deg E = 0。Hermite–Einstein の定数 λ = 2π deg E/(rk E·Vol)。Λ^+⊗C = Λ^{2,0}⊕Λ^{0,2}⊕Cω は補題 B:lem:lambda（固定表の「B:prop:kahler」の主張のうち分解の部分はこの補題にある）。
- **D:ex:s4 へ**：注意 B:rem:conformal で「λ → 0 で境界 S^4 の点 a に、λ → ∞ で ∞ に近づき、この境界が Uhlenbeck のコンパクト化（例 D:ex:s4）で付け加わる」と書いた。問 B_scale(b)(c) で |F|²dvol → 8π²δ_a、A_{a,λ} → g^{-1}dg（平坦、ゲージ変換で自明接続に延びる）を示している。

## 確かめた前の巻の番号（すべて /home/claude/ref のテキストで確認）
- 基礎1（course-01-v3-ja.txt）：定理 4.22（Stokes、コンパクト台、∂M = ∅ も可）、系 4.24（閉多様体）、例 5.31（CP^n のコホモロジー、【文献】の主張）、定義 6.4、命題 6.5（(i) ⋆e^I、(iii) ⋆⋆、(iv) 等長）、例 6.7（R^4 の ⋆ の表）、式 (14)（⋆̃ = e^{(n−2k)u}⋆）、命題 6.8（δ = (−1)^{n(k+1)+1}⋆d⋆ と証明の符号計算）、例 6.9（R^n の δ）、定義 6.10、命題 6.11（(iii) 調和 ⟺ 閉かつ余閉）、定理 6.13（Hodge、【文献】、証明は基礎4 系 6.4）、§6.6（Λ^± の基底、式 (17)、「ゲージ理論への伏線」(i)(ii)(iii)）、§6 のつまずきやすい点 3（⋆ は向きに依存）、問 59（H² = H^+⊕H^−、符号）、例 7.25（S^3 ⊂ H）、定理 7.8（貼り合わせ）、定義 7.16（部分束）、例 8.7（射影接続）、式 (26)・(29)（共変外微分）、定義 8.12、定理 8.13（(c) 変換則、(d) F_{ij} の式）、命題 8.15（小さなループのホロノミー I − ε²F_{ij}）、補題 8.16（積則、d tr = tr d_∇）、定理 8.17（Bianchi）、§8.8 の誘導接続の表（E^* の接続 −A^T）、命題 8.19（(a) A^* = −A、F^* = −F、(b) 存在）、命題 9.6、定理 9.11、§9.5、定義 10.1、定理 10.2、命題 10.12（Whitney）、例 10.13（c_2 = (1/8π²)tr(F∧F)）、§10.8（Maxwell）。
- 基礎2（kiso-02-v2-ja.txt）：定義 1.2、命題 1.3（J^*dz = i dz で Λ^{1,0}）、例 1.4（式 (5) 複素向き）、例 1.5、定義 1.6（ω = g(J·,·)）、命題 1.7、補題 1.8（ユニタリ基底、ω = Σε^{2j−1}∧ε^{2j}）、命題 1.15（n β∧ω^{n−1} = (tr_ω β)ω^n）、命題 1.17（ω^n/n! = 2^n det g vol_0 = vol_g）、定義 5.14、定理 5.15、定理 6.2（Chern 接続の一意性）、命題 6.4（曲率は (1,1) 型）、定義 6.9 と式 (13)（ω_FS = (i/2π)∂∂̄log(1+|w|²)、g_{jk̄}）、問 24（det G、∫_{CP^n}ω_FS^n = 1）、§6.5 末（3262〜3265 行）の DUY の予告と参考文献（Donaldson 1985、Uhlenbeck–Yau 1986）。
- 基礎4（kiso-04-v2-ja.txt）：例 3.7（d^* = δ がコンパクト台の形式でも随伴）、系 6.4（Hodge の定理の証明）。注意 3.20 の変形複体は §3〜§4 では使っていない（第 2 巻への予告は注意 B:rem:bplus・B:rem:adhmall で言葉だけ）。

## 前の巻の約束の果たし方
- 基礎1 §6.6「ゲージ理論への伏線」(i) F = ±⋆F ⇒ Yang–Mills：系 B:cor:asdYM(a)。(ii) ∫|F|² ≥ |∫tr(F∧F) の定数倍|、等号は（反）自己双対：定理 B:thm:energy（式 B:eq:trFF の符号が実形式の式 (17) と逆になる理由を本文とつまずきやすい点に書いた）。(iii) 共形不変性：命題 B:prop:conf。
- 基礎2 §6.5 末の DUY の予告：命題 B:prop:kahler（ASD ⟺ 正則構造＋Hermite–Einstein（次数 0）を証明）、定理 B:thm:duy（【文献】、主張だけ）、Kobayashi–Hitchin 対応（【文献】、DK 第 6 章）、第 2 巻の Kähler 曲面の扱いへ。

## 設計判断
- 内積は A と同じ ⟨α,β⟩vol = −tr(α∧⋆β)（定義 B:def:inner で §A:ss:review の式 A:eq:normtr と同じと明記）。補題 B:lem:inner(d) の tr(α∧β) = −⟨α,⋆β⟩vol から tr(F∧F) の分解が 1 行で出る。
- d_A^* の符号は基礎1 命題 6.8 と同じ導出で (−1)^{n(k+1)+1}⋆d_A⋆ とし、4 次元で −⋆d_A⋆ を明記（コンパクト台の場合を含めるため Stokes は基礎1 定理 4.22 を引いた）。
- 標準 instanton の曲率は、A = B − θ（B = f x̄dx は H 値、θ = Re B は実の閉 1 形式）と分けて F_A = dB + B∧B とする計算で手で示した（3 行）。
- S^4 の 2 枚目の座標は A と同じ y = x^{-1} = x̄/|x|²（向きを保つ）。立体射影との関係（σ(x) = σ'(ȳ)）と共形性を補題 B:lem:stereo で証明。y = x/|x|²（共役なし）は向きを逆にすることをつまずきやすい点に書いた。
- 5 径数族の無限遠での延長は、(a,λ) ごとに y 座標の閉じた式 Im((cȳ−a)dy)/(λ²|y|²+|1−ya|²) を導き、すべての (a,λ) が同じ束 P_1 = P_u に乗ることを示した（共形写像の引き戻しや束の同型の議論を避けた）。
- 't Hooft の ASD 性は一般の正の φ について ⟨F,ω_m^+⟩ = (□φ/2φ)u_m を η 行列（'t Hooft 記号）の代数で証明（第 1 段：微分の項、第 2 段：2 次の項）。特異点の除去は恒等式 B:eq:removal（ψ = 1 + |y|²τ のとき g^{-1}A_ψ g が y = 0 で滑らか）を極と無限遠の両方に使う。エネルギーは Chern–Simons の境界項で、各極の寄与が同じ定数 κ であることと k=1（標準 instanton）との比較から κ = 8π²。κ の直接計算は注意 B:rem:kappa（A の定理 A:thm:degree の −deg と整合：h(y) = ȳ は写像度 −1 で ∫tr((h^{-1}dh)^3) = 24π²）。
- ADHM は四元数の規約で Δ = M − N x̄（x̄ を使うことで ASD になる。x を使うと SD）。データの文字は (M,N)（BPST の中心 a と衝突しないように）。c_2 = k は「Ê^⊥ ≅ L^{⊕k}（L は (M,N) によらない四元数直線束）と Whitney、k=1 の標準 instanton との比較」で示した（|F|² = −½□²log det の公式は使わない）。't Hooft の解が ADHM の特別な場合であること（|w|² = φ、A = A_φ）は問 B_adhm(c) にした。
- 次元簡約・b_+ と generic metric・DUY・M_1(S^4) ≅ B^5・ADHM の完全性は注意と【文献】にとどめた（指示書どおり）。

## 他担当の主張の使い方
- A（表の固定ラベル）：A:sec2、A:def:gaugegroup（ゲージ群。M_k の定義もここ）、A:prop:stab（可約 ⇒ U(1) か SU(2)）、A:thm:cw（c_2 の整数性と接続によらないこと）、A:def:cs（dCS = tr(F∧F)、't Hooft のエネルギー計算で使用）、A:thm:degree（注意 B:rem:kappa で比較のみ）、A:thm:clutch（定理 B:thm:bpst(b) で c_2(P_u) = deg u = 1）。
- A（表にないラベル。integ_notes_A で他担当の使用可とされているもの。partB に `% REF` コメントを付けた）：A:ss:quat、A:lem:quat（ρ、Sp(1) ≅ SU(2)、−tr(ρ(a)ρ(b)) = 2Re(ab̄)。B 側で同じ補題を持っていたが重複を避けて引用に変えた）、A:lem:trFF（tr(F∧F) の分解。B は式 B:eq:trFF として引用し、補題 B:lem:inner(d) からの 1 行の導出も添えた）、A:rem:reduction（E = L⊕L^*、A = a⊕(−a)）、A:ss:review と式 A:eq:normtr（内積）。問 B_cp2 の解答で問 pr:A_abelian(c)（Fubini–Study 計量での U(1) 版）に言及。
- 貼り合わせの規約は A の確定形（s_0 = s_∞ g で c_2 = +deg(g|_{S^3})、y = x^{-1}）に合わせた。B の P_1（s_∞ = s_0 h、h = x̄/|x|）は A の P_u（u = x/|x|）と同じもの。
- C：§C:sec5・§C:sec6 を節の参照だけ（共形不変性の後の段落、つまずきやすい点の「d^*A = 0 は共形不変でない」）。
- D：D:thm:removable（注意 B:rem:noncompact）、D:sec7（図 B:fig:scale の説明、解答 B_scale(c)）、D:ex:s4（注意 B:rem:conformal）。主張の範囲でだけ使用。

## 引用（【文献】）にしたものと出典
- 最小でない Yang–Mills 接続の存在：Sibner–Sibner–Uhlenbeck（Proc. Natl. Acad. Sci. USA、1989）。
- generic metric で可約接続が現れないこと：Freed–Uhlenbeck『Instantons and Four-Manifolds』（章番号は書いていない）。
- Donaldson–Uhlenbeck–Yau：S. K. Donaldson, Proc. London Math. Soc. 50 (1985)、K. Uhlenbeck–S.-T. Yau, Comm. Pure Appl. Math. 39 (1986)（基礎2 の参考文献と同じ）。Kähler 曲面の解説・Kobayashi–Hitchin 対応：DK 第 6 章。
- 次元簡約（モノポール・渦）：Jaffe–Taubes『Vortices and Monopoles』（1980）。
- 標準 instanton の SO(5) 不変性と 5 径数族 = SO(5,1)/SO(5)：Atiyah『Geometry of Yang–Mills Fields』（1979）。
- ADHM の完全性（すべての instanton が ADHM データから得られ、データは作用を除いて一意）、M_k(S^4) の次元 8k−3、M_1(S^4) ≅ B^5：Atiyah–Drinfeld–Hitchin–Manin（1978）、DK 第 3 章、Atiyah『Geometry of Yang–Mills Fields』。

## check_B.py の内容（73 項目）
[1] ρ（A の補題と同じ形）、[2] ⋆ の表・Λ^± の基底と外積・d^* の符号、[3] dx̄∧dx（ASD）と dx∧dx̄（SD）、[4] 標準 instanton の曲率・ASD・|F|² = 48/(1+|x|²)^4・∫ = 8π²・tr(F∧F) = |F|²vol、[5] g^{-1}dg、ゲージ変換後の形と y = x^{-1} での形、x ↦ x^{-1} の向き、[6] 立体射影の共形性・σ(x) = σ'(ȳ)、[7] 't Hooft：一般の φ の ⟨F,ω_m^+⟩、η 行列の関係、σ_{ab} = −Σu_mη^m_{ab}、k=1 と標準 instanton の関係、除去の恒等式、反転の公式、S^3 上 tr((h^{-1}dh)^3) = 12 vol、[8] ADHM（k=1 で A_{a,λ}、k=2 の例で Δ^*Δ 実・Δ^*w = 0・F^+ = 0・F = v^*N f dx̄∧dx N^*v・Δ(y^{-1})ȳ = Mȳ − N）、[9] Kähler 曲面の型分解・Bogomolny、[10] A_{a,λ} の無限遠での閉じた式、'tHooft = ADHM（k=2）、k=1 の ADHM の分類、問 B_scale の積分、Im(x̄dx) の成分表、反 instanton、[11] ∫_{CP²}ω_FS² = 1、[12] k=2 の 't Hooft で |F|² = −½□²log φ と極ごとの寄与 8π²（エネルギー 16π² の独立な確認）。

## 統合・他担当へ
- **統合へ**：front の★問題の一覧に B の★2 問（pr:B_asd、pr:B_scale）を追加。巻末の前提の巻の番号一覧に上の「確かめた前の巻の番号」を入れる。マクロ \qe、\qu を pre_gauge01.tex へ。
- **統合へ**：partB の `% REF` コメント 3 か所（A:lem:quat、A:lem:trFF、A:rem:reduction の引用）は A の表外ラベルの使用の印。A のラベルが残っていればそのままでよい。
- **A へ**：§1.3（A:ss:bpst）の記述と B の定理 B:thm:bpst は整合している（u = x/|x|、A_∞ = u(A − u^{-1}du)u^{-1}、P_u、c_2 = 1）。B の §4.1 は A の補題 A:lem:quat を引用する形にしたので、その番号・内容が変わるときは知らせてほしい。
- **D へ**：λ → 0 の泡の模型（図 B:fig:scale、問 B_scale）と、't Hooft のエネルギー計算で使った「極の近くで A = b + h^{-1}dh（b = O(|y|)）なら CS の境界項は (1/3)∫tr((h^{-1}dh)^3) に収束」の議論は、除去可能特異点・量子化の Chern–Simons の議論と同じ型。
- **C へ**：命題 B:prop:conf の後で「n 次元では拡大で |F|²dvol は λ^{4−n} 倍。これが曲率の L² ノルムが小さいという仮定が尺度によらず意味をもつ理由（§C:sec5・§C:sec6）」と書いた。

## 未解決・自信のない箇所
- DK の章番号（第 3 章＝ADHM と Fourier 変換、第 6 章＝Kähler 曲面上の安定束）は記憶による。指示書が第 3 章を挙げているので第 3 章は確実、第 6 章も確信はあるが、統合で DK の目次と照合してほしい。FU の章番号は書いていない。
- Sibner–Sibner–Uhlenbeck の出典は誌名と年だけ（巻・頁は書いていない）。
- 注意 B:rem:conformal の「向きを保つ共形変換群は SO(5,1) の単位成分」「族は SO(5,1)/SO(5)」は【文献】（Atiyah）として述べた。
