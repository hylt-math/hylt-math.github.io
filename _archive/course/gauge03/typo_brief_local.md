# ゲージ理論 第3巻 表記・図の全点検（分担）
作業ディレクトリ: /home/claude/hylt-math.github.io/_archive/course/gauge03/ （正本 front.tex、partA.tex（§1〜§2）、partB.tex（§3〜§4）、partC.tex（§5）、partD.tex（§6）、partE.tex（§7）、solA〜E.tex、back.tex、pre_gauge03.tex、pre_course.tex、main.tex、build.sh）。数学の査読（review_A〜D.md）は済み、修正は正本に入っている。brief.md の規約に従う。
1. まず ../vol01_v2/typo_brief.md を全部読み、その「添字の規則」「図・見た目の規則」に従う。../gauge02/typo_decisions.md を全部、../gauge02/typo_1.md・typo_2.md は見出しだけ読み、同種の指摘を先回りして防ぐ。
2. この巻に特有の注意：
   - 記号の統一（4 担当が並行に書いた）：スピノル $\varphi$（\varphi に統一。\phi が残っていないか）、spin$^c$・$\Spinc$ の書き方、$\fs$・$\fs_\can$・$\fs_E$・$\bar\fs$、$c_1(\fs)$ と $c_1(L)$、$D_A^+$・$D^+_A$、$\nabla_A$、$\sigma(\varphi)$ と符号数 $\sigma(X)$・$\sigma$、スカラー曲率 $s$・$\scal$・$s_-$、配置空間 $\cC$・$\cC^*$・$\cB$・$\cB^*$、$\cG$・$\cG^0$、$\cM(\fs,g,\eta)$、摂動の空間 $\cP_g$、ホモロジーの向き、$\cK^+$、$w_\fs$、$\SW_X$・$\SW^\pm$、$h$、$N$、$d(\fs)$、$\CPb$、$K$・$K_X$、$E\cdot[\omega]$、$\bar\partial_B$（\dbar の有無）、$N$（Nijenhuis テンソルと指数の衝突）、人名の連結（`--`）、「良い組」「良い摂動」「正則」「部屋」「壁」「壁越え」「首を伸ばす」「爆発・blow-up」「基本類」「単純型」「先験的評価」「可約解・既約解」の書き方。同じものが別の書き方で混在していれば多数派か brief・front の規約表にそろえる（T1 が typo_decisions.md に決定を書く。T2 が先に着いたら多数派でそろえ、記録に書く）。
   - 手順の見出しは \emph{第 N 段：…。} にそろえる。文中の写像 ${f:X\to Y}$ は `{}` で括る（Overfull が出るなら括らない）。log に Missing character が出たら必ず直す。
   - 作業メモ・担当名（"check"、".py"、"REF"、"担当"、"TODO"、"統合"、"brief"、"統括"、"査読" を grep）が本文に出ていないか（tex のコメント行は可。ただし `% REF` のコメントは消す）。`\S\ref` は `§\ref`、手書きの §番号は `§\ref{...}` に（前の巻・文献の § は手書きのまま）。
   - 表紙の日付と版は v1、2026 年 12 月 25 日。front の★問題の一覧と本文の★（8 問）、問題の総数 21 を確かめる。back.tex の番号一覧と本文の引用を grep で突き合わせる。
3. **すべてのページ・式・図・表を画像で点検する**（pdftoppm -r 80〜100 で全ページ、図は -r 150 で拡大。サンプリング禁止。ページの縮小画像は montage 風に 4〜6 枚ずつ並べて読んでよい）。体裁：数式のはみ出し、全角/半角、和文直後の半角句読点、見出しの孤立、文中の式の不自然な分割、大きな空白。
4. 担当ファイルだけを直接修正。ビルドは自分専用のコピー（tpN/ に *.tex と build.sh を cp）で行い、メインのディレクトリではコンパイルしない。最終ビルドはエラー 0・Overfull 0・未定義参照 0。
5. 記録 typo_N.md：修正の表（箇所・旧・新・理由）、担当範囲の全ページのチェックログ（1 頁 1 行で短く）、判断に迷った点。
6. 数学の内容は変えない（明らかな誤記は直して記録）。担当範囲外の問題は直さず記録。git、_posts、assets には触れない（pre_gauge03.tex に触るのは T1 だけ）。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。最後に、直した件数（添字・図・その他）と残る懸念を 10 行以内で報告。
7. 分担：T1＝front.tex・partA.tex・partB.tex・solA.tex・solB.tex・pre_gauge03.tex（記号の統一の決定は T1 が先に typo_decisions.md に書く）。T2＝partC.tex・partD.tex・partE.tex・solC.tex・solD.tex・solE.tex・back.tex。
