# ゲージ理論 第4巻 数学の査読（分担）
作業ディレクトリ /home/claude/hylt-math.github.io/_archive/course/gauge04/（正本）。まず brief.md（規約・引用範囲）と front.tex の規約の表（A:tab:conv）・証明範囲の表（A:tab:scope）を読む。前の巻は /home/claude/ref/*.txt（gauge-01..03, shisu-06, kiso-01=course-01, kiso-04）。
前の作業者の文を信用せず、初見の査読者として読むこと。

1. 担当範囲のすべての主張・証明・式を一行ずつ検査：誤り、飛躍、隠れた仮定、定数や関数空間、符号と係数、循環、図と本文の食い違い、表の数値。他の節のラベルを引く箇所は、引いた先の実際の主張で足りるかを grep で確かめる。前の巻の番号と主張も照合する。
2. 問題と解答：正しいか、本文だけで解けるか、解答が完全か。計算できるものは python3 -I（sympy/numpy あり）で検算（スクリプトは /tmp/rv_X/）。
3. 誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。文体は「だ・である」、平易な日本語、本文中に — や太字の乱用をしない）。証明の穴は埋める。直せない主張は弱めるか\tC（出典つき）にする。担当外の問題は直さず記録。編集直前に該当箇所を読み直す（4 人が並行作業）。
4. ビルドは専用コピーで：mkdir /tmp/rvX; cp *.tex build.sh /tmp/rvX/; そこで ./build.sh。エラー0・Overfull 0・未定義 0。
5. 記録 review_X.md：問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点。こまめに更新。
6. git・_posts・assets・pre_*.tex・main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。インストールはしない。外部への送信もしない。最後に 15 行以内の日本語で報告。
7. 担当と要所
 - R-A：front.tex, partA.tex, solA.tex。収束（Łojasiewicz 型）、安定多様体の証明、線形化の全射性⇔横断性、Sard–Smale による横断性（計量の摂動が f の軌道に届くか、D_u の余核の議論）、§1 の主定理一覧が後の節の実際の仮定と合うか、front の表・最短経路・★8 問の一覧。
 - R-B：partB.tex, solB.tex（§3–4）。Fredholm、切り貼り、指数＝スペクトル流、横切りの公式 B:prop:crossing、重み、λ補題と貼り合わせ、向き、∂²=0（符号）、同型定理、古典的 Morse 理論 B:prop:classical（非コンパクト、(C) の条件）、cap 積 B:prop:cap の後半、Witten の変形 B:thm:witten（IMS の式、最小最大原理、モデル、(ker と H^k)、[HS] の主張）、連続写像、解析的貼り合わせ、図。
 - R-C：partC.tex, solC.tex, partE.tex, solE.tex（§5・§7）。cs の符号、−½cs の勾配、L_B、非退化、θ での重みと指数 −3 の数え方、次数 ℤ/8、Poincaré 球面、泡と θ での折れの次元勘定、貼り合わせ C:prop:glue、C:prop:thetamap（(H1)–(H3) の範囲で足りるか）、C:ex:theta2（Γ 不変性の議論、α=θ と α の向き）、Brieskorn の個数と表 C:tab:brieskorn（公式 C:eq:fs を自分で数値計算して次数・cs を再検算、e の決め方の記述が正しいか）、T³ の SO(3) 束、Casson の符号、作用汎関数の符号、Conley–Zehnder の完全証明 E:thm:cz（とくに第2段の滑らかさ、第3段の勾配、第4段の 4 項の包含列、P の適用範囲、(C) の検証）、小さい Hamilton、手術三角形と関手性の主張の正確さ、文献年。
 - R-D：partD.tex, solD.tex, back.tex（§6）。3 次元 spin^c の規約、csd の勾配と係数、円柱の SW、先験的評価（比較関数 12(x^-2+y^-2)）、爆発のモデル、境界つき Morse ホモロジーの全証明（𝔽₂、∂̌ の式、∂̌²=0 の端の数え上げ、三つのホモロジーの同定、完全列）、S³ の計算、U、Σ(2,3,7) の例 D:ex:sigma237（次数・図・完全列と整合）、Frøyshov 不等式と d の値、D:cor:even、χ(HM^red)=λ+d/2 の表 D:tab:hmred の検算（向きの規約）、Milnor ファイバーの主張、SW 対の公式。back の書誌（確実でないものは \tQ）、前提の巻の番号一覧が全 tex の引用と過不足なく一致するか、【文献】一覧の漏れ。
