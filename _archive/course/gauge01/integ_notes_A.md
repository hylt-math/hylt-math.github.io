# 担当 A（front・§1〜§2・solA）統合メモ

## 進捗
- [x] check_A.py（符号・定数の検算。`python3 -I check_A.py`、約 4 分、最後に「N 項目、すべて OK」）
- [x] front.tex（表紙・この巻で分かるようになること・前提と読み方・この巻で証明する範囲（表 A:tab:scope と DK・FU との関係の短い段落）・全 7 節の地図・目次・規約の表 A:tab:conv）
- [x] partA.tex §1（§1.1〜§1.6、図 A:fig:map、要点・つまずき・問題 A_quat★・A_abelian）
- [x] partA.tex §2（§2.1〜§2.9、要点・つまずき・問題 A_stab・A_degree★・A_u2）
- [x] solA.tex（全 5 問、途中式つき）
- [x] 全ページの文字起こしでの通読と修正（注意 2.18(1) の ρ̄ の誤りを訂正、ほか 2 箇所の表現）
- [x] ビルド（wA/、他担当の part・sol は空）：31 頁、エラー 0、Overfull 0、A の未定義 0・多重定義 0（未定義 96 はすべて B:/C:/D: の固定ラベル）、Underfull 5（日本語の行分割と問題文の行。実害なし）

## 分量
- 31 頁（front 7、§1 6、§2 14、解答 4）。指示書の約 26 頁より 5 頁ほど多い。§2 の柱（安定化部分群、写像度の公式、S^4 の分類）を完全に証明したため。全体 95〜110 頁に収めるのに必要なら、統合時に §1.6 と注意 2.24 を短くできる（数学の内容には影響しない）。

## 規約の決定（B・C・D が使う。確定）
- ゲージ作用：u·A = u^{-1}Au + u^{-1}du（右作用、(uv)·A = v·(u·A)）。F_{u·A} = u^{-1}F_A u。無限小作用 d/dt exp(tξ)·A = d_A ξ = dξ + [A,ξ]（補題 A:lem:gaugeprops）。
- 主束の切断と貼り合わせ：基礎1 式 (32)、s_β = s_α g_{αβ}、A_β = g^{-1}A_α g + g^{-1}dg。
- 内積 ⟨a,b⟩ = −tr(ab)。−tr(φ∧⋆φ) = |φ|² vol（式 A:eq:normtr）。tr(F∧F) = (|F^-|² − |F^+|²)vol（補題 A:lem:trFF、§1 の式 A:eq:trFF）。
- 四元数：ρ(q) = [[a, −b̄],[b, ā]]、a = x1+ix2、b = x3−ix4（基礎1 例 3.26 の形）。ρ(i)=diag(i,−i)、ρ(j)=[[0,−1],[1,0]]、ρ(k)=[[0,−i],[−i,0]]。tr ρ(q) = 2Re q、⟨a,b⟩ = 2Re(a b̄) = 2 a·b、[a,b] = 2 a×b（Im H 上）。|i|² = 2。
- 写像度の公式（定理 A:thm:degree）：S^3 = ∂B^4（外向き法線が先頭、R^4 の向き dx1∧…∧dx4）、SU(2) を ρ で S^3 と同一視して (1/24π²)∫_Y tr((g^{-1}dg)^3) = **−deg g**。tr θ^3 = −12 ω_3、ω_3 = ι_x vol_4|_{S^3}、∫ω_3 = 2π²。
- Chern–Simons（命題 A:prop:csgauge）：**CS(g·A) = CS(A) − (1/3)tr(θ^3) + d tr(A∧dg g^{-1})**、θ = g^{-1}dg。指示書の表の仮の形「+(1/3)tr − d tr(...)」とは符号が逆（sympy で確認）。CS(g^{-1}dg) = −(1/3)tr θ^3。
- 積の公式（補題 A:lem:prod）：tr((gh)^{-1}d(gh))^3 = tr θ_g^3 + tr θ_h^3 − 3 d tr(θ_g ∧ dh h^{-1})。deg(gh) = deg g + deg h。
- 貼り合わせ（式 A:eq:clutch、定理 A:thm:clutch）：S^4 = R^4 ∪ {∞}（R^4 の座標の向き）、s_0（R^4 上）、s_∞（S^4∖{0} 上）、**s_0 = s_∞ g** のとき c_2(P) = +deg(g|_{S^3})。A_0 = g·A_∞、すなわち A_∞ = g A_0 g^{-1} + g d(g^{-1})。S^4∖{0} の座標 y = x^{-1} = x̄/|x|² は向きを保つ。
- 標準 instanton との整合（注意 A:rem:kiso1(2)）：R^4 のゲージでの A、u = x/|x|、g = u。A − u^{-1}du = −Im(x̄dx)/(|x|²(1+|x|²)) = O(|x|^{-3})、A_∞ = u(A − u^{-1}du)u^{-1} が ∞ に滑らかに延びる（B:thm:bpst で示す部分）。その束は P_u で c_2 = deg(id) = 1。check_A.py で、F = dx̄∧dx/(1+|x|²)²、ASD、|F|² = 48/(1+|x|²)^4、∫|F|² = 8π²、c_2 = 1 も確認済み。
- 特性形式（補題 A:lem:charforms）：SU(2) で c_2 = (1/8π²)tr(F∧F)、p_1(ad P) = −c_2(ad P⊗C) = −4c_2。U(2) で (1/8π²)tr(F_0∧F_0) = c_2 − c_1²/4 = −p_1(su(E))/4。SO(3) の内積は ad で移して ⟨X,Y⟩ = −(1/4)tr(XY)、κ(V) = −p_1(V)/4。tr(ad X ad Y) = 4 tr(XY)（su(2)）。
- 安定化部分群：Γ_A = {u : d_A u = 0}、d_A u = du + Au − uA。ev_{p_0}: Γ_A ≅ C_G(Hol_{p_0}(A))。SU(2) で Γ_A ∈ {±1, U(1), SU(2)}。既約 ⟺ Γ_A = {±1}。
- 基点つきゲージ群 𝒢_0 = {u : u(x_0) = 1}、𝒢/𝒢_0 ≅ G、B̃ = 𝒜/𝒢_0（枠つき接続）、SO(3) が B̃^* に自由に作用。
- ℳ_k := {[A] ∈ ℬ_P : F_A^+ = 0}（定義 A:def:gaugegroup の中）。ℬ には C^∞ 位相の商位相。Sobolev 完備化は C、Banach 多様体の構造は第 2 巻と書いた。

## ラベル一覧（番号は wA のビルド）
- 固定表：A:sec1(1)、A:sec2(2)、A:ss:main(1.4)、A:def:gaugegroup(定義 2.4)、A:prop:stab(命題 2.7)、A:prop:free(命題 2.9)、A:thm:cw(定理 2.21)、A:def:cs(定義 2.12)、A:prop:csgauge(命題 2.14)、A:thm:degree(定理 2.17)、A:thm:clutch(定理 2.23)
- 表にない追加（他担当が使ってよい）：
  - 補題：A:lem:quat(2.1 H と SU(2))、A:lem:cent(2.2 中心化群)、A:lem:gaugeprops(2.5 ゲージ作用の性質)、A:lem:hol(2.6 ホロノミー)、A:lem:trFF(2.10 tr(F∧F) の分解)、A:lem:charforms(2.11 特性形式)、A:lem:cs(2.13 dCS = tr F²、超越形式)、A:lem:prod(2.15 積の公式)、A:lem:balltriv(2.19 星状な開集合上の束は自明)、A:lem:clutchcomp(2.20 c_2 = 貼り合わせ写像の写像度)、A:lem:clutchiso(2.22 P_g の同型)
  - 命題：A:prop:affine(2.3 𝒜_P はアフィン空間、F_{A+a} = F_A + d_A a + a∧a)
  - 注意：A:rem:reduction(2.8 U(1) への簡約 E = L⊕L^*)、A:rem:csfunctional(2.16 3 次元の CS 汎関数 mod Z)、A:rem:degsign(2.18 符号・体積・deg の加法性)、A:rem:kiso1(2.24 基礎1 定理 10.6 との関係、標準 instanton)
  - 小節：A:ss:maxwell(1.1)、A:ss:energy(1.2)、A:ss:bpst(1.3)、A:ss:map(1.5)、A:ss:after(1.6)、A:ss:review(2.1)、A:ss:quat(2.2)、A:ss:gauge(2.3)、A:ss:stab(2.4)、A:ss:free(2.5)、A:ss:char(2.6)、A:ss:cs(2.7)、A:ss:degree(2.8)、A:ss:clutch(2.9)
  - 式：A:eq:maxwell(1)、A:eq:YM(2)、A:eq:trFF(3)、A:eq:bound(4 YM ≥ 8π²|k|)、A:eq:bpst(5)、A:eq:transf(6)、A:eq:dA(7)、A:eq:normtr(8)、A:eq:gaugeaction(9)、A:eq:csgauge(10)、A:eq:clutch(11)
  - 図表：A:tab:scope(表 1)、A:tab:conv(表 2)、A:fig:map(図 1)
  - 問題：pr:A_quat（問 1、★基本）、pr:A_abelian（問 2、標準）、pr:A_stab（問 3、標準）、pr:A_degree（問 4、★標準）、pr:A_u2（問 5、発展）
- マクロ：新しいマクロはない（\cA \cG \cB \cM \HH \su \so \g \ad \YM \CS \Sp \Hol \Stab \Map \Ad \tr \star は pre_gauge01.tex のもの）。𝔲(1) は \mathfrak u(1) と直接書いた（\u は LaTeX の短音符命令なので使わない）。

## 確かめた前の巻の番号（すべて /home/claude/ref のテキストで確認）
- 基礎1（course-01-v3-ja.txt）：§1.1 の規約表（∇ = d + A、e' = eg で A' = g^{-1}Ag + g^{-1}dg、F = dA + A∧A、c = det(I + (i/2π)F)）、定理 2.29（1 の分割）、例 3.26（SU(2) = [[a,−b̄],[b,ā]] ≅ S^3）、§3.8・§9.1（行列 Lie 群）、§4.7（境界の向き：外向き法線が先頭）、定理 4.14（Cartan の公式）、定理 4.22（Stokes）、定理 5.5（ホモトピー不変性）、系 5.6（Poincaré の補題）、定理 5.16、定義 5.17（写像度）、定理 5.18（正則値で計算、整数）、§6.6 の式 (17)（α∧α = (|α^+|² − |α^−|²)vol）と Λ^± の基底、式 (14)（共形変換）、例 6.7（R^4 の ⋆）、命題 6.8（δ = (−1)^{n(k+1)+1}⋆d⋆、4 次元で −⋆d⋆）、定理 6.13（Hodge の定理、基礎1 では【文献】）、問 59（H² = H^+⊕H^−）、§7.7（S^n 上の束と π_{n−1} の言及）、§8.4 の末（平行移動による滑らかなホモトピー不変性の証明）、式 (24)（平行移動の ODE）、定理 8.10、定義 8.12、定理 8.13（(c)(d)）、式 (29)（End E 値形式の d_∇）、補題 8.16、定理 8.17（Bianchi）、§8.8 の誘導接続の表、命題 8.19、命題 8.26・注意 8.27（平坦接続のホロノミー）、定義 9.1、式 (32)、命題 9.2、§9.3、例 9.4(3)（ad P）、定義 9.5（条件 (2) H_{pg} = (R_g)_*H_p）、§9.4（水平持ち上げ）、命題 9.6、命題 9.8、定理 9.11、定義 9.12（ゲージ群、Ψ(p) = pφ(p)）、§9.5「ゲージ理論1への橋渡し」、定義 10.1、定理 10.2（超越公式）、§10.2 の自然性・同型不変性、§10.3 末「一般の閉多様体での整数性【文献】」、定理 10.6（S² 上 c_1 = −wind(g)、e_0 = g e_1）、命題 10.12、例 10.13（c_2 = (1/8π²)tr(F∧F)）、§10.7（Pontryagin 類の定義 p_k = (−1)^k c_{2k}(E⊗C)、CS の予告と【文献】）、§10.8（電磁気学）、問 86（dCS = tr F²、T_2 = CS）。
- 基礎2（kiso-02-v2-ja.txt）：定義 6.9（ω_FS = c_1(O(1)) の代表）、問 24（∫_{CP^n} ω_FS^n = 1）、§6.5 末の DUY の予告（3262〜3265 行）。
- 基礎4（kiso-04-v2-ja.txt）：注意 3.20、§7.4（変形複体、指数 8κ − 3(1 − b_1 + b_+)、H^0 = 安定化部分群の Lie 環）。
- 指数定理1・三種の神器は使っていない。

## 前の巻の約束の果たし方
- 基礎1 §9「ゲージ理論1への橋渡し」→ §2.3〜§2.5（𝒜、𝒢、ℬ、Γ_A、自由な作用）。
- 基礎1 §10.7 の【文献】「(1/24π²)∫ tr(g^{-1}dg)^3 が写像度で整数」→ 定理 A:thm:degree で証明。正確な符号は −deg g（注意 A:rem:degsign(1) に明記）。CS の正規化 (1/8π²)∫CS が整数の差を除いて不変 → 注意 A:rem:csfunctional（SU(2) の場合）。
- 基礎1 例 10.13「c_2 をインスタントン数という」→ 定理 A:thm:cw。
- 基礎1 §6.6「ゲージ理論への伏線」(i)(ii)(iii) → §1.2 で予告どおりの形を述べ、正確な証明は B（B:thm:energy、B:prop:conf）に送った。

## 設計判断
- 主束の接続・水平持ち上げは基礎1 §9.4 の主束の言葉で扱い、ホロノミー群を主束の側で定義した（基礎1 の E の平行移動との関係は補題 A:lem:hol(d)）。
- Γ_A ≅ C_G(Hol) の証明は「φ_u が水平曲線に沿って定数 ⟺ d_A u = 0」を鍵にし、像全体の部分は φ を水平曲線の終点で定義して well-definedness と滑らかさを確かめる完全な形にした。Γ_A = SU(2) ⇒ F_A = 0 は、F_A が SU(2) 全体と可換になることから（命題 8.15 は使わない）。
- 写像度の公式は Haar 測度の一般論を引かず、ω_3 = ι_x vol_4|_{S^3} の左不変性（det L_h = 1）と Stokes・Fubini で vol(S^3) = 2π² を出す完全な証明。
- c_2 の整数性（一般の X）は、「P|_{X∖pt} は自明」だけを【文献】にし、貼り合わせの計算（補題 A:lem:clutchcomp）は証明。S^4 の分類は Hopf の写像度定理だけを【文献】にし、P_g の同型（補題 A:lem:clutchiso）は滑らかなホモトピーから h_0、h_∞ を作って証明。すべての整数が現れることは積の公式から deg(u^k) = k。
- U(2)・SO(3) は形式の等式（補題 A:lem:charforms）までを証明し、1/4 Z の整数性は Chern 類・Pontryagin 類の整数性（【文献】）に頼る。w_2 は名前だけ。
- §1 のエネルギー下限・標準 instanton の計算は「動機」として式を示し、証明は B の固定ラベルへ送った（§1.2 では等式の導出を 2 行で示したが、正式な定理は B:thm:energy）。

## 他担当の固定ラベルの使い方
- §1・front で参照（主張の範囲でだけ）：B:sec3、B:sec4、B:prop:EL、B:prop:conf、B:thm:energy、B:cor:asdYM、B:def:bpst、B:thm:bpst、B:prop:thooft、B:thm:adhm、C:sec5、C:sec6、C:prop:confnorm、C:thm:uhlenbeck、C:thm:epsreg、D:sec7、D:thm:removable、D:thm:compact、D:thm:quant。
- 問 A_u2(c) のヒントで B:thm:energy。
- 表にない他担当のラベルは使っていない。

## 他担当・統合へ
- **B へ**：B:thm:bpst の「S^4 の k=1 の束への延長」は、この巻の規約では s_0（R^4 のゲージ）、g = u = x/|x|、s_0 = s_∞ g、A_∞ = gAg^{-1} + g d(g^{-1}) = u(A − u^{-1}du)u^{-1}。これが ∞ で滑らかに延びることを示せば、束は P_u で c_2 = 1（定理 A:thm:clutch(a)、注意 A:rem:kiso1(2)）。∞ の座標は y = x^{-1}（向きを保つ）を使うとよい。'tHooft の k の束も、貼り合わせ写像の写像度で c_2 = k と言える（問 A_degree(d) の方法）。
- **B へ**：tr(F∧F) = (|F^-|² − |F^+|²)vol は補題 A:lem:trFF（§2）にもある。B:thm:energy の証明で引いてよい（B が独自に示しても重複は問題ない）。可約な接続の U(1) 簡約は注意 A:rem:reduction（E = L⊕L^*、A = a⊕(−a)、F_A = diag(F_a, −F_a)）。
- **D へ**：量子化の「泡の c_2 が整数」は定理 A:thm:clutch(a)・A:thm:cw(a) で引ける。除去可能特異点の Chern–Simons の議論では命題 A:prop:csgauge（符号は上の確定形）と注意 A:rem:csfunctional を使える。
- **C へ**：無限小作用 d_A ξ は補題 A:lem:gaugeprops(e)。Coulomb ゲージの動機は §2.3 末で一言だけ書き、§5 へ送った。
- **統合へ**：front の「最短で読むなら」の★問題の行は A の分（問 A_quat・A_degree）だけ。B〜D の★の番号と総数（全体 8 問）は `% 統合時に…` のコメントの位置に追記。巻末の「前提の巻」一覧に上の番号を入れる。front の前提欄の基礎1 の番号の一覧は §1・§2 で使うものだけ。
- **統合へ**：pre_gauge01.tex に新しいマクロは不要。
- course.yml の前提は「基礎1・2・4」（指示書どおり。表紙の要約にもそう書いた）。

## 引用（【文献】）にしたものと出典
- Hopf の写像度定理（S^3 → S^3 は写像度で滑らかなホモトピー類が決まる）：Milnor『Topology from the Differentiable Viewpoint』§7【要確認】（節番号は記憶）。
- 閉 4 次元多様体の SU(2) 束は 1 点の外で自明・閉 3 次元多様体上の SU(2) 束は自明・c_2 による分類（障害理論）：DK 第 2 章【要確認】。
- Chern 類・Pontryagin 類が整数係数の類の像：基礎1 §10.3 末の【文献】、Milnor–Stasheff『Characteristic Classes』§14・§15。
- w_2 = 0 が SU(2) への持ち上げの条件：DK 第 2 章【要確認】。
- 非 ASD の Yang–Mills 解（Sibner–Sibner–Uhlenbeck）：【要確認】（つまずきやすい点での言及のみ）。
- FU（と Donaldson の最初の論文）が逆の向きで自己双対接続を使うこと：【要確認】（規約表と §1 のつまずきやすい点）。
- DK・FU のどの章がこの巻で読めるようになるか（front「この巻で証明する範囲」の段落）：DK 第 2・3・4 章の一部、FU の前半の章、どちらも【要確認】。

## 自信のない箇所・未解決
- 上の【要確認】はすべて章・節番号や本の規約の記憶によるもの。数学の主張には影響しない。
- 分量が約 5 頁超過（上の「分量」）。
- §1.3 の「λ → 0 で |F|²dx → 8π²δ_a」は動機の記述で、証明は D（D:thm:compact・D:ex:s4）に任せた。
