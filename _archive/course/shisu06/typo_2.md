# 点検者 2 記録（第6巻　APS 指数定理）

担当：partD5.tex（§5）、solD.tex、partC6.tex（§6）、solC6.tex、partD7.tex（§7）、solD7.tex、back.tex。
ビルドは tp2_build/ だけで行う。数学の内容は変えない。

（作業中。区切りごとに追記する）

## 0. 前の担当の修正（ccfc658 → c18a0d8、記録なしで中断）の確認

`git diff ccfc658 c18a0d8` の担当 7 ファイル分を全部読んだ。数学の意味を変えた箇所はない。tp2_build に現在の正本を写してビルドし、errors 0、Overfull 0、未定義参照 0、multiply defined 0、Missing character 0（106 頁）。下の表に「前の担当の修正」として要約する（同じ修正は二重にしない）。

| ファイル | 前の担当の修正（要約） | 確認 |
|---|---|---|
| partD5 | 手書きの「§3」「§2・§3」を `§\ref{B:sec3}`・`§\ref{A:sec2}` に（冒頭・解答(3) も） | 正しい（節の並びどおり） |
| partD5 | 長い文中式を別行立て：$G^{(i)}_t$ の形、補題 D:lem:W (a)(c)(d) の式、$e^{-t\lambda^2}p^\kappa_t$ の書き換え、命題 D:prop:model (c) の Parseval、補題 D:lem:etaerfc の 3 式、命題 D:prop:duhamel (a) の極限 | 式は旧と同じ。意味の変更なし |
| partD5 | 「方針」の文の語順（McKean--Singer を主語の前へ）、「Dirichlet 型で 0」→「では 0 である」、「§5 の証明」→「この節の証明」、「問 C_erfc(3) でもある」→「でも扱う」、Bismut--Freed がない場合の言い方 | 文意同じ |
| partD5 | 補題 D:lem:dblcliff と $\tilde D^2$ の行列を `pmatrix` から `\bigl(\begin{smallmatrix}…\end{smallmatrix}\bigr)` に（文中の行列で行が広がらないように）。「定義 3.15 の (14)」に「指数定理1」を補う | 正しい |
| partC6 | 手書きの §4・§5・§2・§3・§7 を `§\ref{…}` に（要点、冒頭、注意 C:rem:dim1、命題 C:prop:varloc とその証明、規約の段落、注意 C:rem:cyl、つまずき） | main.tex の順（§5 が §6 の前）で「§5 の主定理」は正しい |
| partC6 | `\operatorname{sf}` → `\sfl`（本文 19、問題 8 箇所）、`\operatorname{ran}` → `\Ran` | 多数派・マクロにそろえた。正しい |
| partC6 | 冒頭に「前の巻から使う番号」（指数定理1 補題 3.17(c)、命題 3.20(c)、定理 5.25）を追加。「命題 3.20」「補題 3.17(c)」に「指数定理1」を補う | ref で番号を確認済み |
| partC6 | `\subsection{つまずきやすい点}`／`{問題}` を `\subsection*{§6 の…}` に（番号つき小節にならないように） | 方向は正しいが、§ 番号が手書き。§5・§7・解答見出しと合わせて下の修正表で `§\ref*{…}` にした |
| partC6 | ${H^1:=H^1(Y;F)}$、${\rho:[0,1]\to[r_0,r_1]}$、${u:Y\to\U(1)}$ を括る（`U(1)` → `\U(1)`）、第 3 段 (a) と定理 C:thm:var(c) の文の分割、問 C_kato の行列を smallmatrix、問 C_findim の $G_r$、$H_r$ を別行立て | 意味同じ |
| solC6 | `\operatorname{sf}` → `\sfl`（8 箇所）、行列を smallmatrix | 正しい |
| partD7 | 「前の巻から使う番号」から指数定理1 命題 3.16(a) を削除 | §7 の本文・解答で 3.16(a) は引いていない（旧版でも）。正しい |
| partD7 | ${\rho:[0,1]\to I}$、${\Psi:\cH_\R\to H^{2l}_c(X^\circ;\R)}$、${\beta:[0,1]\to\R}$ を括る。命題 D:prop:hodge 第 1 段、定理 D:thm:sign 第 3 段、例 D:ex:disk の $D^+f$ を別行立て。注意 D:rem:sign(c) の文の分割 | 意味同じ |
| partD7 | 「Atiyah--Patodi--Singer I §4」→「の論文 I の §4」。注意 D:rem:radical の括弧書きを文に分け、Poincaré 双対の出典 Bott--Tu を \tC で明記 | [BT] は back.tex にあり、対応する |
| solD7 | 解答 D_sign(1) の写像 3 つを `{}` で括る | 正しい |
| solD | 「§3 の命題」→ `§\ref{B:sec3}` | 正しい |
| back | 文献の説明の §番号を `§\ref{…}` に。[Gi] を「2nd ed.」、[WW] に版と出版社を補う。[WW] の参照先を問 C_heatS1 → 問 C_reflect に | Hurwitz の値は solC の解答 C_reflect（solC.tex 80 行）にある。正しい |
| back | 前提の巻の一覧：基礎4 から定理 2.11、補題 5.6、系 5.9、定理 5.8(a)、定理 2.14(1) を削除。指数定理1 に補題 3.17(d)、定義 3.15 の式 (14) を追加。指数定理5 に §6.2〜§7.3、§7、定理 7.7 を追加 | 本文・解答の全引用を抽出して照合した（下の 3 節）。削除した番号はどこでも引かれておらず、追加した番号は partC.tex 251・285・381 行、partD5.tex 279 行で引かれている。正しい |

## 1. 私の修正表（前の担当の修正のあと）

| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| partD5 / partC6 / partD7 のつまずき・問題の見出し（6 箇所） | `\subsection*{§5 のつまずきやすい点}` など | `\subsection*{§\ref*{D:sec5} のつまずきやすい点}` など | §番号の手書きをやめ、partA〜C の書き方（`§\ref*{…}`）にそろえる |
| solD / solC6 / solD7 の見出し（3 箇所） | `\subsection*{§5 の解答}` など | `\subsection*{§\ref*{D:sec5} の解答}` など | 同上（solA〜solC と同じ形） |
| partD5 注意 D:rem:structure (a)(c) | `$\int_X[\Ahat\ch]$`、`$\int_X[\Ahat\ch]_{(n)}$` | `$\int_X[\Ahat(X)\ch(E/S)]_{(n)}$`（2 箇所） | 本文のほかの箇所の表記にそろえる（(a) は $(n)$ の添字も欠けていた） |
| partC6 定理 C:thm:var(a) | `(4\pi)^{-\frac{n-1}2}` | `(4\pi)^{-(n-1)/2}` | 注意 C:rem:dim1 の同じ量の書き方にそろえる（文中の指数に分数） |
| partC6 注意 C:rem:dim1 の別行式 | `\tr\dot A_r\vol` | `\tr\dot A_r\,\vol` | 直前の文中式（前の担当が `\,` を入れた）とそろえる |
| partC6 問 C_findim(3)、solC6 解答(3) | 「$\{[p,q]\}$ と $c$ は許容分割」／「$\{p,q\}$ と $c$ は許容分割」 | 「分割 $p=s_0<s_1=q$ と $c_1:=c$ は許容分割」（両方） | 問題と解答で書き方が違い、どちらも定義 C:def:sf の「分割と正の数の組」の形でなかった |
| partD7 命題 D:prop:hodge 第 2 段 | 「各 $l$ について $C^l$ 級（…$N>l+\frac n2$ ととる）」 | 「各 $j$ について $C^j$ 級（…$N>j+\frac n2$）」 | この小節では $n=4l$ で $l$ は固定。微分の階数に同じ $l$ を使っていた（記号の衝突） |
| partD7 命題 D:prop:hodge (c) の証明 | 対称形式 $q(\omega,\omega')$（8 箇所） | $\mathsf q(\omega,\omega')$ | 同じ証明の最後で $q$ は負の指数（定義 D:def:sign）。記号の衝突。命題 D:prop:hinf の $\mathsf b$ と同じ書体にした |
| partD7 例 D:ex:disk 余核 | `\sigma1=-\varepsilon` と `\sigma(1)` が同じ行に混在 | `\sigma1` にそろえる | partA・partB・solB の多数派 |
| back 前提の巻 [基礎4] | §5.1 の (F1)〜(F4) | (F1)〜(F3) | 本文（partB 20 行の一覧と本文）が引くのは (F1)〜(F3) だけ |
| back [Me] | 「$b$ 計算による証明。」 | 「$b$ 計算による証明。本文では引かない。」 | Melrose の本は本文・解答で一度も引かれていない（[APS2] は既に「この巻では使わない」と書いてある）。背景文献として残し、その旨を明記 |
| partD5 命題 D:prop:halfline 証明 (b)(d)、補題 D:lem:etaerfc 証明 | 文中の長い式（$\partial_u(G_t(u-v)+G_t(u+v))=\dots=0$、$\partial_u(\kappa e^{\kappa^2t}W_\kappa)\|_{u=0}=\dots$、Cauchy--Schwarz の不等式の連鎖、$\int_0^\infty\kappa W_\kappa\dd v\le\dots=\kappa\sqrt{\pi t}$、$\eta_A(0)=\pi^{-1/2}\int\dots$）が行をまたいで割れ、前後の行が間延び | 別行立て（式そのものは同じ） | 表示の改善。意味は変えていない |
| partD5 命題 D:prop:trace (b) | $\|d_\lambda\|\le2e^{-t\lambda^2}G_t(2u)+\dots$ が割れ、行が大きく間延び（Underfull badness 10000） | 1 本目を別行立て、2 本目 ${\|d_\lambda\|\le C(1+\|\lambda\|)\dots}$ を `{}` で括る | 同上 |
| partD5 命題 D:prop:halfline (c)、命題 D:prop:model 証明、補題 D:lem:etaerfc 証明 | ${\pm G^{(a+b)}_t(u\mp v)}$、${e^{-t\lambda_j^2}\le\dots}$（2 箇所）、${A^2\phi_j=\lambda_j^2\phi_j}$、${s=w^2/\lambda^2}$ が行末で割れていた | `{}` で括る | 同上 |
| partD5 命題 D:prop:model 証明 (a) | 「\eqref{D:eq:sumlambda}（$e^{-t\lambda^2}\le e^{-t\lambda^2/2}$）で和をとると」（直前の行が大きく間延び） | 「$e^{-t\lambda^2}\le e^{-t\lambda^2/2}$ なので \eqref{D:eq:sumlambda} で和をとると」 | 語順だけの変更。間延びが消えた |
| partC6 定理 C:thm:var(a)、注意 C:rem:dim1 本文、partD7「部分積分。」 | `\tr(\dot A_ra^{(r)}_i)\vol` など（3 箇所） | `…)\,\vol` | partC（§4）の書き方 `\,\vol` にそろえる |
| partC6 定理 C:thm:var の証明 第 4 段 | 文中の $\|t^{1/2}H^Q_\rho(t)\|\le\dots\to0$ が割れ、行が間延び | 別行立て | 表示の改善 |
| partC6 問 C_sfprop(2) | 「$B_r:=A_{p+q-r}$（$r\in[p,q]$）について $\sfl(B_r)=\dots$」（行が間延び） | 「$r\in[p,q]$ について $B_r:=A_{p+q-r}$ とおくと $\sfl(B_r)=\dots$」 | 語順だけ。意味同じ |
| partC6 問 C_findim | 1 行目が大きく間延び（Underfull、行 326〜328） | 「Hermite 行列 $A$ について」として $\eta_A$、$\xi_A$ を別行立て、「（和は $A$ の固有値についてとり、重複度をこめる）」 | 定義の中身は同じ。$\eta_A$、$\xi_A$ が $A_r$ だけでなく一般の Hermite 行列 $A$ に対する記号であることが読み取れるようにした |
| partD7「部分積分。」 | 文中の $\dd(\alpha\wedge\star\bar\beta)=(\dots)\,\vol$ で行が間延び | 別行立て | 表示の改善 |
| partD7 例 D:ex:disk 余核 | 文中の $\psi=\sum_{m\ge0}c_m\bar w^me^{-B(\|w\|)}$ の前の行が間延び | 別行立て | 同上 |
| solD7 解答 D_cyl(1) | 文中の $f=\sum_kc_k\exp(-\int_0^u(k+a))e^{ik\theta}$ が exp の括弧の中で行割れ | 別行立て（`\Bigl(\Bigr)`。partD7 70 行の $k_k(u)$ と同じ形） | 表示の改善 |
| solD7 解答 D_sign(1) | 「${\pr:X^\circ\to Y}$ と ${i:Y\to X^\circ}$、$i(y)=(\epsilon/2,y)$ について」（行が大きく間延び） | 「射影 ${\pr:X^\circ\to Y}$ と、$i(y):=(\epsilon/2,y)$ で定まる ${i:Y\to X^\circ}$ について」 | 語順だけ。意味同じ |

この時点のビルド（tp2_build）：errors 0、Overfull 0、未定義参照 0、multiply 0、Missing character 0、106 頁。


試したが戻したもの：partD5 命題 D:prop:model の ${\jp\lambda^p\le\dots}$、${(\cE^{(i)}_tF)_j=\dots}$、partD7 の ${\Ker A=\Phi(\cH(Y))}$ を `{}` で括ると前の行がかえって大きく間延びしたので元に戻した（関係記号の後での改行は許す）。partD7 例 D:ex:disk の 1 行目と問 D_cyl の 1 行目の軽い間延びは、言い換えても改善しなかったので元のまま。

## 2. ページごとの点検ログ（tp2_build/shisu06.pdf、80 dpi で全ページ、図は 150 dpi）

ページ番号は本の頁番号（PDF の頁番号は 1 つ大きい）。

| 頁 | 内容 | 結果 |
|---|---|---|
| 60 | §5 冒頭・要点・方針、前の巻の番号 | 問題なし |
| 61 | 補題 D:lem:W、定義 D:def:halfline、命題 D:prop:halfline | 問題なし |
| 62 | 命題 D:prop:halfline の証明 (a)〜(e) | 文中式の割れ 4 箇所を別行立て・`{}` で修正（修正表）。再描画で確認 |
| 63 | §5.2 半円柱の模型、命題 D:prop:model と証明 | 文中式の割れ・間延びを修正。再描画で確認 |
| 64 | 証明 (c)(d)、命題 D:prop:trace と証明 | (b) の Underfull 10000 を修正。再描画で確認 |
| 65 | 補題 D:lem:etaerfc と証明、注意 | $\eta_A(0)$ の式を別行立て。問題なし |
| 66 | §5.3 二重、補題 D:lem:double・D:lem:doubleheat | 問題なし |
| 67 | 証明、§5.4、図 5（切り落とし関数） | 図：曲線の交差・ラベルの重なりなし（150 dpi で確認） |
| 68 | 補題 D:lem:glue と証明、熱作用素の固有展開 | 問題なし |
| 69 | 補題（熱作用素）と証明、命題 D:prop:duhamel | 問題なし |
| 70 | 証明 (b)(c)、§5.5 定理 1.4(b) の証明 | 問題なし |
| 71 | 注意 D:rem:structure、§5 のつまずき、問 17 | 問題なし（(a)(c) の表記は修正済み） |
| 72 | 問 18、§6 冒頭・要点、前の巻の番号、§6.1 | 問題なし |
| 73 | 補題 C:lem:resolv と証明 | 問題なし |
| 74 | 補題 C:lem:pert と証明（第 1〜4 段） | 問題なし |
| 75 | 証明の続き、§6.2、定理 C:thm:var と証明 | `\,\vol` を補った |
| 76 | 証明の続き、例 C:ex:S1、注意 C:rem:dim1 | 第 4 段の不等式を別行立て。再描画で確認 |
| 77 | 特性形式による表示、命題 C:prop:local と証明 | 問題なし |
| 78 | 円周の確認、§6.3、定義 C:def:sf、図 6、補題 C:lem:sfwd | 図：曲線・点・ラベル（+1、−1、$c$、$-c$、$0$、$p$、$q$）の重なりなし（150 dpi） |
| 79 | 定理 C:thm:sfvar、例 C:ex:S1sf、注意、§6 のつまずき | 問題なし |
| 80 | つまずきの続き、§6 の問題 19〜22 | 問 19(2)・問 22 の間延びを修正。再描画で確認 |
| 81 | §7 冒頭・要点、前の巻の番号、§7.1、定理 D:thm:cylsf | 問題なし |
| 82 | 証明、例 D:ex:cylS1 | 問題なし |
| 83 | §7.2、部分積分、補題 D:lem:decay | 部分積分の恒等式を別行立て。1 行目「$Y$ の調和形式…」の軽い間延びは残る |
| 84 | 補題 D:lem:prim、位相的な符号数、定義 D:def:sign、命題 D:prop:hodge | 問題なし |
| 85 | 命題 D:prop:hodge の証明 | $\mathsf q$ の書体を確認 |
| 86 | 注意 D:rem:radical、補題 D:lem:limit、命題 D:prop:hinf と証明 | 問題なし |
| 87 | 証明の続き、§7.3、定理 D:thm:sign と証明、注意 D:rem:sign | 問題なし |
| 88 | §7.4、例 D:ex:disk | $\psi$ の式を別行立て。1 行目の軽い間延びは残る |
| 89 | 比較、§7 のつまずき、問 23・24 | 問 23 の 1 行目に軽い間延び（残す） |
| 98（後半） | §5 の解答：解答 17 | 問題なし |
| 99 | 解答 18、§6 の解答：解答 19 | 問題なし |
| 100 | 解答 20〜22 | 解答 21(2) に軽い間延び（残す） |
| 101 | 解答 22(2)(3)、§7 の解答：解答 23・24 | 解答 23(1) の割れ、解答 24(1) の間延びを修正 |
| 102 | 解答 24(3) | 問題なし（残りは空白） |
| 103 | 参考文献 | 問題なし |
| 104 | 参考文献の続き、前提の巻、文献一覧 | 問題なし |
| 105 | 文献一覧の続き | 問題なし |

## 3. 図の点検ログ（150 dpi）

| 図 | 箇所 | 結果 |
|---|---|---|
| 図 5 切り落とし関数（D:fig:cutoff） | partD5、67 頁 | 上下 2 段とも曲線は軸と交差せず、目盛ラベル（$\frac14$、$\frac12$、$\frac1{16}$、$\frac18$、$\frac58$、$\frac34$、$1$）・関数名ラベルの重なりなし。本文の値（$\chi_1$ は $u\le\frac14$ で 1、$\frac12$ 以上で 0 など）と一致 |
| 図 6 スペクトル流（C:fig:sf） | partC6、78 頁 | 青（+1）・赤（−1）の交点の位置とラベルが合う。$\pm c$ の破線は固有値の曲線と交わらない（本文の「$\pm c$ が固有値に当たらない」と一致）。$0$ と $p$ のラベルは近いが重ならない |

## 4. 判断したところ（直さなかったもの）

- partC6 §6.1 で $\operatorname{End}F$ の切断を $X$ と書く（多様体 $X$ と同じ文字）。§6.1 の中だけの局所的な記号で、§6 では多様体 $X$ が出ないので残した。
- partC6 補題 C:lem:pert の $\mathcal G(r)_{il}$、$\mathcal M_{kl}$ は有限次元の行列成分で和を明示（$\sum_k$）。正規直交基底なので添字の上下は付けない（手順書のとおり）。
- partD7 で $\int_XL(X)$ と $\int_X[L(X)]_{(n)}$ が混在。前者は注意・つまずき・問題の略記で、定理・証明では後者。数学の慣用なので残した。
- 「関係記号の後での行割れ」は TeX の通常の改行として許し、行が大きく間延びするときだけ別行立てや語順で直した。
- back.tex の [APS2] と [Me] は本文で引かないが、背景文献として残す（どちらも「この巻では使わない／本文では引かない」と明記）。前提の巻の一覧は本文・解答のすべての引用と一致（前の担当の修正後。3.16(a) は front・partA の「命題 3.16」の引用に含まれるので残す）。
- 表紙の日付（v1 2026-12-17）は front.tex（担当 1）の担当なので見ただけ。

## 5. 最終ビルド（tp2_build、全 .tex を正本からコピー）

errors 0、Overfull 0、Underfull 17、未定義参照 0、multiply 0、rerun 0、Missing character 0、106 頁。私の担当ファイルに残る Underfull は partD7 85 行の 1 件（badness 1097、軽い）だけ。
