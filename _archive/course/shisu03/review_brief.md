# 指数定理 第3巻 数学の査読（分担）
作業ディレクトリ /home/claude/hylt-math.github.io/_archive/course/shisu03/（正本）。brief.md（とくに「完全な証明」の基準、記号・規約）と integ_report.md を最初に読む。
1. 担当範囲を節ごとに区切って読み、すべての主張と証明を一行ずつ検査する：誤り、証明の飛躍・省略（「同様に」で済ませた箇所、積分の収束・微分と積分の交換・極限の交換・定数が何によるか・well-defined 性）、隠れた仮定、符号・係数（$D=-i\partial$、$\hat u=\int e^{-ix\xi}u$、$\dslash\xi=(2\pi)^{-n}d\xi$、$a\#b\sim\sum\frac1{\alpha!}\partial_\xi^\alpha a\,D_x^\alpha b$）、引用が brief.md で許された範囲か、前の巻（/home/claude/ref/*.txt、../shisu02/build/shisu02.pdf）の番号が正しいか。
2. 問題：主張が正しいか、★問題が本文で解けるか、解答が完全で正しいか（必要なら Python（fractions/numpy のみ）で検算。スクリプトは rv_X.py）。
3. 他の節の結果を使う箇所は、そのラベルの主張を grep で確かめ、使い方が主張の範囲内か確認する。
4. 見つけた誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。主張の意味を変えたら記録）。担当外の問題は直さず記録。
5. ビルドは自分専用のコピーで：`rm -rf rvX_build && mkdir rvX_build && cp *.tex build.sh rvX_build/ && cd rvX_build && ./build.sh`（自分の担当ファイルの最新版をコピーし直してから）。メインのディレクトリではコンパイルしない。エラー 0・Overfull 0・未定義参照 0。
6. 記録 review_X.md：見つけた問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点（担当外の問題を含む）。
7. git、_posts、assets、pre_shisu03.tex、main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。ファイルは区切って読み、同じ部分を読み直さない（利用量を節約）。利用上限に当たりそうなら review_X.md を先に書く。最後に 15 行以内で報告。
