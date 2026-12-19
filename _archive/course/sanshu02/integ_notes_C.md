# 担当 C 統合メモ（§5 強 Lefschetz と Hodge–Riemann、§6 消滅定理）

## 進捗
- [x] brief・前任の check_C.py を読んだ（検算はそのまま引き継ぎ、追加分を足した）
- [x] partC.tex §5（5.1 表現論 / 5.2 強 Lefschetz / 5.3 Hodge–Riemann / 5.4 曲面の指数定理 / 要点・つまずき・問題 3 問）
- [x] partC.tex §6（6.1 正の直線束 / 6.2 曲率項・Bochner / 6.3 KAN・Kodaira / 6.4 Nakano・Serre / 6.5 Lefschetz 超平面 / 要点・つまずき・問題 3 問）
- [x] solC.tex（6 問すべて）
- [x] check_C.py 追加分（曲率項の作用素の等式、Λ の表示、解答の数値）。`python3 check_C.py` → ALL OK
- [x] ビルド（wC/。A・B の原稿は空ファイルにした。partA.tex は執筆途中で \cP 未定義のエラーが出るため）：エラー 0・Overfull 0・C のラベルの未定義 0・多重定義 0、28 頁（front 込み）

## 問題（6 問、★2）
- §5：C_lefprod（標準）、C_index（★基本）、C_HRcurve（標準）
- §6：C_cpn（★基本）、C_hyp（標準）、C_restrict（標準）

## ラベル（固定表のもの）
C:sec5, C:sec6, C:thm:hardlef, C:thm:HR, C:cor:index, C:thm:KAN, C:cor:kodaira, C:thm:nakano, C:thm:serrevan, C:thm:lefhyp

## ラベル（その他、C 内部で使用）
C:ss:sl2 C:lem:sl2 C:rem:sl2pt C:eq:primker C:ss:hardlef C:lem:harmsl2 C:eq:primcoh C:eq:harmdec C:cor:betti C:fig:lefstrings C:ex:hardlef C:rem:nonkahler C:ss:HR C:eq:Qm C:eq:HRsign C:rem:HRcurve C:ss:index C:ex:index C:rem:index
C:eq:BKN C:ss:pos C:prop:posex C:prop:kahlerclass C:cor:curvepos C:ss:curv C:eq:unitframe C:lem:anticomm C:eq:Fcoef C:lem:curvterm C:eq:curvterm C:eq:curvdiag C:eq:curvnq C:rem:BKNsign C:prop:bochner C:eq:bochner C:ss:KAN C:ex:kodairaCPn C:rem:curvekod C:ss:nakano C:def:nakano C:lem:twist C:rem:TCPn C:rem:serrecurve C:ss:lefhyp C:lem:pushfwd C:lem:hypseq C:eq:seq1 C:eq:seq2 C:ex:hypersurf C:rem:lefhomotopy
- D が使えそうなもの（統合で表に足すか判断）：C:prop:posex（正の直線束：はめ込みの引き戻し・テンソル・積・m≫0 で L^m⊗M 正・O(k) 正 ⟺ k>0）、C:prop:kahlerclass（[c_1(L,h)] が Kähler 類なら c_1(L,h')=ω_0 となる h' があり L 正。D:cor:hodge で使える）、C:cor:curvepos（曲線：正 ⟺ deg>0）。

## 他担当の主張の使い方
- **B:thm:BKN（partB.tex にはまだ書かれていない。brief の固定表の形をそのまま使った）**：X Kähler、(E,h) 正則 Hermite 束、Chern 接続 ∇=∇^{1,0}+∂̄_E。A^{p,q}(X,E) 上で
  Δ_{∂̄_E} − Δ_{∇^{1,0}} = [iF_E, Λ]、Δ_D := DD^*+D^*D。iF_E は (α⊗s) ↦ iF_E∧α⊗s（End E 部分は E に作用）。
  注意 C:rem:BKNsign では E 係数の Kähler 恒等式 [Λ,∂̄_E] = −i(∇^{1,0})^*、[Λ,∇^{1,0}] = i∂̄_E^* も B:thm:BKN の一部として引用。
  → B が別の形・向きにした場合は §6 冒頭の式 (C:eq:BKN) と C:rem:BKNsign を合わせる必要がある（統合で照合）。
- B:cor:lap、B:thm:hodgedec、B:cor:hsym、B:lem:ddbar、B:ex:hodgepn（CP^n の Hodge 数、トーラス h^{p,q}=C(2,p)C(2,q)）：表の範囲で使用。
- A:prop:sl2、A:thm:sl2rep、A:prop:HRpt（i^{p−q}(−1)^{k(k−1)/2} α∧ᾱ∧ω^{n−k} = (n−k)!|α|² vol の形で使用）、A:ex:fs、A:thm:lefdec。
- A:lem:basis は固定表にないので文章で引き、`% REF` を付けた（partC.tex §6.2 冒頭）。
- D:sec7：注意 C:rem:serrecurve で「§7 では系 C:cor:kodaira を爆発の上で使う」と予告。

## 規約（§6 で決めたこと）
- 各点でユニタリ余枠 e^j（|e^j|=1、ω = iΣ e^j∧ē^j。A の規約では e^j = dz^j/√2）。ε(a)=a∧、ι(a)=ε(a)^*。Λ = −iΣ ι(ē^j)ι(e^j)（A の Λ = −2iΣ ι_{∂̄j}ι_{∂j} と同じ）。
- iF_E = iΣ F_{jk̄} e^j∧ē^k、F_{jk̄}^* = F_{kj̄}。Nakano 形式 θ_E(v⊗s, w⊗t) = h(F_E(v, w̄)s, t)。
- [iF,Λ] = ΣF_{jk̄}(ε(e^j)ι(e^k)+ε(ē^k)ι(ē^j)−δ_{jk})、直線束の対角形で Σ_J λ+Σ_K λ−Σλ、ω=iF_L で p+q−n。(n,q) では Σ_S θ_E(τ_S,τ_S)、Σ_S|τ_S|²=q|u|²。
- 記号 α^♮(v) := Σα_{jk̄}v^j v̄^k（前任が §6 冒頭で導入）。

## 確かめた前の巻の番号（§6 で新たに使ったもの）
基礎1 §6.6（Weitzenböck・Bochner の予告）、§7.6（Hermite 計量）。基礎2 補題 1.8、命題 3.7、命題 5.8、命題 5.11（添加公式を含む）、定理 5.18、命題 6.4、6.5、定義 6.12、命題 6.16。基礎3 命題 2.19、定理 4.1（自然性を含む）、定義 4.5・例 4.6(2)、定理 4.7、4.10、5.10。基礎4 定理 6.7、6.10(c)。指数定理1 定理 3.22。三種の神器1 定理 5.11、系 5.13、命題 3.13、命題 6.10、定義 5.22、系 5.23、注意 7.5（sanshu01.aux で確認）。

## 自信のない箇所
- B:thm:BKN の最終的な形（上記）。B の原稿ができたら照合が要る。
- 注意 C:rem:TCPn：Fubini–Study の T CP^n の曲率係数 c(δδ+δδ) は\tC（Demailly 第 VII 章\tQ）。固有値（2c と 0）は check_C.py で確認したが、出典の章番号は未確認。
- 注意 C:rem:lefhomotopy の出典（Milnor『Morse Theory』§7、Andreotti–Frankel 1959）と注意 C:rem:serrecurve の Hartshorne III 定理 5.2 は\tQ。
- 例 C:ex:index(4) の Bl_x CP^2 の交叉数は D の記述と統合で照合（前任の `% REF` あり）。
- 問 C_hyp(c) の χ(Y)=d(d²−4d+6) と d=2 で Y≅CP^1×CP^1 は\tC（三種の神器3 で示す予定。番号は未定）。
- 補題 C:lem:pushfwd(b)（基礎3 定理 4.10 の同型の自然性）は、同定理の証明の構成（(16) の連結準同型の合成）と定理 4.1 の自然性から導いた。
- 分量：§5〜§6 と解答で約 22 頁（front を除く、wC ビルドの 7〜28 頁。brief の目安 28 頁より少なめ）。
