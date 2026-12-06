# 指数定理 第1巻　査読者1 のノート（review_1.md）

日付：2026-12-06　担当範囲：front.tex、partA.tex（§1〜§4）、solA.tex
ビルド用コピー：rv1_build/（main のディレクトリではコンパイルしていない）
検算：rv1_build/check_rv1.py（numpy・fractions のみ、別実装）→ **74/74 OK**

## 1. 修正の表（partA.tex。front.tex・solA.tex は修正なし）

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| 命題 A:prop:realif の証明 | 「両辺は $B$ の共役不変な多項式なので、命題 A:prop:splitgl により $B=\mathrm{diag}(i\beta)$ で確かめればよい」 | 両辺（の各次数）は実ベクトル空間 $\mathfrak u(m)$ 上の多項式で $\U(m)$ 共役で不変（$(gBg^{-1})_\R=g_\R B_\R g_\R^{-1}$、$g_\R\in\SO(2m)$）。歪 Hermite 行列はユニタリ対角化できるので $\mathrm{diag}(i\beta)$ で確かめればよく、$\mathfrak u(m)$ 上で 0 の多項式は係数が 0 なので、成分を可換代数の元にした曲率でも成り立つ。 | 証明の穴。命題 A:prop:splitgl は $\mathfrak{gl}(r,\C)$ 上の $\GL$ 共役不変な**複素**多項式についての主張だが、$\Ahat(B_\R)$、$p_1(B_\R)$ は $B$ の実部・虚部の多項式で $\mathfrak u(m)$ 上でしか定義されない（正則な多項式ではない）ので、そのまま当てはめられない。 |
| 命題 A:prop:euler(c) の証明 | 「両辺は $\mathfrak u(m)$ 上の共役不変な多項式なので」 | 「両辺は $\mathfrak u(m)$ 上の $\U(m)$ 共役で不変な多項式なので（左辺は命題 A:prop:pf(b)。$g_\R\in\SO(2m)$）」 | 上と同じ。 |
| 命題 A:prop:chirality(b) と証明 | $\Gamma^2=1$、$\Gamma v=-v\Gamma$ のみ | $c(v)^*=-c(v)$ の加群上で $\Gamma^*=\Gamma$、固有空間分解は直交、を追加（証明 1 文） | 定義 A:def:cliffmod は $E=E^+\oplus E^-$ が**直交**分解であることを要求するが、$\Gamma$ で次数付けする例（スピノル束、外積代数の符号数の次数、$\Lambda^{0,\bullet}$）で直交性が示されていなかった。 |
| 命題 A:prop:forms(a) の証明 | 「$\Gamma$ は $c$ と向きだけで決まるので平行」 | 枠によらないこと（命題 A:prop:chirality(a)）と $p$ で $\nabla e_i=0$ の枠で \eqref{A:eq:cliffconn} を使い $[\nabla_X,\Gamma]=0$ を示す 1 文 | 飛躍の補充（Clifford 接続が $E^\pm$ を保つことの根拠）。 |
| 命題 A:prop:diracbasic(b) の証明 | 「正規座標の座標ベクトル場を Gram--Schmidt で直交化したもの」 | $p$ で Christoffel 記号と $g_{jk}$ の 1 階微分が 0 なので、得られる枠も $p$ で共変微分 0、を付記 | 「$p$ で $\nabla e_i=0$」の根拠（定理 A:thm:lich、命題 A:prop:forms の証明でも使う）。 |
| 補題 A:lem:lichalg の後 | （なし） | $\mathcal F=\frac{\scal}4+c(F^{E/S})$ が各点で自己随伴であることの証明（$F^{E/S}(e_k,e_l)$ と $c_kc_l$ は可換な歪 Hermite） | §5（B）が一般化 Laplacian の条件として使う。統合で B 側に一文足されたが、§3 側に証明がなかった。 |
| 定義 A:def:spinc | 「各点で $W_x$ が 1 次元の Clifford 加群」、$\ch(E/S)=\exp(\frac i{2\pi}F^{E/S})$ | 「… 1 次元で、次数作用素が $\varepsilon_E=\Gamma$（$\varepsilon_W=1$）」、$\str_{E/S}(1)=1$ を明記 | **符号の誤り**：$\varepsilon_W=-1$（$E^+=S^-$）でも $W$ は 1 次元で、そのとき $\ch(E/S)=-\exp(\cdots)$。旧定義のままでは §4.1 (2) の $\ind D^+=\int\Ahat e^{c_1(L)/2}$ が符号を除いてしか正しくない。 |
| §1.2（\eqref{A:eq:ASpreview} の後） | 「McKean--Singer の公式（基礎4 定理 7.3）」 | 「（定理 B:thm:mks。基礎4 定理 7.3 をこの巻の熱核について確かめたもの）」 | 統合で §4 の証明の流れは B:thm:mks を主に引くことにしたのに合わせた。 |
| 表 A:tab:check のキャプション | 「$\CP^1\times\CP^1$ は $\int p_1=0$ から」 | 「$S^2$、$\CP^1\times\CP^1$ の $\ind D^+=0$ は、標準計量（積計量）のスカラー曲率が正なので系 A:cor:lich(b) から（主定理を使わずに決まる）。K3 の $\ind D^+=2$ は §4.6 の K3 曲面での確認」 | 循環：「左辺（解析側）と右辺（特性数）を独立に比べる表」なのに、左辺を右辺（主定理）から出していた。 |

ビルド（rv1_build/）：エラー 0、Overfull 0、未定義参照 0、多重定義 0、Rerun 0。Underfull 70（統合時 69、`\sloppy` 由来）。**ページ数 100→101**：§2 末の追加で §3 の開始が p.16→p.17 に送られ（§3 冒頭の `\Needspace*{16\baselineskip}`）、p.16 の下半分が空いた。§3.9 の表 3 は §3.9 の見出しの次のページ（p.29）の頭に出る（本文の流れには支障なし）。p.12、15–19、24–25、28–30、35 を目視、崩れなし。

## 2. 確認した項目（誤りなし）

### §4 の特殊化と §6 の正規化の整合（重点）
- **§6 の最終式との一致**：C の命題 C:prop:str（$\str_E A=(-2i)^m\str_{E/S}(\sigma(A)_{[n]})$、正の向きの $e^1\wedge\cdots\wedge e^n$ の係数）、Mehler の $\det^{1/2}\frac{\Omega/2}{\sinh(\Omega/2)}e^{-F}$、$(4\pi)^{-m}(-2i)^m=\kappa^m$、$\kappa=-\frac i{2\pi}$ から $[\det^{1/2}\frac{X/2}{\sinh(X/2)}\str_{E/S}e^{\frac i{2\pi}F^{E/S}}]_n$、$X=\frac i{2\pi}\Omega$。これは定義 A:def:mult（$f[\Omega]=\exp(\frac12\tr\log f(\frac i{2\pi}\Omega))$）と定義 A:def:relch そのもの。$\Ahat$ は $\Omega$ の偶関数なので $\cK$ の中の $\Omega$ の符号に依存せず、符号を決めるのは (i) $\str_S(c_1\cdots c_n)=(-2i)^m$、(ii) $\cK$ の $+F$（Lichnerowicz の $+c(F^{E/S})$、$\gr_2c(F)=F$）、(iii) 向き、の 3 つ。いずれも A と一致。
- C の調和振動子の $\Omega_{kl}$（$\Lambda^2$ 値）$=\sum_{a<b}R_{abkl}e^a\wedge e^b$ は、組の対称性（補題 A:lem:curvsym(d)）により A の曲率行列 $\Omega^k{}_l=\sum_{a<b}R_{klab}e^a\wedge e^b$ と同じ。
- **数値で全連鎖を確認**（一般の位置の代数的曲率テンソル、4 次元、Grassmann 代数の実装）：A の定義による $[\Ahat\ch(E/S)]_4$ が、次数 $(-1)^p$ で $\Pf(\Omega/2\pi)$、次数 $\Gamma$ で $p_1/3$ に一致。C の式 $(4\pi)^{-m}(-2i)^m\str_{E/S}[\det^{1/2}(\cdots)e^{-F}]_n$ も同じ値。分解原理を経ずに（ブロック対角でない曲率で）確かめたことになる。
- 2 次元で §5 の $a_1=\frac{\scal}6-\mathcal F$ から $(4\pi)^{-1}\str a_1=\frac K{2\pi}$（Gauss--Bonnet の向き・符号）、符号数の次数では $0$。
- **GBC の Pfaffian の符号**：$y_j=-a_j/2\pi$、$\Pf(\mathrm{blk}(a))=\prod(-a_j)$ から $e=\prod y_j$、$\Ahat\ch=\prod y_j$。曲面で $e=\frac K{2\pi}\vol$（$\Omega^1{}_2=K\theta^{12}$）。一般位置の $A=g\,\mathrm{blk}(a)g^{\mathsf T}$（$g\in\SO(n)$、$n=2,4,6$）で $\ch(E/S)=\prod2\sinh(y_j/2)$、$\Pf(A/2\pi)=\prod y_j$ を数値確認。
- **符号数定理の $2^m$**：$\Gamma$ 次数では $\str_{E/S}=2^{-m}\tr_\Lambda$、$\tr_\Lambda1=2^{2m}$ で $2^m\prod\cosh(y_j/2)$。$\frac{y}{\tanh(y/2)}$ の $m$ 次部分で $2^{-m}\cdot2^m$ が消え $\prod\frac{y_j}{\tanh y_j}$。$n=2,4,6$ で数値確認、$\Gamma=i^{p(p-1)+m}\star$ も $n=2,4,6$ で確認（基礎4 §6.5 の $\tau$ と一致）。
- **HRR の $e^{c_1/2}$**：補題 A:lem:fockU（$\rho(A)=d_A-\frac12\tr_\C A$）を $m=1,2,3$、ランダムな歪 Hermite で数値確認。$F^{E/S}=\frac12\tr F^{T^{1,0}}+F^V$、$\ch(E/S)=e^{c_1/2}\ch(V)$、$\Td=e^{c_1/2}\Ahat$（命題 A:prop:realif）。$\CP^2$ の spin$^c$ で $\int\Ahat e^{3h/2}=1$。
- $\str_{E/S}=2^{-m}\str_E(\Gamma\,\cdot)$ の規約は front 表・§3・§6（C）で一致。$(-1)^p\Gamma=i^m\hat c_{[n]}$、$c_{[n]}\hat c_{[n]}=(-1)^m(-1)^p$、$R^\Lambda=\rho_E(A)+\hat\rho(A)$、$\hat\rho$ と $c$ の可換性を $n=2,4,6$ で数値確認。

### §2〜§3 の代数（証明を読んで確認、主要なものは数値でも）
- 補題 A:lem:symm、命題 A:prop:splitgl（判別式による稠密性）、A:prop:normal、系 A:cor:splitso、命題 A:prop:pf（(d) の 12 項の打ち消しも手で確認）、補題 A:lem:curvsym の (d) の 12 項。
- $\Ahat=1-\frac{p_1}{24}+\frac{7p_1^2-4p_2}{5760}$、$\Lcl=1+\frac{p_1}3+\frac{7p_2-p_1^2}{45}$、$\Td$ の 3 次 $\frac{c_1c_2}{24}$、$\ch$ の 3 次（fractions で確認）。
- 命題 A:prop:cpn：$\int\ch(\cO(k))\Td(\CP^n)=\binom{n+k}n$（$n\le6$、$|k|\le8$）、$\int\Lcl(\CP^{2k})=1$（$k\le4$）、$\int\Ahat(\CP^2)=-\frac18$。表 A:tab:surf と一般式、偶数次曲面で $\int\Ahat$ 偶数・$\sigma\in16\Z$。K3 の数値。
- Fock 模型：Clifford 関係式、歪 Hermite、$\Gamma=(-1)^{\deg}$、命題 A:prop:str（$\tr c_I=0$、$\str c_I=0$、$\str c_{[n]}=(-2i)^m$）を $m=1,2,3$ で全 $I$ について確認。命題 A:prop:rho(a)。
- 補題 A:lem:lichalg：Kulkarni--Nomizu 積の和で作った一般の代数的曲率テンソル（$n=4,6$）で $\sum R_{ijkl}c_ic_jc_kc_l=-2\scal$。定理 A:thm:lich の $R^E$ 部分の添字の付け替え、命題 A:prop:relcurv の符号（$R^E=-\frac14\sum R_{ijkl}c_ic_j$）。
- 補題 A:lem:module、A:lem:relstr、定理 A:thm:clend、命題 A:prop:dolbeault（(a)〜(d)）、命題 A:prop:indsign。
- 基礎4 の参照番号（定理 5.8・5.12・5.13、系 5.14、例 3.11・3.12・6.15・6.17、定理 6.5・6.10・6.11、系 6.12、定理 7.3）を kiso04 の aux と照合、すべて一致。

### solA.tex
- 全 11 問の解答を手計算で確認（A_motiv の核と余核、A_todd、A_K3(d) の $\Pf=c_1$、A_residue、A_cliff(b) の $\Gamma=\mathrm{diag}(I,-I)$、A_signature(a)(b) の行列、A_fockU、A_hrr(c) の Serre 双対）。誤りなし。

### front.tex
- 規約表の各行（Pontryagin 根の符号、$\Pf$、$R_{ijkl}$ と $\mathcal R_{abcd}=R_{dcab}$、$\Gamma$、$\str_{E/S}$、$\tau$）を本文と照合、一致。★7 問の一覧と「最短で読むなら」の参照は実在。誤りなし。

## 3. 確認できなかった項目
- 【文献】・\tQ 扱いの事実（$\int_{\CP^n}h^n=1$、$w_2$ によるスピン判定、Rokhlin、K3 の単連結性・Yau、Lawson--Michelsohn の章番号）は確認していない（主証明では使われていない）。
- 基礎1〜3 の参照番号（基礎1 式 (31)、定理 10.2、定理 7.21、基礎2 定理 7.14・命題 5.11 など）は PDF と照合していない（基礎4 のみ aux で照合）。

## 4. 残る懸念（担当範囲外を含む）
- 例 A:ex:spinmod のスピノル束は $\Spin(n)$ の群としての性質（$\Ad$ による被覆、$S$ への Clifford 作用の well-defined 性）を【文献】で使う。主証明（Clifford 加群の形の定理 A:thm:AS）には不要で、系 A:cor:ahatint（$\Ahat$ 種数）の例にだけ効くので許容範囲と判断した。
- §3 冒頭の 2 重の `\Needspace*{16\baselineskip}`（§2・§4 の前にも 2 重）は統合の名残り。1 つで足りる。ページ数を 100 に戻したければ §3 の Needspace を少し小さくするか、§2 の問題の後に余白を許す調整が要る（統合担当の判断に任せる）。
- 統合時の問題数 20（目安 14〜18）は未対応のまま（範囲外）。
