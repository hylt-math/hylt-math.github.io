# review_C.md（査読 R-C：partC.tex・solC.tex、§4 Bott 類の指数）

## 読んだ範囲と方法
- partC.tex 全体（§4.1〜§4.6、つまずき、問題 4 問）と solC.tex 全体を一行ずつ検査。
- 前の巻の番号を /home/claude/ref/*.txt で確認：指数定理1 例 7.4・例 7.5・§7.3、指数定理2 系 3.26(a)(c)・系 3.27(a)(c)・補題 5.7(a)・定義 5.6・補題 5.14(a)・補題 5.17(a)(c)(d)・定義 6.3・命題 6.4(b)(c)・命題 6.1(a)(b)(c)・系 6.6、指数定理3 例 7.11(1)(3)、基礎4 例 3.11・定理 5.7・定理 5.13(a)(b)・定理 6.2(a)・系 6.4、基礎1 例 5.13・定理 7.8。すべて主張どおり。
- 使っている A・B のラベル（A:lem:homog、A:lem:zeroext、A:def:jstar、A:lem:homclass、A:def:homtriple、A:def:indU、A:cor:excision、A:thm:inda、A:prop:calA、B:G3、B:def:Gind、B:lem:Gindbasic、B:prop:Ghtpy、B:def:Gsymb、B:lem:Gsymb、B:def:Gtriple、B:lem:Gtriple、B:thm:Gexc、B:thm:Gmult、B:lem:Gquant、B:cor:Gfree、B:def:P1）の主張を grep で確認し、使い方が主張の範囲内であることを確認。
- 検算 rv_C.py（numpy のみ、9 項目すべて OK）：$|z|=3/4$ 上の $b$ の巻き数 $+1$、$c_-$ の巻き数 $+1$、$(\ext_w+\iota_w)^2=|w|^2$、余計量を $c$ 倍したときの随伴 $\iota=c\,\iota^0$、立体射影 $\gamma_S$ の計量 $\phi^2|\dd x|^2$ と $\dd h=\pm\phi^2x\cdot\dd x$（南・北）、$q'_1=-s_k^-$、$\sigma(\dd+\dd^*)=\ext_{i\xi}+\iota_{i\xi}$。

## 重点項目の判定
- **Bott 類の符号（Toeplitz との比較）**：正しい。$b$ は $\xi>0$ 側で 1、$\xi<0$ 側で $e^{2\pi i\kappa(x)}$ で、$\partial U$ を反時計回りに回ると巻き数 $+1$（$z$ と同じ）。斉次化すると $(1,c_-)$、$\wind c_-=1$、例 7.11(3) で $\ind P_{1,c_-}=1$。$[\sigma_{P_f}]=\langle f,1\rangle=-\langle1,f\rangle=-j_{I*}\beta_I$ も (i)(iii) から正しい。指数定理1 例 7.5（$\int_\C\ch\beta=-1$、向き $\dd x\wedge\dd\xi$）・§7.3（$\int\ch_1=\wind f$、$\indt=-\wind f$）・定理 7.10 の $(-1)^n$ と整合（注意 C:rem:bottsign）。
- **同変な Bott 類の構成**（C:def:Rktriple〜C:lem:Rk、C:def:bk）：正しい。貼り合わせ関数 $\tau(x)=s(x,0)$ の同変性・滑らかさ、$\hat s$ の連続性（$|x|\ge\rho_2$ で $\tilde s=\tau$）、延長によらないこと（同変な切除）、合成 (j) の $\hat\tau$ の well-defined 性を確認。欠落 1 件（下記）。
- **$x_1=x_2=1$ の局在化**：正しい。$\sigma_1(\dd+\dd^*)=i(\ext_\xi-\iota_\xi)=\ext_{i\xi}+\iota_{i\xi}$（$\iota$ 共役線形）に実の $r\,\dd h$ を足す変形、極の座標での $t_S=\ext_w+\phi^{-2}\iota^0_w$（$w=\phi^2x+i\xi$）、$\iota=\phi^{-2}\iota^0$（指数定理2 補題 5.17(d) の向き）、北極の $-s_k^-$ と $e^{i\pi r}$ の変形、すべて検算で一致。非同変で $\chi(S^k)=1+(-1)^k$、$O(1)$ の $g=-1$ で指標 $2=1+1$、$SO(2)$ で $2=1+1$ と Lefschetz 数とも整合。$O(1)$ の $\ind(\kappa_1^-)=-\sgnrep\,x_1$（brief の $\lambda^-=-\mathrm{sgn}\otimes\lambda$）と $1-\sgnrep=(1-\sgnrep)x_1$、$\dim x_1=1$ から $x_1=1$。$SO(2)$ は $R_{\pi r}$ が群と可換で $2y=2$、$R(SO(2))$ が自由 Abel 群で $y=1$。
- 循環：§4 は §3（B）と指数定理3 例 7.11 のみを使い、§5 以降を使わない（C:rem:bottsign の照合は証明に使わないと明記）。

## 見つけた問題と直した内容
1. **欠落（直した）** 補題 C:lem:Rk(g) の証明：三つ組の積 $\mu$ は随伴 $s^*$ を含むが、延長の束 $E_l$ の計量は任意で、同一視 $E_l|_W\cong W\times V_l$ は等長と限らないため、「$T^*W$ の上で $\mu(\hat s_1,\hat s_2)=\mu(s_1,s_2)$」は一般には成り立たない。計量を $W^0_a$（$\pi(Z(s_a))$ の $G_a$ 不変な近傍）の上で $V$ の内積に一致するように $G_a$ 不変な切り落とし関数で混ぜて選び、$W_a$ を $W^0_a$ に替えても延長であること、同変指数が計量によらないこと（B:lem:Gtriple(a)）を 1 段落補った。主張は不変。
2. **軽微（直さず）** 記号の重なり：§4.1 の補助関数 $\kappa(x)$、$\mu(\xi)$、$\lambda$ が後の Koszul 三つ組 $\kappa_k$、三つ組の積 $\mu$、$\lambda_{\C^k}$ と同じ文字。$\theta$ は $S^1$ の座標と §4.2 の切り落とし関数、$R$ は半径・回転 $R_\phi$・$R(G)$、$h$ は高さ関数と $a^{-1}ga$。小節ごとに局所的で誤読の恐れは小さいが、統括の判断で $\kappa(x)\to$ 別文字等にしてもよい（他の文字も §4 内で使用中のため今回は変えていない）。
3. **軽微（直さず）** 補題 C:lem:Rk(e) で「同型な三つ組は同じ類」を暗黙に使う（integ_notes_C の自信のない箇所）。指数定理2 の三つ組の関係（同型）そのものなので問題なし。

## 問題・解答
- C_pair、C_S1、C_O2、C_minus：主張・解答とも正しく、★2 問（C_pair、C_S1）は本文の道具だけで解ける。C_minus(b) の $\varsigma R_\phi\varsigma^{-1}=R_{-\phi}$ と非同変性の判定、(c) の $(-\sgnrep)^{\otimes2}=\det|$ も確認。

## ビルド
- rvC_build（partC.tex 修正後の最新版）：エラー 0、Overfull 0、未定義参照 0、多重定義 0、101 頁（Underfull 50 は全体の数）。

## 統括の判断が要る点
- 上記 2 の記号の重なりを直すかどうか（任意）。
- 担当外：なし（B:thm:Gexc・B:thm:Gmult(b) の主張は C の使い方に合っている）。
