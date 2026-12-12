# 査読 B（partB.tex §3–§4、solB.tex）

## 範囲と方法
- partB.tex 全 1112 行と solB.tex を一行ずつ検査。重点：振動積分の well-defined 性（定理 B:thm:osc、命題 B:prop:osprop、補題 B:lem:Iest）、振幅の還元 B:thm:amplitude の剰余評価とセミノルムの添字、合成・随伴の添字、L^2 有界性の定数追跡（κ_j の漸化式、K(n)=24n^2+28n+6）、H^s 有界性の添字、パラメトリクス、Gårding。
- 他節のラベル（A:lem:jpint, A:lem:peetre, A:prop:FS, A:def:tempered, A:prop:sobbasic, A:prop:dualsob, A:prop:multsob, (L1)–(L6)）を partA で確認：使い方はすべて主張の範囲内。基礎4 定義 3.3・命題 3.4(2)・命題 3.6・定義 3.8 の番号を ref テキストで確認：正しい。
- partA/C/D・front・sol が参照する B ラベルはすべて存在。partC の B:eq:keps（|w|≥r_0 での一様評価）と k(s,m)=2K(n)+n+1+⌈|s−m|⌉ の使い方は B の主張と一致。
- 検算 rv_B.py：κ_0<12n^2+12n と 2κ_0+4n+7<K(n)（n=1..29）、随伴の添字の連鎖、問 B_norm(b) の Op(a)u=2F^{-1}h と比 √2（数値）。合成・随伴の符号は既存の check_B.py（厳密）で確認済みであることも見た。

## 見つけた問題と修正
1. 【不明瞭（係数の不整合）】定理 B:thm:amplitude 第 1 段：「2^{|γ|} 個の項の和で、各項は 2^{|γ|}|a|… 以下」だと合計 4^{|γ|} になり (B:eq:ftbound) の 2^{|γ|+ν+|α'|} と合わない。→「（二項係数の重複を込めて）2^{|γ|} 個の項の和で、各項は |a|… 以下」に直した（評価式自体は正しい）。
2. 【不明瞭】定理 B:thm:L2 第 3 段：C_n を中間定数（|r|_{κ_0} の上界）と最終定数の両方に使っていた。→ 中間を C'_n とし、C_n:=(4+C_1C'_n)^{1/2} と明記、(Op(r)u,u)≤‖Op(r)u‖‖u‖ と (B:eq:L2m1) の使用を書き添えた。
3. 【欠落（参照）】命題 B:prop:garding 証明末尾の「§2 の命題（双対性）」が \ref 化されていなかった → 命題~\ref{A:prop:dualsob}(a)。
4. 【誤り（存在しない前方参照）】§4 つまずき「主シンボルの sup は本質的ノルムを決める（§6 以降で扱う）」：partC/partD にそのような結果はない（D:prop:compactop は書かれていない）。→「…ことが知られている（この巻では扱わない）」に変更。
5. 【欠落（「同様に」）】命題 B:prop:elliptic-param(a) の右パラメトリクス a#b''−1∈S^{−∞} を「同様に」で済ませていた → 望遠鏡和の 1 行を書き足した。
6. 【軽微】補題 B:lem:Iest 前の「§3.5」→ §\ref{B:ss:amp}。

## 確認して正しかった主な点（変更なし）
- B:thm:osc：部分積分作用素 ^tL_1, ^tL_2 の転置・係数評価、K_1>l+n, K_2>ν+n での可積分性、正則化族によらないこと、平行移動した族 φ(εy,ε(ζ+η)) の扱い。
- B:prop:osprop(a)–(d)：(L3) の適用、Os[η^α g]=Os[D_y^α g] の符号、Os[h(y)]=h(0) の変数変換と優収束の支配関数。
- B:thm:amplitude：添字 3N+2k+2n+2+⌈|m|⌉+⌈|l|⌉ を再計算して一致。(b) の Fubini と支配。合成 (B:eq:Mcomp)、随伴、L2half の κ=2κ'+4n+4+⌈|μ|⌉、(B:eq:ee) の 2k+4n+7、系 B:cor:Hs の 2K(n)+n+1+⌈|s−m|⌉ もすべて再計算して一致。
- B:prop:kernel（一様収束と滑らかさ、|z|^M 評価）、B:cor:disjoint、B:cor:pseudoloc、B:lem:ellcl、B:prop:elliptic-param(b)(c)、Gårding（実部の記号 h、平方根 e）。
- solB の 5 問すべて：主張・解答とも正しく完全。★2 問（B_leib, B_expo）は本文の定理で解ける。

## 統括の判断が要る点
- 定理 B:thm:L2 の後の注意「x と ξ についてそれぞれ ⌊n/2⌋+1 回程度の微分で足りる（Hörmander III §18.1\tQ）」：最小の微分回数の結果は通常 Calderón–Vaillancourt／Cordes（S^0_{0,0}）に帰せられ、Hörmander III §18.1 にあるかは要確認（\tQ のまま）。
- 参考文献の章・節番号（Kumano-go 第1・2章、Abels 第3章、Hörmander §18.1、Shubin 第I章、Taylor 第II章）は \tQ のまま。
- B:prop:garding はスカラーのみ（brief どおり任意分）。本質的ノルムの結果（brief の任意項目 D:prop:compactop）は巻のどこにもない：指数定理4 で要るなら追加が必要。
- ビルド（rvB_build）：エラー 0、Overfull 0、未定義参照 0、109 頁。
