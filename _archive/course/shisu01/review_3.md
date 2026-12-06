# 指数定理 第1巻 査読ノート（査読者3）

担当：partC.tex（§6）、solC.tex、partD.tex（§7）、solD.tex、back.tex
日付：2026-12-06
ビルド：rv3_build/（担当外も含め、そのときのメインのファイルをコピー）。エラー 0、Overfull 0、未定義参照 0、多重定義 0、Rerun 0、Underfull 69（統合時と同じ）、101 ページ。統合時の 100 ページから 1 ページ増えたが、p.60 より前ですでにずれているので、他の査読者が partA/partB を直した影響と思われる（私の修正はどれも 1〜3 行の追加）。修正したページ（印刷番号 p.66–67、p.70、p.80、p.84、記号表）を目視で確認した。

## 結論
§6 の主証明（Getzler 次数 → Mehler → 超トレース → 局所指数定理 → 主定理）に**数学的な誤りは見つからなかった**。符号と係数（$(4\pi)^{-m}(-2i)^m=(-\frac i{2\pi})^m$、$e^{-F}\to\exp(\frac i{2\pi}F)$、$\Omega\to X=\frac i{2\pi}\Omega$、向き）は一行ずつ追い、さらに数値でも独立に確かめた（下記）。直したのは、完全性のための一言の補足 2 か所、説明文の不正確さ 1 か所、§7 の引用の不正確さ 3 か所、記号の衝突の注記 1 か所。

## 修正の表

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| partC 命題 6.11（C:prop:Hsymb）の証明「0 階の項」 | $F^{E/S}_{ab}(w):=F^{E/S}(e_a(w),e_b(w))\in\cB$ | $\tau^{-1}F^{E/S}(\cdots)\tau\in\cB$ とし、「$F^{E/S}$ の値は $c(e_a(w))$ と可換、補題 C:lem:cliffgauge(a) により $\tau^{-1}c(e_a(w))\tau=c_a$ なので、すべての $c_a$ と可換」を追加 | $\cB=\End_{\Cl}(E_y)$ に値をとることの根拠が書かれていなかった（点 $x$ での $\End_{\Cl}(E_x)$ が自明化で $\End_{\Cl}(E_y)$ に移ること） |
| partC 命題 6.12 の後の説明 | 「$w^jc_ac_b$ は $\lambda\cdot\lambda^{-2}\cdot\lambda^2$ のつりあいで生き残り」 | 「$U_\lambda$ で $\lambda$ 倍、$\delta_\lambda$ で $\lambda^{-2}$ 倍、合わせて $\lambda^{-1}$ 倍で $\partial_k$ と同じ重み。$\nabla_k^2$ の中で $\partial_k$ と組んで $\lambda^2$ と打ち消し合う」 | 旧の勘定は $\partial_k$ の $\lambda^{-1}$ が抜けていて、そのままでは $\lambda^1$ になり「生き残る」と合わない |
| partC 定理 6.16（C:thm:rescale）の証明 | $\lambda_0:=\varepsilon/(2R)$ | $\lambda_0:=\varepsilon/(4R)$（$\lvert\lambda w\rvert\le\varepsilon/4<\varepsilon/2$） | (H2) は $\lvert w\rvert<\varepsilon/2$（開）で述べられており、$\lvert\lambda w\rvert\le\varepsilon/2$ では端が入らない |
| partD 注意 7.11（D:rem:S1diff） | 「これは §5 の系 B:cor:t0 の『奇数次元では微分作用素の指数は 0』の $n=1$ の場合で」 | 「系 B:cor:t0(c) は Dirac 型（$D^2$ が一般化 Laplacian の 1 階の作用素）について示したもので、一般の階数の微分作用素はその仮定の外にあるが、同じ現象の $n=1$ の場合」 | B:cor:t0 は McKean–Singer の設定の $D$ に限った主張で、一般の $m$ 階の楕円型微分作用素は含まない |
| partD §7.7（統合論文）本文 | 「一般次元は仮定 (GEN$_Q$) のもとで定理 92」 | 「定理 92（簡約定理の仮定（SNC、対数シンプレクティック、$r_i\notin\Z_{\ge1}$、(GEN$_Q$)）に加えて $U$ がアフィン、$n$ が偶数のもと）」 | 統合論文 PDF の定理 92 の仮定と照合。(GEN$_Q$) だけでは不正確 |
| partD §7 のつまずき（最後の項） | 「後者は仮定 (GEN$_Q$) のもと」 | 「後者は (GEN$_Q$)、$U$ がアフィンなどの仮定のもと」 | 同上 |
| solD 解答 (d)（D_unified） | 「一般次元は仮定 (GEN$_Q$) のもとで定理 92」 | 「(GEN$_Q$)、$U$ がアフィン、$n$ が偶数などの仮定のもとで定理 92」 | 同上 |
| back 記号表 $\kappa$ の行 | インスタントン数、随伴束 | 「（§6.8 の $\theta_\kappa$、$\kappa=-\frac i{2\pi}$ とは別）」を追加 | §6 の証明で $\kappa=-\frac i{2\pi}$ を使っており、記号表の $\kappa$（§7）と衝突 |

## 確認した項目（誤りなし）

### §6 の主証明（一行ずつ）
- **補題 C:lem:qc**：(a) $\sigma(c(v)a)=(\ext_v-\iota_v)\sigma(a)$。(b) 反対称化の式（並べ替えの符号の議論を含む）。(c) $k=2$。
- **命題 C:prop:filt**：$\beta'$ の最高次が $v_1\wedge\cdots\wedge v_j\wedge\beta_{(l)}$、$j<k$ の場合も両辺 0。係数つき（$\cB$ との非次数付きテンソル積で、$\cB$ は Clifford 作用と可換なので正しい）。
- **再スケーリング** \eqref{C:eq:rescalec}：$\delta_\lambda\ext_v\delta_\lambda^{-1}=\lambda^{-1}\ext_v$、$\delta_\lambda\iota_v\delta_\lambda^{-1}=\lambda\iota_v$。
- **式 (C:eq:grrho)**：$\rho(A)=\frac14\sum\langle Ae_a,e_b\rangle c_ac_b$ は A の命題 A:prop:rho と同じ定義。
- **命題 C:prop:str**：$\str_E(c_1\cdots c_nB)=i^{-m}\str_E(\Gamma B)=(-2i)^m\str_{E/S}(B)$（補題 A:lem:relstr(d)、命題 A:prop:str(b)）。
- **§6.4**：$\Omega^a{}_b(e_k,e_l)=R_{abkl}$（$R_{abkl}=\mathcal R_{klba}$ も確認）。補題 C:lem:radial の $(Z+1)A_k=w^jF_{jk}$、積分表示、Taylor 係数 $\frac1{|\alpha|+2}$。B の命題 B:prop:a1 の $A_{kl}=\frac12F_{lk}(0)$ と一致。式 (C:eq:omegaLC)。補題 C:lem:cliffgauge (a)(b)(c)（$[\rho(A),c_d]=c(Ae_d)$ を独立に計算、交差項の消去、$\rho(\omega)\wedge\rho(\omega)=\rho(\omega\wedge\omega)$）。式 (C:eq:pairsym)（組の対称性 A:lem:curvsym(d)）。
- **Getzler 次数**：定義 C:def:getzler、補題 C:lem:Sfilt (a)–(e)、作用素の次数の合成・和・「$q-1$ 以下なら記号 0」の規則。
- **命題 C:prop:Hsymb**：$\gr_1\widehat{\rho(\omega_k)}=\frac14\sum_{a,b}(\frac12\sum_jw^jR_{bajk})e^a\wedge e^b=-\frac14\sum_jw^j\Omega_{jk}=\frac14\sum_l\Omega_{kl}w^l$（符号を含めて確認）。$A^{E/S}_k\in\cS_{-1}$（$A^{E/S}(0)=0$ は補題 C:lem:radial を $A^{E/S}$ に使って得られる。C:lem:cliffgauge(c) で $A^{E/S}$ の曲率が $F^{E/S}$）。$(g^{jk}-\delta^{jk})\nabla_j\nabla_k$、$g^{jk}\Gamma^l{}_{jk}\nabla_l$、$\frac{\scal}4$、$\mu^{\pm1/2}$ が記号に効かないこと。$c(F^{E/S})$ の記号が $F^{E/S}_y$。
- **命題 C:prop:rescaleop**：$f=\lambda^{k-|\alpha|}w^\alpha\qc(\beta)$、$\lambda$ の冪 $p+q+|\gamma|-j\ge0$。
- **定理 C:thm:order**：(H1) の $\tilde H\Psi_{i-1}$ が B の $\Xi_{i-1}$ と一致（B の式 (B:eq:transport2) と命題 B:prop:formal を読んで照合）。帰納法、$\Phi^\flat_i=\mu^{-1/2}\Psi_i$、一意性。
- **Mehler（定理 C:thm:mehler）**：(a) 多項式性。(b) $\sum_k\partial_kA_k=0$、$\sum_kA_k^2=-\frac1{16}\langle w,\Omega^2w\rangle$、$\sum_kA_k\partial_kG=0$（$\Omega C$ 歪対称）、$\sum\partial_k^2G$、(i)(ii) の帰着、$C'$ の計算、恒等式 (C:eq:scalarid)、$a'a^{-1}$ の計算、$F$ の因子の分離（$X\in\Lambda^{\mathrm{ev}}\otimes1$ が $F$ と可換）。(c) $(\partial_u+\cK)(q_uh)=q_u(\partial_uh+\frac1uZh+\cK h)$ を独立に導出（$\sum w^kA_k=\frac14\langle w,\Omega w\rangle=0$ を使う）、係数比較、一意性で $\eta'_i=\eta_i$。
- **定理 C:thm:rescale** の評価：$q_{\lambda^2u}(\lambda w)=\lambda^{-n}q_u(w)$、$\|\delta_\lambda\beta\|\le\lambda^{-n}\|\beta\|$、剰余 $\lambda^n\lambda^{-n}C\lambda^2u$、Taylor 剰余 $\lambda^{2i+1}$、多項式部分の極限が $\eta_i$。（主証明には使われない。）
- **補題 C:lem:scaling、C:lem:ahatcw**：$\theta_\kappa$ は準同型、$\theta_\kappa(\beta)_{(n)}=\kappa^m\beta_{(n)}$。$\Ahat$ は A の定義 A:def:mult の $f[\Omega]=\exp(\frac12\tr\log f(\frac i{2\pi}\Omega))$ と同じ式（$\Omega_{ab}=\Omega^a{}_b$ の向きも A §2 と一致。転置しても $\tr\log$ は不変）。
- **定理 C:thm:local**：(a)(b) の流れ、$\eta_m(0)$ が (C:eq:mehler0) の $u^m$ の係数で、$u$ が必ず $\Omega$ か $F$ と組になること、$\kappa\Omega=-X$ と偶関数性、$\det^{1/2}$ が $\Lambda^{\mathrm{ev}}\otimes1$ で $\str_{E/S}$ の外に出ること。(c) は (H2) を $N=m$、$l=0$ で使い、B の定理 B:thm:asym（$C^l(M\times M)$ ノルムの評価、$0<t\le1$）により $y$ について一様。系 C:cor:main は (H3)（B:thm:mks）と (c) から。極限の交換は不要（左辺が $t$ によらない定数で、$|\cdot|\le Ct\,\mathrm{Vol}$）。
- **符号と向き**：$\Gamma=i^mc_1\cdots c_n$ と $\vol_g=e^1\wedge\cdots\wedge e^n$ を同じ正の向きの基底でとっていること。向きを逆にすると $\Gamma$、$\str_{E/S}$、$\ch(E/S)$、$\int_M$ が符号を変え $\Ahat$ は変わらないので主定理は不変（注記 (ii) は正しい）。$\frac i{2\pi}$ は基礎1 §10 の $c=\det(I+\frac i{2\pi}F)$ と同じ。
- **表 C:tab:check**：4 行とも（下の数値検算）。キャプションの $F^{E/S}=\frac14\sum\Omega_{ab}\hat c_a\hat c_b$ は A の命題 A:prop:formsch の $\hat\rho$ と一致。
- **注意 C:rem:mehler**：(1) $n=2$、$\beta=iB'$ で $\mathcal M_u(0)=\frac B{4\pi\sinh Bu}$、B の (B:eq:landaudiag) と一致。(2) 古典的 Mehler 核と $w'=0$ での形。
- 「主定理の証明は §5・§6 と §2・§3 の結果だけ」：§6 が使う外部の結果は B:thm:asym、B:prop:formal、B:lem:ptrans、B:lem:normal、B:thm:mks と A の命題・補題だけで、§7・§4 の特殊化は使っていない。§6.7（C:thm:rescale、C:prop:rescaleop）は主証明に使われない（integ.md の依存表と一致）。

### 問題と解答（§6）
- C_symb (a)–(d)、C_radial (a)–(c)、C_dim4 (a)–(c)、C_mehler1 (a)–(c) を一行ずつ確認。誤りなし。

### §7・解答・巻末
- 例 D:ex:chbeta（$\int_\C\ch(\beta)=-1$）、補題 D:lem:chlambda、位相的指数の手順 (a)–(d) の符号 $(-1)^{N+q}=(-1)^n$、$\Td(T_\C X)=\Ahat^2$、Toeplitz の計算（$\ch_1=-\dd(\chi\eta)$、向き $\dd\theta\wedge\dd\xi$、$\indt=-\wind$）、例の 4 つの $f$、$\eta$ 不変量 $1-2a$ と跳び、ASD 次元（$p_1(\mathfrak g_E)=-4c_2(E)$、ねじれ符号数 $r\sigma+4p_1$）、SW の期待次元、K3、$\CP^2$。solD の (a)–(d) 全部。
- §7 が主証明に使われないこと：partA/B/C/front に `\ref{D:` は 0 件。§7 の冒頭と要点に「主証明には使わない」と明記されている。
- **統合論文との照合**（`_posts/2026-11-22-generalized-geometry-poisson-unified.md` と `assets/pdf/generalized-geometry-poisson-unified-v1-ja.pdf` を pdftotext で読んだ）：§10.4 が指数予想、予想 94 の (I1)–(I4) の内容、局所模型 $\nabla z^k=(k-r)z^k\dd z/z$、「補題 12 と局所計算」、定理 22（§4.1、仮定と式、証明の HRR の段）、注意 23（$c_1(E)$ によらない）、注意 24（§4.1、【予想】）、定理 25（§4.2、値 $\chi(U)$）、定理 34（曲面）、定理 92（§10.1）、「既に証明されている部分との対応」「証明すべきこと」の要約、v1・2026-11-22・査読なし。定理 92 の仮定の書き方以外は正確（修正の表）。back の [統合] の節番号（§4.1、§4.2、§10.1、§10.4）も一致。
- back：記号表の各行の定義（$\mathcal R_{abcd}=R_{dcab}$、$R_{ijkl}$、$\Gamma$、$\str$ など）、最小セットの式、参考文献の書誌（章番号は既存の【要確認】のまま）。

## 数値による独立検算（Python、numpy と fractions のみ）
スクリプトは `/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/rv3check/` の chk1.py〜chk5.py。
- chk1：$\Lambda\R^n$（$n=2,4$）上で $c=\ext-\iota$、$\hat c=\ext+\iota$ の関係式、$\sigma(c_I)=e^I$、$\Gamma^2=1$。**命題 C:prop:str** を乱数の $A=\sum a_{IJ}c_I\hat c_J$ で、次数付け $(-1)^p$ と $\Gamma$ の両方について確認。**命題 C:prop:filt** と **補題 C:lem:qc(b)** を乱数のベクトルで確認。
- chk2：Bianchi をみたす乱数の曲率テンソル（A の規約 $R_{ijkl}$）から $\Omega_{ab}=\frac12\sum R_{abkl}e^k\wedge e^l$ を作り、外積代数に値をもつ計算で、§6 の正規化そのまま $(4\pi)^{-m}(-2i)^m2^{-m}\str_E\bigl(\Gamma[\det^{1/2}(\frac{\Omega/2}{\sinh\Omega/2})e^{-F^{E/S}}]_{[n]}\bigr)$ を計算。$E=\Lambda T^*M\otimes\C$ で $F^{E/S}=F^E-R^E=\frac14\sum\Omega_{ab}\hat c_a\hat c_b$ も確認。結果：$n=2$ 偶奇で $\frac K{2\pi}=\Pf(\frac\Omega{2\pi})$、$n=4$ 偶奇で $\Pf(\frac\Omega{2\pi})$、$n=4$ の $\Gamma$ 次数で $\frac13p_1$（いずれも 10 桁一致）。**符号と $\frac i{2\pi}$ の正規化が独立に確かめられた**。
- chk3：$n=4$、成分が $\Lambda^2$ の一般の歪対称 $\Omega$ と $F\in\Lambda^2$ で、漸化式 $(Z+i)\eta_i=-\cK\eta_{i-1}$ を $w$ の多項式として直接解き、$\eta_1(w)=-F-\frac1{48}\langle w,\Omega^2w\rangle$、$\eta_2(0)=[\det^{1/2}(\cdots)e^{-F}]_{(4)}$、$\eta_2$ の $w$ を含む項が 0 であることを確認（Mehler の公式と定理 C:thm:order(c)）。
- chk4：数値の $\Omega$（$n=4$）で $(\partial_u+\cK_0)\mathcal M_u=0$ を差分で確認（相対残差 $10^{-6}$）。注意 C:rem:mehler(1) の値、Landau 準位の和、1 次元 Mehler 核（問 C_mehler1）とその $w'=0$ の形。
- chk5（fractions）：$s\coth s$、$\log\frac s{\sinh s}$ の係数、恒等式 (C:eq:scalarid)、$\frac{1-e^x}x=-e^x\Td^{-1}$、$\Td(x)\Td(-x)=\Ahat(x)^2$、$\prod\frac{x_j}{\tanh(x_j/2)}=4+\frac{p_1}3$、$\CP^2$ の交代和 $=3$。

## 確認できなかった項目
- §7 で【文献】として引用している $K$ 理論の事実（Thom 同型、Bott 周期性、$\inda=\indt$、コホモロジー版の公式の向きと符号の細部、族の指数定理、APS）は原典と照合していない（いずれも主証明に使わず、本文に【文献】【要確認】が付いている）。
- 参考文献・本文中の章番号（[LM]、[BGV] など）は手元に原典がなく確認していない（既存の \tQ のまま）。
- 統合論文の内容そのもの（定理 22・92 などの証明の正しさ）は査読範囲外で、教材の記述が論文の記述と一致することだけを確認した。

## 残る懸念・担当範囲外の気づき（直していない）
- 記号の重なり：§6 の $\eta_i$ と §7 の $\eta_A$、図 D:fig:TS1 の $\eta=\frac1{2\pi i}f^{-1}\dd f$。記号表に前二者の区別は注記済み。図の $\eta$ は §7.3 の中だけなので残した。
- partB の命題 B:prop:formal は $\Phi_i$ を $U_\iota$ 上で作り、§6 の (H1) は $|w|<\varepsilon$（$\varepsilon=\iota/2$）で使っている。範囲は包含されるので問題ない（注記のみ）。
- 問題数 20 は brief_v2 の目安（14〜18）を超える（integ.md の報告どおり。担当範囲では削っていない）。
- ページ数が 100 → 101 になった。担当外の partA/partB の修正（他の査読者）によるものと思われる。統合時に p.27・p.57 付近の空きと合わせて確認が必要。
