# review_B.md — 査読 R-B（partB.tex・solB.tex、§3–4）

## 結論
§3・§4 の主張と証明を一行ずつ検査した。主定理（B:prop:planch、B:prop:PW、B:prop:Hbcyl、B:lem:loc、B:prop:cpt、B:prop:agmon、B:thm:specb、B:prop:model、B:prop:reg、B:thm:fred、B:cor:const）に数学的な誤りはなかった。
直したのは、解答の誤り 1 件、本文の欠落 1 件、不明瞭・不正確 4 件で、どれも最小限の編集。ラベルは変えていない。主張の意味は変えていない。

検算：`rv_B.py`（numpy・fractions・標準ライブラリのみ。sympy・mpmath はこの環境にない）→ 50 項目すべて OK（ALL OK）。
ビルド（rvB_build、main.tex 全体）：errors 0、overfull 0、undefined refs 0、multiply 0、rerun 0、104 頁（underfull 49）。

## 見つけた問題と修正
1. **［誤り］solB B_jordan(c) の末尾**：「形式解の空間の次元 2 は (b) の極の位数・階数の和（NΠ と −iΠ）と対応」と書いていた。実際の階数は 1+2=3 で 2 にならない。正しくは命題 C:prop:formal(b) の block Hankel 作用素 [[A_1,A_2],[A_2,0]] の階数 2 である（rv_B.py で確認）。言い換えた（integ_notes_C の「1+1=2 で合う」という注も誤り）。
2. **［欠落］§3.2「固定する幾何」の存在の証明**：$E$ の計量と接続を「同じ 1 の分割の凸結合」で作ると、計量も同時に貼り合わせているので、移り変わりの部分で接続は計量を保たない。計量を先に $\{x<3/4\}$ で引き戻しになるように貼り、その計量を保つ接続 $\nabla_0$ と $\pr^*\nabla^{E_Y}$ を $\rho$ で凸結合する手順に直した。
3. **［不明瞭］§4 つまずき 1**：「形式解を切り落としたものは $P$ を施すと $x^\infty$ の速さで消える」は、$P=I(P)+xQ$ で $xQ\ne0$ なら誤り。「境界の近くで $P=I(P)$ のとき、$P$ を施すとコンパクトな台をもつ」に限定した。
4. **［不明瞭］§3 つまずき 3**：「$|\lambda|^2$ と $1+(\Re\lambda)^2$ は直線の上で同値」は $\alpha=0$、$\Re\lambda=0$ で成り立たない。$1+|\lambda|^2$ に直した。
5. **［不正確・\tC 部分］B:ss:bcalc**：完全な b 計算で誤差が「側面でも消える」とあったが、改善されるのは前面での消滅（側面では多斉次の展開）。「前面でも消える」に直した。同じ小節の「§D:sec6〜§D:sec7 の APS 指数定理の b 版」は §7 が対数接束の節なので、「§5 の漸近展開・相対指数定理と §6 の APS 指数定理の b 版」に直した。
6. **［軽微］定理 B:thm:fred 第 2 段**：$Q$ は襟の上でしか定義されていないので、命題 B:prop:Hbbasic(c) を使う前に「$\hat\psi Q$ は襟の外で 0 とおいて $X$ の上の b 微分作用素とみなせる」と一言加えた。

## 確かめたこと（問題なし）
- 規約：$\Mel u(\lambda)=\int x^{-i\lambda}u\,\dd x/x$、$|x^{-i\lambda}|=x^{\Im\lambda}$、$x^\alpha\Lb\leftrightarrow\{\Im\lambda=-\alpha\}$、$\Mel u(\xi-i\alpha)=\hat v(-\xi)$、反転公式の $x^{i\lambda}$、PW の上半平面 $\Im\lambda>-\alpha$（$x>1$ で 0）。
- PW(b)：縦の辺の評価（$\xi_R\in[R,2R]$ を選ぶ議論）、$\gamma\to-\infty$ による台の決定、Fatou による重み。
- Hbcyl(b)：比の範囲 $[2^{-k},1]$、全射性（稠密性）の議論。補題 Yspec の偶数階・奇数階。
- 区切り：$\chi_T$、$\tilde\chi_T$ の台と重なりの数（高々 2・4）、$\eqref{B:eq:pou}$、平行移動の範囲（$T-3\ge1>\log2$）、補題 B:lem:loc(c) の双対の議論の定数。
- コンパクト埋め込み：重みの差と Rellich の役割の分担、対角線論法。
- Agmon：$Q_\eta$ の主シンボル（A:prop:indfam(e)）、Peetre の不等式の向き、$g_\sigma>0$（Parseval）、第 4 段の二項展開と $B_k$ の階数、第 5 段の吸収の不等式。
- 解析的 Fredholm 理論：$A_0+F$ の単射性、$(1-K)^{-1}=1+(1-K_V)^{-1}K$、\eqref{B:eq:Iinv}、連結性による $\det M\not\equiv0$、Laurent 係数の値域の滑らかさ（負冪の比較＋楕円正則性）。
- b 楕円正則性：区切りの列 $\zeta_0\prec\dots\prec\zeta_L$ での $\sigma$ の範囲 $[j-m+1,k]$、$R_T=O(e^{-T})$、内部の $Q=\rho P^*P+(1-\rho)(1+\Delta)^m$、負の階数（$j<0$）での補題 B:lem:loc(c) の使い方。
- Fredholm：先験評価、余核の同定（$\Lb$ の対、$k$ によらないこと）、Weyl 列（$n=4^l$、$\|\partial_t^a\phi_n\|=n^{-a}\|\phi^{(a)}\|$、$B_{k'}$ による展開、$xQ$ 項 $O(e^{-n})$）。系 B:cor:const の包含の向き。
- 引用：基礎4 定理 2.14(2)(4)(5)(6)、4.14（$\|u\|_{s+k}\le C(\|Pu\|_s+\|u\|_s)$）、4.15、5.8(b)(c)、5.13、補題 A.9、定理 A.13、§5.1 (F2)(F4)；指数定理3 定理 2.8・2.9(b)(c)・命題 2.16(a)(c)；指数定理6 補題 3.1 の証明第 1・2 段。すべて ref テキストで番号と主張を確認。A のラベル（A:lem:Mellin、A:prop:indfam(d)(e)(f)、A:prop:IP(a)(b)、A:lem:Diffb(a)(c)、A:prop:specb(d)、A:prop:dualw、A:lem:xpow、A:ex:bops(i)、A:ex:blap、A:ex:dirac）は主張の範囲内で使われている。
- 問題 6 問：主張・解答とも正しい（B_gamma の留数と Taylor 項の符号、$\int|\Gamma(a+i\xi)|^2$、B_noncpt、B_Hb、B_agmon のノルム $1/\operatorname{dist}$、B_blap の $n^{-2}$、B_jordan の逆と主要部）。★問題（B_noncpt、B_agmon、B_blap）は本文で解ける。

## 統括の判断が要る点
- B:ss:bcalc の Melrose の本の章番号は \tQ（記憶に基づく）のまま。必要なら確認を。
- integ_notes_C.md の「B_jordan(c) は 1+1=2 で合う」という注は誤り（実際は 1+2=3 で合わない）。solB は Hankel の階数による説明に直した。partC・solC の本文は Hankel の階数で書かれていて正しい。
- pre_shisu07.tex への追加マクロは不要。
