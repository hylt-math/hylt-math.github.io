# 点検者 T1 記録（三種の神器 第3巻）
担当：front.tex、partA.tex、partB.tex、solA.tex、solB.tex、pre_sanshu03.tex。ビルドは tp1/。
## 進捗
- 2026-12-19 開始。typo_brief_local.md・vol01_v2/typo_brief.md・sanshu01/02 の決定を読んだ。
- typo_decisions.md を書いた（記号の統一の決定）。次は作業メモ grep → front から順に読む。

## 1. 修正表
| 箇所 | 旧 | 新 | 理由 |
|---|---|---|---|
| front l.35 前提 | 「§1・§2 で使う番号は次のとおり。§3 以降…まとめてある。」 | 「…使う主な番号は次のとおり。…まとめてあり、全 7 節と解答で引いた番号の全体は巻末の「前提の巻」の一覧にある。」 | brief 指示（一覧は主なもの、全体は巻末） |
| front 表1 l.71 | `$\int_Xc_n(TX)=\chi_{\mathrm{top}}(X)$` | `$\int_Xc_n(X)=\chitop(X)$` | 記号の統一（$c_k(X)$ 多数派） |
| front l.26 | 位相的 Euler 数 | 位相的 Euler 標数 | 用語の統一 |
| front 規約表 射影束 | `$\pi:\PP(E)\to X$` | `${…}$` | 文中の写像 |
| front 規約表 Euler 標数 | `$e(X)=\chi_{\mathrm{top}}(X)=\sum…$` | 「位相的 Euler 標数 $\chitop(X)=\sum…$（§6・§7 の曲面の公式では $e(X)$ とも書く）」 | $e(X)$ の使用範囲を明示（決定 2） |
| front 地図の表 §2 | タウトロジー束 | タウトロジー直線束 | 用語の統一 |
- front.tex 読了・修正済み（★8 問・全 22 問・v1・12 月 20 日を確認）。次は partA。

## 進捗メモ（作業中）
- partA l.1〜438 読了。直す予定：l.79 `\Td(T(X\times Y))=\Td(TX)\Td(TY)`→`\Td(X\times Y)=\Td(X)\Td(Y)`、l.101 $e$ の注、l.138〜142 `\wedge^bT`→`\Lambda^bT`（partD l.683 と同じ記号）、タウトロジー束→タウトロジー直線束（l.235,236,246,262,284,287,291,355）、文中の写像の括り（スクリプトで一括、後でビルド確認）。
- partA 読了・修正済み（下の表）。写像の括りはスクリプト（/home/claude/t1scripts/brace.py）で partA 22・partB 3・solA 2 箇所。partA l.380 の $p_i|_\ell:\ell\to(L_i)_x$ は括ると badness 10000 の Underfull が出たので戻した。次は solA → partB → solB。

| partA l.79 | `\Td(T(X\times Y))=\Td(TX)\Td(TY)` | `\Td(X\times Y)=\Td(X)\Td(Y)` | 記号の統一（$\Td(TX)$ は実の束の類と紛れる。§1 のつまずき点と矛盾） |
| partA l.101 | （$e=\int c_2(X)$） | （$K=K_X$、$K^2=\int_Xc_1(X)^2$、$e=\int_Xc_2(X)=\chitop(X)$。規約表~A:tab:conv） | $K^2$ が未定義のまま使われていた。$e$ の意味を明示 |
| partA l.138〜142 | `\wedge^\bullet T`、`\wedge^bT`（4 箇所） | `\Lambda^\bullet T`（$T=T^{1,0}X$）、`\Lambda^bT` | partA 命題~A:prop:dual・partD l.683 の $\Lambda^b$ と統一 |
| partA（12 箇所：l.235,236,246,262 見出し,284,287,291,355,612 ほか） | タウトロジー束 | タウトロジー直線束 | 用語の統一（brief） |
| partA 定理~A:thm:cw | `\qquad\text{in }H^{2k}(X;\C)\quad(k\ge0)` | `\qquad(H^{2k}(X;\C)\text{ で}、\ k\ge0)` | 英語の混在 |
| partA §2 要点 5 | `\pi^*E(1)` | `\pi^*E\otimes\cO(1)` | 命題~A:prop:releuler の書き方と統一（$E(1)$ は未定義の略記） |
| partA 問 A_blowup | 同次座標 | 斉次座標 | 用語の統一（partB・partC は「斉次」） |
| partA 問 A_nontriv(c) | 「（ヒント：…使え）」 | `\hint{…使え。}` | 体裁の統一（他の問題は \hint） |
| partA 22 箇所（l.122,243,286,303,312,365,382,397,399,406,414×2,420,467×2,469,539×2,599,614,631） | `$f:X\to Y$` など | `${…}$` | 文中の写像を括る |
| solA 解答 A_blowup(a)（2 箇所） | タウトロジー束 | タウトロジー直線束 | 用語の統一 |
| solA l.77, 121 | `$\pi|_C:C\to\CP^1$`、`$\int:H^2(X)\to\R$` | `{}` で括る | 文中の写像 |
- solA 読了（計算を検算：A_todd(c) 係数 1、A_blowup(d) 8 と 4、A_tensor(d) 3 と 30。すべて正しい）。次は partB。
| front・partA（6 箇所） | `問\,\ref` | `問~\ref` | 参照の書き方の統一（多数派） |
| partA 定理~A:thm:axioms(C2)・§2.7 | Whitney の和公式、Whitney 公式 | Whitney 和公式 | 用語の統一（多数派） |
| partB l.16 | `$\int_Xc_n(TX)=\chitop(X)$` | `$\int_Xc_n(X)=\chitop(X)$` | 記号の統一 |
| partB l.20 | Whitney 積公式（命題 10.12） | Whitney 和公式 | 用語の統一 |
| partB l.23 | `$\chi(X)=2-2g$`（三種の神器1 定理 6.2(d)） | `$\chitop(X)=2-2g$` | $\chi(X,E)$（層の Euler 標数）との混同を避ける |
| partB l.28, 412, 536(×2) | `H^\bullet` | `H^*` | 記号の統一（決定 4） |
| partB 注意~B:rem:rational | 「§2 の整係数の注意を参照」 | 「§2 の整数係数の注意~A:rem:integral を参照」 | 用語と参照先の明示 |
| partB l.150, 288, 513, 569 | `check\_B.py の [1]`・`[6]`・`[2]`・`[5]` | 「計算機の記号計算で検算した」など／削除 | 作業メモ（ファイル名）を本文に出さない |
| partB l.231（模型の計算の前） | `$t:=|v|^2=\sum_jv^j\bar v^j$ とし、` | 「…とし（$\C^r$ の標準の Hermite 内積。この小節では和を明記し、$\bar v^k$ の添字の上下は区別しない）、」 | 添字の規則 3：$\varphi_k:=-f\bar v^k/t$、$\partial t=\sum_k\bar v^k\dd v^k$ で上下が食い違って見える |
| partB l.228, 249, 259, 264, 642 | `$2$ 形式`・`$1$ 形式` | `2 形式`・`1 形式` | 決定 6 |
| partB l.312（2 箇所） | 1 の分割 | `$1$ の分割` | 表記の統一 |
| partB 注意~B:rem:thom、B:rem:euler | 第I章、第II章 | 第 I 章、第 II 章 | 表記の統一 |
| partB 命題~B:prop:pont の証明(c) | `${Jv\mapsto…=i\cdot…}$`（括り） | 括らない | 長い等式を括っていて badness 10000 の Underfull（l.507）が出ていた |
| partB つまずき点 | ねじれ | 捩れ | 用語の統一（partA・back） |
| partB 問 B_hirz(c) | 「を (c) と命題…から求め」 | 「を前半と命題…から求め」 | (c) の中で (c) を引いていた |
| partB l.536, 679, 697 | 写像 | `{}` で括る | 文中の写像 |
- partB 読了・修正済み（表~B:tab:ci の全値を手で検算、正しい）。図 B:fig:zero は後で目視。次は solB。
| solB l.28, 73, 95 | `check\_B.py の [7]` | 「計算機の記号計算でも確かめた」／削除 | 作業メモを本文に出さない |
- solB 読了（全計算を検算、正しい）。次は pre_sanshu03.tex 確認 → 残りの grep 点検 → 全ページ目視。
