# 基礎 第4巻 独立査読 共通指示
対象: kiso04.pdf（65頁）。正本は front.tex、partA.tex（§1〜§4）、solA.tex、partB.tex（§5〜§7）、solB.tex、back.tex、pre_kiso04.tex、build.sh、brief.md（執筆指示・規約）、integ.md。前提の巻は基礎1・基礎2・基礎3（基礎3: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso03/kiso03.pdf、基礎2: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/kiso02/kiso02.pdf、基礎1: /tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/vol01v2/vol01.pdf）。
あなたは執筆者とは別人の査読者。数学的に厳しく。
- 見るもの: 定義・定理・証明の誤り/欠落/循環、仮定の不足、符号・係数・規約の不整合（とくに Sobolev 空間・埋め込み・Rellich の証明、楕円評価と正則性の証明（定数係数と、変数係数の凍結による定理 4.13 の議論）、Fredholm 作用素の議論、Hodge 分解の証明、Serre 双対と $\bar\ast$ の符号、Kähler 恒等式の符号（$\omega=i g_{j\bar k}\dd z^j\wedge\dd\bar z^k$ の規約で）、ASD 接続のモジュライの次元公式と符号数作用素の正規化、APS の記述、統合論文（予想 94 など）への言及の正確さ）、例・計算の誤り、問題の不備とレベル表示、★の妥当性、解答の誤り・飛躍、図と本文の不一致、出典（確認できなければ【要確認】）、基礎1 の記述・規約との矛盾。
- 計算は別実装の Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で独立に検算。
- 誤りは**担当範囲のファイルを直接最小限に修正**。ビルドは**自分専用のコピー**（rvN_build/ に cp -r）で行い、メインのディレクトリではコンパイルしない。修正後はエラー0・Overfull 0 を確認し、修正ページを目視。
- review_N.md に修正の表（箇所・旧・新・理由）、確認した項目（誤りなし）、確認できなかった項目、残る懸念。
- 担当範囲外の問題は直さず review ノートに書く。git、_posts、assets には触れない。5時間制限に当たったら止まって報告してよい。最後に要点を簡潔に報告。
