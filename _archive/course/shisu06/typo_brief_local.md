# 指数定理 第6巻 表記・図の全点検（分担）
作業ディレクトリ: /home/claude/hylt-math.github.io/_archive/course/shisu06/ （正本 front.tex、partA.tex（§1〜§2）、partB.tex（§3）、partC.tex（§4）、partD5.tex（§5）、partC6.tex（§6）、partD7.tex（§7）、solA/B/C/D/C6/D7.tex、back.tex、pre_shisu06.tex、pre_course.tex、main.tex、build.sh。節の並びは main.tex のとおり）。数学の査読（review_A〜D.md）は済み、修正は正本に入っている。brief.md の規約に従う。
1. まず ../vol01_v2/typo_brief.md を全部読み、その「添字の規則」「図・見た目の規則」に従う。第3巻の点検記録 ../shisu03/typo_1.md の修正表を読み、同種の指摘を先回りして防ぐ（全部読まなくてよい）。
2. この巻に特有の注意：
   - 記号の統一：境界作用素 $A$、$\sigma$、襟の座標 $u$（内向き）、円柱端の $\hat X$・$\hat D^\pm$、射影 $P_{\ge0}$・$P_{>0}$・$P_{<0}$、$h$、$\eta_A(s)$・$\xi_A$、$h_{L^2}$・$h_\infty$、$D^+_{\mathrm{APS}}$、\erfc、\sfl（スペクトル流）、\sgnX、$B^{\mathrm{ev}}$、\Ahat、$\ch(E/S)$、\Tr・\str。同じものが別の書き方（\operatorname{erfc} と \erfc、sf と \sfl、\operatorname{sign} と \sgnX など）で混在していれば多数派にそろえる。
   - 手順の見出しは \emph{第 N 段：…。} にそろえる。文中の写像 $T:X\to Y$ は `{}` で括る（括って Overfull や大きな Underfull が出るなら括らない）。太字の Ω は \boldsymbol（\mathbf\Omega は欠字になる）。log に Missing character が出たら必ず直す。
   - 作業メモ・スクリプト名・REF 注記・担当名（"check"、".py"、"REF"、"担当"、"TODO"、"統合"、"brief"、"前任"、"SPLIT" を grep。ただし tex のコメント行 `%` は本文に出ないので可）；`\S\ref` は `§\ref` に統一；本巻の §番号を手書きしている箇所は `§\ref{...}` にする（節の並びが執筆の順と違うので、手書きの §番号・「次の節」「前の節」の言い方が正しいか、main.tex の順で確かめる）。
   - 用語の統一（「APS 境界条件」「境界作用素」「円柱端」「襟」「拡張 $L^2$ 解」「スペクトル流」「η 不変量」など。ゆれがあれば多数派か前の巻に合わせる）。
   - 表紙の日付と版：v1、日付は 2026 年 12 月 17 日（済み、確かめるだけ）。
3. すべての式・図・表を点検（サンプリング禁止。ただしファイルは区切って読み、同じ部分を何度も読み直さない）。図は pdftoppm -r 150 で拡大確認。体裁：数式のはみ出し、全角/半角、和文直後の半角句読点、見出しの孤立、文中の式の不自然な分割（写像 $T:X\to Y$ は `{}` で括る）。
4. 担当ファイルだけを直接修正。ビルドは自分専用のコピー（tpN_build/ に *.tex と build.sh を cp）で行い、メインのディレクトリではコンパイルしない。最終ビルドはエラー0・Overfull 0・未定義参照0。
5. 記録 typo_N.md：修正の表（箇所・旧・新・理由）、担当範囲の全ページのチェックログ（1頁1行で短く）、全図のログ、判断に迷った点。
6. 数学の内容は変えない（明らかな誤記は直して記録）。担当範囲外の問題は直さず記録。git、_posts、assets には触れない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。利用上限に当たったら記録を書いて止まってよい。最後に、直した件数（添字・図・その他）と残る懸念を 10 行以内で報告。
