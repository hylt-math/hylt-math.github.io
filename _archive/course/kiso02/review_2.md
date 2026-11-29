# 基礎 第2巻 査読ノート（査読者2）

担当：partB.tex（§5〜§7）、solB.tex、back.tex。日付 2026-11-29。
ビルド：rv2_build/（build.sh の出力名を kiso02_rv2.pdf に変えたコピー）。修正後 xelatex 2 回で **エラー 0・Overfull 0・未定義参照 0・多重定義 0・Rerun 0**（Underfull 28 は修正前と同数）。全 71 ページ（修正前 70。解答 18 の書き直しで 1 ページ増）。
修正前のバックアップ：rv2_work/bak/{partB,solB,back}.tex。検算：rv2_work/check_rv2.py（numpy・fractions のみ、作者の check_B.py とは別実装）、結果 rv2_work/check_rv2.out（47 項目すべて OK）。

番号は修正後のビルドでの番号（定理 5.15＝`B:thm:dbar`、系 7.15＝`B:cor:nablaJ`、命題 7.16＝`B:prop:ricci`、問 18＝`B_KPn`＝執筆者の言う「問3」、問 19＝`B_adj`）。

## 修正の表

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| partB 問 18(b)（`B_KPn`） | 「$\pi^*\kappa_i=\varepsilon_iz_i^{-(n+1)}\Omega_E$ を座標の番号の付け替えで説明せよ（実は $\varepsilon_i=(-1)^i$）」 | 「(a) と同じように外積を展開し、$\pi^*\kappa_i=(-1)^iz_i^{-(n+1)}\Omega_E$ を示せ（$\dd z_i$ を番号順の位置まで動かす互換の数を数える）」 | 申し送りの点。旧解答は「符号を除いて」「ある順序」で済ませており、$\varepsilon_i$ を確定していなかった。直接計算なら短く確定できる |
| solB 解答 18(b) | 置換 $\sigma$ による引き戻しで「符号を除いて」と述べ、最後に主要項の比較で $(-1)^i$ と書くだけ | $\omega_i^{(k\to i)}=(-1)^{\lvert i-k\rvert-1}\omega_k$ を数えて $\pi^*\kappa_i=(-1)^iz_i^{-(n+1)}\Omega_E$ を全項で示す。$n=1$、$i=1$ で $\pi^*\dd w=-z_1^{-2}\Omega_E$、例 5.7 の枠 $-\dd w$ の符号がこの $\varepsilon_1=-1$ に当たると注記。命題 5.8 の証明では $\varepsilon_i$ の値は要らないと注記 | 同上。旧版は「主要項だけの比較」で、他の項の符号が揃うことを示していなかった。Python で $n=1..4$、全 $i$ について検算 |
| solB 解答 19(b) | 「$Y\cong\CP^1$ で、$\cO(1)\vert_Y$ は $\CP^1$ の $\cO(2)$（例 7.8 の Veronese）」 | 1 次変換 $u_0=z_0+iz_1$、$u_1=z_2$、$u_2=-(z_0-iz_1)$ で $Y=\{z_0^2+z_1^2+z_2^2=0\}$ が $\{u_0u_2=u_1^2\}$ に移ることを追記 | 例 7.8 の 2 次曲線は $z_0z_2=z_1^2$ で、問の曲線と違う。移す変換を示さないと引用がつながらない |
| partB 定理 5.15 の証明末 | （なし） | 一意性・貼り合わせの正則性・対応が互いに逆であることは一般の階数でも同じ議論で通ること、階数 1 を使うのは存在の部分（$\alpha\wedge\alpha=0$ で線形の方程式 $\dbar u=\alpha$ に帰着）だけで、$r\ge2$ では非線形の方程式 $\dbar g=-\alpha g$ を解く必要があり文献に任せていること、使った定理 4.12（$\dbar$-Poincaré）自体も本巻では骨格のみであることを 1 段落で明記 | 申し送りの点。直線束の証明は正しいが、どこまでが一般の階数で証明済みかが読者に分からなかった |
| partB 系 7.15 | `\tP` なし。証明（⇒）は「定理の証明で $\nabla=D$ は $J$ と可換」の 1 行。（⇐）の $\nabla\omega=0$ は理由なし | `\tP` を付けた。（⇒）を $\xi^{-1}(iW)=J\xi^{-1}(W)$ と $\nabla^{\mathrm{Ch}}$ の $\C$ 線形性から $\nabla_v(Ju)=J\nabla_vu$ と書き下した。（⇐）に $(\nabla_X\omega)(Y,Z)=(\nabla_Xg)(JY,Z)+g((\nabla_XJ)Y,Z)=0$ を別行の式で追加 | 申し送りの点。論理の誤りはないが飛躍が大きかった |
| partB 命題 7.16 の証明 | 「跡を $TX\otimes\C$ の基底 $\{\partial_a,\partial_{\bar a}\}$ でとる」 | 実の跡が $\C$ 線形延長の跡に等しいこと、成分は双対基底 $\{\dd z^a,\dd\bar z^a\}$ でとること、$R(\bar X,\bar Y)\bar W=\overline{R(X,Y)W}$ と $[\overline W]^{\bar a}=\overline{W^a}$ を使うことを明記。式の後に $\Gamma^a{}_{ak}=\Gamma^a{}_{ka}=\partial_k\log\det g$（Kähler 条件）と $\log\det$ の実性で共役を外すことを追記 | 申し送りの点。計算自体は正しい（下の「確認した項目」）。使っている 2 つの事実を明示した |
| back 参考文献 [GH] | 「第1章（Riemann 面、因子と直線束、Kodaira の定理）」 | 「第1章（因子と直線束、消滅定理、Kodaira の埋め込み定理）、第2章（Riemann 面と代数曲線）」 | Griffiths–Harris の Riemann 面は第2章（第1章は Complex algebraic varieties）。記憶に基づくので【要確認】は残したまま |
| back 記号表 $\omega_{\FS}$ | 「$c_1(\cO(1),h_{\FS})=\frac i{2\pi}\partial\dbar\log\lvert z\rvert^2$」 | 「$c_1(\cO(1),h_{\FS})$（$\pi^*\omega_{\FS}=\frac i{2\pi}\partial\dbar\log\lvert z\rvert^2$）」 | $\log\lvert z\rvert^2$ は $\CP^n$ 上の関数ではない。規約表（front）・定義 6.9 の書き方に合わせた |

## 申し送り 4 点の結論
1. **定理 5.15（直線束のみ証明）**：直線束の証明は正しい（$De'=e(\alpha-\dbar u)\mathrm e^{-u}=0$、$\dbar g=0$、$\dbar_E=D$ の一致）。一意性と逆対応は一般階数でも成立。存在は一般階数では未証明であることを本文で明示した（上表）。【文献】【要確認】は妥当。
2. **命題 7.16 の跡**：$\Ric(\partial_j,\partial_{\bar k})=\sum_a[R(\partial_{\bar a},\partial_j)\partial_{\bar k}]^{\bar a}=\sum_a\overline{[F(\partial_a,\partial_{\bar j})\partial_k]^a}=\overline{-\partial_{\bar j}\Gamma^a{}_{ak}}=-\partial_j\partial_{\bar k}\log\det g$ を手で追い、各段の符号を確認（$F^a{}_b(\partial_c,\partial_{\bar j})=-\partial_{\bar j}\Gamma^a{}_{cb}$ は $\dd\bar z^j\wedge\dd z^c(\partial_c,\partial_{\bar j})=-1$ から）。$\partial_a$ 成分が出ないこと、$\Ric(\partial_j,\partial_k)=0$ も正しい。FS で $\Ric_{j\bar k}=2\pi(n+1)g_{j\bar k}$、$S^2$（面積 1）で $K=4\pi$ と数値で整合。説明を補った。
3. **問 18(b)（$K_{\CP^n}$ の符号）**：$\varepsilon_i=(-1)^i$ は正しい（数値検算）。説明を直接計算に差し替えた。
4. **系 7.15**：主張・論理は正しい。証明を書き下した。

## 確認した項目（誤りなし）
- 規約の整合：$\omega=i g_{j\bar k}\dd z^j\wedge\dd\bar z^k$（§7.1、§6.4 の \eqref{B:eq:gFS}、問 25）、$F=\dbar\partial\log h$、$c_1=\frac i{2\pi}F=-\frac i{2\pi}\partial\dbar\log h$（式 (11)、例 6.6、例 6.7、定理 6.10、注意 6.11）。例 6.7 の $\int c_1(\cO(-1))=-1$ は基礎1 例 10.4（枠 $e_0=(1,z)$、$H=1+|z|^2$、$\theta=\partial\log H$）と同じ計算・同じ符号。基礎1 の $L_k$（$e_0=z^ke_1$、$\int c_1=-k$、基礎1 例 10.5）$=\cO(-k)$ も貼り合わせ関数から一致。
- Chern 接続：$A=H^{-1}\partial H$（$H_{\bar ba}=h_{a\bar b}$、$H'=g^*Hg$）、存在・一意性の証明、$F=\dbar A$ と $(2,0)$ 部分の消滅、ゲージ変換（問 22(a)、数値検算あり）、注意の「基礎1 の $\theta=\partial\log(1+|z|^2)$ は Chern 接続」も基礎1 と一致。
- §5：$\cO(k)$ の貼り合わせ $(z_j/z_i)^k$（解答 16）、例 5.7 の $K_{\CP^1}\cong\cO(-2)$、命題 5.8 の証明（$\varepsilon_i^2=1$ で貼り合わせが $(z_i/z_j)^{n+1}$）、Euler 列、添加公式の向き（$K_Y\cong K_X|_Y\otimes N_Y$）、命題 5.11 の枠によらなさ、命題 5.13 の well-definedness、$D^2$ の公式（$D(e\tau)=e(\dbar\tau+\alpha\wedge\tau)$ の符号）、命題 5.16 の $\Lie_vJ(\partial_{\bar k})=2i\partial_{\bar k}v^j\partial_j$、定理 5.18（$n=1$ の Laurent 比較、一般 $n$ の Hartogs 経由）、$\dim=\binom{n+k}n$（単項式数え上げで検算）、テータ関数（関数等式、係数漸化式 $a_{m+1}=a_m\mathrm e^{\pi i(2m+1)\tau}$、零点 $\frac{1+\tau}2$、偏角の原理で零点 1 個を数値検算）、因子と $\cO(D)$、$\cO(H)\cong\cO(1)$、命題 5.24。
- §6：テータ束の計量の不変性と $\int c_1=1$（$\partial\dbar y^2=\frac12\dd z\wedge\dd\bar z$）、例 6.6、\eqref{B:eq:gFS} と固有値・正定値性、定理 6.10 の積分と図 7（単位円板内にちょうど 1/2）、命題 6.13（Cauchy–Schwarz、数値で半正定値を確認）、命題 6.14 の第2基本形式の公式（$\bar v\,h(a,b)=h(\nabla_{\bar v}a,b)+h(a,\nabla_vb)$ の共役の付き方を含む）、系 6.15、命題 6.16（最大値での Laplacian）。
- §7：命題 7.2、例 7.3、命題 7.4、Hopf 曲面（$b_2(S^1\times S^3)=0$）、Wirtinger と命題 7.7、例 7.8（$\nu^*\cO(1)\cong\cO(2)$、面積 2）、命題 7.9（$\dbar\partial\bar f+\partial\dbar f=i\partial\dbar(2\Im f)$）、命題 7.11（$c^j{}_{lm}=-2\delta^{j\bar k}a_{lm\bar k}$ で 1 次の項が消えることを乱数の係数で数値確認）、例 7.13（$-\partial_l\partial_{\bar m}g_{j\bar k}(0)$、縮約で $\Ric(0)=(n+1)\delta$）、定理 7.14（$h(U,V)=\frac12(g-i\omega)$、捩れの計算）、例 7.17、例 7.18 の表（$K=4\pi,0,-2$ を数値で確認、面積）、Calabi–Yau・Hodge の予告の主張。
- 解答 16〜28：全問を追った。解答 18(b)・19(b) 以外は誤り・飛躍なし（解答 24 の $\int_{\C^n}(1+|w|^2)^{-(n+1)}=\pi^n/n!$ と極座標の計算、解答 25 のポテンシャル、解答 27 の $K=-\frac1{2\mu}\Delta\log\mu$、解答 21(b) の辺ごとの寄与を含む）。
- 問題のレベル・★：§5 6 問（★3）、§6 3 問（★1）、§7 4 問（★2）。★問題は「最短で読むなら」の必須部分だけで解ける。レベル表示も妥当。
- 基礎1 の節番号の参照（§1.5、§4.4、§5.2、§5.6、§7.1、§7.2、§7.5、§7.6、§8.2、§8.3、§8.5、§8.8、§8.9、§10.2、§10.3、§10.4）を基礎1 の目次と照合：すべて内容と一致。
- 本巻内の §番号（§5.5、§5.6、§6.3、§6.4、§6.5、§7.4、§7.6、§7.7 など、back の表・記号表を含む）：実際の小節と一致。
- 図 5〜8：本文と一致、重なりなし（修正後の該当ページを 80dpi で目視）。
- back の雑誌論文の出典（Yau 1978 CPAM 31、Donaldson PLMS 50 (1985)、Uhlenbeck–Yau CPAM 39 (1986)、Harvey–Lawson Acta 148 (1982)）は記憶と一致。Wells・Voisin・Demailly・Huybrechts の章構成の記述も記憶と一致（【要確認】は残す）。

## 確認できなかった項目
- 書籍の章・節番号（Huybrechts §2.3・§2.6・§4.2、GH 第0章 §5・§7、Demailly 第V章、Mumford 第I章 など）は手元に本がなく、記憶との照合のみ。【要確認】のまま。
- 一般階数の定理 5.15（Koszul–Malgrange）と、定理 4.12（$\dbar$-Poincaré、多変数）の完全な証明は本巻にない（どちらも文献扱い）。

## 担当範囲外（直していない）
- 定理 4.12（`A:thm:dbarn`）は【文献】で証明は骨格のみ。§5 の定理 5.15 の証明と §7 の命題 7.9 がこれに依存している（本文の定理 5.15 の段落には明記した）。前付けの「最短で読むなら」で「定理 5.15 は直線束の証明まで」としている箇所は、この依存を一言添えてもよい。
- 規約表（front）の Hermite 計量の行「$(TX,J)$ 上は $h=g-i\omega$」と §7.6 の $h(U,V)=\frac12(g-i\omega)$：表の注意欄に「½ 倍」の説明があるので矛盾ではない。

## 残る懸念
- ページ数が 70 → 71 に増えた（解答 18 の書き直し）。integ.md の「全 70 ページ」の記述は統合担当が更新する必要がある。
- 解答 18(b) の行内式 $\omega_i^{(k\to i)}=(-1)^{|i-k|-1}\omega_k$ の行は字間がやや伸びる（Underfull ではない）。
