# review_B.md（査読 R-B：partB.tex・solB.tex、§3 乗法性）

範囲：partB.tex 全体（§3.1〜§3.4、つまずき、問題 5 問）と solB.tex（解答 5 問）。他担当（A）の主張は partA.tex の該当ラベルを読み、使い方が主張の範囲内か確認した。前の巻の番号は /home/claude/ref/*.txt で確認した（指数定理2 定義 5.6・補題 5.7(a)(c)・命題 5.9・系 5.10・補題 5.11(a)・系 3.27(c)、指数定理3 命題 7.1・系 6.7・補題 6.9・定理 6.10・補題 5.28・補題 7.6(c)・補題 7.7・定義 4.5 の後の注意、基礎4 定理 2.14(2)・補題 5.2・定理 5.8(b)(c)・(F2)(F3)・定理 A.12、基礎1 定義 9.1・§9.3・定理 2.29・命題 7.20）。すべて主張どおり。

## 見つけた問題と直した内容

| # | 場所 | 重さ | 内容 | 対応 |
|---|---|---|---|---|
| 1 | B:lem:twistprod の証明 (ii) | 欠落 | $\mu$ は随伴 $s^*$ を含むので、ユニタリでない束の同型 $\varphi_k$ では $\mu(\varphi_1s\varphi_0^{-1},t)$ は $\mu(s,t)$ の同型な移しにならない（$(\varphi_1s\varphi_0^{-1})^*\neq\varphi_0s^*\varphi_1^{-1}$）。「補題 A:lem:homclass(c) の証明と同じ」では済まない（A の三つ組には随伴がない）。A:lem:triplerep(c) の $\varphi_i$ は連続な同型にすぎないので、well-defined 性の証明に穴があった。 | (ii) を書き直した：$\Theta$ が $E_k$ の Hermite 計量によらないこと（計量の線形補間と指数定理2 補題 5.7(a)・系 3.27(c)）を示し、$E'_k$ の計量を $\varphi_k$ で移してユニタリにしてから三つ組の同型を書いた。主張は不変。rv_B.py で、ユニタリなら移せ、非ユニタリでは素朴な移しが成り立たないことを数値で確認。 |
| 2 | B:lem:prodtype の証明 第 1・3 段 | 不明瞭 | 切り落とし関数 $\chi$ が partB で定義されていない（$\chi(2\xi)$、$\chi(2\zeta)$、$\chi(\varepsilon\zeta/4)$ の評価は「$|\cdot|\le1$ で 1、$|\cdot|\ge2$ で 0」に依存）。 | 第 1 段に「指数定理3 §3 の切り落とし関数（$0\le\chi\le1$、$|\cdot|\le1$ で 1、$|\cdot|\ge2$ で 0、$\R^n$・$\R^{n+d}$ で同じ条件）」と明記。この規約で第 3 段の不等式（$|\zeta|\ge4/\varepsilon$、$|\xi|\ge2$ で $p_a=h_a$、$1+|\xi|^2\le2\varepsilon^2\jp\zeta^2$）がすべて正しいことを確認した。 |
| 3 | B:lem:prodtype 第 3 段 | 軽微 | $\|\Op(\delta_{\rm hi})f\|^2\le\int\|\Op_n(p_a)g(\cdot,y)\|^2dy$ は $|\tilde\psi'_b|\le1$ が要る。 | $0\le\tilde\psi'_b\le1$ を追記。 |
| 4 | B:lem:prodtype(d) の証明 | 不明瞭（「同様に」） | 「役割を入れ替えて同じ議論」だけだった（執筆者も自信のない箇所に挙げていた）。 | 何が替わるか（$Q$ の $F$ 上の分解、$\operatorname{supp}\psi$ の $X$ チャートでの局所化、$g_\varepsilon=h_0(|\eta|/(\varepsilon|\zeta|))$、$y$→$x$ の順の Plancherel、主シンボル、有界部分は $1\otimes B'$）を 1 段落で補った。 |
| 5 | B:thm:Gexc 第 4 段 | 軽微 | $\sup|\theta_1(p''-d)|<\nu_0$ は $0\le\theta_1\le1$ が要る。平均化の注意でも値域が書かれていない。 | 注意に $0\le\theta_0\le1$、$0\le\theta\le1$、第 4 段に $0\le\theta_1\le1$ を追記。 |
| 6 | §3 のつまずき（$\ind_G$ の項） | 不明瞭 | 「逆に dim が 0 でも、$\beta_P$ を通すと 0 になるとは限らず、0 になることもある」は論理が読めない。 | 「逆に $\ind_GQ\ne0$ でも $\beta_P(\ind_GQ)=0$ となることがある（問 B_klein：$\ind_GQ=1-\varepsilon$ で $[\mathcal W_+]-[\mathcal W_-]=0$）」に直した。 |
| 7 | §3 のつまずき（平均化の項） | 軽微 | 「不連続な関数 $f$」「$\sup$」は不正確（一般の不連続関数では言えない、$L^\infty$ のノルムは本質的上限）。 | 「跳びのある区分的に連続な関数」「$\operatorname{ess\,sup}$、跳びの大きさ以上」に直した。 |

## 一行ずつ確認して正しかった主な点（要所）
- 積型の作用素（B:lem:prodtype）：$\varepsilon$ 切り落としの分解 $T_A=S_\varepsilon+K_\varepsilon+D_\varepsilon+T_{B_0}$、$\|D_\varepsilon\|_{H^1\to L^2}\le C\varepsilon$（$C$ は $\varepsilon$ によらない）、$\cA$ の閉性と $\sup|\sigma|\le\|\cdot\|$ による極限、主シンボル $\varphi\sigma_1(A)/|\zeta|$（$\xi=0$ で 0）。随伴の式 (e)。
- $\tilde D$ の核・余核（B:thm:mult(b)）：$c=\langle u^0,v\rangle_F$、$d=\langle u^1,\bar v\rangle_F$ の連立式 $Ac=\sqrt\lambda d$、$A^*d=-\sqrt\lambda c$ と符号、$\lambda>0$ での消滅、$\lambda=0$ で $V_0,\bar V_0$ の添字が別でも議論が通ること、余核の式 $A^*c'=-\sqrt\lambda d'$、$Ad'=\sqrt\lambda c'$、逆向きは $(A^*,-Q)$ への適用。$\mu$ の行列は指数定理2 定義 5.6 と一致（$G_0,G_1$ の成分順も）。(c) の族 $\alpha_r,\beta_r$ と $[G_0,G_1,\nu]_{\hom}=a\boxtimes b$。
- B:lem:susy（$Q^*Q$ の分解、$J_\lambda$ のユニタリ性、稠密性、$G$ 同変性）。
- 同変指数：(G1)〜(G4) の使い方、B:prop:Ghtpy（$\Pi_\rho$ ごとの Fredholm 指数）、共役の連続性（$R_{hg}=hR_gh^{-1}+R_h$ と第二種座標）、平均化 B:prop:Gav、B:lem:Gquant(c) の $K-\Lambda^{-1}=-K(\bar R+i)\Lambda^{-1}$、B:lem:Gtriple(e)、B:thm:Gmult(b) の変形の鎖、B:thm:Gexc（第 1〜5 段、$P$ が $L^2(C)$ と $L^2(X\setminus C)$ を保つこと、注意 A:rem:Gloc の適用）。
- ねじれ積：$\iota_\lambda$ の well-defined 性（$[s_j,v]=[s_i,g_{ij}v]$）、$A_H\iota_\lambda=\iota_\lambda A^\rho$、$Q_V\iota_\lambda=\sqrt\lambda\bar\iota_\lambda J_\lambda$、核の計算の符号（$\sqrt\lambda\|d\|^2=-\sqrt\lambda\|c\|^2$、余核も検算）、主シンボル $\nu_Y$ の可逆性（$\eta=0$ なら $\xi^{(i)}=\xi_H=\xi$）、族 $S_r$ と $\alpha_r,\beta_r$ による $a\cdot b$ との同一視、系 B:cor:Gfree。
- 問題・解答：B_cross（交差項・核・指数、(c) の反例）、B_T2（$\ind A=-1$、$\Ker\tilde D=\C e_0\otimes e_0$）、B_Z2（$\ind_GA=-1-\varepsilon$、指標 $-2,0$）、B_notpsi、B_klein（$\ind_GQ=1-\varepsilon$、切断 $[t,e^{it/2}]$）はすべて正しい。★問題（B_cross、B_Z2）は本文から解ける。検算 rv_B.py（numpy のみ、全項目 OK）。

## 統括の判断が要る点（直していない）
1. 引用の範囲：同伴ファイバー束 $Y=P\times_GF$ の多様体構造を Kobayashi–Nomizu I 第I章で \tC としているが、brief の「引用してよいもの」に入っていない（基礎1 §9.3 はベクトル束の場合のみ）。(G2)（第二種座標）も Lie 群の基本で、brief の列挙（Haar・表現論）より少し広い。許容するか、基礎1 §9.3 の構成を一般のファイバーに延ばす 1 段落を足すか。
2. brief の B:prop:Ghtpy 後の「性質」のうち「$G$ 不変な束でのねじり」は、表現によるねじり（B:lem:Gindbasic(e)）しか書かれていない。C・D の integ_notes を見る限り使われていないので実害はない。
3. 記号：§3.4 の水平部分束 $H$ と B:thm:Gmult の部分群 $H$（$H\times G$）が同じ文字（執筆者のメモどおり）。統合時に片方を替えるか。
4. B:lem:P1(d) の最後の等式（$\inda[\cdot]_{\hom}$）と B:def:Gsymb 以降は $\dim M\ge1$ が前提。B:lem:P1 自体には次元の仮定が書かれていない（$\dim 0$ では $\cP^1$ に意味がないので実害なし）。
5. 文献タグ：Reed–Simon 第II章、Bröcker–tom Dieck 第I・II章は \tQ のまま（brief で許容）。

## ビルド
rvB_build（全体のコピー）：エラー 0、Overfull 0、未定義参照 0、多重定義 0、101 頁。
