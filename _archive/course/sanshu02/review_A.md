# R-A 査読記録（front.tex・partA.tex・solA.tex）
## 進捗
- [x] front.tex
- [x] partA §1
- [x] partA §2
- [x] solA
- [x] ビルド rvA/（main.tex 全体）：100 頁、エラー 0・Overfull 0・未定義参照 0・多重定義 0（Underfull は 19→18）
## 見つけた問題
- front.tex：前提番号（基礎1・2・3・4、三種の神器1）は ref/aux で全部確認、一致。★問題 8 問のラベル実在。
- §1：命題 A:prop:curvepos の各段（Δ_d の符号、i∂∂̄φ=−½Δφ ω、c1 の変換）検算 OK。表の消滅行・KAN の n=1 OK。
- [軽微] §1.4・§1.5 で統合論文の「§2」「§9」と書くが、該当は小節 §2.1・§9.1（sec02.tex の \subsection、sec09.tex の \subsection）。→ 直す。
- §2.1〜§2.3：補題 basis・starmono（積の Hodge 星の符号）、命題 sl2、補題 starL、注意 coordLam (a)–(d)、定理 sl2rep (a)–(g) の各段を一行ずつ検査 OK。
- §2.4〜§2.6：定理 lefdec (a)–(e)、定理 weil（w_j の計算、符号の合同式）、命題 starprim・HRpt（符号・係数）、例 primn2・weiln2、例 cn・fs の基礎2 番号（例 7.3(1)–(6)、例 7.13、問 24、(13)）を確認、OK。
- 他担当の A ラベルの使い方（B: prop:sl2・ex:fs、[Λ,ē_k]=2iι_k は注意 coordLam(c) と一致；C: def:sl2rep・thm:sl2rep・prop:HRpt・thm:lefdec）はすべて主張の範囲内。
- [軽微] front の前提番号の一覧に、§1・問題で実際に使う 基礎2 注意 1.16、三種の神器1 補題 5.26・定理 5.27・命題 6.10 が抜けていた。系 5.12 の説明に Riemann–Roch が抜けていた。→ 追加。
- solA：5 問とも一行ずつ検査、正しい（A_curve(c) の m≤4 の議論、A_hopf の積分 −log4、A_n2 の符号 (3,3)、A_lefdec の c=1/6・β、⋆(ω1ω2)=ω3、Segre の ∫=2）。
- rv_A.py（check_A.py と独立の実装）：n=1,2,3 で sl2 関係、補題 starmono（全単項式）、Λ=⋆^{-1}L⋆、注意 coordLam (a)–(c)、Λ=−2iΣι∂̄ι∂、dim P^{p,q}、P^k=Ker L^{n-k+1}、Weil（全 r）、|L^rα|²、各点 HR、⋆=wΦ をすべて厳密に確認。命題 curvepos の (A:eq:ddbarLap)、問 A_lefdec(b)、A_curve(c) の h^0 も確認。
- 直したこと：partA §1.4 の論文の節番号（§2→§2.1、§9→§9.1、計 3 か所）。front の前提番号の追加。
- [不明瞭] 図 A:fig:lef の説明「各列の点の数を縦に足すと dim Λ^k」は、点の個数ではなく各段の dim P^k の和。→ 文言を直す。
- [軽微] §1.3 の (II) に「基礎4 定理 7.1・7.2 の約束はここで果たす」とあるが、7.1（Kähler 恒等式）は (I)（§3）。→ (I) に 7.1、(II) に 7.2 と分けた。

## まとめ
- 誤り 0、欠落 0、不明瞭 1、軽微 3（すべて直した）。数学の主張の意味は変えていない。ラベルは不変。
## 統括の判断が要る点
- 命題 A:prop:normal（基礎2 命題 7.11 の再掲）は\tC。基礎2 で証明済みなので「基礎2 で証明」の\tP 表記にするか（担当 A の記録にもある）。
- Humphreys §6（Weyl の定理）・§7（sl(2) の表現）、Griffiths–Harris 第 0 章 §7（Kähler 多様体）の\tQ：査読者の記憶でも節の内容は一致するが、確認手段がないので\tQ のままにした。
- 担当外の問題は見つからなかった（B・C の A ラベルの使い方はすべて主張の範囲内）。
