# 一般化幾何 第1巻 数学の査読（分担）
正本：/home/claude/hylt-math.github.io/_archive/course/gg01/。まず brief.md、front.tex の規約の表と証明範囲の表を読む。前の巻のテキストは /home/claude/ref/*.txt（基礎1＝course-01-v3-ja、基礎2＝kiso-02-v2-ja、基礎3＝kiso-03-v2-ja、基礎4＝kiso-04-v2-ja、統合論文＝generalized-geometry-poisson-unified-v1-ja）。
前の作業者の文を信用せず、初見の査読者として読むこと。
1. 担当範囲のすべての主張・証明・式を一行ずつ検査：誤り、飛躍、隠れた仮定（連結性、コンパクト性、向き、被約、階数 0、s と n の範囲など）、符号（Schouten、d_σ、ρ^*、留数）、添字、循環、図・表と本文の食い違い。前の巻から引いた番号と内容が合うか、その主張で足りるかを、テキストで確かめる。
2. 問題と解答：正しいか、本文だけで解けるか、解答が完全か。計算できるものは python3 -I（sympy あり）で検算（スクリプトは /tmp/rv_X/ に置く。1 本 1 分以内）。
3. 誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。文体は「だ・である」、平易な日本語、本文に — や太字の乱用をしない）。証明の穴は埋める。直せない主張は弱めるか \tC（出典つき）にする。担当外の問題は直さず記録。編集直前に該当箇所を読み直す（並行作業）。
4. 表記も見る：和をとる添字の上下（基礎1 の規約。x_i を下付き座標とする線形・トーリックの例では断りがあるか）、全角と半角、記号の統一、用語の統一（Lie 亜代数、葉、Hamilton ベクトル場、対数シンプレクティック、2 重点、2 重ベクトル場）、不自然な日本語。
5. ビルドは専用コピーで：mkdir /tmp/rvX; cp *.tex build.sh /tmp/rvX/; そこで ./build.sh。エラー0・Overfull 0・未定義 0。
6. 記録 review_X.md：問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点。
7. git・_posts・assets・pre_*.tex・main.tex は触らない。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。インストール・外部への送信はしない（文献の確認に web 検索や arXiv を読むのはよい）。最後に 15 行以内の日本語で報告。
8. 担当と要所
 - R-A：front.tex、partA.tex、solA.tex、partB.tex、solB.tex。葉の定理の証明（流れの完備性、小片の一致、位相、複素版への転用）、補題 A:lem:inv の ODE、定理 B:thm:vaintrob の全段、(B:eq:d2) の導出、Mazzeo–Melrose の直和（λ が Z の外で滑らかか、向きづけ不能な法束、Z がコンパクトでないとき）、楕円性の仮定、共鳴の例、modular 類（QA の線形性の符号）、Kronecker の例、全問題と解答。
 - R-C：partC.tex、solC.tex、partD.tex、solD.tex。Schouten 括弧の構成（符号の指数を全部再計算。小さな例を sympy で）、C:eq:Pf、命題 C:prop:jac、C:prop:symp、定理 C:thm:cot の計算、ρ^* の符号、modular ベクトル場の符号と g^* の例、統合論文の M・V_K との比較、KKS の符号、su(2) の例と図 D:fig:leaves、分裂定理の証明、命題 D:prop:2d、線形化の記述の正確さ、全問題と解答。
 - R-E：partE.tex、solE.tex、partF.tex、solF.tex、back.tex。正則な場合への転用（局所流による葉、切り落とし関数を使えない点）、定理 E:thm:real の係数 4、定理 E:thm:match の全段（D が座標・枠によらないこと、D^2=0、擬同型）、E:prop:CP2（E:eq:LieF の符号、超コホモロジー＝大域切断の複体、dim）、対数 de Rham の証明（h の収束、茎のコホモロジー、自己交差のある正規交差因子）、F:thm:equiv の (b)⇒(a)、標準形、F:prop:node（c の一意性）、定理 F:thm:HP の計算 (F:eq:dQ) とホモトピー K（sympy で確認）、(b) の実の場合、F:thm:surf の完全列（H^3、H^4 の部分も）と「2 重点が有限個」、表 F:tab:CP2、全問題と解答、書誌、統合論文との対応表が統合論文の本文と合っているか。
