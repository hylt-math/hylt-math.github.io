# 査読記録 R-C（partC.tex・solC.tex、§5–6）

検算：rv_C.py（`python3 rv_C.py` → ALL OK）。ビルド：rvC/（全 .tex のコピー）でエラー 0・Overfull 0・未定義参照 0・多重定義 0、102 頁。

## 一行ずつ確かめた主な点（問題なし）
- RR（C:thm:RR）：B:lem:sky(b) の長完全列と N(D)=Σ|n_j| の帰納法。基底・両方向とも正しい。
- Serre 双対（C:thm:serre）：β_n の well-defined（ord(fφ)≥−D）、f· の全射（ψ/f）、第 3 段の次元の和 n+3−3g+deg K（検算）、第 4 段 D_1=D+(f)≥B_n と f·=m_f∘π、補題 C:lem:extend の適用、第 5 段の (C:eq:multpair) を f^{-1} に使うときの因子の条件 (ω)≥D_1=D−(f^{-1})。循環なし（deg K は未知定数として使うだけ、RR は Serre を使わない）。
- B:prop:ML の使い方：C は (C:eq:ML) の次元と「H^1 の元＝主要部の類」だけを使い、B の主張（∂ は全射、核は r_D(M(X))）の範囲内。B:prop:ML(a) の証明（φ の多項式で割る）も読んだ：Q∈L(NP)、E=NP+(Q)≥0、(1/Q)∘m_Q＝包含、で正しい。C:cor:meromsec と B:prop:ODline・B:prop:ML の間に循環はない（B は C の結果を使っていない）。
- C:rem:dolb の符号：d(Fω)=∂̄F∧ω=−ω∧∂̄F、∂(X∖∪Δ_p)=−∪∂Δ_p から ∫ω∧α_μ=+2πi⟨μ,ω⟩（局所計算 F=χ(r)/z, ω=dz でも確認）。Čech 側は基礎3 命題 5.12(a) の c_ij=u_j−u_i で c_{p*}=+μ̃_p、B の (B:eq:dpi) c_{p*}=−π_p と逆符号で、∂μ ↔ −[α_μ] は正しい。(b) の単射の除去可能特異点の議論も正しい。
- C:ex:serrecp1：⟨w^m, z^j dz⟩=−δ_{m,j+1}（検算）。基礎4 例 6.17 の「z^m と z^{−1−m}」と一致。[w dz]=[dz/z]（基礎3 注意 3.16 の 3、B の符号規約で ∂[w]=[dz/z]）で、基礎3 の (1/2πi)∮ による同一視とは符号が逆（本文の「留数 −1」で正しく書かれている）。
- ベクトル束：C:lem:skyE、C:lem:linesub（m_x の枠によらなさ、特異点の有限性、U_x∩U_y に特異点がないこと、変換行列の上三角形）、C:thm:RRvb(a) の帰納法、(b) の well-defined（σ∧∂̄u=−∂̄(uσ)）、単射（dz∧dz̄=−2i dx∧dy）、次元の比較（χ(E^*⊗K)=−χ(E)）。正しい。
- C:thm:hodge1 (a)–(d)、注意 C:rem:harm の ⋆dz=−i dz 等（検算）、C:rem:real、C:rem:GB。
- Riemann–Hurwitz（A:lem:pullback の主張の範囲内）、系 C:cor:RHgenus、C:ex:RHpower（℘ の分岐 4 点）。
- C:prop:planegenus（第 1〜3 段、基礎2 例 5.12 の K_Y≅O(d−n−1)|_Y、基礎3 系 6.17）、超楕円曲線（A:ex:hyperell(b)(c) の範囲内）、Fermat 曲線の局所展開 x−ζ=(ζ/d)y^d+O(y^{2d})（検算）、C:rem:polar の d(d−1)。
- C:prop:exist、C:prop:algrel、Clifford（C:lem:orders、C:prop:clifford）、表の注。
- 前の巻の番号：基礎1 定理 2.40・系 5.30・定理 10.10・問 60、基礎2 例 5.7・命題 5.8・5.11・例 5.12・例 5.23・命題 5.24・命題 4.15・注意 5.2、基礎3 例 2.6・定理 3.15・注意 3.16(2–5)・定理 4.1・5.1・5.10・命題 5.12・5.15・注意 6.1・定理 6.10・命題 6.16・系 6.17・命題 6.18、基礎4 系 6.4・6.8・定理 6.10・例 6.17 をすべて ref で確認。主張と合う。
- 他担当ラベルの使い方：A:thm:normal/degree、A:prop:merommap/riemineq、A:cor:nonconst、A:lem:pullback、A:ex:plane(a)(b)(c)/proj(a)(b)/fermat/hyperell(b)(c)/hyperforms(a)(b)/forms(1)/torus、B:def:div(3)(4)、B:def:OD、B:prop:ODline(b)(c)、B:lem:sky(b)、B:prop:ellbound、B:lem:MLdesc(b)、B:lem:MLexact、B:prop:ML(b)、B:thm:finite、B:cor:degprin、B:thm:residue：すべて主張の範囲内。
- 問題 6 問：主張・★2 問（C_ellcurve、C_RH）の可解性・解答の完全性を確認（C_vb(a) の h^0,h^1、C_RH(c) の 12 個の分岐点、C_planeforms(b) の変換式、C_gaps(d) の空隙を検算）。

## 見つけた問題と直した内容
1. 【不明瞭（符号）】注意 C:rem:dolb の冒頭「基礎4 定理 6.10 の Serre 双対は ∫ω∧α で書かれていた」は不正確。基礎4 定理 6.10(b) の対は ([α],[β])↦∫α∧β で、n=1 では ∫α∧ω=−∫ω∧α。→ 基礎4 の対を正しく書き、本文の ∫ω∧α と符号だけ違うことを明記した。
2. 【欠落（軽）】例 C:ex:pic で「次数 0、すなわち c_1=0」：∫c_1=0 から整数類 c_1∈H^2(X,Z) が 0 になるには H^2(X,Z)≅Z（ねじれなし）が要る。→「向きづけられた閉曲面では H^2(X,Z)≅Z（積分で同一視される\tC）」を補った。
3. 【欠落（軽）】命題 C:prop:planegenus(a) 第 2 段：切断 z_1−bz_0 が無限遠点で 0 にならないことが書かれていなかった。→ p_0∉X から z_1≠0、枠 z_1 での成分が 1 であることを補った。
4. 【不明瞭】定理 C:thm:RRvb の後の「Φ_{O(D)} は ι_D の 2πi 倍」：どの同一視のもとでかが不明（∂ を使うと −2πi 倍）。→「注意 C:rem:dolb(b) の同一視 [μ]↦[α_μ] のもとで」と明記。
数学の誤り（主張が偽・証明が成り立たない）は見つからなかった。ラベルは変えていない。主張の意味は変えていない。

## 統括の判断が要る点
- 上の 2 の H^2(X,Z)≅Z を\tC で引いた（基礎1・3 に整数係数の H^2(Σ_g) の明示が見当たらなかった）。brief の「位相の初歩は\tC」の範囲と判断したが、統括で確認を。
- 記号：Fermat の例だけ射影を π と書いている（他は ϖ）。統合で ϖ にそろえるかどうか（C の integ_notes にも記載）。\Hdol と B の H^{0,1}_{\dbar} の統一も未了。
- 例 C:ex:atiyah・C:ex:hodgetorus が §5 の問 C_ellcurve(a)（K_X 自明）を本文中で引いている。体裁上気になるなら、統合で問の (a) を本文の一文に移すとよい（内容は正しい）。
