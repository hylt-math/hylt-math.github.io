# 査読記録 R-B（partB.tex・solB.tex、§3〜§4）

査読者：R-B（独立）。2026-12-20。brief.md、integ_notes_B.md、review_brief.md を読んだうえで、§3（3.1〜3.6、要点・つまずき・問題 3 問）、§4（4.1〜4.4、図、要点・つまずき・問題 3 問）、solB.tex の全 6 問を一行ずつ検査した。

## 結論
- **数学的な誤り：なし。** 符号・係数・規約はすべて基礎1 の規約と A の確定形に一致する。
- **欠落（証明の飛躍）：なし。** 柱（\tP）の主張はすべて完全に証明されている。引用（\tC）は brief の「引用してよい範囲」の中（DUY、Kobayashi–Hitchin、ADHM の完全性と ℳ_1(S⁴)≅B⁵、SO(5,1) の作用、最小でない YM 接続、generic metric、次元簡約）。
- **不明瞭 1 件を修正**（下記）。
- ビルド（rvB/、main.tex 全巻）：エラー 0、Overfull 0、未定義参照 0、多重定義 0、105 頁。Underfull 41（全巻、日本語と式の混在行。既知）。

## 検査した要所と結果（review_brief の R-B の項目順）
1. **第1変分と d_A^* の符号**（補題 B:lem:dAstar、命題 B:prop:EL）：d tr(α∧⋆β) の積則から (d_Aα,β)=(−1)^k(α,⋆^{-1}d_A⋆β)、⋆^{-1}=(−1)^{p(n−p)}⋆（p=n−k+1）で指数 k+(n−k+1)(k−1) ≡ n(k+1)+1 (mod 2) を確認。4 次元で −⋆d_A⋆、3 次元で (−1)^k⋆d_A⋆（つまずきの記述も正しい）。YM(A+ta) の展開の各係数、(c) のテスト形式 a=χ d_A^*F_A も正しい。
2. **⋆ と Λ^± の基底**（表 B:tab:lambda）：基礎1 例 6.7・§6.6 の基底と一致。sol B_asd の外積・内積の計算も正しい。
3. **共形不変性**（B:prop:conf、B:lem:stereo）：基礎1 式 (14) で n=4、k=2。立体射影の計量の dρ² の係数 0、σ'(ȳ)=σ(x)、x↦x̄/|x|² の行列式が正（共役 −1 × 反転 −1）を確認。
4. **エネルギー等式と下限**（B:eq:trFF、B:thm:energy、B:cor:asdYM）：tr(F∧F)=−⟨F,⋆F⟩vol=(|F⁻|²−|F⁺|²)vol、YM=8π²k+2‖F⁺‖²=−8π²k+2‖F⁻‖²。k=0 の場合（平坦）も正しい。A の補題 A:lem:trFF・定理 A:thm:cw の主張の範囲内。
5. **可約 ASD 接続**（B:prop:red）：−tr(F_A∧⋆F_A)=−2F_α∧⋆F_α=8π²|ω_α|²vol、k=−c_1(L)²、(c) の η による修正。A:prop:stab(c)・A:rem:reduction（E=L⊕L^*、A=a⊕(−a)）の主張の範囲内。
6. **Kähler 曲面**（B:lem:lambda、B:prop:kahler）：dz_1∧dz_2=ω_2⁺+iω_3⁺、dz_1∧dz̄_2=ω_2⁻−iω_3⁻、dz_2∧dz̄_1=−ω_2⁻−iω_3⁻、dz_1∧dz̄_1−dz_2∧dz̄_2=−2iω_1⁻ を手で再計算。ε¹∘J=−ε²、ω(e_1,Je_1)=1 の規約、Λ_ω と基礎2 命題 1.15 の tr_ω の一致（ω²=2vol）、∂̄_A²=F^{0,2}、Hermite–Einstein の定数 λ=2π deg E/(rk E·Vol) を確認。
7. **標準 instanton**（B:def:bpst、B:lem:bpstcurv、B:thm:bpst）：F=λ²dx̄∧dx/D²、|F|²=48λ⁴/D⁴、∫=8π²。y=x^{-1} での閉じた式 Im((cȳ−a)dy)/(λ²|y|²+|1−ya|²) を手計算と sympy の両方で確認。束は s_0=s_∞u（u=x/|x|）で A:thm:clutch(a) の規約 s_0=s_∞g ⇒ c_2=deg g と一致し、エネルギーからの c_2=1 と独立に整合。
8. **5 径数族**：(a,λ) ごとの単射性（|F|² の最大点と最大値）。D:ex:s4 の反転 (a',λ')=(ā/c, λ/c) も B の閉じた式の分母 c|y−a'|²+cλ'² から導けることを確認（D の主張と整合）。
9. **'t Hooft**（B:lem:thooftasd、B:prop:thooft）：一般の正の φ で ⟨F,ω_m⁺⟩=(□φ/2φ)u_m を sympy（φ は未知関数）で確認。σ_ab=−Σu_mη^m_ab、η の関係式、第 2 段の ε の符号も手で確認。k=1 の特異ゲージ、除去の恒等式 B:eq:removal、無限遠で A_φ=g^{-1}A_{ψ∞}g（ゲージ変換なしで滑らか）、ψ∞=φ(y^{-1}) を確認。エネルギー：境界の向き、無限遠 O(R^{-4})、極での誤差 O(ε²)、CS(α)=−⅓tr(α³)、κ=8π²（直接計算 12·2π²/3 と A:thm:degree の −deg、deg(y↦ȳ)=−1 とも整合）。
10. **ADHM**（B:def:adhm、B:thm:adhm）：Π=1−ΔfΔ^*、Π(dv)=vv^*dv、F=dv^*∧(1−vv^*)dv=v^*Nf dx̄∧dx N^*v、Δ'(y)=Δ(y^{-1})ȳ=Mȳ−N、(A3) が y=0 での (A2) になること、Ê^⊥≅L^{⊕k} による c_2=k。L の貼り合わせ s_∞=s_0ȳ を正規化すると s_0=s_∞u^{-1} なので A:thm:clutch(a) から c_2(L)=deg(u^{-1})=−1 で、本文の「k=1 との比較で c_2(L)=−1」と独立に一致（記述の追加は不要）。k=2 の 't Hooft 型データで (A1)、Δ^*w=0、|w|²=φ、接続 = A_φ、(Q,R) の作用で (A1) が保たれることを sympy で確認。
11. **問題と解答**：B_asd・B_cp2（∫ω_FS²=1、det g=(2π)^{-2}(1+|w|²)^{-3}、ω²=8 det g vol_0）・B_kahler（Bogomolny の符号）・B_scale（8π²(1−3t²+2t³)、δ 関数への収束、極限のゲージ）・B_quat（成分 A_1〜A_4、原点の F_ab、κ^*A=A^−）・B_adhm（ヒントの w、u^{-1}A_{a,λ}u、(Q,R) の不変性、't Hooft = ADHM）。すべて正しく、★問題 2 問（B_asd、B_scale）は本文だけで解ける。
12. **前の巻の番号**：基礎1（定義 6.4、命題 6.5(i)(iii)(iv)、例 6.7、式 (14)、命題 6.8、例 6.9、定義 6.10、命題 6.11(iii)、定理 6.13(iii)、§6.6 式 (17)、§6 のつまずき 3、問 59、定理 4.22、系 4.24、例 5.31、定理 7.8、定義 7.16、例 7.25、例 8.7、定義 8.12、定理 8.13、命題 8.15、補題 8.16、定理 8.17、命題 8.19、命題 9.6、定理 9.11、定義 10.1、定理 10.2、命題 10.12、例 10.13）、基礎2（定義 1.2、命題 1.3、例 1.4 式 (5)、例 1.5、定義 1.6、命題 1.7、補題 1.8、命題 1.15、命題 1.17、定義 5.14、定理 5.15、定理 6.2、命題 6.4、定義 6.9、問 24）、基礎4（例 3.7、系 6.4）をすべて ref テキストで確認。番号・主張とも一致。
13. **他担当のラベル**：B が使う A:def:cs、A:def:gaugegroup、A:eq:normtr、A:lem:quat、A:lem:trFF、A:prop:stab、A:rem:reduction、A:ss:quat、A:ss:review、A:thm:clutch、A:thm:cw、A:thm:degree、C:sec5、C:sec6、D:ex:s4、D:sec7、D:thm:removable、pr:A_abelian はすべて存在し、使い方は実際の主張の範囲内。逆に front・partA・partC・partD・solD・back が B のラベルを使う箇所も grep で全件確認し、B の主張の範囲内。

## 直した内容（partB.tex、ラベルは不変、主張の意味は実質不変）
- [不明瞭] 命題 B:prop:red(c) の末尾「$c_1(L)\ne0$ なら $k>0$」→「$c_1(L)$ の実係数の類が $0$ でなければ $k>0$」。c_1(L) がねじれ元なら調和代表は 0 で k=0 になるため。
- [不明瞭] 注意 B:rem:bplus の「$c_1(L)\ne0$ ごとに」→「実係数で $c_1(L)\ne0$ となる $L$ ごとに」（同じ理由）。
- solB.tex は変更なし。

## 統括の判断が要る点（担当外を含む）
1. DK の章番号：本文の「DK 第 3 章（ADHM と Fourier 変換）」「DK 第 6 章（Kähler 曲面上の安定束）」は、査読者の記憶（第 3 章 The Fourier transform and ADHM construction、第 6 章 Stable holomorphic bundles over Kähler surfaces）とも一致する。手元の DK で確認できないので、back.tex のとおり第 6 章に\tQ を残す扱いでよい。
2. back.tex の [SSU]（Sibner–Sibner–Uhlenbeck, Proc. Natl. Acad. Sci. USA, 1989）は巻・頁がない。記憶では 86 巻（1989）8610–8613 頁だが確証はないので、付けるなら\tQ つきで（担当外のため未編集）。
3. 統合メモどおり、マクロ \qe・\qu は partB 冒頭の \providecommand のまま動作している（pre への移動は任意）。
4. 査読用スクリプト rv_B.py（27 項目、約 1〜2 分）：`python3 -W ignore rv_B.py` で 27/27 OK。著者の check_B.py とは独立に書いた。
