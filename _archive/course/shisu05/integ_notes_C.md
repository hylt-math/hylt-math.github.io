# integ_notes_C.md（担当 C：§5、solC.tex）

## 進み具合
- [1] brief.md、integ_notes_A.md・integ_notes_B.md、front/partA/partB/solA/solB を読み、ラベル・記号を合わせた。前の巻の番号は /home/claude/ref/*.txt で確かめ、§5 冒頭の「この節で使う番号」に一覧した。
- [2] partC.tex（\setcounter{section}{4}、§5 Chern 指標と Grothendieck--Riemann--Roch）：5.1 ファイバーにそった積分、5.2 コホモロジー形、5.3 Dirac 型の族、5.4 GRR。つまずき、問 4 問（★2）。
- [3] solC.tex に 4 問の完全な解答。
- [4] main_C.tex（front + A + B + C + 解答）を build_C/ で xelatex 3 回。**エラー 0・Overfull 0・未定義参照 0**（CJK イタリック形状の Font Warning だけで A・B と同じ）。77 頁。
- [5] check_C.py（numpy と fractions のみ）：ALL OK。

## C のラベル
| ラベル | 印刷番号 | 内容 |
|---|---|---|
| C:sec5 | §5 | 節 |
| C:ss:fibint, C:ss:coh, C:ss:dirac, C:ss:GRR | 5.1–5.4 | 小節 |
| C:def:fibint | 定義 5.1 | ファイバーにそった積分 $\int_{M/N}$（縦の向き、底空間を先に書く規約） |
| C:lem:fibint | 補題 5.2 | (a) well-defined・局所式 (b) $\int d=d\int$（符号なし） (c) 射影公式 (d) 基底変換 (e) 合成（$L/N$ のあと $M/L$ の向き） (f) 開埋め込みの零延長 |
| C:lem:Tvsplit | 補題 5.3 | $\int_{T^*_vZ/B}=\int_{Z/B}\int_{T^*_vZ/Z}$（$T^*_vZ\to Z$ は「余接の向き」） |
| C:rem:fibpt | 注意 5.4 | $B$=1 点で通常の積分 |
| C:lem:chcfam | 補題 5.5 | ベクトル束型の $\ch_c$ と引き戻し・ファイバー積分 |
| C:thm:coh | 定理 5.6 | **族の指数定理のコホモロジー形** $\ch\inda^{Z/B}(a)=(-1)^n\int_{T^*_vZ/B}\ch_c(a)\pi^*\Td(T_vZ\otimes\C)$（$n\ge1$、$H^{ev}(B;\R)$） |
| C:rem:cohpt | 注意 5.7 | $B$=1 点で第4巻 定理 6.7 に戻る |
| C:rem:cited | 注意 5.8 | 引用は指数定理2 命題 7.20(d) のみ |
| C:rem:n0 | 注意 5.9 | $n=0$ の場合 |
| C:def:vcliff | 定義 5.10 | $T_vZ$ にそった Clifford 加群、Dirac 型の族 |
| C:lem:cliffconn | 補題 5.11 | Clifford 接続の存在と局所表示 $E\cong S\otimes W$ |
| C:def:relch / C:lem:relch | 定義 5.12 / 補題 5.13 | $F^{E/S}$、$\ch(E/S;\nabla^V,\nabla^E)$ とその性質（類は接続によらない） |
| C:lem:Jbundle | 補題 5.14 | 両立する複素構造の束 $\cJ(V)$（ファイバー $\Gamma_l$）、引き戻しの単射性 |
| C:prop:core | 命題 5.15 | $\int_{V^*/M}\ch_c(\sigma_E)=\Ahat(V)^{-1}\ch(E/S)$ |
| C:cor:dirac | 系 5.16 | **Dirac 型の族** $\ch\Ind D^+=\int_{Z/B}\Ahat(T_vZ)\ch(E/S)$（$H^{ev}(B;\C)$、左辺は実の類） |
| C:def:holfam | 定義 5.17 | 正則な族、$\mathcal E=\Lambda^{0,1}_v$、計量 $g_v$, $h$ |
| C:thm:GRR | 定理 5.18 | GRR (a) $\ch\Ind(\dbar_V+\dbar_V^*)=\int_{Z/B}\ch(V)\Td(T^{1,0}_vZ)$ (b) $R^q\pi_*V$ (c) 計量によらない |
| C:rem:GRRpt / C:ex:cp1 | 注意 5.19 / 例 5.20 | $B$=1 点で Hirzebruch--Riemann--Roch／$\mathbb P(E)\to B$ の例 |
| pr:C_odd（★基本）, pr:C_torus（★標準）, pr:C_product, pr:C_gamma | 問 12–15 | 解答は solC.tex |

## D への注意
- C:cor:dirac は $T_vZ$ の**任意の計量接続** $\nabla^{T_vZ}$ とそれに関する Clifford 接続で成り立つ（水平分布と縦の計量から作る接続でよい）。等式は $H^{ev}(B;\C)$ の類の等式（形式の等式ではない）。$n=2l$ 偶数、$T_vZ$ は向きつき。
- C:thm:coh は $n\ge1$ で述べている（$n=0$ は C:rem:n0）。実係数の等式（有理性は指数定理2 補題 7.27(c) の像として述べた）。

## 決めた記号・規約
- $\int_{M/N}$：底空間の形式を先に置く規約（$\int_{M/N}\pi^*\alpha\wedge\beta=\alpha\wedge\int_{M/N}\beta$）。$\Om_{\cv}$ ＝ファイバー方向にコンパクトな台（マクロ \cv）。
- $T^*_vZ\to B$ はファイバー $T^*Z_b$ の標準的な向き。$T^*_vZ\to Z$ の「余接の向き」＝双対の向きの $(-1)^{n(n-1)/2}$ 倍（これで補題 5.3 が符号なしで成り立つ。check_C.py で $n=1..6$ 検算）。
- $\cJ(V)$（マクロ \cJ）、$\Gamma_l\cong SO(2l)/U(l)$、$\theta(A,B)=-\frac1{8\pi}\mathrm{tr}(JAB)$、$\sigma_E$（Clifford 加群の記号類）、$\Theta$、正則の場合 $\kappa\xi=i\xi^{0,1}$（向きの差 $(-1)^m$）。$R^q\pi_*V=\mathcal H^q$。
- 新しいマクロ（partC.tex 冒頭で \providecommand）：\cJ、\cv、\Sym、\Om。\cZ \Lev \Lodd \thom は B と同じ定義で重ねて \providecommand。

## A・B・統合への気づき（ファイルは直していない）
- partA.tex 78 行目の `% REF: C:thm:coh, C:cor:dirac, C:thm:GRR` はこのラベルで置き換えられる。front.tex の `% REF: ... C:thm:coh, C:cor:dirac` も同様。
- front.tex の ★ 問題の一覧（§5 の 2 問）は pr:C_odd、pr:C_torus。
- front.tex の keybox「ファイバーにそった積分の基本性質だけで…\tC として出典を付ける」は古い：C は補題 5.2 で証明した。
- A:thm:maincoh は $H(B;\Q)$ と書くが、C が証明するのは実係数での像の等式（有理性は指数定理2 補題 7.27(c)）。A の文言を「実係数で」に合わせるとよい。
- A:ex:torus の計算は pr:C_torus の解答で行った（$\int=-ds\wedge dt$、$\int c_1=-1$）。A の例と符号が合うか統合で確認を。
- B の $e,\nu,\psi,g,H$ は B:cor:indep により滑らかにとれることを C:thm:coh の証明第 1 段で述べた。
- 小平『複素多様体論』第2章と Borel--Serre を \tC で引いた（参考文献表に入れる場合は統合で）。
