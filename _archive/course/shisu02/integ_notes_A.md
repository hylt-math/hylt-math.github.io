# 担当 A 統合メモ（front.tex、§1〜§3、solA.tex）

## ファイル
- front.tex（表紙、この巻で分かるようになること、前提と読み方、★一覧、7 節の地図、目次、規約表 `A:tab:conv`）
- partA.tex（§1〜§3。先頭で `\setcounter{section}{0}`。冒頭で `\Su`（非簡約懸垂）、`\Cn`（錐）、`\pr`、`\GLlim` を \providecommand。front.tex の先頭でも `\Su`、`\Cn`、`\pr` を \providecommand している）
- solA.tex（問 A_toep、A_S2line、A_proj、A_K1S1、A_wedge、A_triple の解答）
- main_A.tex、build_A/A.pdf（38 頁）、check_A.py（検算。全項目 OK）

## 頁数・問題・図（build_A/A.pdf）
| 範囲 | 頁 | 頁数 | 問題（★） | 図 |
|---|---|---|---|---|
| front（表紙〜規約表） | 1–4 | 4 | – | – |
| §1 動機と地図 | 5–7 | 3 | A_toep（1） | 図 1 `A:fig:map` |
| §2 ベクトル束の位相 | 8–19 | 12 | A_S2line★、A_proj（2、★1） | 図 2 `A:fig:clutch` |
| §3 K 群 | 20–35 | 16 | A_K1S1★、A_wedge、A_triple（3、★1） | 図 3 `A:fig:cone` |
| 解答 | 36–38 | 3 | | |

問題 6 問（★2）、図 3 枚。§2 は指示書の目安（14〜18 頁）より短い。証明は省略していないが、密に組んでいる。
xelatex を 2 回実行した結果：エラー 0、Overfull 0、未定義参照 0（自分の範囲）。

## 他担当への参照（REF コメント）
- front.tex「最短で読むなら」：`REF-B: B:thm:bott, B:cor:per; REF-C: C:thm:six, C:thm:projbundle, C:thm:thom; REF-D: D:def:ch, D:prop:chlambda`（文中は「§4 の主定理」などの言葉で書いた）
- front.tex ★一覧：「［§4〜§7 の★問題：統合時に記入］」というプレースホルダ（`REF-B/C/D`）。統合時に B/C/D の★問題キーに置き換えること。
- partA.tex 命題 A:prop:KS2 の後の注意：`REF-B: B:cor:S2`（$K(S^2)=\Z[\ell]/(\ell-1)^2$ は §3 で Bott を使わずに出る、と書いた）
- partA.tex 注意 A:rem:betasign：`REF-D: D:def:ch`（Kc 上の ch は §7）
- 問題数の `\kisoprobtotal` は front.tex で使っている（統合時に全巻の問題数に置き換え）。

## 他担当が使うラベル（すべて定義済み）
A:lem:extsec, A:lem:extiso, A:lem:exthtpy, A:prop:metric, A:lem:projbundle, A:prop:complement, A:cor:proj, A:lem:proj, A:thm:htpy, A:cor:htpy, A:prop:clutch, A:eq:clutchops, A:lem:GLconn, A:prop:vectsn, A:lem:wind, A:lem:rot, A:prop:loops, A:eq:Eg, A:prop:S2, A:prop:smooth, A:rem:c1sign,
A:def:K, A:prop:stable, A:prop:Kbasic, A:def:Kt, A:def:Krel, A:lem:quot, A:prop:exact3, A:lem:contract, A:def:Kn, A:lem:susp, A:prop:K1GL, A:thm:les, A:cor:split, A:prop:prodpt, A:prop:K1S1, A:prop:KS2, A:prop:toeplitz, A:def:prod, A:lem:sign, A:def:Kc, A:prop:Kc, A:def:triple, A:lem:Lgroup, A:thm:triple, A:cor:triple, A:cor:Kctriple, A:prop:betaL, A:rem:betasign, A:tab:conv。

注意（記号の違い）：
- 簡約外積を §3 では $a\wedge b$ と書いた（定義 A:def:prod(b)）。partB.tex は $a*b$ と書いている。どちらかに揃えること。
- Kc の外積 $\Kc(Y)\otimes\Kc(Y')\to\Kc(Y\times Y')$、$a\boxtimes b$ は、命題 A:prop:Kc の直後の段落で定義した（B が (P2) で使う形）。
- 連結準同型 δ は「$\delta:=(k^*)^{-1}l^*s_Y^*$」（錐 $X\cup\Cn Y$ による）。その符号は Puppe 列の符号の選び方による。§5 の 6 項完全列で周期性と合成するときは、この定義をそのまま使えばよい（定理 A:thm:les の自然性は証明済み）。

## 【文献】の一覧と使い方
- 位相の初歩 (T1)〜(T7)：Munkres『Topology』第2章〜第4章\tQ。§2 の冒頭にまとめ、§2・§3 のすべての商空間・延長・1 の分割で使う。(T5)（閉同値関係による商がコンパクト Hausdorff）は出典の位置に\tQ を付けた。
- そのほかの引用はない。前提の巻からの参照（すべて PDF のテキストで番号を確認）：基礎1 定理 7.8・例 7.5・例 7.9・定理 7.19・定義 10.1・例 10.4・例 10.5、基礎4 定理 5.7・定理 5.8(c)・補題 5.11・定理 5.12（Toeplitz。補題 5.11 は Fejér の定理を【文献】として使っている。Fejér の定理は §4 で証明されるので、統合後は「§4 で証明」と注記するとよい）、指数定理1 定義 7.1・定義 7.3・例 7.4・例 7.5・命題 2.8・§7.2。

## A:prop:betaL（β と [L]−1）の確定
- 規約：$S^2=\C^+=D_0\cup D_\infty$。$E_g$ は内側の座標 $v$ を外側の座標 $g(z)v$ に貼る（式 A:eq:Eg）。$h:\C^+\to\CP^1$、$z\mapsto[z:1]$、$\infty\mapsto[1:0]$。
- $L=\cO(-1)$ の枠 $s_1=([z:1],(z,1))$（内側）、$s_0=([1:w],(1,w))$（外側）について $s_1=z\,s_0$ なので $h^*L\cong E_z$、$h^*H\cong E_{z^{-1}}$。
- 三つ組 $(\triv1,\triv1,z)$ を $U=\{|z|<1\}$ で表すと、系 A:cor:Kctriple(b) の $\hat E$ がちょうど $E_z$ になる。結論：**$\beta=[\triv1,\triv1,z]=h^*([L]-1)=h^*(1-[H])$**（$L\oplus H\cong\triv2$ による）。$\beta=[H]-1$ ではない。
- $\int_\C\ch\beta=-1$（指数定理1 例 7.5）と $\int_{\CP^1}c_1(L)=-1$（基礎1 例 10.4）の両方と符号が合う。$h$ は正則写像なので向きを保つ。
- そのほかの式：$[\triv1,\triv1,z^k]=k\beta$（$k\ge0$）、$[\triv1,\triv1,\bar z]=-\beta$、$\Kc(\C)=\Z\beta$。

## 検算（check_A.py、numpy・fractions のみ）
- A_toep：$\wind f=-1$、$f_t\ne0$、$f_1=-2/z$、$\bar f=(1-z/2)(1-2z)$、$T_f(1/(z-2))=0$（Fourier 係数）。
- 回転の補題 $K_t$ の明示式と $\det$（$g=h=z$ と $g=z$、$h=z^{-1}$）、端点の値。
- $L$ の貼り合わせ $s_1=zs_0$、$\int c_1(L)=-1$（Fubini–Study 計量の数値積分）、$\int\ch\beta=-1$。
- $T^{1,0}\CP^1$ の貼り合わせ $-z^{-2}$ と $\int c_1=2$。射影 $p=vv^*/|v|^2$ の性質、$L^\perp$ の枠と $\det(s,t)=-(1+|z|^2)$。
- 補題（$\GL_n$ のループの持ち上げ）$h(a,b)$ の $h(a,b)a=b$ と可逆性。$\det(zg+(1-z)I)$ が多項式。
- 三つ組の群：$M_\theta^{-1}$ の式、$M_{\pi/2}=\rho\operatorname{diag}(-1,1)$、$\begin{psmallmatrix}0&\tau\\\sigma&0\end{psmallmatrix}=\operatorname{diag}(\tau\sigma,1)\rho$。
- A_K1S1：$\Ker T_f^*\ni(1,-z),(0,1)$、$T_f$ の単射性（打ち切り）、$\wind\det f=2$。A_triple：$\wind(z^2-\frac14)=2$、$\wind\bar z=-1$。

## 自信のない箇所・統合時の注意
- (T5) の出典位置（Munkres の何章か）は未確認（\tQ）。
- 命題 A:prop:smooth（§2.6）の境界つき多様体の場合は、1 の分割による近似の議論が境界まで通ることを前提にしている（境界つきの滑らかな 1 の分割は基礎1 §2.7 の範囲。§2 の本文に書いた）。
- 補題 A:lem:sign(b)（$S^1\wedge S^1$ の座標の入れ替えが $-1$）は、命題 A:prop:Kc(a)(b) の同相写像を先取りして使う（前方参照）。論理の循環はない。
- 定理 A:thm:les の連結準同型の符号は、Puppe 列の段で $\tau^*=-1$ が現れる。完全性には影響しない。§5 で 6 項完全列を作るときは、この δ の定義をそのまま使う（ほかの定義の符号と比べる必要はない）。
- §1・§3 の $K(S^2)$ の計算（命題 A:prop:KS2：$\Kt(S^2)=\Z([L]-1)$、$([L]-1)^2=0$）は Bott を使っていない。B の系 B:cor:S2 との重複は、B 側で「§3 の命題とも一致する」と書けば十分。
- front.tex の「この巻で分かるようになること」と地図の表の §4〜§7 の内容は、指示書の構成から書いた。B/C/D の実際の主張と違えば統合時に直すこと。
