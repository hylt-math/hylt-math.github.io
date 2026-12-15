# 指数定理 第5巻 数学の査読（分担）
作業ディレクトリ /home/claude/hylt-math.github.io/_archive/course/shisu05/（正本）。brief.md（とくに「完全な証明」の基準、記号・規約）と integ_notes_A〜D.md（各担当の記録。brief から変えた点、他担当の主張の書き写し、自信のない箇所） を最初に読む。
1. 担当範囲を節ごとに区切って読み、すべての主張と証明を一行ずつ検査する：誤り、証明の飛躍・省略（「同様に」で済ませた箇所、積分の収束・微分と積分の交換・極限の交換・定数が何によるか・well-defined 性）、隠れた仮定、符号・係数・向き（$T^*X$ の複素構造 $x+i\xi$ と向き、三つ組の積の行列、$\lambda$・$\beta$ の規約、$\int_\C\ch\beta=-1$、指数の符号）、引用が brief.md で許された範囲か、前の巻（/home/claude/ref/*.txt、../shisu02/build/shisu02.aux・../shisu03/build/shisu03.aux（ラベル番号））の番号が正しいか。
2. 問題：主張が正しいか、★問題が本文で解けるか、解答が完全で正しいか（必要なら Python（fractions/numpy のみ）で検算。スクリプトは rv_X.py）。
3. 他の節の結果を使う箇所は、そのラベルの主張を grep で確かめ、使い方が主張の範囲内か確認する。
4. 見つけた誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。主張の意味を変えたら記録）。担当外の問題は直さず記録。
5. ビルドは自分専用のコピーで：`rm -rf rvX_build && mkdir rvX_build && cp *.tex build.sh rvX_build/ && cd rvX_build && ./build.sh`（自分の担当ファイルの最新版をコピーし直してから）。メインのディレクトリではコンパイルしない。エラー 0・Overfull 0・未定義参照 0。
6. 記録 review_X.md：見つけた問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点（担当外の問題を含む）。
7. git、_posts、assets、pre_shisu05.tex、main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。ファイルは区切って読み、同じ部分を読み直さない（利用量を節約）。利用上限に当たりそうなら review_X.md を先に書く。最後に 15 行以内で報告。
8. この巻の要所（担当によらず、自分の範囲に出てきたら重点的に）：指数束の安定化と well-defined 性（部分空間のとり方・ホモトピー・Hilbert 束の型によらないこと）、族の $\mathcal A$ と族の本質的ノルム、族の解析的指数がシンボル類だけで決まること；族の切除・ねじれ積の乗法性・Thom 写像との整合でパラメータについての連続性と一様性が本当に示されているか、$\inda=\indt$ に循環がないか；ファイバー積分の向きと $(-1)^n$、$B=$1 点で第4巻の公式に戻るか、GRR の仮定（次元一定）の使い方；超接続の正規化 $\varphi$ と第1巻の ch の一致、Bismut 超接続の 2 乗の公式、族の熱核のパラメータについての滑らかさ、Getzler の再スケーリングでの $\Lambda T^*B$ の次数、$t\to\infty$ のスペクトルギャップの評価と超越形式の積分の収束。
9. 担当の割り当て：R-A＝front.tex・partA.tex・solA.tex、R-B＝partB.tex・solB.tex、R-C＝partC.tex・solC.tex、R-D＝partD.tex・solD.tex・back.tex。
