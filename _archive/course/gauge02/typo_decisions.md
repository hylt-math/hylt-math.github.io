# ゲージ理論 第2巻　記号・用語の統一の決定（T1、2026-12-23）

T2 はこれを読んでから従う。数学の主張は変えない。件数は 10 ファイル（front, partA〜D, solA〜D, back）を grep で数えた多数派と、brief.md の規約・front の規約表（表 A:tab:conv）による。
**出力が同じ書き方は直さなくてよい**：`\|x\|` と `\nrm{x}`、`\cM^*_k` と `\cM_k^*`、`\cB^*_l` と `\cB_l^*`、`\Om` と `\Omega`、`\Gam` と `\Gamma`、`\CPb` と `\overline{\CP}{}^2`（`\CPb` は pre_gauge02.tex に移す。T1）。1 つの式の中ではどちらかに。

## 1. 接続・作用素・複体
- 外微分は立体 `\dd`。共変外微分 $\dd_A$、随伴 $\dd_A^*$、$\dd_A^+$（全ファイルで既に立体。斜体の `d_A` は 0 件）。
- $D_A:=\dd_A^*\oplus\dd_A^+$（全ファイル一致）。
- 変形複体のコホモロジーは $H^0_A$・$H^1_A$・$H^2_A$（上付きが次数、下付きが $A$。全ファイル一致）、調和空間は $\cH^i_A$、自己双対・反自己双対の調和 2 形式の空間は $\cH^\pm$（計量を明示するとき $\cH^+_g$）。次元は $h^i=\dim H^i_A$。
- 次元公式 $d(k)=8k-3(1-b_1+b_+)$。Betti 数 $b_1$、$b_\pm$（`b_+`、`b_-`。上付きの $b^+$ は 0 件）、$b_2$。
- 行列式直線束：$\det D_A$、束としては $\cL$（partC の記号）。用語は「行列式直線束」（全ファイル一致）。

## 2. 空間・群
- Sobolev 空間は $L^2_l$（$l\ge2$ 固定、$k$ は instanton 数なので Sobolev の添字に $k$ を使わない。`L^2_k` は 0 件）。$\cA_l$、$\cG_{l+1}$、$\cB_l$、$\cB^*_l$、$\cA^*_l$。モジュライ空間 $\cM_k$、既約な部分 $\cM^*_k$、コンパクト化 $\overline{\cM}_1$。
- **基点つきゲージ群は $\cG^0_{l+1}$、枠つき接続の空間は $\tilde\cB_l$、$\tilde\cB^*_l$**（partA §2 の定義。ゲージ1 の $\cG_0$・$\tilde\cB$ の Sobolev 版）。partD l.292・299 の `\cG_0`・`\widetilde\cB^*` は `\cG^0_{l+1}`・`\tilde\cB^*_l` に（T2）。
- 安定化部分群 $\Gamma_A$。スライス $T_{A,\varepsilon}$（**`\varepsilon`**。partA 44・partB 3・front 1・partD 1 が `\varepsilon`、partC の `T_{A,\epsilon}` 6 箇所は T2 が `\varepsilon` に）。小さい正数はすべて `\varepsilon`。**`\epsilon` は向きの符号 $\epsilon_i\in\{\pm1\}$（partD・solD）にだけ**使ってよい。
- 可約点：$P$ の簡約 $E=L\oplus L^{-1}$、$e=c_1(L)$、$\ad P=\underline{\R}\oplus L^{\otimes2}$ の形（`L^{\otimes2}`。全ファイル一致）。
- $\CP^2$、$\overline{\CP}{}^2$（`\CPb` 可）、$S^2\times S^2$、K3、$E_8$。
- 近似解 $A'_{x,\lambda}$、$\mu$ 写像 $\mu(\Sigma)$、点類 $\nu$、$V_\Sigma$、多項式不変量 $q_{k,X}$、交叉形式 $Q_X$（全ファイル一致）。

## 3. 用語
- 「一般の計量」（全ファイル一致。「一般な」は使わない）、「正則な点」「正則な計量」、「既約・可約」、「錐」「錐点」、「端」、「首輪」、「スライス」「変形複体」「局所模型」「横断性」（「横断的」は形容詞として可）、「コボルディズム」、「多項式不変量」、「向きづけ可能」「向きづけ」、「ホモロジーの向き」。
- **「貼り合わせ」**（ゲージ1 の決定と同じ。front 3・partA 3 の「張り合わせ」は T1 が直す）。「接ぎ木」は使わない（back l.29 の「接ぎ木による」1 件は T2 が「貼り合わせによる」に）。
- 「Lie 環」（「Lie 代数」は使わない）。主束、随伴束、ゲージ変換、安定化部分群。
- 人名の連結は en ダッシュ `--`：Sard--Smale、Freed--Uhlenbeck、Atiyah--Hitchin--Singer、Donaldson--Kronheimer、Kobayashi--Hitchin、Atiyah--Singer（単一ハイフンの連結は 0 件）。Levi-Civita は 1 人の名前なのでハイフン。
- instanton はラテン文字。「反自己双対（ASD）」は各ファイルの初出で。

## 4. 書き方の体裁（第 1 巻と同じ）
- 手順の見出しは `\emph{第 N 段：…。}`。文中の写像は `${f:X\to Y}$`（括って Overfull や大きな Underfull が出るなら括らない）。
- `\S\ref` は `§\ref`。この巻の節の手書き §番号は `§\ref{...}`、前の巻の §番号（「ゲージ1 §5」）と文献の §（「DK §4.3」）は手書き。
- 前の巻の番号は「ゲージ1 定理 7.16」「基礎4 定理 6.2」「指数定理1 命題 7.14」（巻名と番号の間に半角空白、括弧の中でも巻名を付ける）。
- 問題の参照は `問~\ref{pr:…}`、小問は (a)(b)(c)、ヒントは `\hint{…}`。
- 作業メモを本文に出さない。**計算機による検算は「（計算機の記号計算で確かめた）」と書く**（solB の「check\_B.py [n]」は T1 が直す。他のファイルにもあれば同様に）。
- 地の文の数字は数式にしない（「4 次元」「2 形式」）。値としての数（「$k=1$」「$0$ である」）は数式。
- Čech は `\Cech`。log の Missing character は必ず直す。

## 5. 追記（点検の途中で決めたこと）
（T1・T2 が追記する）
- (T1) 向きの符号は **$\epsilon_i\in\{\pm1\}$**（partD・solD の多数派 35）。partA l.81・189 の `\varepsilon_i` は T1 が `\epsilon_i` に直した。小さい正数の `\varepsilon` とは区別する。
- (T1) $K3$ は数式で書く（`$K3$`、`$Q_{K3}$`、`$K3\#\CPb$`。partB・C・D の多数派 19）。partA・solA の地の文の「K3」は T1 が `$K3$` にした。
- (T1) 変形複体の次元は $h^i=\dim H^i_A$（front・partA）。partB の $h^i_A$（8 件）は T1 が $h^i$ にした。
- (T1) 対角行列は `\mathrm{diag}`（全ファイル 21 件がこの形で一致。`\operatorname` に直す必要はない）。
- (T1) 商 $/\{\pm1\}$ は `\{\pm1\}` と書く（`/\pm1`、`/\pm` は直す）。
- (T1) 英文の書誌の年は半角括弧「Amer.\ J.\ Math.\ 87 (1965)」（partA の多数派）。和文の中の「Atiyah--Hitchin--Singer（1978）による」は全角のまま。
- (T1) 作業メモの痕跡：partB l.741「D は…」（担当名）を「§\ref{D:sec7} では…」に直した。T2 も「^[ABCD] は」などを grep すること。
- (T2) 作業メモ「check\_C.py」「check\_D.py [n]」（partC 7・partD 7・solC 3・solD 9）：記号計算は「計算機の記号計算で確かめた」、数値の検算は「計算機で数値的に／数え上げても確かめた」。単純な整数の計算の確認は括弧ごと削除。
- (T2) Levi-Civita 記号は partC 命題 6.9 の $\varepsilon_{lmn}$ だけ。上の決定（`\epsilon` は $\epsilon_i$ だけ）に従い `\varepsilon` のまま（ゲージ1 の決定とは逆だが、この巻ではこれで一貫）。
- (T2) partD の `\cG_0`・`\widetilde\cB^*`（補題 7.16）は `\cG^0_{l+1}`・`\tilde\cB^*_l` に直した。注意 7.17 の「ゲージ1 §2.5 で予告した『$\widetilde\cB^*\to\cB^*$ …』」は引用なのでそのまま。
- (T2) 体積要素の前の細い空き：`f|F_A|^2\,\dd\mathrm{vol}`、`r^3\,\dd r` など（partC・partD・solC・solD 計 21 箇所を直した）。
