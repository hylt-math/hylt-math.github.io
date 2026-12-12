# 担当 C（§5〜§6、solC.tex）査読記録

対象：partC.tex、solC.tex。brief.md の規約（$\beta=[\C,\C,z]=h^*([L]-1)=h^*(1-[H])$、$H=[\cO(1)]$、$L=\cO(-1)$、$\lambda_E$ の偶部分が第 1 成分）との整合も確認した。

## 総評
数学的な誤り（主張が偽、または証明が成り立たない箇所）は見つからなかった。重点項目の判定：

- **射影束の定理**（C:thm:projbundle）：(b) は $H_E\otimes p^*E$ の消えない切断の Koszul 三つ組で正しい（$E=\C^{n+1}$ で $(1-H)^{n+1}=0$ に一致、Hatcher の $\sum(-1)^i\lambda^i(E)L^{r-i}=0$ とも同値）。(a) は有限閉被覆の個数についての帰納法 $Q(m)$、Mayer--Vietoris（C:prop:MV）、5 項補題で完全。$K^1$ は $S^1\times X$ への埋め込み（C:lem:S1、C:lem:S1free）で $K^0$ に帰着しており、帰納法の仮定の使い方（$A$、$C$、$S^1\times(\cdot)$）にも循環はない。$\Delta^1$ の四角の可換性は $\Delta^1$ の $K(X)$ 線形性（C:prop:deltalin(b) を経由）と自然性で示されている。一次独立性（単射性）は 5 項補題に含まれる。自明な場合は C:prop:XCP（$\CP^{k-1}\subset\CP^k$ の胞体と $J_!(a\boxtimes\beta^{\boxtimes k})=\pr_1^*a\,(1-H)^k$）。
- **Thom 同型**（C:thm:thom）：$h_!\varphi_E(a)=\bar p^*a\cdot\lambda_{-\bar H}(E)$ と、対 $(P(E\oplus1),P(E))$ の完全列＋射影束の定理（$E$ と $E\oplus1$）から $j=0$、$S^1$ との分裂列から $j=1$。Bott 周期性への依存は C:prop:XCP（系 B:cor:per(c)）を経由し、循環なし。
- **Koszul 複体の零切断外での完全性**：C:lem:koszul(a) の $(\ext_s+\iota_s)^2=|s|^2$ で完全。
- **$\beta$ の符号**：C:lem:CPcell で $j_!\beta=[\kappa(H,z_0)]=1-H=[L]-1$。A:prop:betaL と一致。
- 解答 5 問の計算はすべて手計算で再確認し正しい（check_C.py も 123 項目通過）。

## 指摘と修正（すべて partC.tex。ラベルは変更なし）

| # | 箇所 | 重要度 | 内容 | 修正 |
|---|---|---|---|---|
| 1 | C:thm:thom の証明（$j=0$、$[h^*\kappa]=\lambda_E$） | 欠落 | 引き戻した計量は「$\C^N$ からの埋め込み計量 $g$ の関数倍」であって $E$ に与えられた計量の関数倍ではない。C:lem:koszul(d) だけでは $\lambda_E$（与えられた計量）に届かない。また $\bar H\otimes\bar p^*E$ の計量が未指定だった。 | 計量をテンソル積で指定し、$[h^*\kappa]$ は計量 $g$ の Koszul 類に等しい → C:prop:lambda(a)（計量によらない）で $\lambda_E$、と 1 文追加。 |
| 2 | §6.2 末尾「$\chi[\pi^*E_0,\pi^*E_1,\sigma|_{S(E)}]$ に対応する」 | 欠落 | C:prop:DSP(a) の同一視（同相 $v\mapsto v/\sqrt{1+|v|^2}$）と、類の定義に使う $c_U$ が同じ写像を誘導することが示されていなかった。 | 両者の基点つきホモトピーを明示（$\infty$ での連続性の理由つき）。 |
| 3 | C:thm:thom の証明（$j=1$、$E\times S^1$ の分裂列） | 軽微 | 「同様に」で、$q^*=(J_E)_!$（C:lem:jtriple(b) はコンパクトな $Y$ の主張）が省略されていた。 | 商写像が $c_{E\times\R}$ であることを括弧で追加。 |
| 4 | C:lem:CPcell(a) の証明 | 軽微 | $\pi e_k=z\bar z_k/|z|^2$（$z$ は正規化されていない）。 | 式を訂正（比をとるので結論は不変）。 |
| 5 | C:lem:module(c) の証明 | 軽微 | 記号の混同「$Y=\emptyset$」→ 補題の記号では $W'=\emptyset$。 | 訂正。 |
| 6 | C:prop:XCP の証明冒頭 | 不明瞭 | 「二つの写像は…自己同型の差しかない」が日本語として不自然。 | 「$(1-H)^i$ の写像は、$H^i$ の写像に…自己同型を合成したもの」に書き換え。 |
| 7 | §5.5 冒頭 | 軽微 | 「は 定義」の余分な空白。 | 削除。 |

solC.tex は修正不要。

## 確認済みで修正不要としたもの（参考）
- C:thm:six の $K^0(Y)$・$K^1(X,Y)$ での完全性（$\Bott$ の全単射性と自然性）、C:prop:deltalin(a) の $\delta=(\bar\rho^*)^{-1}\bar j^*(\bar\iota^*)^{-1}$（写像 $\gamma$ と $S$ のつぶしの各等式を追跡）、C:prop:MV の代数的補題（3 か所の完全性）。
- 三つ組の積 $\mu$ の行列と $D_{t\cdot t'}=D_t\otimes1+\varepsilon\otimes D_{t'}$、C:lem:koszul(c) の符号 $(-1)^{|\omega|}$。
- 例 C:ex:disc、C:ex:RP2（$K^0(\R P^2)=\Z\oplus\Z/2$、$K^1=0$）、C:ex:torus、C:ex:thomL。
- 参照番号：partA/partB の参照先（A:cor:Kctriple(a)–(e)、A:prop:Kc(a)–(d)、A:cor:triple(a)(b)、A:cor:split、A:prop:prodpt(b)、A:prop:K1S1、B:cor:per(a)–(c) など）の項目記号は主張と一致。C 内の未定義参照 0。

## ビルド
`xelatex -interaction=nonstopmode -output-directory=build_C main_C.tex` を 2 回：エラー 0、Overfull 0。未定義参照は partA 内の `A:tab:conv`、`D:ss:chc`（他担当、想定内）のみ。

## 編集判断が必要な点
1. 定義 C:def:PE は $E=\operatorname{im}P$ に $\C^N$ の計量を入れ直すが、§6 では $E$ に計量が与えられている。現状は修正 #1 で C:prop:lambda(a) を経由して処理した。代わりに「§6 では $P$ を $E$ の与えられた計量に関して等長な埋め込みにとる」と規約化する案もある（どちらでも正しい）。
2. 問 C_torus (c) は例 C:ex:torus の本文とほぼ同じ内容（階数 $2^{n-1}$ の導出）。★問題としての重複を残すか、(c) を別の内容（たとえば $K^*(T^2\times\CP^2)$）に替えるかは統括判断。
3. C:thm:thom の主張では $j=1$ の $K(X)$ 線形性を述べていない（$j=0$ のみ）。指数定理4 で $K^1$ の線形性が要るなら補足が必要（現状の証明の範囲外）。
