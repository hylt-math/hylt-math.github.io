# integ_notes_D.md（担当 D：§6〜§7、solD.tex、back.tex）

## 進み具合
- [1] 設計済み（数式は手で確認）。partD.tex を節ごとに書き足している。
- [2] partD.tex §6.1〜6.5（D:rem:resc まで）は前任者が書いた（598 行）。全部読んだ。
- [4] §7.1〜7.3 を書いた（D:rem:local, D:lem:famfilt, D:lem:famgauge, D:lem:famcurv, D:prop:famsymb, D:thm:famcoef, D:thm:tzero, D:prop:etazero, D:cor:class）。ビルド通過。次は §7.4（D:lem:gap, D:prop:kerbundle, D:lem:Rest, D:lem:words, D:thm:tinf）と §7.5（D:cor:local, D:rem:nonconst）。
- [3] 399 行の文を言い換えた（D:rem:nonconst を参照）。§6 のつまずき・問題（D_phi, D_inv★, D_bott）を書いた。次は §7.1。
- 次：§6 のつまずき＋問題（D_phi, D_inv★, D_bott）→ §7.1〜7.5 → §7 つまずき＋問題（D_product★, D_euler）→ solD.tex → back.tex → check_D.py → main_D.tex / build_D。

## §7 の設計（確定）
- 7.1 族の Getzler 次数：C=Λ T_b^*B ⊗^ Cl(V)、C_(k)=⊕_j Λ^j⊗Cl_(k-j)、gr_k→Λ^k(V^*⊕T^*B)。
  str_E(Σ f^J A_J)=(-2i)^l Σ f^J str_{E/S}(σ(A_J)_[n])。δ_λ 全次数、λ=√t で δ_t。
- 7.2 ゲージは \hnabla の動径平行移動。\tilde c_a=c_a+γ_{aα}f^α、γ(0)=0、gr_1=e^a。
  gr_2 \hat F_{jk}(0)=-½Ω_{jk}（Ω_{jk}(X,Y)=<R^v(X,Y)e_k,e_j>、T_yZ 全体の 2 形式）。
  記号 K=-Σ(∂_k+¼Ω_{kl}w^l)^2+F_y。定理6.13・Mehler 6.14 を可換 A=Λ^ev(T_y^*Z) で。
- 7.3 D:thm:tzero：冪 t^{i-l-|J|/2}≥0、κ 因子 (4π)^{-l}(-2i)^l(2πi)^{-j}=κ^{l+j}。
- η_t の t→0 有界性：計量 g^v/u の族 Z×R_+→B×R_+。
- 7.4 D:thm:tinf：一様ギャップ、Riesz 射影、Volterra、主要項 P e^{-(∇^K)^2} P、ch 誤差 O(t^{-1/2})、η 誤差 O(t^{-3/2})。
- 7.5 D:cor:local：A:cor:kercoker と指数定理2 定義7.1・補題7.27(c)。

## A〜C への気づき（直していない）
- partA.tex 98 行・front.tex 45 行の `% REF: D:thm:transg, D:thm:tzero, D:thm:tinf, D:cor:local` は D で定義する（下のラベル）。
- front.tex の★一覧（49 行付近）に D の★として pr:D_inv と pr:D_product を入れてほしい。

## [5] §7.4–§7.5・§7 の問題（完了）
- §7.4（D:ss:tinf）：D:lem:gap、D:prop:kerbundle、D:lem:Rest、D:lem:words、D:thm:tinf（語展開 D:eq:wordexp、6 段）を書いた。
- §7.5（D:ss:local）：D:cor:local、A:thm:bismut との対応の段落、D:rem:nonconst（\tC。C^N を偶な部分に加える安定化）。
- §7 のつまずきやすい点（7 項目）、問題 D_product（★基本）、D_euler（標準）。
- ビルド：エラー 0、Overfull 0、未定義参照 0、109 頁（solD・back はまだスタブ）。
- 次：solD.tex（D_phi, D_inv, D_bott, D_product, D_euler の解答）→ back.tex → check_D.py → 最終ビルド。

## [6] solD・back・check_D・最終ビルド（完了）
- solD.tex：D_phi、D_inv、D_bott、D_product、D_euler の解答（途中式つき）。
- back.tex：参考文献（[AS4] [Bi] [BF] [BGV] [Fr] [Qu] [Ge] [BL] [Ko] [BS] [BT]）、前提の巻の番号一覧（A〜D・解答の全引用を grep で集めて巻ごとに整理）、【文献】一覧。記号表と「次に読む巻」は書いていない（brief に指定なし。統合時に必要なら追加）。
- check_D.py（numpy のみ）：κ、D_bott の (a)(b)(c)、Clifford の str と超交換子、Riesz 射影、HG=Q、単体の体積、有限次元版の t→∞（B=R^4 で ch(∇+√tV)→ch(Ker,P∇P)、4 次成分の誤差が 1/t で減ることを確認、2 次成分は誤差なし）、P∇²P−P∇Q∇P=(P∇P)²。ALL OK。
- 最終ビルド（main_D）：エラー 0、Overfull 0、未定義参照 0、116 頁。§6〜§7 は 67〜99 頁（約 33 頁。目安 40〜50 頁より少ない）。
- 注意~\ref{D:rem:nonconst} の出典は front の規約に合わせ「[BGV] 第9章\tQ と [BF]」（節番号は書かない）。

## A〜C への気づき（追加）
- front.tex 45 行の★一覧の REF コメント：§6・§7 の★は pr:D_inv と pr:D_product。front.tex 41 行の REF（D:thm:transg, D:thm:tzero, D:cor:local）は定義済み。
- partA.tex 98 行の REF（D:thm:transg, D:thm:tzero, D:thm:tinf, D:cor:local）もすべて定義済み。
- 前提の巻の引用で「同 補題 3.19」（partB 264 行）は指数定理4、「同 補題 6.1」（partC 128 行）は指数定理4 と読んで back.tex に入れた。違っていれば back.tex を直すこと。
- 参考文献は back.tex にまとめた。C が本文で挙げた小平『複素多様体論』と Borel--Serre は [Ko]、[BS] として入れたが、本文側には文献キーを書いていない（A〜C は直していない）。
