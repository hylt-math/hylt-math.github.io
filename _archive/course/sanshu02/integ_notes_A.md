# 担当 A（front・§1〜§2・solA）統合メモ

## 進捗
- [x] front.tex（前任が作成。内容を確認して使用）
- [x] check_A.py（前任が作成、全検査通過を確認。問題用の検算を追記予定）
- [x] partA.tex §1（§1.1〜§1.5、問題 A_curve★・A_hopf）
- [x] partA.tex §2（§2.1〜§2.6、要点・つまずき・問題 A_n2★・A_lefdec・A_segre）
- [x] §1 末に要点の keybox を追加（他節と体裁を揃えた）
- [x] solA.tex（全 5 問、途中式つき）
- [x] check_A.py に check_problems() を追加（問題の数値）。`python3 check_A.py` で「すべて OK」
- [x] ビルド（wA/）：31 頁、エラー 0、Overfull 0、自分のラベルの未定義 0・多重定義 0（未定義 122 件はすべて B:/C:/D:）、Underfull 5（表・出典行・解答の行分割。実害なし）

## 方針メモ（執筆中）
- 規約：ω = Σ dx^j∧dy^j = (i/2)Σ dz^j∧dz̄^j（標準計量、g_{jk̄}=δ/2）。|dz^j|^2=2。⟨,⟩ は第1成分で線形。
- L = ω∧、Λ = L^*（各点）、H = Σ(k−n)Π_k。[L,Λ]=H。
- \star は実の Hodge 星の C 線形延長、α∧\star β̄ = ⟨α,β⟩vol。\star(Λ^{p,q}) = Λ^{n−q,n−p}。
- 原始的 = Ker Λ（最低ウェイトのベクトル）。V(m) の基底 v_r = X^r v_0、Hv_r=(2r−m)v_r、Yv_r = r(m−r+1)v_{r−1}。

## ラベル一覧（担当 A）
- 節・小節：A:sec1（A:ss:curve, A:ss:hard, A:ss:main, A:ss:paper, A:ss:map）、A:sec2（A:ss:herm, A:ss:sl2, A:ss:rep, A:ss:lefdec, A:ss:weil, A:ss:examples）
- 固定表のもの：A:prop:sl2、A:thm:sl2rep、A:thm:lefdec、A:prop:starprim、A:prop:HRpt、A:ex:cn、A:ex:fs
- 追加：A:prop:curvepos、A:lem:basis、A:lem:starmono、A:def:LLam、A:ex:sl2small、A:lem:starL、A:rem:coordLam、A:def:sl2rep、A:ex:primn2、A:thm:weil（⋆=e^Le^{-Λ}e^L∘Φ）、A:ex:weiln2、A:prop:normal（基礎2 命題 7.11 の再掲、\tC）
- 式・図表：A:eq:c1change、A:eq:ddbarLap、A:eq:tensorinner、A:eq:stardef、A:eq:starprod、A:eq:Vm、A:eq:primcomp、A:tab:curve、A:tab:paper、A:tab:conv（front）、A:fig:map、A:fig:lef
- 問題：pr:A_curve（★）、pr:A_hopf、pr:A_n2（★）、pr:A_lefdec、pr:A_segre

## 規約の決定（確定）
- 定理 A:thm:lefdec の項目：(a) P^k=0（k>n）、P^k=Ker L^{n-k+1}∩Λ^k（k≤n）／(b) ΛL^rα=r(n−k−r+1)L^{r−1}α、|L^rα|²=r!(n−k)!/(n−k−r)!|α|²／(c) Lefschetz 分解（直交）／(d) L^{n−k}:Λ^k≅Λ^{2n−k}、L は k≤n−1 で単射・k≥n−1 で全射／(e) 型と両立、dim P^{p,q}=C(n,p)C(n,q)−C(n,p−1)C(n,q−1)
- Φ（型 (p,q)、次数 k）= (−1)^{k(k−1)/2} i^{q−p}。w=e^Le^{−Λ}e^L は単項式で 1↦ω_j、ω_j↦−1（因子ごと）。
- Weil：⋆L^rα=(−1)^{k(k+1)/2} i^{p−q} r!/(n−k−r)! L^{n−k−r}α。各点 HR：i^{p−q}(−1)^{k(k−1)/2}α∧ᾱ∧ω^{n−k}=(n−k)!|α|²vol（C の §5 の使い方と一致を確認済み）。
- マクロ：partA.tex 冒頭で \providecommand に \Prim \Lef \Lam \cP（統合時に pre_sanshu02.tex へ）。
- front.tex の前提番号に 基礎2 補題 1.8・定理 6.10・問 24・命題 7.9・例 7.10 を追加。

## 自信のない箇所
- 問 A_curve(c) の解答で「m≤4 では埋め込みにならない」を三種の神器1 命題 6.10（平面曲線の種数）と「像の次数 = deg L」で示した。後者は三種の神器1 定理 7.3(b) の文言（deg≥2g+1 の場合）を一般の埋め込みに流用している（直線との交点 = 切断の零点、で一行説明を付けた）。
- Humphreys の §6・§7、Griffiths–Harris 第0章 §7 の出典は\tQ（章番号未確認）。
- 命題 A:prop:normal は基礎2 の再掲で\tC としたが、基礎2 で証明済みなので\tP 表記（「基礎2 で証明」）にするかは統合で判断。
