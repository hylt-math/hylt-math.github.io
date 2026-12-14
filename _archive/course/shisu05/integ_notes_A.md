# integ_notes_A.md（担当 A：front.tex、§1〜§2、solA.tex）

## 進み具合
- [1] brief.md と前の巻の番号を確かめた（下の「確認した引用番号」）。pre_course.tex をコピーし、pre_shisu05.tex を作った（第4巻版に \Ind \cW \cU \cE \cL と \Diff \Fred \Iso \pr を追加）。
- [2] front.tex を書いた：表紙、ゴール、前提と読み方、★一覧、目次、規約表 A:tab:conv。
- [3] partA.tex §1 を書いた：例 3 つ、主定理 3 つ、第4巻との対応表と図、つまずき、問 A_gauge。
- [4] partA.tex §2 を書いた：2.1 Hilbert 束、2.2 指数束、2.3 族の擬微分作用素、2.4 族の $\cA$、2.5 族の解析的指数。つまずきと問 5 問（★2）。
- [5] solA.tex に 6 問の解答を書いた。問 A_toep(b) の文は $L^2(S^1)$ の内積の規格化 $(e_k,e_l)=2\pi\delta_{kl}$ に合わせて $(g,k_w)=2\pi g(w)$ に直した。
- [6] ビルド完了：build_A/main_A.pdf、35 頁。エラー 0・Overfull 0・未定義参照 0（フォント形状の警告だけ）。§1 の図は画像で確かめた（8 頁）。

## 確認した引用番号（ref テキストで確認）
- 指数定理2：定義 3.1、命題 2.9 とその後の注意（ユニタリ枠）、(T1)〜(T5)、補題 2.3(a)(b)、補題 2.10、命題 2.11、系 2.12、系 2.15(a)、補題 2.23、命題 2.24(a) の証明、命題 3.3(b)(c)(d)、命題 3.15(a)(b)。
- 指数定理3：§1.2（Fourier 係数の規格化）、定義 5.9・5.10、補題 5.3・5.4・5.5・5.11・5.12、命題 5.13・5.16、系 5.17、定理 5.6（主張と証明の第 1〜6 段）、定理 5.29(4)（Rellich）、命題 5.31(a)〜(d)、§5.5 の核のノルム $\|K_R\|_{(j)}$、定理 3.23、補題 3.25、(M1)〜(M7)、系 6.7、定理 6.10(a)(b)(c)、命題 6.12(a)、命題 7.1、定義 7.2、補題 7.3・7.4。
- 指数定理4：定義 2.1・2.6・2.10、命題 2.7(a)〜(e)、定理 2.2、補題 2.11・2.12（証明）・2.14、定理 2.15。
- 基礎4：§5.1 (F1)〜(F4)、補題 5.6、定理 5.8(a)(b)、系 5.9、定理 5.12、§2.2 の Sobolev ノルム。

## 設計メモ（担当 A の判断。統合時の注意）
- **Kuiper は使わない。** 指数束は有限次元の安定化 $(\cW,\iota)$ で定義する：$\Ind T:=[\Ker(T\oplus\iota)]-[\cW]$（A:def:Ind）。安定化によらないことは A:lem:Indwd。
- **Hilbert 束には「型」がある**（A:def:hilb）。型は開被覆とチャートの組で、変換は強連続・局所有界、随伴も強連続とだけ仮定する。作用素の族の連続性は、同じ型のチャートで見た作用素ノルムの連続性（A:def:contfam）。Sobolev の族 $\mathcal H^s(Z/B;E)$ の変換が強連続でしかないので、この形にした。
- **$C^{0,\infty}$**：$B$ について連続、ファイバー方向に滑らか（$X$ 方向の微分がすべて $B\times X$ 上連続）。ファイバー束の変換は $C^{0,\infty}$ な $\Diff(X)$ 値（A:def:fibbdl）。縦に滑らかな束は「族の自明化」$\tau=(V_\tau,\Theta_\tau,E_\tau,\Phi_\tau)$ で定める（A:def:vsbdl）。
- **族の擬微分作用素**（A:def:famX、A:def:family）：固定した $X$ の上で、局所化データ $D$ に関する局所シンボルがセミノルムで連続、剰余の核が $C^j$ で連続な族。座標変換のパラメータ版は A:lem:paramcoord（恒等写像に近い $h_\lambda$ に帰着し、大域的な微分同相に延ばす）。
- **Sobolev の Hilbert 束**は $\Lambda_s$ の内積で作る（$\Lambda_0:=1$）。階数の引き下げ $L=1+Q^*Q$ は作用素の族として連続であることだけ示した。全シンボルとしての連続性は示していない（A:lem:orderred の注意）。
- **$\cA(Z/B)$**（A:def:famA）：各 $A_b\in\cA(Z_b)$ で、作用素ノルムで連続な族。族の本質的ノルムは 1 の分割と A:lem:strong(b) で示した（A:prop:famA(c)）。
- **$\Ind[\sigma]$**：$\sigma(A)=\sigma$ となる Fredholm な $A$ をとって $\Ind A$（A:lem:Indsigma）。$\inda^{Z/B}$ は第4巻の補題 2.11・2.12 をそのまま移して作る（A:thm:famind）。$s$ によらないことは滑らかな安定化で示した。
- **$K(B)$ 加群**は $\pi^*V$ とのテンソル積で定める。$n=0$（有限被覆）の場合は $\pi_*$ で読む（A:rem:n0）。

## 成果物
- front.tex、partA.tex（§1〜§2、約 815 行）、solA.tex（6 問）、pre_shisu05.tex、pre_course.tex、main_A.tex、build_A/main_A.pdf。
- 問題：§1 が A_gauge（基本）。§2 が A_stab（★基本）、A_sflow（標準）、A_toep（★標準）、A_comp（標準）、A_module（標準）。計 6 問で★は 2 問。

## 主なラベル（B・C・D が使うもの）
- §1：A:sec1、A:ss:families、A:ex:sflow、A:ex:toep、A:ex:torus、A:ss:main、A:thm:main、A:thm:maincoh、A:thm:bismut、A:ss:map、A:tab:vol4、A:fig:map。
- §2.1 Hilbert 束：A:ss:hilb、A:def:hilb、A:lem:strong(a)(b)、A:def:contfam（和・合成・Neumann による逆・引き戻し・ホモトピー・有限階数の束 $V$ とのテンソル積）、A:lem:kerbdl(a)(b)、A:lem:split、A:lem:constrank。
- §2.2 指数束：A:ss:Ind、A:def:stabilizer、A:eq:rank、A:lem:stab(a)(b)(c)、A:def:Ind、A:lem:Indwd、A:rem:fd（有限階数なら $\Ind=[\cH_0]-[\cH_1]$）。
  - **A:prop:Ind**：(a) ホモトピー不変性、(b) 引き戻し、(c) 直和・合成・可逆なら 0、(d) コンパクト摂動、(e) $\dim\Ker$ が一定なら $\Ind T=[\Ker T]-[C]$（$H_1=\operatorname{im}T\oplus j(C)$ となる任意の $(C,j)$。$C=:\Coker T$）、(f) 1 点、(g) $\Ind(T\otimes1_V)=\Ind T\cdot[V]$。**D は (e) を使う。**
- §2.3 族の擬微分作用素：A:ss:famPsi、A:C1、A:def:fibbdl、A:def:vsbdl、A:lem:approx、A:lem:vsmooth、A:def:famX、A:lem:paramcoord、A:eq:Tla、A:prop:famX、A:lem:pullback、A:def:Hs、**A:def:family**、A:prop:famL2(a)〜(f)、A:lem:famOp、A:lem:orderred。
- §2.4 族の $\cA$：A:ss:famA、**A:def:famA**、A:lem:fibnorm、A:eq:normcomp、**A:prop:famA**(a)〜(e)。
- §2.5 族の解析的指数：A:ss:famind、A:def:famhom、A:lem:famhom、A:lem:Indsigma(a)〜(e)、**A:thm:famind**(a)〜(f)（(a) 一意性、(b) 楕円型の族の指数束 $=\inda[\sigma_P]$ で $s$ によらない、(c) 全射性、(d) $K(B)$ 加群、(e) 引き戻し、(f) 1 点なら第4巻の $\inda^X$）、A:rem:n0、A:cor:kercoker。
- front：A:tab:conv。
- 問題キー：pr:A_gauge、pr:A_stab、pr:A_sflow、pr:A_toep、pr:A_comp、pr:A_module。

## 決めた記号
- $C^{0,\infty}$（$B$ について連続、ファイバー方向に滑らか）。$T_vZ$、$T^*_vZ$、$B^*_vZ$、$S^*_vZ$（縦の接束・余接束・単位球束・単位球面束）。
- 族の自明化の集合 $\mathcal T_E$、$\mathcal T_{E,F}$。
- $\mathcal H^s(Z/B;E)$（Sobolev の Hilbert 束）、$\mathcal L^2:=\mathcal H^0$。
- $\Psi^m_{\mathrm{cl}}(Z/B;E,F)$（族の古典的擬微分作用素）、$\Op^{Z/B}$。
- $\cA(Z/B;E_0,E_1)$、$\cK(Z/B)$、$\|\cdot\|_\infty$。
- $[E_0,E_1,\sigma]_{\hom}$（斉次な三つ組の類）、$\ell=\min(|\xi|,1)$、$\Ind[\sigma]$。
- $\Ind T\in K(B)$（指数束）、$\inda^{Z/B}$、$\indt^{Z/B}$（B が定義）。$\Coker T$ は A:prop:Ind(e) の $C$。
- $K(B)$ 加群の作用 $[V]\cdot x$（$\pi^*V$ とのテンソル積）、引き戻し $f^*$、$n=0$ では $\pi_*$。

## 他担当への参照（% REF）
- partA.tex 67 行：B:thm:main。78 行：C:thm:coh、C:cor:dirac、C:thm:GRR。98 行：D:thm:transg、D:thm:tzero、D:thm:tinf、D:cor:local。いまは文章で書き、`% REF:` を付けた。
- front.tex 45 行（最短で読むなら）：B:thm:main、C:thm:coh、C:cor:dirac、D:thm:transg、D:thm:tzero、D:cor:local。
- front.tex 49 行（★の一覧）：「§3・§4 の 2 問、§5 の 2 問、§6・§7 の 2 問」を B・C・D の★問題のラベルで置き換えること。

## 引用と使い場所
- 指数定理2 命題 3.3(b)(c)：A:prop:Ind(a)(b)。補題 2.3(b)：A:lem:split と解答 A_module。補題 2.10・系 2.12：解答 A_module。命題 3.15：例 A:ex:toep と解答 A_sflow(c)。
- 指数定理3 定理 5.6 の証明の段：A:lem:paramcoord。補題 5.4 の定数の一様性：A:prop:famX。命題 5.31：A:prop:famL2。定理 5.29(4)：解答 A_sflow(b)。
- 指数定理4 補題 2.11・2.12：A:thm:famind(a)。定理 2.15：A:thm:famind(f)。
- 基礎4 定理 5.8：$\ind T_b$ の局所定数性（§2.2 冒頭）。定理 5.12：例 A:ex:toep と解答 A_toep。

## 検算
- 問の答え：A_stab $\Ind=0$。A_sflow は $[-\frac12,\frac12]$ 上でも $\R/\Z$ 上でも $\Ind D=0$（スペクトル流 $+1$ は $K^{-1}$ の量）。A_toep $\Ind=-[\C]$、$\ind T_w=-1=-\wind f_w$。A_module $\Ind(S\otimes1_V)=-[V]$、$\Ind T_p=-[\operatorname{im}p]$、$\Ind T_p^*=[\operatorname{im}p]$。
- 各点の階数は \eqref{A:eq:rank} と合う（A_stab、A_sflow、A_toep で確かめた）。

## 自信のない箇所
- A:lem:paramcoord は、指数定理3 定理 5.6 の証明の各段がパラメータについて連続に働くことに頼っている（段ごとに確かめたが、統合時にもう一度見てほしい）。
- 指数定理3 補題 5.4 の定数が一様であることは、主張ではなく証明から読んだ。
- A:lem:orderred の $L$ は、作用素の族としての連続性だけを示した。全シンボルとして $\Psi^m_{\mathrm{cl}}(Z/B)$ に入るとは主張していない。C・D がこれを使う場合は注意。
