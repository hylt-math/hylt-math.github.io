# review_B.md（査読 R-B：partB.tex・solB.tex）

## 範囲と方法
- brief.md、integ_notes_A〜D.md を読み、partB.tex（§3・§4、601 行）と solB.tex（5 問）を節ごとに一行ずつ検査した。
- partA の引用先（A:def:contfam、A:lem:stab(a) の証明、A:def:Ind、A:lem:Indwd、A:def:family、A:prop:famX(c)(d)、A:lem:pullback、A:prop:famL2、A:prop:famA、A:thm:famind(a)〜(f)、A:lem:Indsigma、A:lem:famhom、A:lem:orderred、A:rem:n0、A:thm:main）を grep で読み、使い方が主張の範囲内であることを確かめた。
- 前の巻の番号は /home/claude/ref/*.txt で全件照合した（指数定理4：定義 2.1・2.17・2.25・3.18・3.20・3.25・3.28・4.14・5.9、定理 2.2・2.24・3.30・4.5・5.6・5.10、補題 2.4・2.16・2.20〜2.22・3.3・3.5・3.17・3.19・3.21・3.26・3.27・3.29・5.2・5.4・5.5・5.8、命題 2.7、系 4.21、注意 2.27、(G3)；指数定理2：(T4)、補題 2.3(b)・2.4・2.6・2.23・5.7、系 2.15・3.27、命題 2.24・3.2・3.22(d)・5.9・6.1(a)〜(d)・6.4(a)、定義 6.3、定理 6.5、系 6.6；指数定理3：系 4.11、補題 7.4・7.6、定理 5.29(4)・6.5、(M6)；基礎1 付録 定理 A.7；基礎4 定理 2.14）。**番号の誤りはなかった。**
- 修正後 rvB_build でビルド：エラー 0・Overfull 0・未定義参照 0・多重定義 0、116 頁。

## 重点項目の判定
1. **族の切除（B:lem:locop、B:thm:excision）**：パラメータの連続性は示されている。$A$ は箱ごとに $b$ によらない局在データとセミノルム連続なシンボルで書け（第 4 段）、運搬した $A'$ は $Z'$ のチャートを $b$ ごとの微分同相 $\ell_b$ で取り替えて座標を $b$ によらなくしたうえで命題 A:prop:famX(b)(c) を使う（第 5 段）。安定化は $U$ の中のコンパクト集合 $\tilde C$ に台をもつ切断で一様にとり、A:lem:stab(a) の証明が「切断の値の張る空間＋$\operatorname{im}T_{b_0}$ が稠密」で通ることを本文で注意している（証明を読んで正しいことを確認）。核の束の同型は全空間の連続写像 $\mathcal J$（局所有界・強連続 → A:lem:strong(a)）と指数定理2 補題 2.3(b) で、ファイバーごとの議論で終わっていない。
2. **ねじれ積の乗法性（B:thm:twist）**：$\tilde DL^{-1}\in\cA(Y/B)$ は、成分ごとにチャート $\tau_j$ で $b$ によらない持ち上げデータ＋B:lem:tensorest の一様評価＋B:lem:onechart で示されている。$\ind_G b=1$ のとき $Q$ を $Q_1+\phi\Pi_R$ に替えて $\cW_-=0$ とし、安定化 $(\cW,J_1\iota)$ を $Z$ から $Y$ へ運ぶ（$J_k$ はチャートで定数）。核の同型の証明（弱解の正則性、$J_0^*J_0=1$）も正しい。連続性・一様性は本当に示されている。
3. **Thom 写像との整合（B:thm:thomcomp）**：解析は第 1 段（定理 B:thm:twist の後半、$s'=\beta_k$、系 4.21(b)）に押しこまれ、第 2〜4 段は各点の等式と、局所切断で書いた写像の $C^{0,\infty}$ 性・コンパクト集合の外での同型性（系 3.27(c)）だけ。$\Psi_l$ の well-definedness、Koszul 写像の共役、非同型点の集合（零切断上の零ベクトル）を確かめた。
4. **位相的指数が埋め込みによらないこと（B:cor:indep）**：定理 B:thm:main の後に $\indt=\inda$ から出す形で、循環はない。B:def:indt は一つの選び方 $(e,N,\psi)$ に対して定義され、B:thm:main はその任意の選び方について $\inda=\indt$ を示す（証明中で $\indt$ の独立性は使っていない）。
5. **B:thm:main の論理**：使うのは B:thm:thomcomp（← B:thm:twist ← §2 の A:thm:famind・A:prop:Ind）、B:cor:excision(a)（← B:thm:excision）、B:lem:bottB（← B:cor:excision(b)、A:thm:famind(d)(e)(f)、第4巻 定義 2.25・注意 2.27・定理 4.5）。どれも $\indt$ や B:thm:main を前提にしておらず、**循環はない**。
6. **partB 264 行の「同 補題 3.19」**：直前の「指数定理4 補題 3.17(b)」を受けた**指数定理4（第4巻）の補題 3.19**。ref で確認：(b) は同変可逆切断の連続族で $\ind_G$ 不変、(d) は $\ind_GQ=\ind_G(\sigma_1(Q)|_{S^*M})$。使い方（$\ind_GQ_1=\ind_G(\sigma_1(Q_1)/|\eta|)=\ind_G(b)=1$）は第4巻 系 3.31(b) の証明と同じで正しい。本巻 §3 には補題 3.19 はない（§3 は注意 3.17 まで）が、読み違えを避けるため「指数定理4 補題 3.19(b)(d)」と明記した。

## 見つけた問題と修正（すべて partB.tex、ラベルは変更なし）
| 箇所 | 重さ | 内容 | 修正 |
|---|---|---|---|
| B:thm:twist 第 1 段（264 行） | 不明瞭 | 「同 補題 3.19(b)(d)」がどの巻か読み取りにくい | 「指数定理4 補題 3.19(b)(d)」に |
| B:thm:twist $n=0$ の段（266 行） | 欠落 | $L_b^{-1}-\Lambda^{-1}:L^2\to H^1$ のコンパクト性を「(M6) による」としていたが、差は $\Psi^{-2}_{\mathrm{cl}}$＋平滑化で、(M6) だけでは $L^2\to H^2$ の有界性まで。コンパクト性には Rellich が要る | 「差は $\Psi^{-2}$ と平滑化の和で、(M6) により $L^2\to H^2$ 有界、Rellich（指数定理3 定理 5.29(4)）により $L^2\to H^1$ コンパクト」に（第 4 段は「$n=0$ の段と同じく」で受けるので連動して直る） |
| B:lem:locop 第 5 段（143 行） | 軽微（欠落） | $\hat\kappa_b=\id+\mu(\kappa_b-\id)$ の $\mu$ の台が $\kappa_b$ の定義域に入ることが書かれていなかった（$\kappa_b$ は $\varphi_a(K)$ の近傍でしか定義されない） | $\mu$ の台を、$b_0$ の近くで共通にとれる $\kappa_b$ の定義域に入れると明記（$K$ のコンパクト性と (C1)） |
| B:thm:main の主張（539 行） | 不明瞭 | 「これで定理 A:thm:main が証明された」。§4 は $n\ge1$ を仮定し（B:thm:thomcomp、B:def:indt も $n\ge1$）、$n=0$ は証明していない | 「（この節の仮定 $n\ge1$ のもとで）証明された」と限定 |
| §4 つまずき 2 項目（586 行） | 軽微 | 「$(\pi,e)$ が単射であることだけが要る」は不正確（各 $e_b$ が埋め込みで $(\pi,e)$ が $C^{0,\infty}$ であることが要る） | そのとおりに書き直した |

## 確かめて問題なしとしたもの（抜粋）
- B:lem:locvs(a) の行列 $\sum_\alpha\chi_\alpha g_{\beta\alpha}(b,x)g_{\alpha\beta}(b_0,x)$ は正しい（手で検算）。B:lem:invfn の縮小写像の定数（$r/4+r/4$、連続性の $2|\cdots|$）も正しい。
- B:lem:onechart の評価 $T^{\tau'}_b-T^{\tau'}_{b_1}=g_1(b_1)[\hat g_1T^\tau_b\hat g_0^{-1}-S]g_0(b_1)^{-1}$ と近似の議論。
- B:thm:excision 第 3 段の $\nu_0$ による可逆性（$L_1$ の近く・$L_2\setminus L_1$・$L_2$ の外の 3 通り）、第 4 段の分解 $P_b=P_{C,b}\oplus M_{\hat\tau}$、第 6 段の核の台の議論。
- B:lem:TV の座標表示と $x+i\xi$ の規約（$v+iw_g$）、B:lem:tube の $r_\varepsilon$ とその逆 $w/\sqrt{\varepsilon^2-|w|^2}$。
- B:lem:bottB：$c:B\to\mathrm{pt}$ の引き戻しで第4巻 定理 4.5 に帰着（三つ組の引き戻しが $\mathrm{pr}_2^*$）。
- 解答 5 問：B_onechart（(a) の $2\cos(1/2)>1$、(b) の跳び、(i)(ii) の本質的ノルムの議論）、B_cover（$\pi_*\C\cong\C\oplus L_\C$、Borsuk–Ulam、最高次外積）、B_jstar（外積・零延長の自然性）、B_trivial、B_torus（$(t,x)\sim(t-1,\varphi^{-1}x)$ と $\Theta_1$ の座標）はいずれも正しく完全。★問題（B_onechart、B_trivial）は本文の結果で解ける。B_onechart (b) の解答の最初の一文（$x-b\in(x_0-2\delta,x_0-\delta)$）は使われていない余分な文だが誤りではないので残した。

## 統括の判断が要る点（担当外を含む）
1. **A:thm:main（partA）の $n$ の範囲**：A:thm:main は $n$ を限定していないが、証明（B:thm:main）は $n\ge1$。$n=0$（有限被覆）は $\indt$ 自体が §4 で定義されていない。A:thm:main に「$n\ge1$」を加えるか、$n=0$ について一言（$\inda=[\pi_*E_0]-[\pi_*E_1]$、A:rem:n0）を入れるのがよい。B 側は主張を「$n\ge1$ のもとで」と限定した。
2. B の記号の衝突：§3.3・§4 では $G$ 同変切断を $b$、底空間の点も $b$ と書く（第4巻の $a\cdot b$ に合わせたもの）。読めるが、統合で気になるなら切断を別の文字にする余地がある（直していない）。
3. integ_notes_B の「A への指摘」（front.tex の★問題のラベル、A:def:fibbdl でモデルが局所定数でよいことの一言）は未対応なら統括で。
