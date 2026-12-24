# 担当 A（front・§1〜§2・solA）統合メモ（ゲージ理論 第3巻）

## 進捗（途中で止まったらここから再開）
- [x] brief.md・見本・ref の番号確認
- [x] check_A.py（`python3 -I check_A.py`、最後に「46 項目、すべて OK」）
- [x] partA.tex §1（図 A:fig:map、問 A_dims★・A_flat）
- [x] partA.tex §2（2.1〜2.9、要点・つまずき・問 A_hopf★・A_torsion・A_duality）
- [x] solA.tex（5 問、途中式つき）
- [x] front.tex（★問題の一覧は統合時に B〜D の分を書き足す。`% 統合時` のコメントの場所）
- [x] ビルド（wA/）：エラー 0・Overfull 0・A のラベルの未定義 0・多重定義 0。全ページを PNG で目視

## 設計判断（数学）
- Clifford の行列 (A:eq:q) は指数定理1 の Fock 模型（e_2=ie_1、e_4=ie_3）を基底 1, f_1∧f_2 | f_1, −f_2 で書いたもの。q_j がすべて SU(2) に入り、Spin^c(4)={det A_+=det A_-} と電荷共役 J が一様に書ける。S^+ の基底は概複素の公式の (α,β) と同じ。
- spin^c 構造の分類：torsor は Hom_Cl(S,S') で完全に証明。存在と c_1≡w_2 は変換関数のコサイクルで証明し、「w_2 のコサイクル表示」「w_2 の整数持ち上げ」「Wu の公式」だけ引用。
- σ(φ) の公式の追加分：⟨c(ζ)φ,φ⟩=4⟨ζ,σ(φ)⟩、dσ_φ^*(ζ)=½c(ζ)φ、dσ_φ dσ_φ^*=½|φ|²、|σ(φ)−σ(ψ)|≤|φ+ψ||φ−ψ|/(2√2)。
- 電荷共役は「\bar S＝同じ実の束に逆の複素構造、J＝恒等写像」で定義。(A,φ;η)↔(\bar A,Jφ;−η)。
- Rokhlin の定理（指数定理1 定理 4.14 では【文献】）を、J²=−1 と指数から証明した（A:cor:rokhlin）。
- \bar{𝔰_E}≅𝔰_{K⊗E^{-1}} は c(ω) の固有空間で証明（A:prop:acx(c)）。D がそのまま使える。

## brief から変えた・加えた点
- brief の「統括の計算」・規約の係数に誤りは見つからなかった（全部導き直し、check_A.py で確認）。
- §2 の小節は 2.1 Spin^c(4)、2.2 分類、2.3 例、2.4 2 形式、2.5 σ、2.6 接続と D_A、2.7 指数、2.8 電荷共役、2.9 概複素。
- A:prop:acx は (a)〜(e)。Kähler の D_A は E が正則でなくても成り立つ形（∂̄_B=(d_B)^{0,q+1}）。概 Kähler は D:prop:symdirac。

## ラベル一覧
- 表・図・式：A:tab:scope、A:tab:conv（front）、A:tab:compare、A:fig:map、A:eq:sw、A:eq:flat、A:eq:q、A:eq:qdet、A:eq:LE2、A:eq:mu、A:eq:comega、A:eq:sigmacoord、A:eq:dim、A:eq:Ksq
- §1：A:sec1、A:ss:heavy、A:ss:history、A:ss:glance、A:ss:apriori、A:ss:main、A:ss:map、A:ss:after
- §2：A:sec2、A:ss:clifford、A:prop:spincgroup、A:ss:spinc、A:def:spinc、A:def:L、A:prop:spinc、A:rem:spin、A:ss:examples、A:ex:spinc、A:ss:forms2、A:prop:clifford2、A:ss:sigma、A:def:sigma、A:lem:sigma、A:lem:cliffiso、A:ss:dirac、A:prop:conn、A:def:dirac、A:prop:lich、A:rem:gauge、A:ss:index、A:prop:index、A:ex:index、A:ss:conj、A:prop:conj、A:cor:rokhlin、A:rem:pin2、A:ss:acx、A:prop:acx、A:rem:acx
- 問題：pr:A_dims（★基本）、pr:A_flat（標準）、pr:A_hopf（★標準）、pr:A_torsion（標準）、pr:A_duality（発展）
- 固定ラベル（表の A の 11 個）はすべて定義済み

## 確かめた前の巻の番号（back.tex の「前提の巻」に A の分として）
- 指数定理1：命題 2.10、補題 3.3、定義 3.5、定理 3.6、補題 3.7、定義 3.8、命題 3.9〜3.11、定義 3.12、定義 3.15、命題 3.16、例 3.18、命題 3.20、定理 3.22、命題 3.27、定義 3.28、定理 4.1、定理 4.6、定理 4.14、§7.6
- ゲージ1：定義 2.4、補題 2.5、表 3、命題 3.7、補題 3.15、定理 6.3、定理 7.21
- ゲージ2：§1.1、定理 1.4、補題 2.16(c)、系 3.6、定理 3.7、定理 3.15、定理 4.7、定理 7.8、§7.8・§7.9
- 基礎4：例 3.12、定理 5.13、定理 6.2、定理 6.10。基礎2：定理 7.14、系 7.15。基礎1：§6.6。基礎3：注意 4.8（直線束の分類。文献と並べて 1 回だけ。基礎3 は表紙の前提に入れていない）。三種の神器2：系 5.10（front で言及）

## 引用（【文献】）にしたものと出典
- Seiberg–Witten 1994、Witten 1994、Kronheimer–Mrowka 1994、Taubes 1994、Donaldson 1996（§1.2 の経緯）
- 直線束の分類：Milnor–Stasheff。w_2 のコサイクル表示：Lawson–Michelsohn 第 II 章。w_2 の整数持ち上げ：Hirzebruch–Hopf 1958、Whitney、Gompf–Stipsicz【要確認】。Wu の公式：Milnor–Stasheff
- SU(2)→SO(3) の全射性：ゲージ2 補題 2.16(c) と同じ（Bröcker–tom Dieck）
- 概複素構造の存在条件 c²=2χ+3σ：Wu、Hirzebruch–Hopf 1958
- 3CP² の正のスカラー曲率：D:cor:symp で引用するものを使う（問 A_dims）
- 他書の規約（Morgan、Kronheimer–Mrowka、Witten、Nicolaescu）はすべて【要確認】

## 他担当の主張の使い方
- §1 の主定理の一覧・front・問題で、表の固定ラベルを主張の範囲で \ref しただけ。証明には使っていない（解答 A_dims(c) だけ B:cor:psc を使う）。

## 統合への申し送り
- front の★問題の一覧、「8 問」の数、証明の範囲の表（完全に／要点）を、B〜D の最終稿と照合する。
- 指数定理1 定理 4.14 の解説「もう 1 つの 2」との対応が A:cor:rokhlin。C が K3 や偶奇の議論で Rokhlin を引くならここを引ける。
