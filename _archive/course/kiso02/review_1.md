# 基礎2 査読ノート（査読者1：front.tex、partA.tex §1〜§4、solA.tex）

日付：2026-11-29。ビルド：rv1_build/（xelatex 2回）→ エラー 0、Overfull 0、未定義参照 0、多重定義 0、70 頁。修正箇所の頁（印刷 4 頁＝PDF 5 頁の規約表、印刷 19–20 頁）を 110dpi で目視、規約表は 1 頁に収まったまま。
検算：rv1_build/rv1_check.py（numpy のみ、執筆者の check_A.py は見ずに別実装）→ 62/62 OK（出力 rv1_check.out）。

## 修正の表

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| front.tex 規約表「Chern 接続・$c_1$」行 | 正則枠で $A=H^{-1}\partial H$（\eqref{B:eq:theta}） | 正則枠で $A^a{}_b=h^{\bar ca}\partial h_{b\bar c}$、行列で $A=H^{-1}\partial H$（$H_{\bar ba}=h_{a\bar b}$、行 $\bar b$・列 $a$） | 表の Hermite 行は $h_{a\bar b}=h(e_a,e_b)$ だけを与えるので、読者が $H=(h_{a\bar b})$（行 $a$）と読むと $A=H^{-1}\partial H$ は誤り（数値で確認：行 $a$ の規約では整合条件が崩れ、§6 の $H_{\bar ba}$ の規約では成り立つ）。§6 冒頭の定義に合わせて枠の規約を表にも明記。 |
| partA.tex 命題 3.19（可積分性）の証明 (a)⇔(b) | $N_J(Z,W)=[Z,W]+iJ[Z,W]-iJ[Z,W]-[Z,W]=0$ | $[Z,W]-iJ[Z,W]+iJ[Z,W]-[Z,W]=0$ | $Z\in T^{1,0}$, $W\in T^{0,1}$ で第2項 $-J[JZ,W]=-iJ[Z,W]$、第3項 $-J[Z,JW]=+iJ[Z,W]$。各項の符号が入れ替わっていた（和は 0 で結論は正しい）。 |
| partA.tex 例 3.12（Hopf） | 「$\C^N$ にも $\CP^N$ にも複素部分多様体として入らない例として覚えておけばよい」 | 「$n\ge2$ の $X$ は…入らない例…（$n=1$ のトーラスは $\CP^2$ の 3 次曲線として入る）」 | 例は $n\ge1$ で定義され、$n=1$ は直前の文のとおり楕円曲線で射影的。主張は $n\ge2$ に限る。 |
| partA.tex 例 3.9（Riemann 面）末尾 | 「Riemann 計量は複素構造を定める（$J$ は…回転）」 | 「概複素構造 $J$ を定め、これは可積分で複素構造を与える（正則座標の存在は等温座標の定理による。§3.4 の NN の後の段落）」 | §1 の注意と問 10(a) から出るのは概複素構造と $N_J=0$ まで。複素構造（正則座標）には等温座標（または NN）が要る。§3.4 の段落と記述を揃えた。 |

## 確認した項目（誤りなし）

- **規約**：$\partial_j,\dd z^j$ と双対性、$J\partial_j=i\partial_j$、$\dd z\wedge\dd\bar z=-2i\,\dd x\wedge\dd y$、$\vol_0=(\frac i2)^n\prod\dd z^j\wedge\dd\bar z^j$（$n\le4$ で検算）。$\omega=g(J\cdot,\cdot)=i\,g_{j\bar k}\dd z^j\wedge\dd\bar z^k$、$g_{j\bar k}=g_{\C}(\partial_j,\partial_{\bar k})$、標準計量で $\frac12\delta$、$\omega_0=\sum\dd x\wedge\dd y$、$h=g-i\omega=2g_{j\bar k}v^jw^{\bar k}$、$h(Ju,v)=ih(u,v)$（ランダムな両立計量で検算）。基礎1 §1.5（$\omega=g(J\cdot,\cdot)$、$h=g-i\omega$ 第1成分線形、$\C$ で $\omega=\dd x\wedge\dd y$）と一致。
- **Fubini–Study と $c_1$**：$\int_{\CP^1}\frac i{2\pi}\partial\dbar\log(1+|z|^2)=1$、$F=\dbar\partial\log h$・$c_1=\frac i{2\pi}F$ で $\cO(1)$（$h=1/(1+|z|^2)$）が $+1$、基礎1 §10.3 の例（$\cO(-1)$、$\theta=\partial\log H$、$F=\dd\bar z\wedge\dd z/(1+|z|^2)^2$、$-1$）と同じ規約で整合。命題 4.16 の $\eta$ が $2\pi\omega_{\FS}$、問 14(c) の $2\pi$ も整合。
- **Chern 接続の枠の規約**：$H_{\bar ba}=h_{a\bar b}$ で $A=H^{-1}\partial H$ が $\partial h_{b\bar c}=A^a{}_bh_{a\bar c}$ と $\dbar h_{b\bar c}=\overline{A^a{}_c}h_{b\bar a}$ を満たす（階数 2 の非自明な計量で数値検算）。partB 式 (10) とも一致。
- §1：補題 1.1、命題 1.3、三つ組命題 1.7 の (1)–(3)、補題 1.8、命題 1.9、命題 1.13（正値性 $\beta(v,Jv)=2\beta_{j\bar k}v^jv^{\bar k}$）、命題 1.15（同時対角化、$n\beta\wedge\omega^{n-1}=\tr_\omega\beta\,\omega^n$：$n=1,2,3$ で検算）、命題 1.17（$\omega^n/n!=2^n\det g\,\vol_0$：$n=1,2,3$ で検算）。
- §2：CR、合成、逆関数定理、Cauchy の公式・系 2.5（係数・評価）、一致の定理、最大値原理（$\partial_k\partial_{\bar k}|f|^2=|\partial_kf|^2$）、Hartogs 図形の延長（$W$ の連結性・$S$ の連結性を含む）、系 2.11 の $RH\not\ni0$。
- §3：$\CP^n$ の座標変換、トーラス、陰関数定理、射影超曲面（Euler の公式の使い方）、Cayley 変換と逆、Grassmann、Veronese、Segre の逆写像（検算）、Hopf（$n=1$ の $\C/(2\pi i\Z\oplus\Z\log2)$）、定理 3.13・系 3.14、命題 3.16、$\CP^1$ の正則ベクトル場（$\partial_z=-w^2\partial_w$）、アフィン 2 次曲線の逆写像（検算）、Nijenhuis の計算 $N_J(Z,W)=-4[Z,W]^{1,0}$、(b)⇔(c)⇔(d)。
- §4：命題 4.1・4.4、例 4.3、$\dd\dd^c=2i\partial\dbar$ と GH 流 $\frac i{4\pi}$ の換算、Cauchy–Pompeiu（向き・符号）、定理 4.10、系 4.11、定理 4.12 の骨格、命題 4.13（Runge 型の極限）、命題 4.14（Laurent 分解）、命題 4.15（$\tau=\bar\tau$ の矛盾）、命題 4.16（$z=1/w$ での不変性を検算）、Hodge 数の表。
- 解答 1–15 すべて：A_Omega の符号（$n\le4$）、A_positive(c) の $8(ac-|b|^2)$、A_CPn の Jacobi 行列と行列式 $-w_1^{-3}$（数値微分）、A_conic（像・全単射の式）、A_surfJ(b) の項ごとの計算、A_nonint（$J$ 実・$J^2=-1$・$[\bar W_1,\bar W_2]=\partial_1$・$N_J=-4\partial_1$ を数値の Lie 括弧で検算）、A_dbarsol（$\partial_{\bar z}u$、$U=u$ を 3 点で数値積分）、A_ddbar（(a) の式を数値 2 階微分、(b) の固有値 $1/s^2$・$1/s$、(c) $2\pi$）、A_dbarC2。
- front：★11 問（A 5・B 6）と問題 28 問が partA/partB の実数と一致。レベル表示（基本／標準のみ）とも一致。基礎1 の節参照（§1.5、§1.6、§2.3、§2.5 Whitney、§2.6、§3.9 Frobenius、§4.3、§4.5、§4.7 Stokes、§5.2、§6.1 $\vol_g$、§6.5 トーラスの Hodge、§7.6、§10.3、§10.4 毛玉）を基礎1 のソースで確認。
- 図：三つ組（命題と一致）、Hartogs 図形（$1-\varepsilon<r<1$ の赤破線は青の帯の中）、トーラス、Dolbeault 菱形（$\partial$ 左上・$\dbar$ 右上）と本文が一致。

## 確認できなかった項目

- 出典の章番号（Huybrechts 第1・2章、Griffiths–Harris 第0・1章、Demailly 第I章、Voisin 第I巻第2章、$\dd^c$ の GH の正規化の位置）は手元に文献がなく未確認。いずれも本文で【要確認】が付いており、そのままでよい。
- 例 3.17 の「$\mathrm{PGL}(2,\C)$ は $\CP^1$ の双正則変換の全体\tC」には書名が付いていない（担当範囲内だが内容は正しく、出典の追加は書名を確認できないので見送り）。

## 残る懸念（軽微・担当範囲外を含む）

- 注意 2.6 の「冪級数の収束域は $\log$ で凸」は正確には「収束域の内部が対数凸な完全 Reinhardt 領域」。読み物として許容範囲。
- 定理 4.12 の「$P$ 全体（$\C^n$ も含む）で解ける」は【文献】のみで、本文の証明は $P'$ 上と $n=1$ だけ。§4.4 の公式集で「$\HH^{p,q}(\text{多重円板})=0$」と書くのも同じ扱い（文献つきなので可）。
- 担当範囲外：なし（partB の式 (10) の $H$ の規約は本文で明示されており問題なし）。
