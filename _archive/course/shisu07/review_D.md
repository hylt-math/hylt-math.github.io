# 査読 R-D：partD.tex（§6–7）・solD.tex・back.tex

## 読んだ範囲と方法
- partD.tex 全 674 行、solD.tex 全 109 行、back.tex 全 62 行を一行ずつ検査した。前の R-D が止まる前に残した編集（git diff）も一つずつ確かめた。
- 他の節のラベルの主張を grep で読み、使い方が主張の範囲内か確かめた：B:prop:reg、B:thm:fred、B:cor:const、C:def:formal、C:prop:formal(c)、C:thm:asym(a)(b)、C:thm:relind、C:cor:split(a)(b)、C:ex:dirac、A:ex:dirac、A:ex:discdbar、A:prop:indfam(a)(b)、A:prop:dualw、A:lem:xpow、B:ss:Hb の固定データ。
- 前の巻の番号を /home/claude/ref で照合：指数定理6 定理 1.4、系 1.5、例 1.7（$u=0$ の端の境界作用素が $A_{a_0}$、$\int=a_1-a_0$）、注意 2.6、定義 2.21（拡張 $L^2$ 解、$D^-$ の $g=\sigma h$）と直後の注意、系 2.22、定理 3.18(a)〜(d)、定義 6.7（端点の規約）、定理 6.9、例 6.10、注意 6.11、定理 7.1。基礎2 §6.3 の式 (11)（$F=\dbar\partial\log h$）。一致。
- 統合論文 paper_cond_ja：予想 conj:index (I1)〜(I4) の文言、§10.4 の「枠組み」「既に証明されている部分」「証明すべきこと」、§2 の留数の規約（sec02 lem:res、$\nabla e=\sum r_i\dlog z_i\,e$、$c_1=-\sum r_i[D_i]$）を読んで照合。定理環境の通し番号を数え直し、補題 12＝lem:iso、定理 22＝thm:E、定理 25＝thm:K1、系 26＝cor:wall、定理 34＝thm:B、定理 92＝thm:K、予想 94＝conj:index を確認。本文の引用は一致し、予想を証明済みと書いた箇所はない。
- 申し送りの点：§6〜§7 で漸近展開 C:thm:asym を使うのは命題 D:prop:ker の 3 か所だけで、いずれも (a)（$\beta\le\alpha+1$）の範囲内（下の 1）。C:cor:split（$\alpha<\beta\le\alpha+1$ を仮定）を使う箇所（注意 D:rem:E、注意 D:rem:total、問 D_total の解答、問 D_RS(c) の解答）もすべて範囲内。§1 の主定理 (III) の制限と矛盾する使い方はない。留数の符号は §10.4 に合わせてあり、§2 との食い違いは本文（§D:ss:local）と「つまずきやすい点」(2) で注意済み。$\deg V=\sum r_i$ は §10.4 の規約で正しい（§2 の規約なら $-\sum r_i$ で、論文 lem:res の $c_1=-\sum r_i[D_i]$ と合う）。
- 検算 rv_D.py（numpy・fractions）：8850 項目すべて OK。定理 D:thm:large の式・単調性・跳び、問 D_sf (a)(b)(c)、命題 D:prop:sf と例 6.10、系 D:cor:bAPS の符号と問 D_total(c)、問 D_total(a) の $I(D,\lambda)^{-1}$ の式・1 位の極・留数の階数 $2h$（有限次元の模型で数値）、定理 D:thm:RS と問 D_RS(a)(b)（$\CP^1$ の 2 点で Laurent 係数を直接数え上げ）、問 D_RS(c) の表と解答の $Q=\rho_c^{-1}\dbar_V\rho_c$ による照合（$d_\cF=1$、$\rank\mathsf E=0,1$、$\beta\le\alpha+1$）、例 D:ex:CP1、注意 D:rem:RSbAPS、系 D:cor:flatlog の二つの式と問 D_deg(b)(c)、$\infty$ での留数 $d-r_0$、命題 D:prop:local (a)(b)(c)（差分）、問 D_GB (a)(b)(c)、命題 D:prop:logb の三つの式（差分）、問 D_log(a) の係数。
- ビルド rvD_build（main.tex 全体）：errors 0 / overfull 0 / undef refs 0 / multiply 0 / rerun 0、105 頁。

## 前の R-D の編集の確認
1. partD 命題 D:prop:ker：(c) に「$\varepsilon\le\frac12$ のとき」を付け、証明の冒頭で系 B:cor:const(a) により $\varepsilon\in(0,\delta)$ によらないことから $\varepsilon\le\frac12$ に帰着、(a) の漸近展開の $\beta=\varepsilon\le\frac12$。**正しい（残した）**。もとは $\alpha=-\varepsilon$、$\beta=\varepsilon$ で C:thm:asym(a) を使っていて、$\delta>\frac12$ のとき条件 $\beta\le\alpha+1$ を外れていた（欠落）。$-\Im\specb(D^\pm)=\mp\operatorname{spec}A$ の符号も例 A:ex:dirac と一致。
2. 注意 D:rem:E に「$0<\varepsilon\le\min(\delta,\frac12)$」、注意 D:rem:total に「系 B:cor:const(a) により $\varepsilon\le\frac12$ としてよい」。C:cor:split の仮定に合わせたもので**正しい（残した）**（欠落）。
3. solD 問 D_RS(c) の解答：もとは C:cor:split(a)（一つの重みの定理）を成分ごとの重み $(\alpha_1,\frac12)$ にそのまま使っていた（誤り：定理の範囲外）。$Q:=\rho_c^{-1}\dbar_V\rho_c$、$c=(0,\frac12)$・$(-1,\frac12)$、$Q$ の重み $\mp\frac14$ に書き直したもの。重みの対応（$m_2=1$ のまま）、$d_\cF=1$、$\rank\mathsf E=0$ と $1$、$Q$ の形式解 $\rho_c^{-1}z^{-1}e_1=e^{-i\theta}e_1$ をすべて検算し、**正しい（残した）**。
4. back.tex：前提の巻の節見出しが \ref{A:sec2} などこの巻の節番号の参照になっていたのを §2 などの文字に直した（出力の数字は同じだが意味が違う）、[統合] の「§\ref{A:sec2}（対数接続の留数の規約）」を論文の「§2」に直した、基礎4 に定義 3.8 を追加（front・partA で使用）、補題 A.15 を削除（本文に出てこない）。**正しい（残した）**（軽微）。
5. back.tex [LMc]：「本文では名を挙げていないが」と書き換えていたが、**誤り**：partA の §A:ss:map（証明の地図）に「Lockhart--McOwen と Melrose の方法による」とある。冒頭文の「この巻で実際に引いたものと、この巻の方法の出典（[LMc]）だけを挙げる」ももとに戻し、[LMc] は「§\ref{A:ss:map} で主定理の証明の方法（Mellin 変換・模型の逆・貼り合わせ）の出典として名を挙げた」に直した。

## 新たに見つけた問題と直した内容
6. **不明瞭**（partD 例 D:ex:S1）：「例 1.7 の Dolbeault 型の作用素で、片方の端だけを完全な b 計量の端に替えたもの」では、もう一方の端に APS 型の境界が残り §6 の設定（境界はすべて b 端）に入らない。「例 1.7 の円柱の $u=1$ の端を円板でふさぎ（$L$ と接続は円板の上に延ばす）、$u=0$ の端を完全な b 計量の端に替えたもの。境界作用素は $u=0$ の端の $A_{a_0}$ で、$a=a_0$」に直した（指数定理6 例 1.7 で $u=0$ の境界作用素が $A_{a_0}$ であることを確認）。
7. **軽微**（partD §D:ss:dirac の設定の後）：「B の §\ref{B:ss:Hb} では」と執筆担当名が本文に残っていた。「§\ref{B:ss:Hb} では」に直した。
8. **軽微**（solD 問 D_deg(a)）：「$q\in U\setminus U'$」の $U$ が未定義。「$q\in\Sigma\setminus U'$、$q\ne p_i$（$s$ の位数 $n_q\ne0$ の点）」に直した。

上のほかは誤りを見つけなかった。主な確認：定理 D:thm:bAPS の (a)(b)(c) は指数定理6 定理 3.18(b)(c)(d) と定義 2.21 の範囲内で、$\ind_{-\varepsilon}-\ind_\varepsilon=h$ の二つの証明（定理 3.18(d) と相対指数定理／C:cor:split(b)）は独立で整合している；系 D:cor:bAPS の符号；定理 D:thm:large の $N_\pm$ と単調減少；命題 D:prop:shift の $x^{-\alpha}Dx^\alpha$ が形式的自己随伴でないこと；命題 D:prop:sf の端点の規約（$p,q$ は許されるので端点は効かない）と注意 D:rem:cyl・問 D_sf(c) の $-\alpha=\int\dot\xi$；命題 D:prop:blowup・D:prop:logb；命題 D:prop:local（Chern 接続、平坦切断 $z^r$、重み $r$、指標根 $-ir$）；補題 D:lem:multiw（$I(P_\alpha,\lambda)=I(P,\lambda-i\alpha_i)$、余核の重み）；補題 D:lem:adj（部分積分の定数 2、$J$、$\bar\star=-iJ$）；定理 D:thm:RS（$k\ge m_i$、余核 $k\ge1-m_i$、Serre 双対性、RR）；注意 D:rem:RSbAPS の Gauss--Bonnet との照合；系 D:cor:flatlog；§D:ss:conj の予想の文言と論文の自己評価の紹介。

## 統括の判断が要る点
- §D:ss:btrace（\tC の概観）の「滑らかな核 $K_Q$（b 二重空間の上で多重斉次）」は、$\Psi_{\mathrm b}^{-\infty}$（小さい計算）なら b 二重空間の上で滑らかな核というのが正確。概観で証明に使わないので直していない。跡の欠陥公式の定数 $\frac i{2\pi}$ の符号は\tQ のまま（Mellin の規約による。手元の Melrose の本で確かめられれば外す）。
- back.tex の [LMc]・[GS]・[GL] の巻・頁、[Me] の章番号、[dC] 4-5 節、[Ha] 3.H 節、[Hi] 第 4 章 §6 は記憶に基づき\tQ 付き（D の統合メモ 7 のとおり）。
- 担当外：partC の例 C:ex:dirac は「$\varepsilon\le\frac12$ のとき」と C:cor:split の範囲を明記済み（R-C 側で処理されている）。front の★一覧に pr:D_sf・pr:D_RS は入っている。
