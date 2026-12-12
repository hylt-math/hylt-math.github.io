# 査読記録 A（front.tex、partA.tex §1〜§2、solA.tex）

## 範囲と方法
- §1（動機・Leibniz の補題・Szegő/Toeplitz・ホモトピー・地図）、§2 全体（A:lem:jpint〜A:prop:fourierseries）、問題 5 問と解答を一行ずつ検査。
- 前の巻の番号：基礎1（定理 2.29、定義 7.1、定理 7.8・7.19、命題 7.20）、基礎4（補題 2.1、命題 2.2、定義 2.3・2.10、定理 2.11・2.13・2.14、§2.6、定義 3.1・3.3・3.5・3.8、命題 3.4、定理 4.14・4.15、付録 A の定理 A.3・補題 A.4〜A.10、§5.1 (F1)〜(F4)、補題 5.2、定理 5.7・5.8、補題 5.11、定理 5.12、定理 5.13、系 5.14(c)(d)、§5.4、系 6.12）、指数定理1（定義 3.15、命題 3.16・3.25・3.27・4.5、定理 7.6）、指数定理2（定義 3.23、定理 3.25 は shisu02 の aux で確認）を ref テキストで照合：すべて正しい。
- 他節のラベル（B:prop:kernel、B:cor:pseudoloc、B:def:classical、B:cor:comm、B:cor:Hs(b)、C:thm:bddM(c)、C:thm:sobM(2)、D:lem:fmult、D:eq:sigmaPi、D:cor:reg など）の主張を grep で確認：使い方は主張の範囲内。§5（partC）での A:prop:fourierseries・A:thm:rellich・A:thm:sobemb・A:prop:multsob の使い方も主張の範囲内。
- 数値検算 rv_A.py（numpy・fractions）：問 A_resolv(a)、問 A_sign(a)、Gauss 関数の補題、Peetre の不等式（無作為 2 万点）、問 A_peetre(b) の最良定数 4/3、$\|\delta\|_{-1}^2=1/2$、補題 A:lem:jpint(a) の係数 $c_{k,\alpha}$（厳密）、命題 A:prop:fourierseries（$n=1$、$s=0,1,2$ で等号、$s=1/2,-1$ で比が 1 に近い）、補間の不等式。すべて合格。
- ビルド（rvA_build）：エラー 0、Overfull 0、未定義参照 0、109 頁。

## 見つけた問題と修正
| 重さ | 場所 | 内容 | 修正 |
|---|---|---|---|
| 欠落 | 命題 A:prop:fourierseries(b) の証明（左の不等式） | $\sum_m h(\xi-m)\le A_h$ を使うが、$A_h$ は $\sup_\eta\sum_m h(m-\eta)$ で定義。$h(\zeta)=2^{\lvert s\rvert/2}\jp\zeta^{\lvert s\rvert}\lvert\hat\chi(\zeta)\rvert$ は $\chi$ が複素数値だと偶関数とは限らない | $\chi,\chi'$ を実数値にとると明記し、$\hat\chi(-\zeta)=\overline{\hat\chi(\zeta)}$ から $h$ が偶関数であることを 1 文で補った（主張は不変） |
| 誤り（記述） | 命題 A:prop:Sbasic(d) の証明 | 「$\gamma\ne0$ なら $\lvert x\rvert\ge R$ でしか $0$ にならない」は逆（正しくは $\lvert x\rvert<R$ で $0$） | 「$\lvert x\rvert<R$ で $0$ である」に修正 |
| 不明瞭 | 補題 A:lem:supp(b) の証明 | 未定義の $V$ を参照し、(a) を使うことも書いていない | 「$f=1$ となる $F$ を含む開集合の上で $0$ なので、(a) により $0$」に修正 |
| 不明瞭 | 解答 A_delta(c) | 「命題 A:prop:dualsob(c) を $\ell=\delta$、$-s$ に使う」は誤解を招く（実際は同じ $s$ で使う） | 「$\ell=\delta$ に使う（$s$ はそのまま）」に修正 |
| 軽微 | §1.1 | 「§5 ではこの評価と…」が基礎4 の §5 を指すのに、この巻の §5 と読める | 「基礎4 §5 では」に修正 |
| 軽微 | §1「逆を作る考え方」 | $\R^n$ 上の変数係数では一様な楕円性が要る | 「（$x$ について一様に）楕円型なら」 |
| 軽微 | 定義 A:def:tempered の後 | $p=1$（$p'=\infty$）では「$Np'>n$」が意味をなさない | 「$p=1$ なら $N=0$ でよい」を追加 |
| 欠落 | front.tex「前提と読み方」 | 本文（主に partC・partD）が使う前の巻の番号のうち、基礎1 命題 7.20、基礎4 定義 2.10・3.1・3.5・3.8・補題 5.2・系 6.12、指数定理1 定義 3.15・命題 3.25・3.27・4.5 が一覧になかった。また引用の (L7)（微分同相の変数変換）が §5 冒頭にあることが書かれていなかった | 一覧に追加。「§2 の冒頭（微分同相による変数変換は §5 の冒頭）」と修正 |

数学の主張の意味を変えた箇所はない。ラベルは変えていない。

## 問題なしと確認した主な点
- Leibniz の補題（$(\xi+D_x)^\beta$ の二項展開と $\frac1{\alpha!}\partial_\xi^\alpha\xi^\beta$ の一致）、Toeplitz の恒等式 $T_fT_g-T_{fg}=-[\Pi_+,f](1-\Pi_+)g\Pi_+$、$P_f=T_f\oplus\id$。
- 反転公式（Gauss の補題、$J_\varepsilon$ の二通りの計算と変数変換の係数）、Parseval、畳み込み公式の $(2\pi)^n$ の因子、Plancherel の延長と $L^1\cap L^2$ での一致、$\Sch'$ 上の $\mathcal F(D^\alpha\ell)$・$\mathcal F(x^\alpha\ell)$ の符号。
- $H^s$ の基本性質、Peetre（定数 $2^{\lvert s\rvert/2}$）、双対性（共役線形の扱い）、掛け算の定数 $c_s(f)$ の $(2\pi)^{-n}$、Sobolev の埋め込みの定数、補題 A:lem:cptsupp（$C_1$、$C_2(R)$）、Rellich（高周波と立方体分割の評価）、補間、トーラス比較の $C_\chi$。
- 問題 5 問（★2）はいずれも本文で解け、解答は完全で正しい。
- front の★一覧（問 1, 2, 8・9, 12・13, 15, 17）は各ファイルの★問題と一致。規約表・地図表の \ref はすべて実在し、内容も本文と一致。

## 統括の判断が要る点（担当外を含む）
- ★問題は全巻で 8 問（A 2、B 2、C 2、D 2）。brief の目安「★必須 6〜7 問」を 1 問超える（総数 17 は範囲内）。
- 参考文献の Folland の章番号（第2・6・8章）は \tC のまま。brief では確信がなければ \tQ とあるが、標準的な章構成なので変更していない。
