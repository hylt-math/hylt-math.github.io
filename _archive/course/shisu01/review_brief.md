# 指数定理 第1巻 独立査読 共通指示
対象: shisu01.pdf（100頁）。正本は front.tex、partA.tex（§1〜§4）、partB.tex（§5）、partC.tex（§6）、partD.tex（§7）、solA/B/C/D.tex、back.tex、pre_shisu01.tex、main.tex、build.sh、brief.md・brief_v2.md（執筆指示と方針）、integ.md（統合記録・主証明の依存関係表）。前提の巻：基礎1〜4（/tmp/claude-0/-home-claude/3764233b-ffbe-5ebe-8574-810b73d47330/scratchpad/course/ の vol01v2/vol01.pdf、kiso02/kiso02.pdf、kiso03/kiso03.pdf、kiso04/kiso04.pdf）。
あなたは執筆者とは別人の査読者。数学的に厳しく。**この巻の方針は「証明はすべて完全な形で」**（brief_v2.md）。
- 見るもの：(1) 正しさ：定義・定理・証明の誤り、仮定の不足、符号・係数・規約（曲率の符号 $R_{ijkl}:=\langle R(e_k,e_l)e_j,e_i\rangle$ と §5 の $\mathcal R_{abcd}$ の関係、Clifford 関係式 $v\cdot v=-|v|^2$、$\operatorname{ch}(E/S)$、$\frac{i}{2\pi}$ の正規化、向き、$\Gamma$ と $\varepsilon_E$）、例・計算の誤り、問題と解答。(2) **完全性**：証明に飛躍・「同様に」「容易に」での省略・未証明の補題の暗黙の使用・評価の定数や収束や極限の交換の正当化の欠落がないか。brief_v2 で引用が許されたもの（基礎4 で【文献】扱いの解析の事実、主証明で使わない位相的事実）以外の引用が主証明に紛れ込んでいないか。見つけたら**証明を補って書く**（短い補題の追加を含む）。
- 計算は別実装の Python（fractions / numpy のみ。sympy・pip・ネットワーク不可）で独立に検算。
- 誤りは**担当範囲のファイルを直接修正**。ビルドは**自分専用のコピー**（rvN_build/ に cp -r）で行い、メインのディレクトリではコンパイルしない。修正後エラー0・Overfull 0・未定義参照0 を確認し、修正ページを目視。
- review_N.md に、修正の表（箇所・旧・新・理由）、確認した項目（誤りなし）、確認できなかった項目、残る懸念。
- 担当範囲外の問題は直さず review ノートに書く。git、_posts、assets には触れない。5時間制限に当たったら止まって報告してよい。最後に要点を簡潔に報告。
