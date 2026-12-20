# 点検者 T2 記録（三種の神器 第3巻　特性類と Hirzebruch–Riemann–Roch）

担当：partC.tex（§5〜§6）、partD.tex（§7）、solC.tex、solD.tex、back.tex。ビルドは tp2/ だけで行う。
開始時点で typo_decisions.md（T1）はまだない → 来たら読んで従う。それまでは多数派でそろえ、ここに記録。

## 1. 修正表
| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| partC 補題 C:lem:dbarprod の証明（l.150 の別行立て） | `\sum_I{}'`（2 箇所） | `\sideset{}{'}\sum_I` | 同じ証明の文中は `\sum'_I`（素数記号が Σ の右肩）。別行で `{}'` だと ′ が I の後ろに離れていた |
| partC 補題 C:lem:simplex の証明（l.229〜231） | (a)(b)(c) が改行だけで 1 段落につながる | 空行を入れて段落を分ける | 他の証明（命題 C:prop:chiadd など）と同じ体裁 |
| partC 命題 C:prop:HRRcpn の主張 | `…=\binom{n+k}n:=P_n(k)=\chi(\CP^n,\cO(k))` | `…=P_n(k)=\chi(\CP^n,\cO(k))` | 明らかな誤記。主張は全 $k\in\Z$ で、通常の二項係数は $k<-n$ で $0$（つまずき (1) が注意するとおり）。また $P_n$ は系 C:cor:chicpn で定義済みで `:=` は不適 |
| partC 補題 C:lem:koszul の証明（$x\in X$ の茎） | 正則な逆関数定理（基礎2 命題 3.7） | 正則な逆関数定理（基礎2 命題 2.3） | 名前と番号の不一致。基礎2 の 2.3 が逆関数定理、3.7 が陰関数定理（kiso02/partA.tex で確認）。座標を $f_i=z_i$ ととる議論は逆関数定理。back.tex の一覧に 2.3 を足す |
| partC 定理 C:thm:bertini の証明 (c) | `H^0(X,\C)`、`H^0(D_a,\C)`（3 箇所） | `;\C)` | 特異/de Rham の係数はセミコロン（front の規約表 $H^*(X;\C)$、全体で多数派） |
| partC 補題 C:lem:veryample(a) | 「とくに $m\ge m_0$ で $L^m$ は非常に豊富」 | 「とくに、ある $m_0$ について $m\ge m_0$ なら…」 | $m_0$ が未定義だった |
| partC 問 C_cech(b) | 「$Fc$ は…の元で、$\delta(Fc')=F\,\delta c'$ をみたす」 | 「…の元で、任意の余鎖 $c'$ について $\delta(Fc')=F\,\delta c'$ が成り立つ」 | $c'$ が未定義（解答 solC の読み方に合わせた） |
| partC 注意 C:rem:curves | 「位相的な Euler 数に等しい…$\chi(\cO_X)=\frac12e(X)$」 | 「位相的 Euler 標数 $\chitop(X)$ に等しい…$\frac12\chitop(X)$」 | typo_decisions §2・§7（$e(X)$ は §6・§7 の曲面の公式だけ、用語は「位相的 Euler 標数」） |
| partC §5 冒頭「§2・§3 から使うこと」、solC 問 C_ci(a) | `c(TX)` | `c(X)` | decisions §1（$c_k(X):=c_k(T^{1,0}X)$。命題 B:prop:adj の書き方と一致） |
| partD §6 冒頭・要点 (l.27, l.366) | `\mathrm{PD}[D]`、`\mathrm{PD}[C]` | `\PD[D]`、`\PD[C]` | decisions §4 |
| partD §6「この節の約束」 | `$e=e(X)=\sum_k(-1)^kb_k(X)$ は位相的 Euler 標数` | `$e=e(X):=\chitop(X)=\sum_k…$` | decisions §2・§7（$e(X)$ を最初に使う所で $\chitop$ との関係を断る） |
| partD 例 D:ex:int(2) | `\{pt\}` | `\{\mathrm{pt}\}` | 斜体の pt。§7 の `[\mathrm{pt}]`・`\Td(\mathrm{pt})` とそろえる |
| partD 補題 D:lem:pushC | `$i:C\hookrightarrow X$` | `${i:C\hookrightarrow X}$` | 文中の写像を `{}` で括る |
| partD 補題 D:lem:seq の証明 | `\chi(L(-C))` | `\chi(L\otimes\cO(-C))` | 同じ補題の主張の書き方にそろえる（$L(-C)$ はここだけ） |
| partD 系 D:cor:hilb・D:cor:noether・命題 D:prop:altchi の証明（5 箇所） | (b)(c)(d) が前の行に続けて同じ段落 | 空行で段落を分ける | 他の証明と同じ体裁 |
| partD 系 D:cor:noether の証明 (d) | 「$\int c_2=e$ は同定理 4.3」 | 「…指数定理1 定理 4.3」 | 「同定理」が何を指すか読めない（直前は定理 4.8） |
| partD 例 D:ex:surfaces、例 D:ex:applications(2)、命題 D:prop:chiy の証明 (d)、例 D:ex:hodgehyp（4 箇所） | `check\_D.py` | 「計算機の記号計算でも確かめた」など | 作業メモ（ファイル名）を本文に出さない（decisions §6） |
| partD 例 D:ex:applications(3)（3 箇所） | `\mathrm{Pf}(E)` | `\Pf(E)` | pre のマクロ（演算子名）に統一 |
| partD §7 要点 (4) | 「$y=-1$ が Euler 数」 | 「$y=-1$ が位相的 Euler 標数」 | decisions §7 の用語 |
| partD 式 D:eq:groth | `\qquad\text{in }H^*(\PP(E))` | `\qquad\bigl(H^*(\PP(E))\text{ で}\bigr)` | 英語の混在 |
| partD 補題 D:lem:relT の証明 | `u\in\ell\setminus0` | `\ell\setminus\{0\}` | 集合の差は集合で（他の箇所 `\setminus\{p\}` とそろえる） |
| partD 定理 D:thm:GRR(a) | Hirzebruch『Topological Methods』 | Hirzebruch『Topological Methods in Algebraic Geometry』 | 書名をそろえる（partC・back と同じ） |
| partD 定理 D:thm:GRR の証明（2 箇所） | `\mathrm{Fl}(E)` | `\Fl(E)` | decisions §1 |
| partD 注意 D:rem:chiysig | 「$L$ 類」 | 「$\Lcl$ 類」 | partC・partB の `\Lcl` にそろえる |
| partD 命題 D:prop:altchi(b) | `\rk(E)`（2 箇所） | `\rk E` | decisions §1（論文の引用の quote 内 `\rk(E)` は原文どおり残す） |
| partD 命題 D:prop:altchi の証明 (b) | `$\int\ch(E)\cdot$((a) の形式)`、「次数 0 の部分」 | `（(a) の形式）`、「次数 $0$ の部分」 | 和文中の半角括弧、数字は数式で |
| partD §7 の押し出しの冒頭・つまずき (2) | 「0 にならない切断」 | 「$0$ にならない切断」 | partC の書き方にそろえる |
| partD 統合論文 §10 の段落 | 「(C) 全 Euler 標数 に分け」 | 「…標数に分け」 | 余分な空白 |
| partD §6・§7 のつまずき・問題の見出し（4 箇所） | `\Needspace` なし | `\Needspace*{10\baselineskip}` と区切りのコメント行 | partC と同じ形（見出しの孤立を防ぐ） |
| solD 問 D_abelian(a)（2 箇所） | `\mathrm{Pf}(E)` | `\Pf(E)` | partD と同じ |
| solD 問 D_ci(a) の Koszul 分解 | `\cO\to\cO_X\to0` | `\cO\to i_*\cO_X\to0` | 補題 C:lem:koszul・問 C_ci の書き方（$\CP^4$ 上の層の列） |
| back.tex [Hi] | 「Todd 類と $L$ 類」 | 「Todd 類と $\Lcl$ 類」 | 本文の `\Lcl` とそろえる |
| back.tex 前提の巻 [基礎1] | §10.1・§10.2 がない | 「§10.1・§10.2（Chern 類の定義と自然性）」を足す | front・partA が「基礎1 §10.1」「基礎1 §10.2」を 7 箇所で引いている（grep で突き合わせ） |
| back.tex 前提の巻 [基礎2] | 命題 2.3・§5.5 がない | 「命題 2.3（正則な逆関数定理）」「§5.5」を足す | 2.3 は partC の修正（上）で引く番号。§5.5 は partB が 2 箇所で引いている |
| back.tex 前提の巻 [基礎4] | `\mathrm{ind}(\dbar+\dbar^*)` | `\ind(\dbar_E+\dbar_E^*)` | 本文（partC §4）の書き方・マクロにそろえる |
| back.tex 前提の巻 [指数定理1] | §4.4 がない | 「§4.4・定理 4.6（符号数定理）」 | partB が「指数定理1 §4.4 の符号数定理」と引いている（back の橋渡しの表にも §4.4） |

## 2. ページごとの点検記録

## 3. 図の点検記録

## 4. 判断に迷った点・範囲外の指摘
- back.tex の前提の巻の一覧を、全 9 ファイル（front・partA〜D・solA〜D）の「巻名＋番号」の引用と機械的に突き合わせた（/tmp の自作スクリプト。巻名の後に続く番号を同じ文の中で拾う）。差は上の 4 件だけ（他は巻名の切り替わりを拾い損ねた誤検出：partD の「基礎3 系 6.5 から…。命題 7.8(b)」は三種の神器2 の番号、partB l.20 の基礎4 の後の基礎1 の番号など）。
- partC §4〜§5 の斉次座標・多重円板の座標は下付き $z_i$、$z_j$（$z^m$ が多重指数の冪なので上付きにすると冪と衝突）。和の規約は使っていないので変えない。partD のアーベル曲面は $\dd z^1\wedge\dd z^2$（上付き、規約表どおり）。
- partD 定理 D:thm:RRsurf の証明第 2 段 $L=A-aH=(A^{m+1}-A^m)-a(H^{m+1}-H^m)$ は、和の記法の中に冪 $A^m$ が混じる（§6 の約束で $mL:=L^{\otimes m}$）。意味は通るので変えない。
- partD の統合論文の引用（quote 内の $\wedge^\bullet T$、$\rk(E)$、$\chi(X)$）は「文言どおり」の引用なので表記をそろえない。$H^\bullet(X,E)$（l.698 付近）も decisions §4 どおり残す。
- 範囲外（T1 の担当）：partB l.525 付近「Bott--Tu 第II章 §12」は空白なし（back の [BT] は「第 I 章」と空白あり）。
