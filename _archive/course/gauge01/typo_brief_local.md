# ゲージ理論 第1巻 表記・図の全点検（分担）
作業ディレクトリ: /home/claude/hylt-math.github.io/_archive/course/gauge01/ （正本 front.tex、partA.tex（§1〜§2）、partB.tex（§3〜§4）、partC.tex（§5〜§6）、partD.tex（§7）、solA〜D.tex、back.tex、pre_gauge01.tex、pre_course.tex、main.tex、build.sh）。数学の査読（review_A〜D.md）は済み、修正は正本に入っている。brief.md の規約に従う。
1. まず ../vol01_v2/typo_brief.md を全部読み、その「添字の規則」「図・見た目の規則」に従う。../sanshu03/typo_1.md と ../sanshu03/typo_decisions.mdを読み（全部読まなくてよい）、同種の指摘を先回りして防ぐ。
2. この巻に特有の注意：
   - 記号の統一（4 担当が並行に書いたので揺れがある）：接続 $A$・$\nabla_A$・$\dd_A$・$\dd_A^*$、曲率 $F_A$・$F^\pm$・$\pi^\pm$、$\star$、内積 $\langle\cdot,\cdot\rangle$ と $|\cdot|$、ノルム $\nrm{\cdot}$ と $\|\cdot\|$（どちらかに統一するかは判断し記録）、$\YM$・エネルギー $\cE$、$k$・$c_2(P)$、ゲージ群 $\cG$・作用 $u\cdot A$、$\cA$・$\cB$・$\cM_k$・$\IM$、$\Gamma_A$、$\Hol$、$\CS$・$\csn$、四元数 $\HH$・$\Im\HH$・$\Sp(1)$、標準 instanton $A_{a,\lambda}$、Sobolev 空間 $L^p_k$（$L^2_k$）、球 $B$・$B_r$・$B(x,r)$・$\Bb$、$\dd\mathrm{vol}$ と $\vol$、Uhlenbeck・Chern--Simons・Yang--Mills の綴り（\verb|--|）、「反自己双対（ASD）」「instanton」「泡」「理想 instanton」「Coulomb ゲージ」「ε 正則性」の書き方。同じものが別の書き方で混在していれば多数派か brief・front の規約表にそろえる（T1 が typo_decisions.md に決定を書く）。
   - 手順の見出しは \emph{第 N 段：…。} にそろえる。文中の写像 ${f:X\to Y}$ は `{}` で括る（括って Overfull や大きな Underfull が出るなら括らない）。log に Missing character が出たら必ず直す（Čech は \Cech）。
   - 作業メモ・担当名（"check"、".py"、"REF"、"担当"、"TODO"、"統合"、"brief"、"前任"、"並行" を grep。tex のコメント行 `%` は本文に出ないので可）；`\S\ref` は `§\ref` に統一；手書きの §番号は `§\ref{...}` に。
   - 用語の統一（「主束」「随伴束」「ゲージ変換」「安定化部分群」「既約・可約」「写像度」「貼り合わせ」「共形不変」「動径ゲージ」「連続法」「除去可能特異点」「パッチ」「コンパクト化」など）。
   - 表紙の日付と版：v1、2026 年 12 月 21 日（確かめるだけ）。front の★問題の一覧と本文の★が一致するか、問題の総数が 21 か。front の前提番号の一覧は「主なもの」と断り、全体は巻末の一覧を見るよう一文添える（back.tex の一覧は全節分に合併済み）。
   - back.tex の前提の巻の番号一覧が、本文で実際に引いた番号と合っているか（grep で突き合わせる）。
3. すべての式・図・表を点検（サンプリング禁止。ただしファイルは区切って読み、同じ部分を何度も読み直さない）。図は pdftoppm -r 150 で拡大確認。体裁：数式のはみ出し、全角/半角、和文直後の半角句読点、見出しの孤立、文中の式の不自然な分割。
4. 担当ファイルだけを直接修正。ビルドは自分専用のコピー（tpN/ に *.tex と build.sh を cp）で行い、メインのディレクトリではコンパイルしない。最終ビルドはエラー0・Overfull 0・未定義参照0。
5. 記録 typo_N.md：修正の表（箇所・旧・新・理由）、担当範囲の全ページのチェックログ（1頁1行で短く）、全図のログ、判断に迷った点。
6. 数学の内容は変えない（明らかな誤記は直して記録）。担当範囲外の問題は直さず記録。git、_posts、assets には触れない（pre_gauge01.tex にマクロを足す必要があれば T1 だけが足す）。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。利用上限に当たったら記録を書いて止まってよい。最後に、直した件数（添字・図・その他）と残る懸念を 10 行以内で報告。
7. 分担：T1＝front.tex・partA.tex・partB.tex・solA.tex・solB.tex・pre_gauge01.tex（記号の統一の決定は T1 が先に typo_decisions.md に書き、T2 はそれを読んでから従う。T2 が先に着いたら多数派でそろえ、記録に書く）。T2＝partC.tex・partD.tex・solC.tex・solD.tex・back.tex。
