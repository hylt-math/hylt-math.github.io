# 担当 D（§7・solD・back）統合メモ

## 進捗（中断したらここから再開）
- [x] brief・前の巻の番号の確認（下の「確かめた前の巻の番号」）
- [x] 設計（下の「設計判断」）
- [x] check_D.py（`python3 -I check_D.py`、約 10 秒、最後に ALL OK）
- [x] partD.tex §7.1 格子の補題（D:ss:lattice）
- [x] §7.2 符号数とコボルディズム（D:ss:bord）
- [x] §7.3 ℳ_1 の構造：他担当の結果の使う形 (M0)〜(M6)（D:ss:m1）、図 1 枚
- [x] §7.4 対角化定理の証明（D:ss:diag）、系、注意
- [x] §7.5 普遍束と μ 写像（D:ss:mu）
- [x] §7.6 多項式不変量、well-definedness（\tC）、計量の道が可約接続を避けること（\tP）（D:ss:inv）
- [x] §7.7 連結和での消滅・代数曲面での非消滅（\tC）、同相だが微分同相でない組（D:ss:vanish）
- [x] §7.8 その後（D:ss:after）、§7.9 第3巻への予告（D:ss:preview）
- [x] 要点・つまずき・問題 5 問（★2）
- [x] solD.tex（5 問、途中式つき）
- [x] back.tex（参考文献、前提の巻の番号（D の分）、【文献】一覧（D の分）、次の巻への橋渡しの表。A〜C の分は `% A〜C:` の印の場所に統合で追記）
- [x] ビルド（wD/。front・他担当の part/sol は空ファイル、main_D.tex に `\setcounter{section}{6}` と `\input{back.tex}` を加えた）：エラー 0・Overfull 0・Underfull 8・D のラベルの未定義 0・多重定義 0。25 頁（§7 本文 約 18 頁、解答 約 3 頁、巻末 約 4 頁）。図 1 枚は目視で確認。

## ラベル一覧（担当 D）
- 表の固定ラベル（すべて定義済み）：D:sec7、D:lem:lattice、D:thm:diag、D:cor:nonsmooth、D:def:mu、D:def:invariant、D:thm:wd、D:thm:vanish。
- 表にない追加ラベル：
  - 小節：D:ss:lattice、D:ss:bord、D:ss:m1、D:ss:diag、D:ss:mu、D:ss:inv、D:ss:vanish、D:ss:after、D:ss:preview。
  - §7.1：D:ex:e8。§7.2：D:prop:bordsig（境界の符号数 0、\tP）、D:rem:thom。
  - §7.3：D:rem:smoothg（滑らかな計量でとれること\tC）、D:lem:top（ℬ_l の第 2 可算性、エネルギー測度の弱収束、Uhlenbeck 収束 ⇒ ℬ 収束）、D:fig:w。
  - §7.4：D:rem:diaguse、D:rem:pi1、D:rem:rokhlin、D:rem:exotic、D:rem:bc。
  - §7.5：D:lem:univ（普遍束の局所自明性、{[A]}×X と ℬ*×{x_0} への制限）、D:rem:muform。
  - §7.6：D:lem:conf（計量の変分と Λ^±：⟨⋆̇κ,η⟩=−2|κ|²|η|²）、D:lem:periodvar（周期の変分）、D:prop:pathred（計量の道が可約接続を避ける、\tP）、D:rem:wall。
  - §7.7：D:cor:exotic（K3#CP̄² と 3CP²#20CP̄²）、D:rem:k3。
- 問題：pr:D_lattice（★基本）、pr:D_signs（★標準）、pr:D_sig（標準）、pr:D_dims（標準）、pr:D_period（発展）。計 5 問・★2。

## マクロ（partD.tex 冒頭で \providecommand。統合で pre_gauge02.tex へ）
- \Sym（\operatorname{Sym}）、\Gr（\operatorname{Gr}、Grassmann 多様体）、\tors（\operatorname{tors}）、\cC（\mathcal C、計量の空間）、\bbP（\mathbb P、普遍束）、\IM（\mathrm{I}\cM、ゲージ1 と同じ）、\CPb（\overline{\CP}{}^2）。
- 文中で \mathsf k（コホモロジー類）、\mathsf A_g（周期のグラフ）、\mathfrak D_M を使う（マクロ不要）。

## 確かめた前の巻の番号（ref テキストで本文を確認）
- ゲージ1（gauge-01-v1-ja.txt）：命題 2.3(c)（F_{A+a}=F_A+d_Aa+a∧a）、定義 2.4（u と Ψ_u(p)=pφ_u(p)）、補題 2.5（右作用、F_{u·A}=u⁻¹F u、|F| 不変）、命題 2.9(c)（ev、枠つき接続 ℬ̃ と SO(3) 作用 [A]_0·ev(u)=[u·A]_0。§2.5 末の μ 写像の予告）、補題 2.11(b)（p_1(ad P)=−4c_2(E)）、定理 2.23(d)（SU(2) 束の c_2 による分類\tC）、命題 3.13(c)・注意 3.14（可約 ASD と b_+、「第 2 巻」の予告）、表 3（ω_m^±）、定理 3.17 とその後の段落（Kobayashi–Hitchin、「第 2 巻で Kähler 曲面の例」）、注意 7.10（CS の勾配流）、定理 7.16、定義 7.20（理想 instanton、Uhlenbeck の位相、収束の特徴づけ (i)(ii)）、定理 7.21、例 7.23（S⁴、k=1、ℳ̄_1≅B̄⁵）。§7 の「第 2 巻への予告」（D:ss:preview）の対角化定理の筋書きを §7.4 で果たした。
  - 注意：ゲージ1 は自明な接続を Θ（大文字）と書いた。brief に合わせこの巻では θ（A・B も θ）。
- 基礎1（course-01-v3-ja.txt）：定理 1.15（陰関数定理）、定理 2.14（Sard、一般次元は【文献】）と定理 A.5（等次元の Sard、【証明あり】）、§4.7（境界の誘導向き：外向き法線が先頭）、定理 4.22（Stokes）、系 4.24、命題 8.26（平坦接続とホロノミー表現）、定理 10.2（Chern–Weil：(i) 閉、(ii) 超越公式 (34)）と §10.2 の「基本的な性質」（自然性）、問 59（ℋ^± と交叉形式の符号）。
- 基礎4（kiso-04-v2-ja.txt）：系 6.4（Hodge の定理）、定理 6.5（Poincaré 双対）。
- 指数定理1（shisu-01-v1-1-ja.txt）：§2.4（Pontryagin 形式 p(E,∇)=det(I+Ω/2π)）、定理 4.6（Hirzebruch の符号数定理、σ=⅓∫p_1）、例 4.7（σ(CP²)=1、K3 の σ=−16、b_+=3、b_−=19）、定理 4.14（Rokhlin\tC）。

## 他担当の固定ラベルの使い方（使った仮定を正確に。§7.3 の (M0)〜(M6) に書き写した）
- (M0) **A:thm:slice**：ℬ_l は Hausdorff。π:𝒜_l→ℬ_l は開写像（これはスライス定理によらず、ゲージ群が同相写像で作用することから）。D:lem:univ(a) では「T_{A,ε}/Γ_A→ℬ_l が [A] の近傍への同相（Γ_A=±1 なら T 自身）」を使う。
- (M1) **B:thm:generic・B:thm:index**：一般の計量で ℳ*_1 は ℬ*_l の部分多様体の 5 次元多様体（位相は部分空間の位相）。
- (M2) **B:prop:reducible**：b_1=0、b_+=0 で可約点 ↔ {±e : e²=−1}。B の現在の partB.tex の (c) の形と一致。
- (M3) **B:prop:redreg・B:thm:cone**：同相 Φ_i: B(ε_i)/U(1) → N_i で、原点の外で ℳ*_1 への微分同相。小さい ε で基本近傍系。B の現在の文（「𝒩∖{[A]} は ℳ*_1 の開集合として CP²×(0,δ) と微分同相」）で足りる。
- (M4) **B:prop:strata** と ゲージ1 定理 7.21：ℳ_0={θ}、IM_1=ℳ_1⊔({θ}×X)。
- (M5) **C:thm:collar**：λ_0>0 と τ: X×(0,λ_0)→ℳ_1 で (T1) τ は ℳ*_1 の開集合への微分同相、(T2) τ̄(x,0)=(θ,x) で延ばした τ̄ は X×[0,λ_0) から {θ}×X の ℳ̄_1（Uhlenbeck の位相）での開近傍への同相。**C の主張がこの形（とくに (T2) の「開近傍への同相」と (T1) の「既約」）を含むことを統合で確認すること。** 含まなければ C に一文足してもらうか、D の §7.3 の (M5) に注を足す。
- (M6) **C:thm:orient**：ℳ*_1 は向きづけ可能（X 単連結）。
- **C:prop:detorient、C:def:det**：§7.6 の (ii)・(V2) で言及だけ。
- **B:prop:redcx**：解答 D_lattice(d)（k=2 の錐が CP⁶ 上の錐になる、複素指数 4k−1）で言及だけ。
- **A:sec1**：交叉形式・ユニモジュラー性・E_8 の定義の参照先。A の partA.tex は格子を Λ_X と書くので、D も Λ_X に合わせた。
- **A:thm:donaldson**：定理 D:thm:diag の主張の中で「（定理 A:thm:donaldson）」と参照。主張は一致（単連結、負定値 ⇒ −I_n）。

## 設計判断
- **符号数のコボルディズム不変性を \tP にした**（命題 D:prop:bordsig）。brief では\tC でよいとされていたが、4 次元では指数定理1 定理 4.6（σ=⅓∫p_1、証明済み）＋基礎1 定理 10.2（Chern–Weil）＋Stokes で 1 段落で証明できるので、柱の証明に引用が入らないようにした。一般次元は Thom を\tC で注意に。
- **境界の CP² の向き ε_i を決めない**：0=−ε_0n+Σε_i から n=|Σε_i|≤m。ε_i がすべて ε_0 に等しいことは問 D_signs(a) で事後的に。
- **格子の補題はユニモジュラー性を使わない形**で証明（m=n なら x=−Σ(x·e_i)e_i）。
- **W のコンパクト性**：ゲージ1 定理 7.21 の点列コンパクト性と (T2) から点列コンパクト、ℬ_l の第 2 可算性（𝒜_l が可分で π が開写像）と Urysohn の距離づけ定理（\tC）でコンパクト。ゲージ1 注意 7.22（Uhlenbeck の位相の距離づけ可能性\tC）は使わない形にした。首輪の閉じた部分 C=τ(X×(0,λ_1]) が ℳ_1 の閉集合であることは、エネルギー測度の弱収束（補題 D:lem:top(b)）と (T2) の比較で示した。
- **滑らかな計量**：(M1)〜(M5) を Baire で同時にみたす計量をとり、滑らかにとれることは注意 D:rem:smoothg で\tC（DK §4.3\tQ、FU）。B が §4 で C^∞ の場合を扱うなら、この注意は B の番号を引く形に直せる。
- **brief の誤りの訂正**：brief の D:thm:vanish の系「K3 と 3CP²#19CP̄² は同相だが微分同相でない」は誤り（K3 は偶、3CP²#19CP̄² は奇で、同相でない）。正しい古典的な例 **K3#CP̄² と 3CP²#20CP̄²**（ともに奇・階数 23・σ=−17、Serre と Freedman で同相、K3#CP̄² は代数曲面で q≠0、3CP²#20CP̄²=(CP²#10CP̄²)#(2CP²#10CP̄²) で q=0）を系 D:cor:exotic として証明し、注意 D:rem:k3 と問 D_dims(a)・つまずき 6 で注意した。**front.tex や §1 に「K3 と 3CP²#19CP̄²」と書かれていたら統合で直すこと**（現時点の front.tex・partA.tex には見当たらない）。
- **D:thm:wd の扱い**：全体は\tC（DK 第 9 章、Donaldson 1990）で証明の要点だけ。ただし (c)「b_+≥2 で計量の道が可約接続を避ける」は命題 D:prop:pathred で完全に証明（周期写像の滑らかさ (P1) と一意接続性 (P2) は\tC）。証明は (i) 関係する類は有限個（‖e‖_g²=k）、(ii) 補題 D:lem:conf：M=κ̂η̂ で ⟨⋆̇κ,η⟩=−2|κ|²|η|²（四元数の左右の積の可換性）、(iii) 補題 D:lem:periodvar：dG_e(ġ)(k)=−½∫⟨⋆̇κ,η⟩、(iv) 有限次元の族と等次元 Sard（基礎1 定理 A.5 を Z×ℝ^{N−dim Z}→ℝ^N に使う）。B の §4（B:thm:generic の b_+≥1 の部分）と内容が重なる可能性がある。統合で B の証明が同じ変分の計算をしていれば、D の補題 D:lem:conf・D:lem:periodvar を B の番号の引用に置き換えて短くできる（逆に B が要点＋\tC なら D の証明がこの巻の唯一の証明になる）。
- **安定範囲**の正確な不等式は書かない（DK §9.2\tQ）。「k が十分大きい」とした。
- **μ の定義**は有理係数（スラント積）。整数性は DK\tQ。普遍束の局所自明性はスライス定理から直接（D:lem:univ(a)）。ゲージ1 §2.5 の予告「μ 写像は ℬ̃*→ℬ* の特性類から作られる」は D:lem:univ(c)（点の類 ν）で果たした。
- **定理 B・C** の主張（b_+≤2 の偶形式）と文献年は\tQ（記憶が不確か）。
- A の §1（partA.tex）も 11/8 予想・古田の 10/8 定理・⟨−1⟩⊕−E_8 の例に触れている。D の注意 D:rem:bc と問 D_lattice(c) と重なる。統合で重複を減らすなら、D:rem:bc を「§A:sec1 を参照」に短くできる（問題は解答つきなので残してよい）。
- B の問 B_index(b)（d(k) 偶 ⟺ b_+ 奇、K3 の最小の k）と重ならないよう、D の問 D_dims は交叉形式の比較・連結和の次元・χ(𝒪) の式・層の切り落としにした。問 D_dims の冒頭で「§B:sec3 の問題を参照」と書いた（`% REF`：統合で `問~\ref{pr:B_index}(b)` にしてよい）。

## 引用（\tC）にしたものと出典
- 普遍係数定理、van Kampen、連結和の交叉形式が直交和、Urysohn の距離づけ定理、Baire の定理：位相の基本事項。
- 滑らかな計量での一般性：DK 第 4 章 §4.3\tQ、FU。注意 D:rem:smoothg。
- 単連結でない場合の対角化定理、一般の向きづけ可能性：Donaldson 1987（JDG 26, 397–428）、DK 第 8 章\tQ。注意 D:rem:pi1。
- Freedman の分類（JDG 17 (1982) 357–453）、Serre の不定値形式の分類（A Course in Arithmetic 第 V 章）、Wu の公式、Rokhlin（指数定理1 定理 4.14\tC）。
- エキゾチック ℝ⁴：Gompf 1983\tQ、Taubes 1987\tQ、Gompf–Stipsicz。
- 定理 B・C：Donaldson 1986（JDG 24, 275–341）\tQ。10/8：Furuta 2001。
- 符号数の一般のコボルディズム不変性：Thom 1954。
- μ の整数性、V_Σ の構成（c_1(ℒ_Σ)=μ(Σ)）、安定範囲、径数つきの横断性・向き、well-definedness 全般：DK 第 5 章 §5.1・§5.2・第 9 章\tQ、Donaldson 1990（Topology 29, 257–315）。
- 周期写像の滑らかさ (P1)：DK 第 4 章 §4.3\tQ。一意接続性 (P2)：Aronszajn 1957。
- 連結和での消滅、代数曲面での非消滅（Kobayashi–Hitchin、モジュライ空間の次元・一般の点での滑らかさ：Donaldson、Zuo、Gieseker–Li、O'Grady\tQ）：Donaldson 1990、DK 第 9・10 章\tQ、Friedman–Morgan。
- b_+=1 の壁越え（Kotschick、Kotschick–Morgan、Göttsche\tQ）、Dolgachev 曲面（Donaldson 1987 Irrationality, JDG 26, 141–168）。
- 構造定理（Kronheimer–Mrowka, JDG 41 (1995) 573–734）、Witten の予想（Witten, MRL 1 (1994) 769–796）。

## front への申し送り
- ★問題：D_lattice（★基本、§7）、D_signs（★標準、§7）。
- 「この巻で証明する範囲」に入れてほしい D の項目：格子の補題（完全）、境界の符号数 0（4 次元、完全。指数定理1 の符号数定理から）、対角化定理（(M1)〜(M6) を組み立てて完全）、計量の道が可約接続を避けること（b_+≥2、周期写像の滑らかさと一意接続性を引用して完全）、普遍束の局所自明性と μ の正規化（完全）、K3#CP̄² と 3CP²#20CP̄² が同相だが微分同相でないこと（不変量の性質・Freedman・Serre を引用）。引用：μ の整数性、V_Σ の構成、不変量の well-definedness、連結和での消滅、代数曲面での非消滅、π_1≠1 の対角化定理。
- DK・FU との対応（短く）：§7 は DK 第 8 章（対角化定理）・第 5 章（μ）・第 9 章（不変量）・第 10 章（代数曲面）の要点（章番号は\tQ）。FU は対角化定理の証明までを扱う（章は\tQ）。

## 統合で知っておくべきこと・未解決
1. (M5) の C:thm:collar の形（(T1)(T2)）を C の主張と照合すること（上記）。
2. 頁数：目標 24 頁に対し 25 頁（§7 本文 18 頁、解答 3 頁、巻末 4 頁。巻末は A〜C の分が加わるとさらに増える）。削るなら注意 D:rem:exotic・D:rem:bc・§7.8 を短くできる。
3. back.tex の文献・前提番号・【文献】一覧は D の分だけ。A〜C の分は `% A〜C:` の印の場所に追記する。
4. wD/main_D.tex は `\setcounter{section}{6}` で §7 として番号づけた（統合の main.tex では不要）。
5. brief の「K3 と 3CP²#19CP̄²」の訂正（上記）。
6. D:prop:pathred と B §4 の重複の整理（上記）。
