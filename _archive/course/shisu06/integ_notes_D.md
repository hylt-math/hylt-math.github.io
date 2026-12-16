# 統合メモ（担当 D：§5・§7・solD・back）

## 進捗（すべて完了）
- [1] partD5.tex（§5 主定理の熱核による証明。A:thm:main(b) を §\ref{D:ss:proof} で証明。D:thm:main は作っていない）。図 1 枚（D:fig:cutoff、150 dpi で目視確認）。
- [2] partD7.tex（§7 応用と例：円柱の指数＝スペクトル流、L² 調和形式と符号数、APS 符号数定理、直線束つきの葉巻形円板）。図なし。
- [3] solD.tex（4 問の解答、途中式つき）。
- [4] back.tex（参考文献・前提の巻の番号一覧（A/B/C/D の統合）・【文献】一覧。shisu05/back.tex の書式）。
- [5] check_D.py（mpmath。§5 の熱核・erfc・Robin、§7 の円柱・円板の数え上げと ODE。`python3 check_D.py` → ALL OK）。
- [6] ./build_D.sh（main_D.tex = front, A, B, C, D5, C6, D7, 解答 solD, back）：errors 0、Overfull 0、未定義参照 0、multiply 0、94 頁（§5 は p.59 付近〜、§7 は p.80〜88、解答 p.89〜、back p.92〜）。Underfull 51（多くは A/B/C 由来。D7 の分も badness は小さい）。

## 確認した前巻の番号（/home/claude/ref/*.txt で grep 済み）
- 指数定理1：定義 2.9、定義 3.15、命題 3.16(a)(b)、命題 3.20(b)(c)、定義 3.21、定理 3.22、命題 3.25(b)(c)（(c) Γ=i^{p(p−1)+m}⋆、4l 次元の中央次数で Γ=⋆）、命題 3.27(c)(d)、命題 4.2(b)（Γ 次数で [Âch(E/S)]_n=[L]_n）、補題 5.3(b)、補題 5.15、定理 5.23(b)(c)、定理 5.25、定理 6.1(c)。
- 基礎1：定理 4.22（Stokes）、定理 5.5（ホモトピー不変性）、定義 5.22（コンパクト台コホモロジー）、定理 5.24（Poincaré 双対。注意 D:rem:radical のみ、\tC 付き）、命題 6.8（δ=±⋆d⋆ と d(α∧⋆β) の計算）。
- 基礎2：定理 6.2（Chern 接続）。
- 基礎4：定理 2.14(3)、定理 4.15（閉多様体の楕円正則性、弱解）、系 6.4（Hodge）。
- back.tex の前提の巻の一覧は integ_notes_A/B/C の「確認した番号」と本文の grep を合わせたもの（指数定理5 の番号は C のもの）。

## ラベル（D）
- §5：D:sec5、D:ss:halfline、D:eq:Gder、D:lem:W、D:def:modes、D:prop:halfline、D:ss:model、D:prop:model、D:eq:sumlambda、D:eq:dlambda、D:prop:trace、D:lem:etaerfc、D:ss:double、D:lem:dblcliff、D:lem:kM、D:ss:glue、D:eq:cutoff、D:fig:cutoff、D:lem:Q、D:lem:Kt、D:prop:duhamel、D:eq:Fw、D:ss:proof（A:thm:main(b) の証明）、D:rem:structure。
- §7：D:sec7、D:ss:cyl、D:thm:cylsf（ind(D_ρ^+)_APS = sf(A_r)_{r0→r1} − h(A_{r1})。sf_{r0→r1} は r0>r1 で −sf_{[r1,r0]}）、D:ex:cylS1（円周、a0<a1 で余核 0 を直接確認）、D:ss:harm、D:eq:Phiform（Φ(φ)=2^{-1/2}(φ−du∧Jφ)、σΦ(φ)=2^{-1/2}(Jφ+du∧φ)）、D:eq:greenR、D:lem:closed、D:eq:L2split、D:lem:prim、D:def:sign（sign(X) は H^{2l}_c(X°) の交叉形式 Q の符号数）、D:prop:hodge、D:rem:radical、D:lem:limit、D:prop:hinf（V_+=Φ(𝓘)、V_-=Φ(⋆_Y𝓘)、h_∞(D̂^±)=h/2）、D:ss:sign、D:thm:sign（sign(X)=∫L−η_{B^ev}(0)）、D:rem:sign、D:ss:disk、D:ex:disk（直線束つき葉巻形円板、ind=−⌊b⌋）。
- 問題キー：pr:D_robin（§5、基本）、pr:D_Pplus（§5、★標準）、pr:D_cyl（§7、★標準）、pr:D_sign（§7、基本）。計 4 問、★2。
- マクロ：partD5 で `\providecommand{\erfc}`、partD7 で `\providecommand{\sgnX}`（sign）、`\sfl`（sf）、`\cI`。統合時に pre_shisu06.tex へ移してもよい。

## 設計上の判断
- §5：内部の誤差は O(t^N)（指数定理1 定理 5.25 は対角外を O(t^∞) としか言わないので e^{-c/t} とは書かない。D:rem:structure(b)）。熱核の Duhamel 評価は B:prop:Delta(e) の sup 評価で核のレベルで行い、トレース族の議論は使わない。二重 M の Clifford 加群（X' 側で次数を逆に）を D:lem:dblcliff で確認。
- §7 円柱：C:prop:varloc の証明の第 1・2 段が ρ の単調性・値域を使わないことを指摘し、C:thm:sf と合わせて任意の端点順で示した（C:rem:cyl の一般化）。
- §7 符号数：X° の Poincaré 双対を使わずに、Q の根基への分解（D:prop:hodge）で sign(X)=tr(⋆|ℋ^{2l}) を示した。h_∞=h/2 は「𝓘 は等方的なので dim≤h/2」と B:thm:L2(d) の V_+⊕V_-=Ker A から（D:prop:hinf）。
- 正則性：X°の内部は B:def:double の P（X 上で D^+）と基礎4 定理 4.15 を入れ子の切り落とし関数で、円柱端は A:lem:weak で。

## 統合で直すもの（D は A/B/C・front を編集していない）
- partA.tex 105 行 `% REF: (a) は §3 の B:thm:fred と B:thm:reg、(b) は §5 の D:thm:main` → (b) は「§5（§\ref{D:ss:proof}）で証明する」。D:thm:main というラベルは存在しない。
- partA.tex 116 行 `% REF: … §7 の円柱の指数とスペクトル流の一致` → 定理~\ref{D:thm:cylsf}。
- partA.tex 155 行（例 A:ex:cyl「このとき余核が 0 であることは §7 で確かめる。」）→「（例~\ref{D:ex:cylS1}）」を付けて % REF を消す。a0>a1 は問~\ref{pr:D_cyl}。
- partA.tex 455 行 `% REF: §7 の境界つきの符号数定理（D）` → 定理~\ref{D:thm:sign}。
- partB.tex 383 行 `% REF: §5 の D:thm:main、§6 の C:thm:sf、§7 …` → 定理~\ref{A:thm:main}(b)（§\ref{D:ss:proof} で証明）、定理~\ref{C:thm:sf}、定理~\ref{D:thm:cylsf}。
- partB.tex 509 行 `% REF: §7（D）の符号数定理で V_± を使う場合` → 命題~\ref{D:prop:hinf}（符号数作用素では V_+=Φ(𝓘)、V_-=Φ(⋆_Y𝓘)、h_∞(D̂^±)=h/2）。
- partB.tex 580 行 `% REF: §5（D）の熱核・McKean--Singer（D:thm:main 等）` → 命題~\ref{D:prop:duhamel}、§\ref{D:ss:proof}。
- partC6.tex 174 行 `% REF: §5 の D:thm:main` → 削除（本文は既に定理~\ref{A:thm:main}(b) を引いている。証明は §\ref{D:ss:proof}）。
- partC6.tex 280 行 `% REF: §7（D）…` → C:rem:cyl の「§7 でこれを詳しく扱う」に「（定理~\ref{D:thm:cylsf}、例~\ref{D:ex:cylS1}）」。
- front.tex 47 行 `% REF: … D:thm:main` → 「§5 の主定理の主張」は A:thm:main、証明は §\ref{D:ss:proof}。front 35 行（§3〜§7 の前巻の番号一覧）：D の分は §5・§7 冒頭の「前の巻から使う番号」リストのとおり。front 52 行の★一覧：D は問~\ref{pr:D_Pplus}（§5）・問~\ref{pr:D_cyl}（§7）。§3〜§7 の★は B 2・C 4・D 2 で 8 問（front の「全体で 8 問」と一致）。
- front.tex 42 行の【文献】の範囲（「de Rham コホモロジーと相対コホモロジー・Poincaré--Lefschetz 双対」）は D7 の \tC 2 か所（相対コホモロジーとの同一視、Poincaré 双対）に対応。back.tex の【文献】一覧にも載せた。
- main.tex では解答の順が solA〜solD、その後 back。back.tex は pr:C_heatS1 と A/C/D のラベルを \ref するので、全部を入力したビルドで未定義参照がないことを確かめること（main_D では solA〜C を入れていないが、問題ラベルは part 側にあるので解決している）。
