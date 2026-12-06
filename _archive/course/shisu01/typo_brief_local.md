# 指数定理 第1巻 表記・図の全点検（分担）
作業ディレクトリ: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/shisu01/ （正本 front.tex、partA.tex（§1〜§4）、partB.tex（§5）、partC.tex（§6）、partD.tex（§7）、solA/B/C/D.tex、back.tex、pre_shisu01.tex、main.tex、build.sh → shisu01.pdf）。数学の査読（review_1〜3.md）は済み、修正は正本に入っている。
1. まず /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/typo_brief.md を全部読み、その「添字の規則」「図・見た目の規則」に従う。基礎2〜4 の点検記録（course/kiso02/typo.md、kiso03/typo.md、kiso04/typo.md）も読み、同種の指摘を先回りして防ぐ。
2. この巻に特有の注意：正規直交枠の添字 $e_i$・$c_i$・$\Omega_{ij}$・$R_{ijkl}$（上下を区別しない旨の注記と $\sum$ の明記）と、座標の添字 $x^j$・$w^k$・$\Gamma^k{}_{ij}$（Einstein 和）の使い分け、$R_{ijkl}$ と §5・§6 の $\mathcal R_{abcd}$ の区別、$\Gamma$（カイラリティ）／$\Gamma(E)$／$\Gamma^k{}_{ij}$、$\varepsilon_E$ と $\ext_v$、$\operatorname{ch}(E/S)$ など演算子名の書体、$\hat A$ の書き方の統一、Clifford の $c(v)$ と $c_i$、作業メモ・スクリプト名が本文に残っていないか（"check"、".py" を grep）。
3. すべての式・すべての図・表を点検（サンプリング禁止）。図は pdftoppm -r 150 で拡大確認。体裁：数式のはみ出し、字間の開き、全角/半角、見出しの孤立、空白ページ、文中の式の不自然な分割。
4. 担当ファイルだけを直接修正。ビルドは自分専用のコピー（tpN_build/ に cp -r）で行い、メインのディレクトリではコンパイルしない。最終ビルドはエラー0・Overfull 0・未定義参照0。
5. 記録 typo_N.md：修正の表（箇所・旧・新・理由）、担当範囲の全ページのチェックログ（1頁1行）、全図のログ、判断に迷った点。
6. 数学の内容は変えない（明らかな誤記は直して記録）。担当範囲外の問題は直さず記録。git、_posts、assets には触れない。5時間制限に当たったら記録を書いて止まってよい。最後に、直した件数（添字・図・その他）と残る懸念を簡潔に報告。
