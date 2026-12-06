# 指数定理 第1巻 査読ノート（査読者 2）

担当：partB.tex（§5 熱核の構成と漸近展開）、solB.tex。日付 2026-12-06。
ビルド：rv2_build/ にコピーして build.sh。最終結果：エラー 0、Overfull 0、未定義参照 0、多重定義 0、Rerun 0、100 ページ（Underfull 70。統合時 69 から +1、`\sloppy` による行の伸びで目視で問題なし）。修正したページ（p.39–40、42–43、46、48、51、54、解答 p.90 付近）を 70dpi で目視確認。

## 修正の表

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| 補題 B:lem:semigroup(d) の証明 | 「平均値の定理から $\lvert\frac{e^{-h\lambda}-1}h\rvert\le\lvert\lambda\rvert e^{c_0}$（$\lambda\ge-c_0$、$\lvert h\rvert\le1$）なので各項は $(1+e^{c_0})^2e^{2c_0t}\lambda_j^2\lvert f_j\rvert^2$ で抑えられ…」 | $\frac{e^{-h\lambda}-1}he^{-t\lambda}=-\lambda e^{-\xi\lambda}$（$\xi$ は $t$ と $t+h$ の間、$0\le\xi\le t+1$）から $\le\lvert\lambda\rvert e^{c_0(t+1)}$。各項を $(e^{c_0(t+1)}+e^{c_0t})^2\lambda_j^2\lvert f_j\rvert^2$ で抑える。注意書きを追加 | **誤り**。$h<0$ では $\frac{e^{-h\lambda}-1}h=\frac{e^{\lvert h\rvert\lambda}-1}{-\lvert h\rvert}$ が $\lambda\to+\infty$ で有界でなく、旧評価は成り立たない（$h<0$ は Duhamel・一意性の証明で $s\to t$ の側で使う）。$e^{-t\lambda}$ と組にすれば一様に抑えられる |
| 補題 B:lem:ptrans の証明（滑らかさ） | 「パラメータ $(y,w)$ を…付け加えれば基礎1 定理 1.16(3) が使え、解は $(s,y,w)$ について滑らか（線形方程式の解は $[0,1]$ 全体で存在する。基礎1 §8.4）」 | 係数が定義される開集合 $W$ 上で $s,y,w$ も未知関数に加えた自律系をつくり、基礎1 定理 3.13（流れの定義域は開、流れは滑らか）と定理 8.10（線形方程式の解は $[0,1]$ 全体で存在）から時刻 1 の値の滑らかさを導く | **穴**。基礎1 定理 1.16(3) は小さい時間 $(-\varepsilon,\varepsilon)$ での滑らかな依存しか述べていない。時刻 1 までの滑らかさには流れの定義域が開集合であること（定理 3.13）が要る（測地流の補題 B:lem:geod(d) と同じ論法に揃えた） |
| 補題 B:lem:radial の証明 | 「座標での発散の公式 $\operatorname{div}X=\mu^{-1}\sum_i\partial_i(\mu X^i)$ から…」 | $\operatorname{div}X:=\sum_ag(\nabla_{e_a}X,e_a)$ と定め、$\sum_i\Gamma^i{}_{ik}=\partial_k\log\mu$ から座標の公式を導き、さらに $\sum_a(e_ae_af-(\nabla_{e_a}e_a)f)=\operatorname{div}\operatorname{grad}f$ を示して、補題 B:lem:qcalc の $\Delta q=-\operatorname{div}\operatorname{grad}q$ が補題 B:lem:product の $\Delta f$（枠の式＝関数の上の $\nabla^*\nabla$）と同じものであることを明記 | **穴**。補題 B:lem:product は $\Delta$ を枠の式で、補題 B:lem:radial・B:lem:qcalc は $-\operatorname{div}\operatorname{grad}$ と座標の発散公式で使っていて、両者の一致が述べられていなかった（輸送方程式の導出に直結） |
| 補題 B:lem:gauss の主張と証明（後半） | 「$f$ が $\{d\le\varepsilon/2\}$ の近くで $0$ なら」「台の上で $d\ge\varepsilon/2$ なので…」 | 「$f$ が $\{d<\varepsilon/2\}$ の上で $0$ なら」。証明は「開集合 $\{d<\varepsilon/2\}$ で $f$ の全微分が $0$、$\partial^\gamma(q_tf)$ は $d\ge\varepsilon/2$ でしか非零でなく、そこで前半の評価が $Ct^{-(n+\lvert\gamma\rvert)/2}e^{-\varepsilon^2/32t}\le C_Kt^K$」 | **仮定の不一致**。補題 B:lem:rN で使う $\Delta_x\chi$、$\operatorname{grad}_x\chi$ は $\{d<\varepsilon/2\}$ で $0$ だが、$d=\varepsilon/2$ の「近く」で $0$ とは限らない（$\psi$ は $s\le\varepsilon^2/4$ で $1$ としか仮定していない）。証明が実際に使うのは弱い方の仮定 |
| 補題 B:lem:rN の証明（$\chi$ の微分の項） | 「$\nabla_{\operatorname{grad}\chi}G$ は $q_t$ に $t^{-1}$ 程度の因子と滑らかな関数を掛けたもの…の和なので…$O(t^K)$」 | $(\Delta_x\chi)G-2\nabla_{\operatorname{grad}_x\chi}G=\sum_it^iq_t\bigl((\Delta_x\chi)\Phi_i+\frac1t(Z\chi)\Phi_i-2\nabla_{\operatorname{grad}_x\chi}\Phi_i\bigr)$ と明示し、3 つの関数が $t$ によらず滑らか・$\{d<\varepsilon/2\}$ で 0・台が $\overline{U_\varepsilon}$ に含まれることを確認して補題 B:lem:gauss 後半を適用、$K=N$ | 補題 B:lem:gauss は $t$ によらない $f$ についての評価なので、$t$ 依存を分離した形を書いた（$\operatorname{grad}_xq_t=-\frac{q_t}{2t}Z$、$Z=\frac12\operatorname{grad}_x\rho$） |
| §5.5 冒頭（補題 B:lem:riemann の前） | 「$m$ を $2m>\frac n2$ となる整数とする」 | 「$2m>\frac n2$ となる最小の整数（$m\le\frac n4+1$）」 | 定理 B:thm:kernel(a) は $N\ge n$ だけを仮定し、Fubini の可積分性 $s^{N-n/2-m}$ に $m$ の最小性を使う（証明末尾の括弧書きでは最小性を使っていたが定義になかった）。括弧書きにも (b) の $N\ge n+m_l+l$ が「指数 $>-1$」にしか使われないことを補足 |
| 定理 B:thm:smooth(b) の証明 | 「$t\ge t_0$ では $e^{-t\lambda_j}(1+\lvert\lambda_j\rvert)^{2m_l+p}\le Ce^{-t_0\lambda_j/2}$（$\lambda\ge-c_0$ で…有界）」 | 負の固有値は有限個なのでそれらの項を除き、$\lambda_j\ge0$ の項だけで評価 | **誤り（小）**。$\lambda_j<0$ の項では $e^{-t\lambda_j}$ が $t\to\infty$ で増大し、「$t\ge t_0$ で一様」の評価が成り立たない。有限個なので一様収束には影響しない |
| 例 B:ex:S1heat | 「差は $e^{-\pi^2/t}$ 程度（$t=0.1$ で $10^{-43}$ 程度）」 | 「差は Poisson の和公式から $2\sqrt{\pi/t}\,e^{-\pi^2/t}$ 程度（$t=0.1$ で $1.5\times10^{-42}$ 程度）」 | 数値の検算（$2\sqrt{\pi/0.1}\,e^{-10\pi^2}=1.54\times10^{-42}$） |
| solB 解答 B_transport (b) | 「（差は $e^{-\pi^2/t}$ 程度）」 | 「（差は $2\sqrt{\pi/t}\,e^{-\pi^2/t}$ 程度で、どの $t^K$ よりも速く $0$ に近づく）」 | 本文と合わせた |

## 確認した項目（誤りなし）

### 一行ずつ追った解析
- 補題 B:lem:ellnorm（帰納法、(S2) の $s=2m-2$）、式 (B:eq:Hicoef)（稠密性）、補題 B:lem:semigroup (a)(b)(c)。
- 補題 B:lem:geod、命題 B:prop:exp（逆関数定理・単射性の背理法・対称性）、補題 B:lem:gausslemma（(c) の $h_k$ の斉次性による議論）。
- 命題 B:prop:metricexp：$\partial_a\Gamma^k{}_{bc}(0)=\frac13(\mathcal R_{abck}+\mathcal R_{acbk})$、$g_{ij}=\delta_{ij}-\frac13\sum\mathcal R_{iklj}w^kw^l$、$\mu=1-\frac16\Ric(w,w)$。**Python（numpy）で独立検算**：Kulkarni–Nomizu 積で作ったランダムな代数的曲率テンソルについて、$T$ の $b,c$ 対称性、$T_{abc}-T_{bac}=\mathcal R_{abck}$、全対称化が $0$、$\frac12\partial_a\partial_bg_{ij}w^aw^b=-\frac13\sum\mathcal R_{iklj}w^kw^l$、トレース $=-\frac13\Ric(w,w)$ がすべて成立。単位球面の例・$\mathcal R_{abcd}=R_{dcab}$ の換算も確認。
- 補題 B:lem:product、B:lem:qcalc（$\partial_tq+\Delta q=q\frac{Z\mu}{2t\mu}$）、輸送方程式 (B:eq:transport)(B:eq:transport2)、命題 B:prop:formal（一意性の $\lambda^ih$ の議論、$\Psi_i$ の積分表示の微分 $g'(1)=-i\Psi_i-\Xi_{i-1}$、(B:eq:formalerr) の添字ずらし）。
- 命題 B:prop:a1：放射状ゲージで $A_k(0)=0$、$A_{kl}=\frac12F_{lk}(0)$、$\sum\partial_kA_k(0)=0$、$\mu^{-1/2}=1+\frac1{12}\Ric(w,w)+\cdots$ の Laplacian $=\frac{\scal}6$、$a_1=\frac{\scal}6-\mathcal F$。**数値検算**：$S^2$ の熱核 $\sum\frac{2l+1}{4\pi}P_l(\cos r)e^{-tl(l+1)}$ を $q_t\Phi_0$（$\Phi_0=(\sin r/r)^{-1/2}$）で割ると $(k/(q\Phi_0)-1)/t\to0.3335\ldots$（$t=0.0025$、$r=0,0.05,0.1$）で $\Phi_1(y,y)=\frac13$、$\Phi_1=\frac13+O(r^2)$ と整合。
- 補題 B:lem:gauss（$\lvert\gamma_p\rvert=1$ の因子の数 $a$ と $k\le(\lvert\gamma'\rvert+a)/2$ の数え方、$t^{a/2-k}\le t^{-\lvert\gamma'\rvert/2}$）、補題 B:lem:rN、補題 B:lem:approx（Schur の評価、近似単位元の一様収束、$L^2$ の稠密性）。
- 命題 B:prop:duhamel：$h(s)$ の微分（積の微分、形式的自己随伴性、半群 (d) の片側微分）、$\delta\to0$ の極限、積分の収束（$N\ge n$ で被積分関数は有界）、内積と Riemann 積分の交換。
- 補題 B:lem:riemann、定理 B:thm:kernel (a)(b)：$\lVert\partial_y^\beta v_s\rVert_{2m_l}\le Cs^{N-(n+2m_l+\lvert\beta\rvert)/2}$、$e^{-\tau H}$ の $H^{2m_l}$ 有界性・同時連続性、$\partial_x^\alpha$ の評価に (S1)（$2m_l>\frac n2+\lvert\alpha\rvert$）、$s$ の積分 $\int_0^ts^a\dd s=t^{a+1}/(a+1)$（$a>-1$）、Fubini の可積分性、連続核の一意性。$l=0$ の場合の $N\ge n$ で十分であることの計算（$N-\frac n2-m\ge\frac n4-1>-1$）。
- 定理 B:thm:smooth (a)(c)(d)（Parseval と Hilbert–Schmidt ノルム、$t'=\min(t,1)/2$ の議論、補題 B:lem:hstrace による基底の独立性）、定理 B:thm:unique。
- 定理 B:thm:asym：$N'=N+n+m_l+l$ で定理 B:thm:kernel(b) の仮定 $N'\ge n+m_l+l$ を満たし、剰余 $t^{N'+1-n/2-m_l-l/2}\le t^{N+1-(n+l)/2}$（$N'-m_l\ge N$、$t\le1$）。第 1 項は $f=\chi\Phi_i$（$N<i\le N'$）に補題 B:lem:gauss。**剰余の次数 $t^{N+1-(n+l)/2}$ は正しい。**
- 定理 B:thm:mks（固有空間の $\pm$ 分解、$\lambda>0$ で $D:V^\pm_\lambda\to V^\mp_\lambda$ 単射、$V^\pm_0=\Ker D^\pm$、基礎4 定理 5.13(c)）、式 (B:eq:strint)、系 B:cor:t0（発散項の係数を高い冪から消す議論、奇数次元）。
- 引用番号：基礎1 定理 1.14、1.16、3.13、8.10、命題 8.19(c)、定義 8.21、§8.4 の (24)、(16) の $\Delta$；基礎4 定理 2.14、4.14、5.13(c)、例 5.10、例 7.4、系 6.12、§7.2 を PDF のテキストで照合（存在と内容が一致）。

### §6 との接続（B:thm:asym・B:prop:formal・B:cor:t0・B:thm:mks の主張は §6 の使い方に十分）
- C の (H1)：$\Psi_i$ の滑らかさ・$\Psi_0=\id$・$(Z+i)\Psi_i=-\tilde H\Psi_{i-1}$（$\tilde H\Psi_{i-1}=\Xi_{i-1}$）・各 $y$ ごとの一意性は命題 B:prop:formal がそのまま与える。C:thm:order は $w$ についての Taylor 級数だけを使うので、$y$ を止めた滑らかさで足りる。
- C の (H2)：$(y,w)$（$\lvert w\rvert<\varepsilon/2$）について一様な $O(t^{N+1-m})$ は定理 B:thm:asym の $l=0$ と $\chi=1$（$\lvert w\rvert\le\varepsilon/2$）から。C:thm:local(c) は $N=m$ の対角で $O(t)$、$y$ について一様（$C^0(M\times M)$ ノルムの評価なので）。
- C の (H3)：定理 B:thm:mks の仮定（1 階・形式的自己随伴・楕円・奇・$D^2$ が一般化 Laplacian、$\mathcal F$ が各点で自己随伴）は A:prop:diracbasic と A:thm:lich と統合時の追記で満たされる。
- 系 B:cor:t0 は §6 では動機（p.58）でしか使われない。奇数次元の主定理は系 B:cor:t0(c) で $0=0$。
- C の補題 C:lem:radial は B:lem:ptrans を $TM$ に使う。今回の修正で $(y,w)$ についての滑らかさの証明が完全になった。

### 例・問題・解答（検算）
- $S^2$：$\Theta(t)=\frac1t+\frac13+\frac t{15}+\frac{4t^2}{315}+\cdots$ を中点 Euler–Maclaurin（Bernoulli 数を fractions で計算）で独立に導出し一致。表 B:tab:S2heat の全数値（$\Theta$、$\Tr e^{-t\Delta_1}$、超トレース 2、近似式）と図の座標を固有値和の数値計算で確認（図の $t=1.033$ で 2.780 vs 2.781 の丸め差のみ、無視できる）。
- $\Delta_1$ のスペクトル、$a_1$ による定数項 $\frac13$・$-\frac43$、Gauss–Bonnet の $\str a_1=2K$。
- $S^1$：$P_a^*P_a=P_aP_a^*=\lvert im+a\rvert^2$、$\sum e^{-0.1m^2}=5.604991216\ldots=\sqrt{\pi/0.1}$。
- Landau：$c(e_1)c(e_2)=\mp i$、$c(F)=\mp B$、超トレース $=k$、$\frac B{2\pi}\sum e^{-(2l+1)Bt}=\frac B{4\pi\sinh Bt}$、$\str$ の密度 $\frac B{2\pi}=(\frac i{2\pi}F)(e_1,e_2)$（数値でも確認）。A の $D^2=\nabla^*\nabla+\frac{\scal}4+c(F^{E/S})$、$c(F)=\sum_{k<l}c_kc_lF(e_k,e_l)$ と一致。
- 問 B_twist2d：$c_1,c_2$ の関係式、$\Gamma=\operatorname{diag}(1,-1)$、$c(F)=\operatorname{diag}(-\vartheta,\vartheta)$ を numpy で確認。$a_1^\pm$、$\ind D_L^+=\deg L$。
- 問 B_transport：(a) $\Phi_i=(-c)^i/i!$、(b)、(c) の評価。解答 B_S2heat (a)–(c)。

## 確認できなかった項目
- 例 B:ex:landau の Landau 準位とその重複度（\tC で引用、主証明に使わない）と、$\R^2$ での対角値 (B:eq:landaudiag) の「単位面積あたりの重複度」による導出は発見的（$\R^2$ は閉多様体でなく、§5 の定理の範囲外）。§6（p.70 付近、C の式との一致の確認）でも比較にしか使われないので残した。
- 1 形式の Bochner 公式 $\Delta_1=\nabla^*\nabla+\Ric$（\tC、定理 B:thm:GBheat で「認める」と明記）は検証していない（主証明外）。
- 基礎4 の【文献】扱いの (S1)–(S3) の内容そのもの（brief_v2 で引用可）。

## 残る懸念（担当範囲外・軽微を含む）
- 注意 B:rem:volterra の「$m$ 回の畳み込みは $O(t^{m(N-n/2+1)-1}/m!)$」は $r^{\#m}$ の評価としては正しいが、級数の項 $k^N\#r^{\#m}$ では指数が 1 大きい。注意なので変更していない。
- 命題 B:prop:formal の積分変数 $\rho$ が $\rho=d^2$ と同じ記号（文脈で区別できるので変えていない）。
- partC の (H2) は $q_t(w)=(4\pi t)^{-m}e^{-\lvert w\rvert^2/4t}$ と $n=2m$ を前提にしている。奇数次元の扱いは C の担当（系 B:cor:t0(c) があるので主定理には影響なし）。
- 統合記録の Underfull 69 → 70（今回の追記による。目視で問題なし）。
