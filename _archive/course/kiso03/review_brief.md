# 基礎 第3巻 独立査読 共通指示
対象: kiso03.pdf（71頁）。正本は front.tex、partA.tex（§1〜§4）、solA.tex、partB.tex（§5〜§7）、solB.tex、back.tex、pre_kiso03.tex、build.sh、brief.md（執筆指示・規約）、integ.md。前提の巻は基礎1・基礎2（基礎2: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso02/kiso02.pdf、基礎1: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/vol01.pdf）。
あなたは執筆者とは別人の査読者。数学的に厳しく。
- 見るもの: 定義・定理・証明の誤り/欠落/循環、仮定の不足、符号・係数・規約の不整合（とくに Čech 余境界・総複体 $D=d+(-1)^{q+1}\delta$・同型 $\Psi$ の符号、連結準同型 $\partial$ と $c_1$ の符号、Čech の $c_1$ と Chern–Weil の $c_1=\frac{i}{2\pi}F$ の一致、$\int_{\CP^1}c_1(\mathcal O(1))=1$、$S^2$ の4半球被覆の生成元の符号、層の完全性・非輪状性の議論、超コホモロジーの定義と統合論文への予告の正確さ）、例・計算の誤り、問題の不備とレベル表示、★の妥当性、解答の誤り・飛躍、図と本文の不一致、出典（確認できなければ【要確認】）、基礎1 の記述・規約との矛盾。
- 計算は別実装の Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で独立に検算。
- 誤りは**担当範囲のファイルを直接最小限に修正**。ビルドは**自分専用のコピー**（rvN_build/ に cp -r）で行い、メインのディレクトリではコンパイルしない。修正後はエラー0・Overfull 0 を確認し、修正ページを目視。
- review_N.md に修正の表（箇所・旧・新・理由）、確認した項目（誤りなし）、確認できなかった項目、残る懸念。
- 担当範囲外の問題は直さず review ノートに書く。git、_posts、assets には触れない。5時間制限に当たったら止まって報告してよい。最後に要点を簡潔に報告。
