# review_C.md — 査読 R-C（partC.tex・solC.tex、§5）

## 結論
§5 の主張と証明を一行ずつ検査した。主定理（C:prop:formal、C:lem:model、C:thm:asym、C:thm:relind、C:cor:split）の主張に数学的な誤りはなかった。
直したのは、証明の欠陥 1 件（構成が実行できない場合がある）、欠落 3 件、不明瞭 3 件、軽微 1 件。どれも最小限の編集で、ラベルは変えていない。主張の意味を変えたのは問 C_blap(b) の ε の範囲だけ（下の 5）。

検算：`rv_C.py`（numpy・fractions・標準ライブラリのみ）→ 72 項目すべて OK（ALL OK）。前の査読者の書きかけのうち、2b の Laurent 主部の検査（式が壊れていた）を書き直し、7〜12 を追加した。
ビルド（rvC_build、main.tex 全体）：errors 0、overfull 0、undefined refs 0、multiply 0、rerun 0、105 頁（underfull 45）。

## 見つけた問題と修正
1. **［誤り（証明）］定理 C:thm:asym(b) の証明・第 2 段**：$\beta>\alpha+1$ のとき「$[\gamma_1,\alpha+1]$ が $-\Im\Sigma_\alpha(P)$ と交わらない $\gamma_1<\alpha+1$」をとるとしていたが、$\alpha+1\in-\Im\specb(P)$（したがって $\in-\Im\Sigma_\alpha$）なら取れない。第 4 段で要るのは開区間 $(\gamma_1,\alpha+1)$ に点がないことだけなので、半開区間 $[\gamma_1,\alpha+1)$ に直し、第 4 段にもその理由を書き添えた。定理の主張は変わらない。
2. **［欠落］注意 C:rem:kerexp**：$\alpha_1<\beta<\min(\alpha+1,\alpha_2)$ は $\alpha_1\ge\alpha+1$ だと空で、主張が成り立たない形だった。系 B:cor:const(a) で $\alpha$ を $\alpha'\in(\alpha,\alpha_1)$ に替えて $\alpha_1<\alpha+1$ としてよい、と補った（最後の文も循環しないよう言い換えた）。
3. **［欠落］例 C:ex:blap**：系 C:cor:split(b) は $\varepsilon\le\frac12$ を仮定するのに $0<\varepsilon<\sqrt{\nu_1}$ で使っていた。系 B:cor:const(a) で指数は ε によらないので $\varepsilon\le\frac12$ としてよい、と補った。
4. **［不明瞭］例 C:ex:dirac**：写像 $\mathsf E$（系 C:cor:split(a)、$\beta\le\alpha+1$ が必要）の説明に「$\varepsilon\le\frac12$ のとき」を加えた（§6 の命題 D:prop:ker は $\min(\delta,\frac12)$ で正しく使っている）。
5. **［欠落・問題文を変更］問 C_blap(b)**：定理 C:thm:asym(a) を $\alpha=-\varepsilon$、$\beta=\varepsilon$ で使うには $\varepsilon\le\frac12$ が要る。問題文を $0<\varepsilon<\min(\sqrt{\nu_1},\frac12)$ に直し、解答に「Ker は ε によらないので (c) の結論は弱まらない」と一文加えた。
6. **［欠落］解答 C_blap(c)**：「$\int\psi_T|du|^2$ は T について単調に増加」は θ の単調性を仮定していない問題文では言えない。$|du|^2$ の可積分性（境界の近くで $du=dw$、$w\in x^\varepsilon\Hb^1$）と優収束定理に直した。
7. **［不明瞭］例 C:ex:jordan**：「重みが $-k_0$ をまたぐごとに指数は 2 ずつ変わる」は、問 B_jordan の模型そのもの（$\Zc$ の上でいつも同型、指数 0）には当てはまらない。「境界の近くでこの模型に一致するコンパクトな X 上の作用素では」と限定し、模型自体は指数 0 であることを括弧で添えた。
8. **［軽微］§5 冒頭の要点の枠 2**：漸近展開の要約に「β が有限個の値を避けるとき」を加えた。

## 確かめたこと（問題なし）
- 規約と符号：$\tau_{\lambda_0}=-i\Res(x^{i\lambda}\cdot)$ の閉じた式、$\Mel(\mathbf 1_{(0,1]}x^{i\lambda_0}(\log x)^{k-1})=(-1)^{k-1}(k-1)!\,i^k/(\lambda-\lambda_0)^k$ と主部がちょうど R になること、積分路を下げると $-2\pi i/2\pi=-i$（つまずき 4）、B_gamma の留数 $i(-1)^n/n!$ と Taylor 係数の整合、$x^\alpha\Lb\leftrightarrow\{\Im\lambda=-\alpha\}$、相対指数の和の範囲 $-\beta<\Im\lambda<-\alpha$ と符号（跳びは 0 以上）。
- 命題 C:prop:formal：主部の係数 $\sum_jA_{k+j}g_j$、τ の全単射、Hankel 作用素の値域、(c) の log の次数、(d) の境界定義関数の取り替え（A:prop:indfam(c) の式）。**形式解の空間の次元は block Hankel 作用素の階数で、partC・solC の本文はこの点で正しい**（極の位数×階数や階数の和とは書いていない。つまずき 2 も正しい）。integ_notes_C の「1+1=2 で合う」は誤りで、solB 側は R-B が「1+2=3 ではなく Hankel の階数 2」に直し済み。
- 補題 C:lem:indep の下からの評価（$\int_T^{T+L}\|h\|^2\ge LS-C_1$、$t^{2K_0}\ge T^{2K_0}$ の使い方）、補題 C:lem:xQ の Taylor 展開と余りの減衰、補題 C:lem:model の各段（第 0 段の直線のずらし、弱い解と定理 4.15、Laurent 係数の滑らかさ、PW(b) に必要な三領域の一様評価、第 5 段の Mnorm と模型の一様評価による正則性の回復）。
- 定理 C:thm:asym：第 1 段の交換子と xQ の重み、第 3 段の $e'_-=0$（C:lem:indep）、指数が $\Sigma_\alpha$ に閉じること、(a) が (b) の特別な場合であること。§1 の主定理 (III)（partA 236 行、$\alpha<\beta\le\alpha+1$、β は許される）と整合。
- 定理 C:thm:relind：定義域 $\mathcal D$ の分解、$T_1$ の指数 $\ind_\beta P+d$、有限階数の $T_2$、余核の写像 J の全単射性（稠密性＋有限次元の商）。系 C:cor:split (a)(b) の計算。
- 引用：基礎4 定義 5.1、補題 5.2、例 5.3、定理 4.15、定理 5.8(b)（ref テキストで確認）。指数定理6 定義 2.21、定理 3.18(d)、命題 7.9（ref で確認）。B のラベル（B:prop:planch(a)、B:prop:PW(a)(b)、B:prop:Hbcyl(a)(b)(c)、B:eq:Mnorm、B:prop:Hbbasic(a)(c)(d)、B:thm:specb(a)(b)(c)、B:prop:model の第 1 段、B:prop:reg、B:thm:fred(a)(b)(c)、B:cor:const(a)(b)）と A のラベル（A:lem:xpow、A:prop:IP(a)(b)、A:prop:specb(b)(c)(d)、A:prop:indfam(a)(c)(f)、問 A_mellin(b)）は主張の範囲内で使われている。
- 問題 5 問：主張・解答とも正しい（C_formal の Hankel 行列式 $\pm c_0^N$ と Jordan の log 解、C_twoend の両端の指標族と反転、C_blap の $\int t\theta''=-1$、C_frob の漸化式と $|a_n|\le3$、C_adj の Laurent 係数の随伴と $\cF(P^*,-ik_0)$）。★問題（C_twoend、C_blap）は本文で解ける。

## 統括の判断が要る点
- 問 C_blap(b) の問題文の ε の範囲を $\min(\sqrt{\nu_1},\frac12)$ に変えた（主張の意味の変更。結論は ε によらないので実質は同じ）。
- 担当外：なし（§6 の C:cor:split の使い方、§1 (III)・(IV) の主張、solB B_jordan(c) の Hankel の記述はいずれも §5 と整合）。
- partC 冒頭の \providecommand（\cF、\Res、\pp、\Hank）は、pre_shisu07.tex に集約するなら移してよい（任意）。
