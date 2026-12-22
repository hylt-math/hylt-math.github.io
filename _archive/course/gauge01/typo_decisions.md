# ゲージ理論 第1巻　記号・用語の統一の決定（T1、2026-12-22）

T2 はこれを読んでから従う。数学の主張は変えない。**出力が同じ書き方（マクロの別名や添字の順）は直さなくてよい**：`\|x\|` と `\nrm{x}`、`F_A^+` と `F^+_A`、`\dd\vol` と `\dd\mathrm{vol}`、`\Bb` と `\overline{B}`、`\Om` と `\Omega`、`\Gam` と `\Gamma`。
件数は 10 ファイル（front, partA〜D, solA〜D, back）を grep で数えた多数派と、brief.md の規約・front の規約表（表 A:tab:conv）による。

## 1. 微分・接続・曲率
- 外微分は立体 $\dd$（`\dd`、全体で約 1400 箇所の多数派）。斜体の `d` を外微分に使わない（`\nabla=d+A` → `\nabla=\dd+A`、`d^*` → `\dd^*`）。
- **共変外微分は $\dd_A$、形式的随伴は $\dd_A^*$**（立体）。A・B・front・solA の斜体 `d_A`（約 120）は `\dd_A` に直す（T1）。C・D は既に `\dd_A`。理由：同じ文の中で「$\dd$ を共変外微分 $d_A$ に替えた」と立体・斜体が混在していた。`\dd_{u\cdot A}` などの添字も同じ。
- 共変微分（作用素として）は $\nabla_A$。曲率 $F_A$、自己双対部分・反自己双対部分 $F_A^\pm$（$A$ が明らかなら $F^\pm$）。$\Lambda^2=\Lambda^+\oplus\Lambda^-$ への射影は $\pi^\pm$（partD の多数派）。
- Hodge 星は `\star`（$\star$）。`\ast`・`*` を Hodge 星に使わない。

## 2. 内積・ノルム・エネルギー
- 各点の内積 $\langle\cdot,\cdot\rangle$（$\langle a,b\rangle=-\tr(ab)$）と $|\cdot|$。$L^2$ 内積 $(\cdot,\cdot)$、ノルム $\|\cdot\|$（`\|…\|` と `\nrm{…}` は同じ出力なので混在可。1 つの式の中では片方に）。Sobolev ノルムは $\|f\|_{L^p_k}$、領域を書くとき $\|f\|_{L^p_k(U)}$。
- Yang--Mills 汎関数 $\YM(A)=\int_X|F_A|^2\,\dd\vol$（`\YM`）。**領域 $U$ の上のエネルギーは $\cE(A;U)=\int_U|F_A|^2\,\dd\vol$**（partD の記号）で、$\cE(A;X)=\YM(A)$。$\cE$ は初出（partD）で定義と $\YM$ との関係を一言書く（T2 が確認）。
- 体積：**微分形式としての体積形式は $\vol$**（$\tr(F\wedge F)=(|F^-|^2-|F^+|^2)\vol$、$\alpha\wedge\star\beta=\langle\alpha,\beta\rangle\vol$）。**関数の積分は $\int_Xf\,\dd\vol$**（`\,\dd\vol`）。`\int_X f\vol` の形（A・B・solB に数箇所）は `\int_X f\,\dd\vol` に（T1）。数としての体積 $\vol(S^3)=2\pi^2$ はそのまま。

## 3. 群・空間
- instanton 数 $k=c_2(P)$。束 $P$、$E=P\times_G\C^2$、**随伴束 $\ad P=P\times_{\Ad}\g$**（用語は「随伴束」。初出で名前を書く）、$\Ad P$。
- ゲージ群 $\cG$。**$\cG$ の元は $u$、作用は $u\cdot A$**（右作用、多数派 67）。局所的な $G$ 値写像（遷移関数・貼り合わせ写像・局所ゲージ変換 ${g:U\to G}$）は $g$ で、$g\cdot A:=g^{-1}Ag+g^{-1}\dd g$ と書いてよい（partA §2.7 の CS の公式など）。**「$g\in\cG$」と書いて $g\cdot A$ とする箇所は $u$ に**（partB に 2〜3 箇所、T1。partC の 7 箇所は T2 が文脈で判断）。**`u^*A`（partC 7 箇所）は $u\cdot A$ と同じ意味なら `u\cdot A` に（T2）**。
- 接続の空間 $\cA_P$（$P$ が明らかなら $\cA$）、$\cB=\cA/\cG$（$\cB_P$ も可）、安定化部分群 $\Gamma_A$、ホロノミー群 $\Hol_x(A)$ など `\Hol`、モジュライ空間 $\cM_k$（底空間を書くとき $\cM_k(X)$、$\cM_1(S^4)$）、コンパクト化 $\overline{\cM}_k$、理想 instanton の空間 $\IM_k$（`\IM`）。
- Chern--Simons：形式 $\CS(A)$（`\CS`）と $S^3$ 上の汎関数 $\csn$（`\csn`、partD の記号）を区別する（$\csn$ の初出で $\CS$ との関係を一言、T2）。
- 四元数 $\HH$、純虚部 $\Im\HH$、$\Sp(1)=S^3\cong\SU(2)$。四元数の基底は `\qe`・`\qu`（partB の定義）。
- 標準 instanton とその平行移動・拡大は $A_{a,\lambda}$（中心 $a$、尺度 $\lambda$ の順。全ファイル一致）。
- Sobolev 空間 $L^p_k$、$L^2_k$（`L^p_k` の順。全ファイル一致）。基礎4 の $H^k$ は「$L^2_k=H^k$」の対応を言う箇所だけ。
- 球：$\R^4$ の単位球 $B=B^4$、閉球 $\overline{B}$（`\Bb`）、原点中心半径 $r$ の球 $B_r$、**点 $x$ 中心半径 $r$ の球は $B(x,r)$**（partD の多数派 17）。**partC・solC の `B_r(x_0)`・`B_t(x)`・`B_r(x)`（約 11 箇所）は `B(x_0,r)` などに（T2）**。$S^4$ の 5 次元の球 $B^5$、$\overline{B}{}^5$。

## 4. 用語
- 「反自己双対（ASD）」：各ファイルの初出（§1 の最初、§3 の最初）で「反自己双対（ASD）」、以後は ASD。自己双対は「自己双対（SD）」。
- instanton（ラテン文字、カタカナにしない）、標準 instanton、理想 instanton、泡、Coulomb ゲージ、**$\varepsilon$ 正則性**（数式の $\varepsilon$。Unicode の `ε 正則性`（partC 1・partD 7・solD 1・back 1）は `$\varepsilon$ 正則性` に（T2））。小さい正数は `\varepsilon`。**`\epsilon` は Levi-Civita 記号 $\epsilon_{mnp}$ にだけ**使い、カットオフや小さいパラメータの `\epsilon`（partC・partD・solC）は `\varepsilon` に（T2）。
- 主束（主 $G$ 束、主 $\SU(2)$ 束）、随伴束、同伴束（一般の $P\times_G F$）、ゲージ変換、ゲージ群、基点つきゲージ群、安定化部分群、既約・可約、ホロノミー群、中心化群、写像度（`\deg`）、貼り合わせ（「張り合わせ」は直す）、貼り合わせ写像、共形不変、動径ゲージ、連続法、除去可能特異点、パッチ、コンパクト化、Hermite--Einstein、Uhlenbeck のゲージ固定、Uhlenbeck のコンパクト性。
- 人名の連結は en ダッシュ `--`：Yang--Mills、Chern--Simons、Donaldson--Kronheimer、Freed--Uhlenbeck、Donaldson--Uhlenbeck--Yau、Hermite--Einstein（全ファイル一致を確認済み）。'tHooft は `'tHooft`。

## 5. 書き方の体裁（第 1〜3 シリーズと同じ）
- 手順の見出しは `\emph{第 N 段：…。}`。文中の写像は `${f:X\to Y}$`（括って Overfull や大きな Underfull が出るなら括らない）。
- `\S\ref` は `§\ref`（現在 0 件）。この巻の節の手書き §番号は `§\ref{...}`、前の巻の §番号（「基礎1 §9.2」）は手書き。
- 前の巻の番号は「基礎1 定義 9.12」「基礎4 定理 6.2」（巻名と番号の間に半角空白）。
- 問題の参照は `問~\ref{pr:…}`、小問は (a)(b)(c)、ヒントは `\hint{…}`。
- 作業メモ（"check"、".py"、"REF"、"担当"、"TODO"、"統合"、"brief"、"前任"、"並行"）を本文に出さない。計算機による検算は「計算機の記号計算で確かめた」と書く。
- Čech は `\Cech`。log の Missing character は必ず直す。

## 6. 追記（点検の途中で決めたこと）
（T1・T2 が追記する）
- (T1) **地の文の数字は数式にしない**：「4 次元」「2 形式」「5 径数族」「3 個」「1 つ」「1 対 1」（B・C・D の多数派）。front・partA・solA の `$4$ 次元` などは T1 が直した。値としての数（「$0$ である」「$k=1$」）は数式のまま。
- (T1) 人名は **'t Hooft**（空白あり。partB の多数派 10、正しい綴り）。front・partA の `'tHooft` は T1 が直した。
- (T1) 外微分の立体化：front・partA・partB・solA・solB の斜体 `d_A`・`d^*`・`\star d\star`・`\nabla=d+A`・`d_\nabla` 計 135 箇所を `\dd` にした（スクリプト /home/claude/t1scripts/dd.py）。
- (T1) 対角行列は `\operatorname{diag}`（A・solA・solD の多数派 9）。`\mathrm{diag}`（partB 2・solB 1 は T1、partC 1・solC 1 は T2）を直す。
- (T1) 用語は「Lie 環」（6 対 3）。「Lie 代数」（partB 2 は T1、partD 1 は T2）を直す。
- (T1) 多様体の体積（数）は `\vol(X)`（`\vol(S^3)=2\pi^2` と同じ）。partB の `\mathrm{Vol}(X)` は T1 が直す。
- (T1) 前の巻の番号には必ず巻名を付ける（「基礎1 定理 8.17」）。同じ文で直前に巻名が出ていても、括弧の中で番号だけ（「（定理 8.17）」）にしない。
- (T1) **頁ずれの注意**：front の目次の後の `\clearpage` を外した（目次の最終頁がほぼ空白、規約の頁が 5 行だけで表が次頁に流れていたため）。T1 の版では §1 以降の頁番号が 1 つ前に詰まる（全 104 頁）。T2 の頁ログは自分のビルドの頁番号で書いてよいが、その旨を記録に一言。
