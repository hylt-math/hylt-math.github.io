# SW 理論とホモトピー論 第1巻 数学の査読（分担）
正本：/home/claude/hylt-math.github.io/_archive/course/swh01/。まず brief.md（規約・引用範囲）と front.tex の規約の表・証明範囲の表を読む。前の巻は /home/claude/ref/*.txt（shisu-02 が主、kiso-04、shisu-04、gauge-03、gauge-04）。
前の作業者の文を信用せず、初見の査読者として読むこと。
1. 担当範囲のすべての主張・証明・式を一行ずつ検査：誤り、飛躍、隠れた仮定（基点、連結性、CW 性、c≥1 など）、次元と連結度の不等式の±1、符号、循環、図・表と本文の食い違い。引いているラベルの先の主張で足りるか、前の巻の番号と内容が合うかを確かめる。
2. 問題と解答：正しいか、本文だけで解けるか、解答が完全か。計算できるものは python3 -I（sympy/numpy あり）で検算（スクリプトは /tmp/rv_X/ に置く）。
3. 誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。文体は「だ・である」、平易な日本語、本文に — や太字の乱用をしない）。証明の穴は埋める。直せない主張は弱めるか \tC（出典つき）にする。担当外の問題は直さず記録。編集直前に該当箇所を読み直す（並行作業）。
4. ビルドは専用コピーで：mkdir /tmp/rvX; cp *.tex build.sh /tmp/rvX/; そこで ./build.sh。エラー0・Overfull 0・未定義 0。
5. 記録 review_X.md：問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点。
6. git・_posts・assets・pre_*.tex・main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。インストール・外部への送信はしない。最後に 15 行以内の日本語で報告。
7. 担当と要所
 - R-A：front.tex, partA.tex, partB.tex, solA.tex, solB.tex（§1〜4）。Puppe 補題のホモトピーと符号、Freudenthal の証明（道の空間、相対 Künneth の次数、切断の同定）、補題 A:lem:perm の符号、第2の完全列、π_1^s、Pontryagin–Thom の第2段、命題 A:prop:J（纏絡数・標準の枠）、双対の存在証明の図式の可換性、判定法 B:lem:dualcrit、Atiyah 双対、KU、Thom スペクトラムの well-defined、Adams 演算、M_k の値、e(ν)、J の像と Bernoulli 数の符号・定数、Hopf 不変量の v(n) の計算、可除代数の系、全問題と解答、★と一覧。
 - R-C：partC.tex, solC.tex, partE.tex, solE.tex, back.tex（§5・§7）。同変懸垂定理（ρ がファイバー空間、F の連結度、m_H）、安定範囲、低い次元の消滅、Z/p の写像度（障害類と H^n(S^V/G,S^{V^G})、p=2 や向き）、S^1 の写像度、束の懸垂の補題、C:prop:free、C:thm:s1maps（W_P=lH の同定、b≥2 で両端が 0）、例 C:ex:BF（SW の偶数性の主張、次元 2(m−l)−b−1）、C:prop:isotropy、C:prop:pinmaps と例 C:ex:pin1、局所化定理、写像度の公式と実表現版、Borsuk–Ulam の証明、合同式、重みつきの場合、表 E:tab:pin、注意 E:rem:limit、完備化、書誌（確かでないものは \tQ）、前提の巻の番号一覧が全 tex の引用と過不足なく一致するか、【文献】一覧の漏れ。
 - R-D：partD.tex, solD.tex（§6）。表現環、Pin(2) の既約表現と環構造、G 束の補題（Peter–Weyl による埋め込み）、K_G の基本性質 (K1)〜(K4)、Toeplitz 作用素の合成の補題（ノルムの公式・K_jK_j^* の計算を n=2,3 で数値検算）、族の指数、α の well-defined、(A1)〜(A3)（Koszul の計算、G の作用、核と余核、符号）、局所コンパクトな底、周期性定理の (i)〜(iii)、Thom 同型の 2-out-of-3 の議論、Gysin 列、RP の K 群、射影空間の定理、例 D:ex:Rt、注意 D:rem:three の記述の正確さ、問題と解答。
