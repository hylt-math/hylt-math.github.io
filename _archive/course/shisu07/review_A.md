# 査読 R-A：front.tex・partA.tex（§1–2）・solA.tex

## 読んだ範囲と方法
- front.tex 全体、partA.tex 1–834 行、solA.tex 全体を一行ずつ検査。
- 前の巻の番号を /home/claude/ref/*.txt で照合：基礎1 補題 3.2(c)；基礎4 定義 3.1・3.3・3.5・3.8、命題 3.4(1)・3.6、定理 4.15（弱解を含む）、定義 5.1、補題 5.2(a)、定理 5.8、5.13、命題 5.17（$a_\pm$ は $|x|\ge R$ で定数、指数 $\frac12(\sgn a_+-\sgn a_-)$）；指数定理1 定義 3.15；指数定理3 定理 2.9（Plancherel、$\int|\hat u|^2\bar d\xi=\int|u|^2$）；指数定理6 表 1（$D^+=\sigma(\partial_u+A)$、$D^-=(-\partial_u+A)\sigma^{-1}$）、定理 1.4、例 1.7（$A_a=-i\partial_\theta+a$、固有値 $k+a$）、問 4（平坦な円柱の APS 指数 $-h(a)$）、定義 2.1(iii)、命題 2.3(d)（$\sigma_A=i\gamma(\xi)$）、定理 2.10(a)、命題 2.11(a)、補題 2.16・2.19、命題 2.20、定義 2.21。すべて主張と番号が一致。
- 論文 sec10.tex の予想 conj:index (I1)〜(I3) と §1 A:ss:why の紹介文を照合：一致（\tK つき）。
- 他担当のラベルとの整合：B:thm:specb、B:thm:fred、C:thm:asym、C:thm:relind、D:thm:bAPS の主張を読み、§1 の主定理 (I)〜(V) の予告と比べた。
- 検算 rv_A.py（numpy・fractions）：ALL OK（48 項目）。補題 A:lem:ode の評価と恒等式、命題 A:prop:cyl の定数、Weyl 列、(A:eq:twoweight)・例 A:ex:twoend の数え上げ、問 A_halfline2 の指数表、円錐の指標根と $\alpha=-n/2$ が許されない $n=2,4$、問 A_bLap の $\Delta_g=I(\Delta_g)+xQ$、問 A_bdf(c) の共役、命題 A:prop:indfam(f) の随伴公式（$S^1$ 上で b 密度・計量の重みつき、数値で）、(III) の反例。
- ビルド rvA_build（main.tex 全体）：errors 0 / overfull 0 / undef refs 0 / multiply 0 / rerun 0、104 頁。

## 見つけた問題と直した内容
1. **誤り**（partA §1 A:ss:main 主定理 (III)）：漸近展開を「$\beta>\alpha$ なら $u$ は指標根 $\lambda$（$-\beta<\Im\lambda<-\alpha$）の項の有限和と $x^\beta\Hb^\infty$ の元の和」と述べていたが、$\beta>\alpha+1$ では偽（例：$P=x\partial_x+x$、$Pu=0$ の解 $e^{-x}=1-x+\cdots$。指標根は $0$ だけだが $x,x^2,\dots$ が現れる）。また $\beta$ が許されない／$-\Im\Sigma_\alpha$ に当たると剰余は $x^\beta$ でなく $x^{\beta-\varepsilon}$。C:thm:asym の (a)(b) の区別に合わせ、「$\alpha<\beta\le\alpha+1$、$\beta$ は許される重み」のときの主張に限定し、$\beta>\alpha+1$ では $\lambda-il$ の項が現れ剰余は一般に $x^{\beta-\varepsilon}\Hb^\infty$ と一文を追加（主張の意味を弱めた変更）。
2. **軽微**（partA §1 冒頭の前提一覧）：使っていない基礎4 補題 A.15（du Bois-Reymond）を挙げ、実際に使う指数定理6 定理 1.4・命題 2.3・命題 2.11・補題 2.16・2.19・定義 2.21・問 4 が抜けていた。Fourier の規約の参照先「§2 の規約表」は誤り（§2 の枠にはなく表 A:tab:conv にある）。一覧を直した。
3. **軽微**（partA §2 冒頭・front「前提と読み方」の一覧）：指数定理1 定義 3.15、指数定理6 定理 1.4・定義 2.1・例 1.7 が抜けていた。追加した。
4. **不明瞭**（注意 A:rem:shisu6）：$t:=-u$ としていたが、表 A:tab:corr・規約表は $t=1-u$（$x=e^{u-1}$）。同じ注意の後半で $x=e^{-t}$ を使うので食い違う。$t:=1-u$（表を参照）に直した（$\partial_u=-\partial_t$ で以下の議論は不変）。

上のほかは誤りなし：Mellin の規約と Plancherel（$\Im\lambda=-\alpha$）、$x\partial_x\mapsto i\lambda$、許される重み $\alpha\notin-\Im\specb$、双対の重み、Dirac 型 $\specb(D^+)=i\operatorname{spec}A$、指数定理6 との向きの対応表、b 接束・b 密度・b 主シンボル・指標族の well-defined 性と随伴公式、各例の指標根、解答 6 問はすべて確認した。

## 統括の判断が要る点
- (III) の訂正は §1 の予告文だけで、C:thm:asym 本体とは整合するようにした。front の「この巻で分かるようになること」3 は文言上問題なし。
- 担当外で気づいた点：なし（B・C・D の定理文は §1 の予告と、上の (III) を除き一致）。
- 襟の存在の出典（Hirsch 第 4 章 §6）は \tQ のまま。
