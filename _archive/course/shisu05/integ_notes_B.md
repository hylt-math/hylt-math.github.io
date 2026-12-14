# integ_notes_B.md（担当 B：§3〜§4、solB.tex）

## 進み具合
- [1] brief.md、integ_notes_A.md、partA.tex を読み、A のラベル・記号に合わせた。前の巻の番号は /home/claude/ref/*.txt で確かめた（下の一覧）。
- [2] partB.tex を書いた：§3 族の切除と乗法性（3.1 準備、3.2 切除、3.3 ねじれ積）、§4 位相的指数と族の指数定理（4.1 Thom 写像、4.2 Thom 写像と指数、4.3 埋め込みと主定理）。図 1 枚（B:fig:embed）、つまずき、問 5 問（★2）。
- [3] solB.tex に 5 問の完全な解答を書いた。
- [4] main_B.tex（front + partA + partB + solA + solB）を build_B/ で xelatex 3 回。**エラー 0・Overfull 0・未定義参照 0**（CJK のイタリック形状の警告だけで、A と同じ）。58 頁。

## B のラベル（他の担当が引くもの）
| ラベル | 印刷番号 | 内容 |
|---|---|---|
| B:sec3 / B:sec4 | §3 / §4 | 節 |
| B:ss:prelim, B:ss:exc, B:ss:twist | 3.1, 3.2, 3.3 | 小節 |
| B:ss:thom, B:ss:thomcomp, B:ss:main | 4.1, 4.2, 4.3 | 小節 |
| B:lem:locvs | 補題 3.1 | 局所枠（$C^{0,\infty}$ の変換）による縦に滑らかな構造。貼り合わせはこれで済む |
| B:lem:cutoff | 補題 3.2 | $C^{0,\infty}$ の切り落とし関数 |
| B:rem:model | 注意 3.3 | **モデルが局所定数のファイバー束**（$B$ を開かつ閉な有限個に分け、$K(B)=\bigoplus K(B_c)$、$\inda$ は成分ごと） |
| B:lem:onechart | 補題 3.4 | 各 $T_b\in\cA$ で一つのチャートでノルム連続なら $T\in\cA(Y/B)$ |
| B:lem:invfn | 補題 3.5 | パラメータつきの逆写像 (a) 一様な局所単射性 (b) 逆の $C^{0,\infty}$ 性 |
| B:def:openemb | 定義 3.6 | 族の開埋め込み $j$、$j_\natural$、$j_*$（$K(B)$ 線形、引き戻しと可換） |
| B:lem:excrep | 補題 3.7 | 切除に向いた表示（第4巻 補題 2.21 の族版） |
| B:lem:locop | 補題 3.8 | 局在した量子化とその運搬（族版の作用素 $A$。チャートを $b$ ごとに微分同相で取り替える） |
| B:thm:excision | 定理 3.9 | 族の切除 |
| B:def:indU | 定義 3.10 | $\ind^{U/B}:=\inda^{Z/B}\circ\iota_*$ |
| B:cor:excision | 系 3.11 | (a) 開埋め込みで不変 (b) $K(B)$ 線形・引き戻しと可換 |
| B:def:vsprin | 定義 3.12 | 縦に滑らかな主 $G$ 束 |
| B:def:twistprod | 定義 3.13 | 族のねじれ積 $a\cdot b$（(a) $n\ge1$、(b) $n=0$） |
| B:lem:twistprod | 補題 3.14 | well-defined、$G$ 三つ組版 |
| B:lem:tensorest | 補題 3.15 | $\|T_T\|_{H^1\to L^2}\le C\|T\|_{H^1\to L^2}$ |
| B:thm:twist | 定理 3.16 | **ねじれ積の乗法性** $\inda^{Y/B}(a\cdot b)=\inda^{Z/B}(a)$（$\ind_G b=1$、$n\ge0$） |
| B:rem:twistgeneral | 注意 3.17 | 一般の $\ind_Gb$ の場合は使わない |
| B:lem:iota | 補題 4.1 | $\jmath:V\to Y=\Pfr\times_{O(k)}S^k$ |
| B:lem:TV | 補題 4.2 | $\Phi_{g,H}:T^*_vV\to T^*_vZ\oplus V_\C$ |
| B:def:thomV | 定義 4.3 | 族の Thom 写像 $\thom_V$ |
| B:lem:thomV | 補題 4.4 | well-defined と三つ組の式 |
| B:thm:thomcomp | 定理 4.5 | $\ind^{V/B}\thom_V(a)=\inda^{Z/B}(a)$（$n,k\ge1$） |
| B:lem:embed | 補題 4.6 | 族の埋め込み $(\pi,e):Z\to B\times\R^N$、$N=mM\ge n+1$ |
| B:lem:tube | 補題 4.7 | 族の管状近傍 |
| B:def:indt | 定義 4.8 | **族の位相的指数** $\psi_*\thom_\nu(a)=x\cdot\lambda_B$ の $x$ |
| B:lem:bottB | 補題 4.9 | $\ind^{B\times\R^N/B}(x\cdot\lambda_B)=x$ |
| B:thm:main | 定理 4.10 | **族の指数定理** $\inda^{Z/B}=\indt^{Z/B}$（定理 A:thm:main の証明） |
| B:cor:indep | 系 4.11 | $\indt$ の選び方によらないこと、$K(B)$ 線形、引き戻し |
| B:rem:compare | 注意 4.12 | 第4巻との比較 |
| B:fig:embed | 図 2 | 族の埋め込みと管状近傍 |

問題のキー（参照は `pr:...`）：
- §3：**B_onechart（★基本）**、B_cover（標準）、B_jstar（標準）
- §4：**B_trivial（★基本）**、B_torus（標準）

## 記号（B で決めたもの。partB 冒頭で `\providecommand`）
- `\cP` = $\mathcal P$：第4巻の作用素のクラス $\mathcal P^1$ にだけ使う。
- `\Pfr` = $\mathfrak P$：縦に滑らかな主束（§3.3、§4 の正規直交枠束）。$\mathcal P^1$ と区別するために導入した。
- `\cT` = $\mathcal T$（族の自明化の集合 $\cT_E$）、`\cZ` = $\mathcal Z=T^*_vZ\oplus V_\C$。
- `\Lev`、`\Lodd`、`\thom`（= $\vartheta$）：第4巻と同じ。
- $\mathrm p:Y\to Z$（ねじれ積・球面束）、$\mathrm p:V\to Z$（ベクトル束）、$\jmath:V\to Y$、$\lambda_B:=\mathrm{pr}_2^*\lambda_{\C^N}\in\Kc(B\times\C^N)$。
- $\ind^{U/B}$（開いた族の解析的指数）、$\ind^{V/B}:=\inda^{Y/B}\circ\jmath_*$。
- $T^*\R^N=\C^N$ は第4巻 §4 の規約 $x+i\xi$。$T^*_v(B\times\R^N)=B\times\C^N$。
- 位相的指数の値は $K(B)$。定義には指数定理2 定理 6.5・系 6.6（自明束の Thom 同型）を使う。A の §1 は「Bott 周期性（指数定理2 系 4.36）」と書いており、矛盾はない（系 6.6 は系 4.36 から出る）。

## 確認した引用番号（ref テキストで確認）
- 指数定理4：定義 2.1、定理 2.2、命題 2.7(a)(c)、補題 2.4（行列の平方根）、補題 2.16（零延長）、補題 2.20、補題 2.21、補題 2.22、定理 2.24、定義 2.25、注意 2.27、定義 3.2、補題 3.3(a)〜(d)、補題 3.5(a)〜(e)、補題 3.17(b)(c)、定義 3.18、補題 3.19(b)(d)、定義 3.20、補題 3.21(e)、定義 3.25、補題 3.26(a)(b)、補題 3.27(a)〜(d)、補題 3.29、定理 3.30(a)(b) とその証明、系 3.31、(G3)、定理 4.5、定義 4.14、系 4.21(a)(b)、補題 5.2(a)(b)(c)、定義 5.3、補題 5.4(b)(c)、補題 5.5、定理 5.6（証明の第 3・4 段）、補題 5.8、定義 5.9、定理 5.10。
- 指数定理2：(T2)、(T4)、補題 2.3(b)、補題 2.4、補題 2.6、系 2.15(a)、命題 3.2(b)（安定同型）、命題 3.22(d)、系 3.27(c)(e)、補題 5.7(a)(c)、命題 5.9、命題 6.1(a)〜(d)、定義 6.3、命題 6.4(a)、定理 6.5、系 6.6。
- 指数定理3：系 4.11、補題 7.4(a)、補題 7.6(c)、定理 6.5（パラメトリクス）、(M6)。
- 基礎1：付録 定理 A.7（Whitney）。基礎4：定理 2.14(2)。

## 設計メモ（統合時の注意）
- **連続性の扱い**：作用素の族の連続性は A:def:contfam（すべてのチャート）。B:lem:onechart で、$\cA$ の元については「各 $b$ で $\cA$ に入り、各点の近くで一つのチャートでノルム連続」で足りるようにした。§3.3 の $\tilde DL^{-1}$ はこれで確かめる（$A_H$ 自体は擬微分作用素ではない）。
- **切除**（B:thm:excision）：第4巻の作用素 $A$ を族の箱に局在させ（B:lem:locop）、運搬した族の連続性は $Z'$ のチャートを $b$ ごとの微分同相で取り替えて確かめる。指数束の比較は、安定化の切断を $U$ の中のコンパクト集合 $\tilde C$ に台をもつようにとり、核の束を $j$ で運んで行う（指数定理2 補題 2.3(b)）。A:lem:stab(a) は「各点で切断の値の張る空間と $\operatorname{im}T_{b_0}$ の和が稠密」で証明が通ることを本文で注意した。
- **ねじれ積**（B:thm:twist）：$\ind_G(b)=1$ のとき $Q$ を $Q+\phi\Pi_R$ に替えて $\Ker Q=\C v_0$（自明表現）、$\Ker Q^*=0$ とする。これで $\cW_-=0$ になり、**随伴の族の指数（A にない）を使わずに済む**。指数束は安定化 $(\cW,J_1\iota)$ を $Z$ から $Y$ へ運んで比べる（核の同型を弱解の正則性で示す）。
- **モデルが局所定数**：$Y=\Pfr\times_GF$ や球面束は、$B$ の連結成分ごとにファイバーの型が違いうる。A:def:fibbdl はモデル $X$ を固定しているので、B:rem:model で $B$ を開かつ閉な有限個に分けて扱った。統合時に A の定義の後に一言あるとよい（A は直していない）。
- **ファイバーの内積**：$Y_b$ の $L^2$ には第4巻の密度（$\mu_b\otimes\mu_F$ の押し出し）を使う。ノルムが同値な内積の取り替えは作用素の族の連続性・$\cA$・$\Ind$ を変えない（本文で一言）。
- **A:lem:orderred**：$L$ は作用素の連続族としてだけ使い、全シンボルの連続性は使っていない。$L_b^{-1}-\Lambda^{-1}$ のコンパクト性はファイバーごとに示す。
- 主定理では $N=mM\ge n+1$ をとるので法束の階数は $q\ge1$。Thom 写像との整合（B:thm:thomcomp）は $n,k\ge1$ だけ示した（$n=0$ は不要）。

## A への指摘（A のファイルは直していない）
- front.tex 49 行目の `% REF: B, C, D の★問題のラベルで置き換える`：B の★問題は `pr:B_onechart`（§3）と `pr:B_trivial`（§4）。
- partA.tex 67 行目の `% REF: B:thm:main`：定理 4.10 として存在する（本文の主張は A:thm:main と同じ形で、最後に「これで定理~\ref{A:thm:main} が証明された」と書いた）。
- A:def:fibbdl はモデルを固定しているが、§3.3・§4 の $Y$ はモデルが局所定数になる。B:rem:model で補ったが、A の定義の直後に「モデルが $B$ の開かつ閉な部分ごとに違ってもよい」と一言あると自然。
- A:thm:famind の主張は $n\ge1$。$n=0$ は A:rem:n0 にある。B は $n=0$ を B:thm:twist（$n=0$ の場合）と問 B_cover でだけ使う。
