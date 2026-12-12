# 査読記録：partB.tex（§4 Bott 周期性）・solB.tex

## 全体の判定
§4 の主張と証明は、brief.md の規約（$S^2=D_0\cup D_\infty$、内側の $v$ を外側の $f(z)v$ と貼る、$L=\cO(-1)\leftrightarrow z$、$\beta=h^*([L]-1)$、簡約外積 $a\wedge b$）と整合しており、Atiyah–Bott の議論が完全な形で書かれている。次の点はすべて確かめた。
- clutching：補題 clutchchar（(U4) からの特徴づけとホモトピー不変性）、clutchbasic (a)–(e)、$L\cong[\C,z]$ の向き（$s_0=z\,s_\infty$）、$[E,z^mf]\cong[E,f]\otimes\pr_2^*L^{\otimes m}$、$(\ell-1)^2=0$ の回転行列のホモトピー、すべての束が $[E,f]$ の形（命題 allclutch）。
- 一様近似：Fejér 核の性質、パラメータつき Fejér の定理（補題 paramint・unif による一様性）、Neumann 級数による可逆性の保存（系 laurent）。
- 次数の上げ下げ：$\lin_n(q)U_1$、$V_1\lin_n(q)U_1=q\oplus1$ の計算、補題 linshift (i)(ii) のブロック三角性、$(m,n)\to(m,n+1),(m+1,n+1)$ での $P$ の変化と $\nu_0$ の不変性。
- 1 次式の分解：レゾルベント等式、$p(z)Q=Q'p(z)$、$Q^2=Q$（半径をずらした二重積分）、補題 Lpm の固有値の議論（$a$ が特異な場合も含む）、定理 linsplit、$V_+$ の自然性・ホモトピー不変性。
- 逆写像：$\nu$ の well-defined 性（近似・$(m,n)$・表示 $F\cong[E,f]$。同型 $\Theta$ を $t\to0$ に縮めるホモトピーの $t=0$ での連続性を含む）、$\mu_R\nu=\id$、$\nu\mu_R=\id$（$\lin_1(z)$ の $Q=\mathrm{diag}(1,0)$）、抽象環 $R$ による循環の回避。
- 周期性：(P1) による像の特徴づけ、$S^1\wedge S^1\cong S^2$ と smash の結合性、$\Kc(Y)\cong\Kc(Y\times\C)$ の交換写像。
- 問題 B_linpt★・B_fejer・B_S2S2★：主張は正しく、解答は途中式まで完全（$Q_p$、$\operatorname{adj}M(\frac12)A$、$Q$ を数値積分でも検算、Fejér 係数・誤差評価 $e(4)<\frac12$ も確認）。
- 参照：partB/solB 内の B: ラベルの未定義なし。A: ラベルはすべて partA.tex に存在し、引いている主張（A:prop:clutch(a)(c)(d)(e)、A:prop:prodpt(b)、A:prop:betaL 等）と内容が合う。指数定理1 例 7.2(2)・例 7.4・例 7.5・定理 7.7、基礎1 例 7.5・7.9・10.4・§6.5、基礎4 §5 の番号は参照テキストで確認。

## 指摘と修正
| # | 箇所 | 重大度 | 内容 | 対応 |
|---|---|---|---|---|
| 1 | 定義 B:def:laurent | 誤り | 「$m'\le0$ のもの（$z$ の非負べきだけ）を多項式」は添字が逆（和は $k=-m$ から $m'$ なので、非負べきだけの条件は下端側）。 | 「$k<0$ の係数 $a_k$ がすべて $0$ のもの」に修正。 |
| 2 | 補題 B:lem:ell2 の証明 | 軽微（記号の衝突） | ホモトピー $h_t$ が同じ補題の主張の $h=[H]$ と衝突。 | $\chi_t$ に改名。 |
| 3 | 補題 B:lem:linearize(b) とその証明 | 軽微（記号の衝突） | $H_t$ が $H=\cO(1)$ と衝突。 | $J_t$ に改名。 |
| 4 | 補題 B:lem:onept の証明 | 欠落（小） | $\infty$ の近傍の逆像が開であることを「〜を含む開集合」とだけ書いていた。 | 逆像を 3 つの開集合の和として明示し、等号と開性の理由を書いた。§3 の命題 A:prop:Kc(a) と同じ主張であることも注記。 |
| 5 | 系 B:cor:per(b) の証明 | 不明瞭 | (P2) で $S^1=I/\partial I$ としたのに「$S^1=\R^+$（立体射影）」と書いていた。 | 同相 $t\mapsto\tan(\pi(t-\frac12))$ と命題 A:prop:Kc(b) を明記。 |
| 6 | 系 B:cor:per(c) の証明 | 欠落（小） | $a\boxtimes\beta\leftrightarrow a\wedge(\ell-1)$ に簡約外積の自然性を黙って使っていた。 | $\mathsf q^*$ で比べる 1 文を追加（同相は $\jmath$ と書き、$h=[H]$ との衝突を避けた）。 |
| 7 | 定理 B:thm:bott の後の段落 | 軽微 | §3 の命題 A:prop:KS2 がすでに $K(S^2)$ を初等的に計算していることに触れていなかった（読者が循環を心配する）。 | 1 文追加。 |
| 8 | 補題 B:lem:L の前 | 軽微 | 「これは 命題」の余分な空白。 | 削除。 |
| 9 | 解答 B_S2S2(d) 末尾 | 軽微 | $S^2\wedge S^2\cong S^4$ を理由なしに使用。 | 補題 B:lem:onept と立体射影による理由を追加。 |

ビルド：`xelatex -interaction=nonstopmode -output-directory=build_B main_B.tex` を 2 回。エラー 0、Overfull 0。未定義参照は A: ラベル（他担当）だけ。

## 編集判断が要る点
- 補題 B:lem:onept は §3 の命題 A:prop:Kc(a) と同じ主張。統合時に B 側の証明を削って参照だけにしてもよい（現状は注記つきで残した）。
- 系 B:cor:per(b)(c) は brief.md の想定（A:thm:les の自然性から導く）とは違い、smash 積の同相だけで導いている。数学的には正しく短いので、このままでよいと考える。
- 系 B:cor:per(b) の同型は $S^1\wedge S^1\cong S^2$ のとり方に符号の分だけ依存する（本文の注記どおり）。§5 の 6 項完全列などで符号を使う担当 C と、同じ同相を使っているか統合時に確認されたい。
- 問題は 3 問中 ★2（B_linpt、B_S2S2）。brief の「★1〜2」の範囲内。
