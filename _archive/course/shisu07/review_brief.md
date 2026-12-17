# 指数定理 第7巻 数学の査読（分担）
作業ディレクトリ /home/claude/hylt-math.github.io/_archive/course/shisu07/（正本）。brief.md（とくに「完全な証明」の基準、記号・規約、引用してよい範囲）と integ_notes_A〜D.md（各担当の記録。brief から変えた点、他担当の主張の書き写し、自信のない箇所）を最初に読む。統合でマクロは pre_shisu07.tex に集約し、\epsilon は \varepsilon に統一、節番号は \ref にした。
1. 担当範囲を節ごとに区切って読み、すべての主張と証明を一行ずつ検査する：誤り、証明の飛躍・省略（「同様に」で済ませた箇所、積分の収束、積分路の移動の正当化（水平帯での減衰）、極限・微分と積分の交換、評価の定数が何によるか、$\lambda$ についての一様性、well-defined 性）、隠れた仮定、符号・係数・向き（Mellin 変換 $\Mel u(\lambda)=\int x^{-i\lambda}u\frac{\dd x}x$、$x\partial_x\mapsto i\lambda$、$x^\alpha\Lb\leftrightarrow\{\Im\lambda=-\alpha\}$、許される重みの条件 $\alpha\notin-\Im\specb(P)$、相対指数定理の和の範囲 $-\beta<\Im\lambda<-\alpha$ と符号、指数定理6 の $u$ と $t=-\log x$ の向き、$\Ker A$ と $\pm\varepsilon$ の関係）、引用が brief.md で許された範囲か、前の巻（/home/claude/ref/*.txt）の番号と主張が正しいか。
2. 問題：主張が正しいか、★問題が本文で解けるか、解答が完全で正しいか（必要なら Python（fractions/numpy/sympy のみ）で検算。スクリプトは rv_X.py）。
3. 他の節の結果を使う箇所は、そのラベルの主張を grep で確かめ、使い方が主張の範囲内か確認する。
4. 見つけた誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。主張の意味を変えたら記録）。担当外の問題は直さず記録。
5. ビルドは自分専用のコピーで：`rm -rf rvX_build && mkdir rvX_build && cp *.tex build.sh rvX_build/ && cd rvX_build && ./build.sh`（自分の担当ファイルの最新版をコピーし直してから）。メインのディレクトリではコンパイルしない。エラー 0・Overfull 0・未定義参照 0。
6. 記録 review_X.md：見つけた問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点（担当外の問題を含む）。
7. git、_posts、assets、pre_shisu07.tex、main.tex は触らない（マクロが要るなら記録に書く）。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。ファイルは区切って読み、同じ部分を読み直さない（利用量を節約）。利用上限に当たりそうなら review_X.md を先に書く。最後に 15 行以内で報告。
8. この巻の要所（担当によらず、自分の範囲に出てきたら重点的に）：Mellin 変換の Plancherel と Paley--Wiener（重みつき空間との対応、正則延長の範囲）；重みつき b Sobolev 空間と円柱の Sobolev 空間の一致、双対、コンパクト埋め込み（重みの差が正であることの使い方）；指標族のパラメータつき楕円評価と有理型性（解析的 Fredholm 理論の適用条件）、模型の逆の有界性、パラメトリクスの誤差のコンパクト性、Fredholm 性の必要性（Weyl 列）、余核と随伴の同定；漸近展開の定理の (a) $\beta\le\alpha+1$ と (b) 一般の場合の区別、形式解の空間の次元と留数の対応（Jordan 鎖・$\log$ の冪）、相対指数定理の証明；b APS 定理の指数定理6 定理 3.18・定理 1.4 への帰着が主張の範囲内か、$\ind_{-\varepsilon}-\ind_\varepsilon=h$ の二つの証明の整合；穴あき円板・点つき Riemann 面の重みつき $\dbar$ の指数と Riemann--Roch の計算、留数の符号の規約、指数予想（\tK）を証明済みのように書いていないか。
9. 担当の割り当て：R-A＝front.tex・partA.tex・solA.tex（§1–2）、R-B＝partB.tex・solB.tex（§3–4）、R-C＝partC.tex・solC.tex（§5）、R-D＝partD.tex・solD.tex・back.tex（§6–7）。
