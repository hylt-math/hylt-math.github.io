# SW 理論とホモトピー論 第3巻 数学の査読（分担）
正本：/home/claude/hylt-math.github.io/_archive/course/swh03/。まず brief.md、front.tex の規約の表と証明範囲の表を読む。前の巻は /home/claude/ref/*.txt（swh-01 が第1巻、swh-02 が第2巻、gauge-04、gauge-03、gauge-02、gauge-04、kiso-04-v2、shisu-02）。
前の作業者の文を信用せず、初見の査読者として読むこと。
1. 担当範囲のすべての主張・証明・式を一行ずつ検査：誤り、飛躍、隠れた仮定（基点、連結性、b の範囲、m≥1、d≥0、b_1 など）、次元と連結度の±1、符号、循環、図・表と本文の食い違い。第1巻・ゲージ3 などから引いた番号の先の主張で本当に足りるか、番号と内容が合うかを、テキストで確かめる。
2. 問題と解答：正しいか、本文だけで解けるか、解答が完全か。計算できるものは python3 -I（sympy/numpy あり）で検算（スクリプトは /tmp/rv_X/ に置く）。
3. 誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。文体は「だ・である」、平易な日本語、本文に — や太字の乱用をしない）。証明の穴は埋める。直せない主張は弱めるか \tC（出典つき）にする。担当外の問題は直さず記録。編集直前に該当箇所を読み直す（並行作業）。
4. ビルドは専用コピーで：mkdir /tmp/rvX; cp *.tex build.sh /tmp/rvX/; そこで ./build.sh。エラー0・Overfull 0・未定義 0。
5. 記録 review_X.md：問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点。
6. git・_posts・assets・pre_*.tex・main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。インストール・外部への送信はしない（文献の確認に web 検索や arXiv を読むのはよい）。最後に 15 行以内の日本語で報告。
7. 担当と要所
 - R-A：front.tex, partA.tex, solA.tex, partB.tex, solB.tex, back.tex（§1〜3）。固有性、つぶし写像の性質 (i)〜(v)、定理 A:thm:approx の三つのホモトピーと同一視の整合、(b)(d)、族の版（V' が束、Hilbert 束の自明性、宇宙）、定理 A:thm:zeros（κ、N の選び方と W' の順序）、命題 B:prop:bdd（u_n で動かしたあとの調和成分の議論、計量が動くとき）、命題 B:prop:proper（最大値原理、ν≥5、D_A^-ψ の評価、内積の正の項）、定理 B:thm:BF（向き、ν の独立性、b=0 のときの向き）、B:prop:b0 の一意性、対角化、B:thm:pic の作用と自明化、表 B:tab:ex のすべての値、全問題と解答、書誌。
 - R-C：partC.tex, solC.tex, partE.tex, solE.tex（§4・§6・§7）。定理 C:thm:SW（μ' の全射、向きの議論、Euler 類、h の一致）、C:prop:b1、C:prop:d0、C:prop:d12、壁越えの証明（持ち上げの差、r(ι) の Euler 類）、整除性（Bott 周期性と ch、M の表）、忘却写像の次数、連結和の証明の要点が Bauer II（arXiv:math/0204267）と合うか、系 E:cor:blowup・vanish・nosplit、E(4)#K3 の計算、HLSX の値（arXiv:1812.04052）、11/8 予想の述べ方、§7 の各記述（Manolescu の主張の正確さ）、全問題と解答。
 - R-D：partD.tex, solD.tex（§5）。J と c・σ・D の交換、Pin(2) 作用、命題 D:prop:BFpin（線形な f^{S^1} への取り替え）、定理 D:thm:pin（R(Pin(2)) の基底、連続性、式 (14) の使い方、y が奇数のときや実表現の複素化）、10/8（b_1 任意）、交叉形式の系（スピン性、b_2=0、負定値、k=0）、図 D:fig:forms、K3 と球面の議論、Σ(2,3,11)（Milnor ファイバー、Mayer–Vietoris、向き）、対合の定理（持ち上げの位数、固有空間の指数、各元の固定点の次元、複素化の重複度、b_+^τ=b_+(X/τ)、偶型・奇型の固定点）、系 D:cor:K3inv と例、hopf の同変性、偶奇の定理（ねじれ係数、2 重被覆、δ の制限）、全問題と解答。
