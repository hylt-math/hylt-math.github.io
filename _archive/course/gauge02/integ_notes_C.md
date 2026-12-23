# 担当 C 統合メモ（ゲージ理論 第2巻 §5 向きづけ・§6 Taubes の構成と端、solC）

## 進捗（途中で止まったらここから再開）
- [x] brief・見本（../gauge01 の partC/solC/integ_notes_C/check_C）・ref テキストの確認
- [x] 構成の設計（下の「設計判断」）
- [x] check_C.py 初版（行列式直線の規約と安定化の整合、直和の符号、複素の向き、su(3) の分解、特異ゲージ、誤差積分、Weitzenböck の点検、縮小写像）
- [x] §5 本文（5.1〜5.5、要点・つまずき・問題 3 問：C_detline★基本、C_cxor、C_su3）（前の担当）
- [x] §6 本文の初稿（6.1〜6.5、要点・つまずき・問題 2 問）を partC.tex に追記（2026-12-23 後任。バックアップ /tmp/cwork/partC_backup_before_sec6.tex）。設計は下の「§6 の設計（後任）」
- [x] solC（5 問、途中式つき）
- [x] ビルド（wC/、`bash wC/setup.sh && bash wC/build_C.sh`）：エラー 0・Overfull 0・Underfull 18・C のラベルの未定義 0・多重定義 0、28 頁（§5 約 11.5 頁、§6 約 12 頁、解答 約 4 頁）。未定義 44 件はすべて A・B・D のラベル（各担当のファイルに定義あり）。
- [x] 見直し（§6 と解答を PDF で通読、図 1 枚を目視）。check_C.py 全 476 項目 OK

## ビルドの方法
wC/ に pre_course.tex・pre_gauge02.tex・main_C.tex・build_C.sh をコピーし、partC.tex・solC.tex をコピー、
front.tex と他担当の part・sol・back は空ファイル（並行執筆中のため）。`bash wC/build_C.sh`。

## §6 の設計（後任、2026-12-23）
- 6.1 特異ゲージ（C:lem:singgauge）：A^♯=u^{-1}·A_{0,λ}（u=x/|x|、ゲージ1 問 18(a) の h·A）。|A^♯|²=6λ⁴/(|x|²(λ²+|x|²)²)、回転 R(z)=qzp̄ で R^*A_{0,λ}=p̄·A_{0,λ}、R^*A^♯=q̄·A^♯。
- 6.2 近似解：枠 f∈Fr、Ψ_f(z)=exp_x(Σz_ie_i)（指数写像・単射半径は\tC）。‖G_f(z)−δ‖≤c_X|z|。点ごとの線形代数 C:lem:linalg（C_*）。b=√λ、β（|β'|≤2）。束 P_{f,λ}：U_0=Ψ_f(B_{2b})、U_1=X∖Ψ_f(B̄_{b/2})、s_0=s_1 u（ゲージ1 補題 2.20 で c_2=1）。A'_1=β(|z|/b)A^♯、A'_0=u·A'_1（B_b で A_{0,λ}）。C:lem:frame（枠によらない）。C:prop:approx：‖F^+‖≤C_0λ、エネルギー下限 8π²−C_2√λ。
- 6.3 線形化：C:lem:2dplus（\tP、係数なしで 2d^+d^*=Δ、平坦なら ∇^*∇）、C:prop:weitz（\tC：2d_A^+d_A^*=∇^*∇+s/3−2W^++{F^+,·}、{F^+,ξ}=2Σε_{lmn}[F_l,ξ_m]ω_n^+、平坦・定数係数で数値確認 α=2）、C:cor:s4reg（S⁴ の ASD はすべて H²=0）、C:prop:uniform（\tC：L=d^+d^{+*} 可逆、Q=d^{+*}L^{-1}、‖Qη‖_{L⁴}+‖∇Qη‖_{L²}≤C_Q‖η‖_{L²}）。
- 6.4 C:lem:wedge（|a∧a|≤|a|²、|B(a,b)|≤2|a||b|）、C:lem:contraction（x+q(x)=y、‖y‖<1/(4k)）、C:thm:taubes（b_+=0、任意の計量）。k=C_Q²。正則（d^+_AQ=1+E）、既約（エネルギー集中 vs 可約の曲率の有界性）。
- 6.5 C:thm:collar：X 単連結・b_+=0・任意の計量。(a)\tP well-defined・既約正則・τ(x_n,λ_n)→(θ,x)。(b)\tC (T1)(T2)（D の (M5) と同じ形）。C:rem:gluingpar、C:rem:general、C:rem:bplus。
- 問題：C_glue（★標準）、C_contr（標準）。

## ビルドの補足
- wC/setup.sh：gauge02 の pre・main_C・build_C・partC・solC をコピーし、front・partA・partA2・partB・partD・solA・solB・solD・back を空ファイルにする。

## ラベル一覧（担当 C）
- 表の固定ラベル（すべて定義済み）：C:sec5、C:sec6、C:def:det、C:prop:detorient、C:thm:orient、C:lem:contraction、C:prop:approx、C:thm:taubes、C:thm:collar。
- §5（前の担当）：C:ss:detfin、C:lem:ses、C:lem:four、C:eq:Phi、C:rem:order、C:lem:cxor、C:ss:detfam、C:def:stab、C:lem:kerbundle、C:eq:fourterm、C:prop:detbundle、C:rem:surj、C:cor:func、C:lem:detsum、C:lem:cxdet、C:ss:descent、C:lem:Dfam、C:lem:eps、C:prop:descent、C:ss:orient、C:lem:su3、C:eq:Dsplit、C:rem:pi0、C:ss:modor、C:rem:homor、C:rem:conecollar。
- §6（後任）：C:ss:sing、C:lem:singgauge、C:ss:approx、C:eq:Gdelta、C:lem:linalg、C:lem:wedge、C:def:approx、C:fig:glue、C:lem:frame、C:eq:Fbeta、C:rem:errors、C:ss:weitz、C:lem:2dplus、C:prop:weitz、C:eq:weitz、C:rem:weitzcheck、C:cor:s4reg、C:prop:uniform、C:eq:uniform、C:rem:uniformidea、C:ss:taubes、C:eq:quadlip、C:rem:smoothdep、C:ss:collar、C:rem:gluingpar、C:rem:general。
- 問題：pr:C_detline（★基本、§5）、pr:C_cxor（標準）、pr:C_su3（標準）、pr:C_glue（★標準、§6）、pr:C_contr（標準）。計 5 問・★2。
- マクロ（partC.tex 冒頭で \providecommand）：\nrm、\Fr、\cL、\Ad、\Ind（pre_gauge02 に同名のものがあれば無害）。本文で \mathfrak u（u(z)=z/|z|）を使う。

## 確かめた前の巻の番号（/home/claude/ref で本文を確認）
- ゲージ1：問 1（ρ、|i|²=2）、命題 2.3(c)、補題 2.5(b)(c)(d)、補題 2.11(b)（p_1(ad P)=−4c_2）、補題 2.20（貼り合わせ写像と c_2、s_in=s_out g で A_in=g·A_out）、定理 2.23(c)(d)、表 3（ω_m^±）、命題 3.7、定理 3.9、命題 3.13(a)(b)、定義 4.2、補題 4.3、定理 4.4、注意 4.11、問 12（尺度）、問 17(a)（E(r)）、問 18（特異ゲージ）、注意 6.7(3)（L²_1 の Coulomb ゲージ、【文献】）、命題 7.4、定理 7.16、定理 7.17(b)、注意 7.18、定義 7.20（収束の特徴づけ (i)(ii)）、定理 7.21(a)(b)、例 7.23(1)。§4 の「次元 8k−3 は第 2 巻で」は問 C_contr(c) で果たした。
- 基礎4：定理 5.13、系 6.4（Hodge の定理）。§5 では定義 5.1、補題 5.2、定理 5.8(a)(b)、定理 5.13（前の担当）。
- 基礎1：命題 8.26、問 59（b_±=dim ℋ^±）。
- 指数定理1：命題 7.14 とその証明（§5、前の担当）。

## 設計判断（§6、後任）
- 座標はゲージ1 補題 7.2 の Ψ_x（x について不連続）ではなく、枠 f∈Fr の測地的正規座標 Ψ_f=exp_x∘f にした（(x,λ) への依存と枠の独立性を扱うため）。‖G_f(z)−δ‖≤c_X|z| だけ使い（2 次の評価は注意と問）、計量の歪みの寄与は 4πc_Xλ。
- 近似解の束 P_{f,λ} は U_0=Ψ_f(B_{2b})、U_1=X∖Ψ_f(B̄_{b/2})、s_0=s_1 𝔲 でゲージ1 補題 2.20 の形にそろえ、c_2=1 をそれから出した。
- 2 次の項の Lipschitz 定数は前の担当の check の k=√2C_Q² ではなく、補題 C:lem:wedge（|a∧a|≤|a|²、|B(a,b)|≤2|a||b|、q(a)−q(c)=½B(a−c,a+c)）で k=C_Q² とした（check_C.py の 6 節のコメントも直した）。
- 一様評価（C:prop:uniform）は ‖Qη‖_{L⁴}+‖∇_{A'}Qη‖_{L²}≤C_Q‖η‖_{L²} の形で引用（尺度不変なノルム）。∇ の項は既約性（エネルギー集中）の証明に使う。DK の正確な形は\tQ。
- Weitzenböck の公式は\tC（Bourguignon–Lawson 1981、FU 付録 C\tQ、DK §6.1\tQ）。曲率の項 {F⁺,ξ}=2Σε_{lmn}[F_l,ξ_m]ω_n^+（表 3 の基底、|ω|²=2）を定数係数の接続で数値的に確定し、s/3−2W⁺ は定曲率と Kähler で整合を確かめた（注意 C:rem:weitzcheck）。
- Taubes の定理は b_+=0・任意の b_1・任意の計量で述べた（一様評価と L²_1 の ASD 接続の正則性を引用、縮小写像・誤差・正則性（H²=0）・既約性・エネルギー集中・同変性は完全）。
- 端の記述 C:thm:collar は X 単連結・b_+=0・**任意の計量**で述べた（D の (M5) は一般の計量で使うので、より強い形）。(a)（well-defined、像が既約で正則、λ→0 で (θ,x) に Uhlenbeck 収束、したがって \overline{ℳ}_1=ℳ_1⊔({θ}×X)）は\tP。(b)＝D の (M5) の (T1)(T2) と同じ文言で\tC（DK 第 7 章 §7.2〜§7.3・第 8 章 §8.2\tQ、FU 第 8〜9 章\tQ、Donaldson 1983、Taubes 1982）。B:prop:strata(c) が使う \overline{ℳ}_1=ℳ_1⊔({θ}×X) は (a) に入っている。

## 他担当の主張の使い方（§6）
- A:prop:elliptic（H²_A≅Ker d_A^{+*}）、A:thm:kuranishi、A:def:regular、A:prop:regularity（言及のみ）。
- B:prop:reducible(a)(d)（e²=−k、b_+=0 で有限個）、B:thm:index（d(k)）、B:prop:strata、B:thm:generic(a)（解答 C_contr(d)）。
- D:thm:vanish、D:sec7、D:thm:diag（言及のみ）。D の (M5)・(M6) と C:thm:collar・C:thm:orient の主張は一致（(M5) の「一般の計量」は C の「任意の計量」に含まれる）。

## 引用（\tC）にしたものと出典
- §5（前の担当）：単連結な X で 𝒢_{P̂} が弧状連結（障害理論。Donaldson 1987 JDG 26、DK §5.4\tQ）、一般の X の向きづけ可能性（同）、Banach 空間の陰関数定理、切除による k の異なる向きの比較（DK §7.1、Donaldson 1987\tQ）、錐・端の符号の規約（DK 第 8 章\tQ）。
- §6：指数写像・単射半径（Gallot–Hulin–Lafontaine 第 2 章）、SO(4)=Sp(1)×Sp(1)/±1、ゲージ1 定理 2.23(d)、Weitzenböck の公式（上記）、右逆写像の一様評価（Taubes 1982 JDG 17、DK §7.2\tQ、FU 第 8 章\tQ）、L²_1 の ASD 接続の正則性（ゲージ1 注意 6.7(3)、DK §2.3・§4.2\tQ、Wehrheim）、Banach 空間の陰関数定理（滑らかな依存性）、ADHM（ゲージ1 注意 4.11）、端の記述の (T1)(T2)（上記）、障害写像・k≥2 の張り合わせ・切除（DK 第 7 章\tQ）。

## 統合で知っておくべきこと
1. 頁数：28 頁（brief の目安 26 頁を少し超える）。削るなら注意 C:rem:errors・C:rem:general・C:rem:gluingpar を短くできる。
2. §6 の冒頭の「この節で使う前の巻の番号」は上の一覧と同じ。back.tex の前提番号一覧に C の分（上記）を追記すること。
3. back.tex の文献に追加してほしいもの：Taubes 1982（JDG 17, 139–170）、Donaldson 1983（JDG 18）、Donaldson 1987（JDG 26, orientation）、Bourguignon–Lawson 1981（CMP 79）、Gallot–Hulin–Lafontaine『Riemannian Geometry』、Wehrheim『Uhlenbeck Compactness』。
4. front の「この巻で証明する範囲」に入れてほしい C の項目：行列式直線束の構成（完全）、単連結な X での向きづけ可能性（𝒢_{P̂} の連結性を引用して完全）、正則な点の向き（完全）、近似解と誤差評価（完全）、縮小写像の補題（完全）、Taubes の存在定理（一様評価と正則性を引用して完全）、S⁴ の ASD 接続の正則性（Weitzenböck を引用）、端の記述の (a)（完全）。引用：一様評価、Weitzenböck の公式、端の (T1)(T2)。
