# 統合メモ（担当 B：§4 Bott 周期性）

## ファイル
- `partB.tex`（676 行。先頭 `\setcounter{section}{3}`、`\providecommand` で `\Aut`・`\lin`・`\pr`）
- `solB.tex`（110 行。問題の解答）
- `check_B.py`（fractions / numpy のみ。139 項目 ALL OK、約 2 秒）
- `main_B.tex`（単体ビルド用）、`build_B/B.pdf`（22 ページ。2 回ビルドで エラー 0・Overfull 0・未定義参照 0）
- この `integ_notes_B.md`

## ページ・問題・図
| 小節 | 開始ページ（B.pdf） |
|---|---|
| 4.1 規約と主定理 | 2（節頭・要点・動機は 1） |
| 4.2 clutching 関数 | 3 |
| 4.3 準備（ノルム・パラメータ積分・可逆性） | 5 |
| 4.4 Fejér の定理と Laurent 近似 | 6 |
| 4.5 多項式から 1 次式へ | 8 |
| 4.6 1 次式の分解 | 9 |
| 4.7 逆写像 ν と主定理の証明 | 12 |
| 4.8 周期性の各形 | 15 |
| つまずき・要点 | 17 |
| 問題 | 18 |
| 解答 | 19–22 |

- 本文 18 ページ、解答 4 ページ、計 22 ページ。
- 問題 3（★2）：B_linpt（★基本）、B_fejer（標準）、B_S2S2（★基本）。
- 図 2：B:fig:clutch（X×S² の clutching、p.3）、B:fig:split（1 次式の分解、p.12）。150 dpi で目視確認済み（矢印とラベルの交差なし）。

## 主なラベル（他担当が参照してよいもの）
- B:thm:bott（K(X)⊗K(S²)≅K(X×S²)）、B:cor:S2（K(S²)=Z[ℓ]/(ℓ−1)²）、B:cor:per（周期性 (a) K̃(X)≅K̃(S²∧X)、(b) K^{-n}≅K^{-n-2}、(c) Kc(Y)≅Kc(Y×C)）
- B:def:clutch（[E,f]）、B:lem:clutchbasic、B:lem:L、B:lem:zm、B:lem:ell2、B:prop:allclutch
- B:thm:fejer（パラメータつき Fejér）、B:cor:laurent、B:lem:linearize、B:thm:linsplit、B:prop:Q
- B:lem:onept（(Y×Y')⁺≅Y⁺∧Y'⁺）

## L / clutching の向きの規約
- [E,f]：X×D₀ 側の (x,z,v) を X×D_∞ 側の (x,z,f(x,z)v) と同一視（内側→外側）。A の (A:eq:Eg) と同じ向き（A の X₁=X×D₀、X₂=X×D_∞、φ=f）。
- L=O(−1)≅[C,z]（枠 s₀=(z,1)、s_∞=(1,1/z)、s₀=z s_∞）。H=O(1)≅[C,z^{-1}]。A の命題（S² 上の束）と一致。
- [E,z^m f]≅[E,f]⊗pr₂*L^{⊗m}。ℓ^m=1+m(ℓ−1)。
- β ↔ ℓ−1 は §3 の命題（A:prop:betaL）として仮定。自前の計算（check_B.py）でも、三つ組 (C,C,z) を D/S¹≅C⁺ に降ろすと clutching 関数 w/2、巻き数 +1 で L と一致。
- S² の基点は ∞。

## 他担当への参照（REF コメント。本文には \ref でなく文言で書いた）
- REF-A: A:prop:metric（Hermite 計量）
- REF-A: A:prop:complement, A:lem:projbundle, A:cor:proj（補束、連続な射影の像は部分束）
- REF-A: A:thm:htpy, A:cor:htpy（ホモトピー不変性）
- REF-A: A:prop:clutch（(a) 商が束、(c) ホモトピー、(d) 同型、(e) 直和・引き戻し）
- REF-A: A:def:K（Grothendieck 群、普遍性、K(pt)=Z）
- REF-A: A:prop:S2, A:prop:vectsn（S² 上の束、L≅E_z）
- REF-A: A:def:prod, A:prop:prodpt（簡約外積と q*: K̃(X∧Y)→K(X×Y) の単射性・像の記述）
- REF-A: A:def:Krel, A:def:Kn, A:def:Kc（K^{-n}(X,Y)=K̃(Σⁿ(X/Y))、Kc(Y)=K̃(Y⁺)）
- REF-A: A:prop:betaL（β ↔ [L]−1）
- 使わなかったもの：A:lem:extiso、A:thm:les（長完全列は A:prop:prodpt の中で使われるはず）。

## 文献の引用と使用箇所
- 基礎1 例 7.5・例 7.9（O(−1)、g₁₀=z）、例 10.4（∫c₁(O(−1))=−1）：注意 4.2（B:rem:conv）
- 基礎1 §6.5、基礎4 §5：Fejér の定理は引用だった、と §4.4 冒頭で言及
- 指数定理1 例 7.2・7.4・7.5・定理 7.7：動機と系 B:cor:S2 の後の注意、注意 4.2
- Atiyah『K-Theory』§2.2、Atiyah–Bott (Acta Math. 112, 1964)、Hatcher『Vector Bundles and K-Theory』§2.2：動機の段落で出典として（\tQ）
- 「位相の初歩」（貼り合わせの補題、チューブ補題、コンパクト→Hausdorff の全単射は同相）：§4.1 の「使うこと」と各証明

## 確認したこと
- 循環論法の回避：抽象環 R=Z[η]/(η−1)² と ι: R→K(S²) を使い、μ_R の同型（B:prop:bottR）から X=pt で K(S²) を得て、最後に B:thm:bott。(ℓ−1)²=0 は直接の clutching ホモトピーで先に証明。
- check_B.py：Fejér 核の恒等式と評価、|θ| の Fourier 係数、Lipschitz 評価；ランダムな 1 次式（a 特異を含む）で Q²=Q、Q'=p(1)Qp(1)^{-1}、p(z)Q=Q'p(z)、半径によらない、rk Q=wind det p、可換性；lin_n の恒等式とホモトピー (i)(ii)；問題 B_linpt の厳密値（fractions）；K(S²×S²) の計算；β の降下の巻き数；B_fejer(d) の σ₄f の明示式と誤差 0.25<1/2、評価 e(4)=0.486。
- 記号の衝突回避：1 次式化は lin（L と区別）、Fejér 核 Φ_N、環の生成元 η、写像は κ（D_k の添字 k と区別）、射影は π, π₀, π_∞, pr₁, pr₂。

## 不確かな点・統合時に確認してほしいこと
1. 確認済み（partA_s3a.tex）：A:prop:prodpt(b) は「K̃(X∧Y)→K(X×Y) は単射で、像は X∨Y への制限の核」。B の (P1) はこれに (a)（K̃(X∨Y)≅K̃(X)⊕K̃(Y)）を合わせた言い換えとして書いた。
2. 確認済み（partA_s3a.tex）：A:def:Kn で K^{-n}(X,Y)=K̃(Σⁿ(X/Y))、Σ=S¹∧（S¹=I/∂I）。B の (P2) と一致。外積 A:def:prod、Kc の定義 A:def:Kc、A:prop:betaL は partA_s3a.tex にはまだ無い（後続ファイルにあると想定してラベル名で REF した）。
3. A:prop:betaL の符号が β ↔ ℓ−1 でなく 1−ℓ になっていても、B:cor:per の同型の主張はそのまま成り立つ（生成元の符号が変わるだけ）。本文の「対応する」の記述だけ直せばよい。
4. A のラベル A:prop:clutch の項目記号 (a)〜(f) は partA_s2.tex（現時点）に合わせた。A が改訂して記号がずれたら (U4) の「(a)(c)(d)(e)」を直す。
5. 系 B:cor:per(b) の同型は S¹∧S¹≅S² の同相の選び方に符号の分だけ依存する（本文で、立体射影と R²=C による同相に固定すると明記）。§5 で 6 項完全列を作るときにこの符号の規約と合わせてほしい。
