# integ_notes_D.md（担当 D：§5・§6、solD.tex、back.tex）

## 進み具合
- [開始] brief.md を読んだ。前の巻の書式を確認中。
- [設計] A・B・C の主張を読み、§5・§6 の証明の設計を決めた（下の「設計メモ」）。
- [§5.1] 余接束の標準的な向き（D:lem:orient）と T^*V の構造（D:lem:TV）を書いた。
- [§5.2] Thom 写像（D:def:thomV）とその性質（D:lem:thomtriple）を書いた。
- [§5.3] V の Y への埋め込み（D:lem:iota）と Thom 同型との整合（D:thm:thomcomp）を書いた。図 D:fig:sphere。
- [§5.4] 管状近傍（D:lem:tube、証明つき）、D:def:indt、D:thm:main、D:cor:indep、D:cor:axioms を書いた。
- [§5 末] つまずきやすい点と問題 D_orient（★基本）、D_trivial（標準）を書いた。
- [§6.1 前半] §6 冒頭、ch_c の性質（D:lem:chc）、正規化（D:lem:normal）、積の Chern 指標（D:lem:thomch）を書いた。
- [§6.1 後半・§6.2] ファイバー積分（D:lem:fubini）、D:lem:indtint、D:thm:coh、注意 D:rem:cited を書いた。
- [§6.3] 例 D:ex:toeplitz、命題 D:prop:odd、例 D:ex:odd、D:ex:euler、命題 D:prop:RR、例 D:ex:RR（CP^1）、D:ex:dirac を書いた。
- [§6 末] つまずき（5 項目）、問 D_toep（★標準）、D_odd（標準）、D_RR（発展）。partD.tex 完成。
- [solD] solD.tex（§5・§6 の解答 5 問）を書いた。
- [back・検算・ビルド] back.tex、check_D.py（197 項目 OK）を書き、main_D をビルド：エラー 0、Overfull 0、未定義参照 0、100 ページ。
- [仕上げ] D:prop:RR のシンボルを基礎4 例 3.12 の引用に直し、integ_notes を整理。再ビルド：エラー 0、Overfull 0、未定義参照 0、100 ページ。

## 依拠する A・B・C の主張（実際の形を写したもの）
- A:thm:inda (a) $n\ge1$ で $\inda[E_0,E_1,\sigma]_{\hom}=\ind[\sigma]$（$\sigma$ は $S^*X$ 上の連続な可逆切断）。$n=0$ では $\inda(\sum k_x[\{x\}\times\C])=\sum k_x$。(b) 楕円型 $P$ で $\inda[\sigma_P]=\ind P$。(c) 全元が $[\sigma_P]$（$P\in\Psi^0_{cl}$）。
- A:def:homtriple $[E_0,E_1,\sigma]_{\hom}=[\pi^*E_0,\pi^*E_1,m\sigma]$、$m=\min(|\xi|,1)$。A:lem:homclass (b) ホモトピー不変。
- A:lem:triplerep (b) 全元が $[E_0,E_1,\sigma]_{\hom}$。
- A:lem:zeroext $\hat T$ の非同型点集合が開集合 $W$ のコンパクト部分集合に入れば $j_![\hat T|_W]=[\hat T]$。
- A:def:jstar $j_\natural(x,\xi)=(j(x),\xi\circ dj^{-1})$、$j_*=$（移送）∘（零延長）、$(j'j)_*=j'_*j_*$、三つ組の公式。
- A:prop:indabasic (a) 規格化、(c) 非交和で加法的。
- A:def:indU $\ind_U=\inda^X\circ j_*$（埋め込みによらない）。閉多様体なら $\ind_U=\inda^U$。
- A:cor:excision 開埋め込み $i:U\to V$ について $\ind_V\circ i_*=\ind_U$。
- A:thm:maincoh（D:thm:coh で示す主張）：$T^*X$ の向き $dx^1\wedge d\xi_1\wedge\cdots>0$、$\inda(a)=(-1)^n\int\ch(a)\pi^*\Td(T_\C X)$。
- B:def:twistprod, B:lem:twistprod：$G$ 三つ組 $s'$ について $[\pi^*G_0,\pi^*G_1,\mu(m(\xi_H)\sigma(\xi_H),s'(\eta))]=a\cdot s'_c$。$H$ は任意の水平部分。
- B:cor:Gfree (b)：$\ind^F_G(s')=1$ なら上の類の $\inda^Y$ は $\inda^X(a)$（$n\ge1$、$d\ge1$）。
- C:cor:Gbott (a) $E^k_0|_{\R^k}=\R^k\times\Lambda^{ev}\C^k$ 等、$O(k)$ は $\Lambda g$、$\beta_k(x,\xi)=\ext_{x+i\theta_k(x)\xi}+\iota_{\cdots}$（C:def:bk、$\theta_k$ は $|x|\le1$ で 1、$O(k)$ 不変）、非同型点は原点の零ベクトルだけ。(b) $\ind^{S^k}_{O(k)}(b_k)=1$。
- C:thm:bottn $\ind_{\R^k}(\lambda_{\C^k})=1$（$k\ge1$）。C:lem:kappa (a) $\Lambda g\,\ext_w\Lambda g^{-1}=\ext_{gw}$。

## 設計メモ
- D:lem:TV は $\Phi_{g,H}:T^*V\to Z=T^*X\oplus V_\C$、$(\zeta)\mapsto(\xi_H,v+iw)$。向きを保ち、$(g,H)$ を変えても引き戻しは固有ホモトピーで不変。
- D:def:thomV $\theta_V(a)=\Phi^*\Delta^*(a\boxtimes\lambda_{V_\C})$。Thom「同型」とは呼ばない。
- D:thm:thomcomp は $Y=P\times_{O(k)}S^k$、$\jmath(v)=[p,p^{-1}v]$（縮約 $\iota_u$ との衝突を避けて $\jmath$ に改名）、$H^V=d\iota^{-1}H$。
- D:def:indt の管状近傍は本文で証明（逆関数定理とコンパクト性）。
- §6：$\ch_c$ の性質（滑らかな三つ組での式、微分同相、零延長）、積の公式（回転 $c'$ と接続の補正 $-dc'\otimes J$）、Fubini。7.20(d) は【文献】。奇数次元の消滅は 7.20(d) を使わずに示す。

## ファイル・分量
- partD.tex：§5（pp.67–75、約 9 ページ、図 1：D:fig:sphere）、§6（pp.76–86、約 11 ページ）。
- solD.tex：§5・§6 の解答（約 2.5 ページ）。back.tex：次に読む巻・参考文献・【文献】一覧・記号表（約 5 ページ）。
- main_D.tex（front＋partA〜D＋solA〜D＋back）を build_D/ で xelatex 2 回：エラー 0、Overfull 0、未定義参照 0、全 100 ページ。
- 問題：D_orient（★基本）、D_trivial（標準）、D_toep（★標準）、D_odd（標準）、D_RR（発展）＝ 5 問、★ 2。巻全体では A〜C の 14 問（★6）と合わせて 19 問（★8）。brief の巻全体の目安 16〜18 問を 1 問超える。
- 新しいマクロ（partD.tex 冒頭の \providecommand）：\Lev、\Lodd、\Om、\Vc、\thom。統合時に pre_shisu04.tex へ。

## 他担当への REF（統合時に \ref に直すもの）
- front.tex「最短で読むなら」§5〜§6：定理 D:thm:thomcomp、定義 D:def:indt、定理 D:thm:main、定理 D:thm:coh（証明は §5 の主定理まで、§6 は D:lem:thomch の第 2・3 段を初読で飛ばしてよい）。
- front.tex ★問題：§5 は問 \ref{pr:D_orient}、§6 は問 \ref{pr:D_toep}。
- partA.tex 36・47・48・86・120・121 行、partB.tex 619 行、partC.tex 472 行の REF-D コメント：ラベルはすべて partD.tex にある（D:def:indt、D:thm:main、D:thm:coh、D:thm:thomcomp、D:cor:axioms）。

## 引用（【文献】）と使い場所（D の分）
- 指数定理2 命題 7.20(d)（前の巻で【文献】：Bott–Tu 第I章 §6・§12、Milnor–Stasheff 第14章 \tQ）：D:thm:coh 第 1 段、D:prop:RR。主定理 D:thm:main は依存しない。$\R^{n+1}$ の超曲面では 7.20(c) で足りる（D:rem:cited）。
- Bott–Tu 第I章 §6（ファイバー積分の局所的な定義）：§6.1 の D:lem:fubini の前。
- Atiyah–Singer III、Lawson–Michelsohn 第III章 \tQ：D:ex:euler（Euler 類への書き直し）、D:ex:dirac（$\Ahat\ch(E/S)$ への書き直し）。例だけで、定理の証明には使わない。
- Lang 第IV章 \tQ：管状近傍の参考（D:lem:tube は本文で証明）。
- 前の巻：基礎1 定理 1.14・7.8・7.19・10.2(i)、例 9.3(2)、§10.4、付録 定理 A.7；基礎4 例 3.11、系 6.12(a)(b)；指数定理1 定義 2.7、命題 2.3・2.6・2.8、定義 3.15、定理 4.1・4.8、§7.2・§7.3、注意 7.11；指数定理2 系 3.27、定義 5.6、補題 5.7、命題 5.9、系 5.10、命題 6.1、定義 6.3、命題 6.4、定理 6.5、系 6.6、補題 7.5・7.9・7.11、定義 7.4、定理 7.10、系 7.19、命題 7.20、注意 7.21；指数定理3 例 7.11。番号は /home/claude/ref/*.txt で grep して確認した。

## 検算（check_D.py、197 項目すべて OK）
- Todd の係数、$(1-e^x)/x=-e^x\Td(x)^{-1}$、RR の根ごとの恒等式 $\Td(x)\Td(-x)e^x\Td(x)^{-1}=\Td(x)$、$(-1)^{N+q}=(-1)^n$。
- 向きの符号：$(-1)^{m(m-1)/2}$、$\alpha_X$ の次数 $(-1)^n$、RR の向き $(-1)^m$（座標変換のヤコビ行列）、D:lem:TV の剪断の行列式 1。
- D:lem:thomch の行列：交差項の消去、$J=BA^*$ の非対角成分、$J^*=-J$、ユニタリの場合の $J\mu'=\cos c\,B-\sin c\,A$ と $\mu'$ のユニタリ性、$\mu(\sigma,0)$ の可逆性。
- Toeplitz：$\int\ch_c=\wind f-\wind g$ の数値積分（3 例）と、有限の窓で数えた $\ind P_{z^a,z^b}=b-a$（$-3\le a,b\le3$）。
- RR：曲線の $d+1-g$、$\CP^1$、$\CP^2$ の $\chi(\mathcal O(d))=(d+1)(d+2)/2$、問 D_RR(b)。

## 自信のない箇所
- D:prop:RR 第 1 段のシンボルは基礎4 例 3.12（$\sigma_{\dbar}=i\xi^{0,1}\wedge$、$\sigma_{\dbar^*}=-i\iota(\xi^{0,1})$）で確認し、本文もそれを引用する形にした。
- D:prop:RR 第 4 段の「共役束の Chern 根は $-x_j$」は分解原理（指数定理1 命題 2.3）と $\bar L\cong L^*$ による短い議論で済ませた。
- 参考文献の章番号（Lawson–Michelsohn 第III章 §8〜§13・§12、Milnor–Stasheff 第14章、Lang 第IV章、Palais、Atiyah『K-Theory』、Higson–Roe、Hörmander III 第19章、Shubin 第I章、Reed–Simon、Bröcker–tom Dieck）は記憶に基づく。\tQ を付けた。
- 「次に読む巻」の表は後の巻の構成が未確定なので目安として書いた（指数定理3 の back.tex と同じ断り書き）。

## 直してほしい点（A〜C、front）
- front.tex 34 行：基礎1「付録 A.5」とあるが、§5 で使うのは付録 定理 A.7（Whitney の埋め込み定理・弱い形、【証明あり】。ref で確認）。また基礎1 定理 2.26（Whitney、【文献】Lee）は D では使っていない（A.7 で足りる）。
- front.tex 前提一覧に D で使うものが抜けている：基礎1 §9（例 9.3(2) の枠束）・§10（定理 10.2(i)、§10.4）、基礎4 例 3.11・系 6.12、指数定理1 §2（定義 2.7、命題 2.3・2.6・2.8）・定義 3.15・定理 4.1・4.8・注意 7.11、指数定理2 補題 7.5・7.9・7.11、指数定理3 例 7.11。また「指数定理1：記号・規約と例でだけ使う」は、§6 で指数定理1 §2 の特性類の命題を証明に使うので「§2 の特性類と §7 の記号・規約・例で使う」などに直したほうがよい。
- front.tex 41 行：「管状近傍定理（§5）」は引用とされているが、§5 では補題 D:lem:tube として証明した（Lang は参考に挙げただけ）。引用の一覧から外すか「証明つき」と書き換えてほしい。
- partA.tex の (K)（コンパクト自己随伴作用素のスペクトル分解、Reed–Simon I 第VI章 \tC\tQ）は、基礎4 定理 A.12（【証明あり】、ref で確認）と同じ主張。前の巻の定理として引けば【文献】が一つ減る（back.tex の一覧ではその旨を併記した）。
