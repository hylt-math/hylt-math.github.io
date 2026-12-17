# 指数定理7 担当 D 統合メモ（partD.tex（§6〜§7）・solD.tex・back.tex・check_D.py）

## ビルド
- `./build_D.sh` → main_D.pdf：errors 0、overfull 0、undef refs 0、multiply 0（underfull 49、partD/solD 分は 9 で軽微）。全 104 頁。
- §6 は p.66〜、§7 は p.75〜p.87（§6〜§7 で約 22 頁）。解答 solD は p.98〜p.101（約 3.5 頁）。back は p.102〜p.104。
- `python3 check_D.py` → "check_D: all OK"（大きな重みの公式と相対指数定理、sf の数え上げ、問 D_sf の公式と指数定理6 例 6.10、CP^1 の RS 指数（核・余核・Laurent 直接計算）、RS と bAPS の Gauss--Bonnet 照合、平坦対数の恒等式 Σ{r_i}∈[1,N−1]、GB の境界行列（自己随伴・固有値 ±(k+a)・指標根・h・η=0）、極座標の式の差分検査、bAPS の符号）。

## ラベル
- 節・小節：D:sec6、D:ss:dirac、D:ss:bAPS、D:ss:large、D:ss:btrace、D:sec7、D:ss:log、D:ss:local、D:ss:RS、D:ss:conj
- §6：D:prop:hatX、D:lem:integrand、D:prop:ker、D:rem:E、D:eq:extdim、D:thm:bAPS、D:cor:bAPS、D:ex:hzero、D:ex:S1、D:thm:large、D:fig:stair、D:prop:shift、D:prop:sf、D:rem:cyl、D:rem:total
- §7：D:def:logT、D:lem:logframe、D:prop:blowup、D:fig:blowup、D:prop:logb、D:eq:locconn、D:prop:local、D:rem:GB、D:lem:multiw、D:lem:adj、D:thm:RS、D:ex:CP1、D:rem:RSbAPS、D:cor:flatlog、D:conj:index
- 問題（6 問、★2）：pr:D_total（基本）、pr:D_sf（★標準）、pr:D_log（基本）、pr:D_GB（標準）、pr:D_RS（★標準）、pr:D_deg（標準）

## 確かめた前の巻の番号（/home/claude/ref で確認）
- 指数定理6：定義 1.3、定理 1.4(b)、系 1.5、例 1.7（ξ_{A_a}=½−{a}）、定義 2.1、命題 2.3、注意 2.6、命題 2.20、定義 2.21、定理 3.18(a)〜(d)、定義 6.7、定理 6.9、例 6.10、注意 6.11、定理 7.1。
- 指数定理1：定義 3.15、命題 3.27、定理 4.8 とその後の「曲線」の段落。
- 基礎2 定理 6.2・§6.3、基礎3 定義 6.12・命題 6.14・6.16・系 6.17（留数定理は既知の前提、基礎3 の 69 行目付近）、基礎4 補題 6.9・定理 6.10(c)・定理 5.8、基礎1 定理 4.22。
- 統合論文 v1 の番号（定理環境を数えて求め、shisu01 の引用と整合）：補題 12、定理 22、定理 25、系 26、定理 34、定理 92、予想 94（§10.4）。
- back.tex の「前提の巻」は、front・partA〜D・solA〜D を grep して作った（A・B・C の integ_notes の確認済み番号とも突き合わせた。A の notes にあって本文に出てこない番号（基礎4 定理 5.7、指数定理6 例 1.6・問 3・系 2.22 など）は載せていない）。

## 設計上の判断
- b 版 APS は熱核を新たに使わず、指数定理6 定理 3.18(b)(c)(d)・定理 1.4 に帰着した（X°=X̂_0、u=1+log x）。h の跳びは C:ex:dirac / C:cor:split とも独立に一致。
- 大きな重みの公式 D:thm:large、スペクトル流 D:prop:sf は D:prop:shift（x^{-α}Dx^α の境界作用素は A+α）で証明。x^{-α}Dx^α は形式的自己随伴でないので Dirac 型でない、と明記。
- §7 の Riemann 面の定理 D:thm:RS は、多重重みの補題 D:lem:multiw、共役線形 J（\bar⋆=−iJ）、Serre 双対性、RR で完全に証明。bAPS との整合は Gauss--Bonnet（\tC）による照合で、証明には使わない。
- 留数の規約は統合論文 §10.4 の ∇z^k=(k−r)z^k dz/z に合わせた（∇1=−r dz/z、計量 |z|^{−2r} の Chern 接続、自然な重み r、許される ⇔ r∉Z）。§2 の ∇e=Σr_i dlog z_i e は符号が逆で、\tQ を付けて注意した。
- 予想 94 は \tK で忠実に引用し、論文が自分で示したとする部分は「論文の主張」として紹介。n≥2 では予想のどの部分も証明していないと明記。「証明済み」とは書いていない。
- 予想の環境 conj は partD 冒頭で `\@ifundefined{conj}{\newtheorem{conj}[defn]{予想}}{}` により定義。
- partD で \tC に出典を付けた：Gauss--Bonnet（[dC]）、局所系（[Ha]）。

## 統合時に直すべき点（他担当・pre のファイルは触っていない）
1. `% REF` の置き換え：front.tex 87 行（表の節番号 §3〜§7）、partA.tex 259 行（D:thm:bAPS）・293 行・300 行、partC.tex 460 行（D:thm:bAPS）。front 40–41 行、partA 211・234・239・260・301・605・803 行付近の地の文の「§6」「§7」も \ref{D:sec6}・\ref{D:sec7} に。partB 710 行の「§6〜§7 の APS 指数定理の b 版」は内容は正しい（\ref 化のみ）。
2. partC.tex 460 行（C:ex:dirac）の「§6 では、ind_{±ε}D^+ を熱核で計算して」は事実と違う。§6 は熱核を使わず指数定理6 定理 3.18・定理 1.4 に帰着している（定理 D:thm:bAPS）。「§6 では指数定理6 の APS 指数定理から ind_{±ε}D^+ を求め」などに直す。
3. front の★一覧に D の ★ 問題 pr:D_sf、pr:D_RS を加える。
4. partD 冒頭の \providecommand（\Vb \bT \bTs \Diffb \Mel \specb \Lb \Hb \sigb \bdd \tK \cF \sfl）と conj 環境は pre_shisu07.tex へ移すのが望ましい（pre のコメントは「\cF は置かない」だが、C・D で使っている）。
5. 記法：A と D は \epsilon、B・C は \varepsilon。どちらかに統一。
6. 統合論文の留数の符号（§2 と §10.4）の食い違いは論文側の問題で、partD 本文と「つまずきやすい点」で注意済み。記号表に「留数 r：§10.4 の規約」を加えるとよい。
7. back.tex の [LMc]・[GS]・[GL] の巻・頁、[Me] の章番号、[dC]・[Ha]・[Hi] の節番号は記憶に基づく（\tQ 付き）。手元の版で確認できれば \tQ を外す。
8. 全ページの目視は §6・§7 の図（p.70 の階段図、p.76 の爆発図）と back だけ。統合後の全体目視は未実施。
