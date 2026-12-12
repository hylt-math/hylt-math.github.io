# integ_notes_D（§6・§7、解答、巻末）

## ファイル
- partD.tex（§6・§7。先頭 `\setcounter{section}{5}`）、solD.tex（§6・§7 の解答）、back.tex（次に読む巻・最小セット・参考文献・前提の巻・【文献】一覧・記号表）、main_D.tex（pre＋partA＋partB＋partD＋solA/B/D＋back）、check_D.py。
- ビルド：`xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_D main_D.tex` ×2。エラー 0、Overfull 0、未定義参照 0（80 頁。§6 は 48–56 頁、§7 は 57–72 頁、§6・§7 の解答は 73–76 頁、巻末 77–80 頁）。
- 図：§6 図 D:fig:param（パラメトリクスの流れ）、§7 図 D:fig:SS1（S^*S^1 の 2 つの円周）。pdftoppm -r 150 で重なりなしを確認。
- 問題：§6 D_jp（★基本）、D_reg（標準）、§7 D_toep（★基本）、D_torus（標準）。計 4 問、★2。

## ラベル（指数定理4 が引用するもの）
D:def:ellM, D:thm:param, D:cor:reg, D:thm:fred, D:prop:indprop, D:prop:orderred, D:lem:quant, D:thm:htpy, D:cor:indsym, D:ex:toeplitz, D:ex:dirac。補助：D:lem:locdecomp, D:lem:clorder, D:lem:asymM, D:lem:pairing, D:lem:indcomp, D:def:Ck, D:lem:homsemi, D:lem:nu, D:lem:approx, D:lem:fmult, D:rem:Kc, D:M1〜D:M7（§5 から使う事実の一覧）。
- D:prop:compactop（任意）は省いた。

## C との接続（REF-C、統合時に要確認）
partD.tex 冒頭の (M1)〜(M7) に §5 から使う事実をまとめ、各項に `% REF-C:` を付けた（本文では \ref していない）。C が次の形で証明していることを確認してほしい：
- (M1) Ψ^m_cl の線形性・包含（整数ずつ）・合成・形式的随伴・微分作用素・直和・Ψ^{-∞}=滑らかな核・台が交わらないとき平滑化（C:def:psidoM, C:prop:psidoMalg, C:prop:kernelM）。
- (M2) 局所表示 φAψ=κ^*Op(a)κ_*ψ+R、a の x の台は κ(U) のコンパクト集合（C:def:psidoM）。
- (M3) 逆向き：κ^*Op(a)κ_*ψ ∈ Ψ^m_cl、主シンボルは ψ a_m（C:thm:symbexact の全射性の構成, C:thm:coord）。§7 の量子化 Op_M はこれを固定した被覆で書いたもの。
- (M4) σ_m の全射性・核 Ψ^{m-1}_cl・乗法性・随伴・直和・微分作用素で基礎4 定義 3.3 と一致（C:def:prsymb, C:thm:symbexact）。
- (M5) H^s(M;E)：稠密性、H^0=L^2、コンパクトな包含、∩H^s=C^∞、H^{-s}≅(H^s)^* の双対、整数 s で基礎4 §2.6 と同値（C:def:sobM, C:thm:sobM）。
- (M6) H^s→H^{s-m} 有界、平滑化はコンパクト（C:thm:bddM）。
- (M7) ‖κ^*Op(a)κ_*ψ‖_{H^s→H^{s-m}} ≤ C|a|^{(m)}_k（C:prop:normdep）。
- 補題 D:lem:fmult (c) の「座標近傍の族 1 組で確かめれば十分」は C:def:psidoM / C:thm:coord による（コメントあり）。
- C の (M3) で主シンボルの式が ψ a_m でなく別の形（例えば座標変換の Jacobi 行列つき）なら、§7 の補題 D:lem:quant (a) の証明 1 行を直す必要がある。

## 引用（前の巻。/home/claude/ref と ../shisu02 の PDF で番号を確認済み）
- 基礎4：§2.1（Riesz–Fischer、Parseval (v,w)=2πΣ v̂ w̄̂）、命題 2.2、§2.6、定義 3.3、§5.1 (F1)–(F4)、補題 5.2、定理 5.7、定理 5.8(a)(b)(c)、補題 5.11、定理 5.12（証明のホモトピー f_t も使用）、系 5.14(c)(d)、§5.4、系 6.12(a)。
- 指数定理1：定義 3.15、命題 3.16(a)、命題 3.25(a)(b)（n 偶数）、命題 3.27(b)(c)（Kähler）、命題 4.5、定理 7.6（【文献】）。
- 指数定理2：定義 3.23、定理 3.25。基礎1：定理 2.29、定理 7.19、命題 7.20。
- 巻末の参考文献の章番号（Hörmander §18.1/§19.2、Shubin 第I章、Taylor、LM 第III章 §3 など）は記憶によるので \tQ。

## 検算（check_D.py、ALL OK、約 1 秒）
単項式の組の指数 b−a（組合せと行列）、a=b で P−z^a の階数 |a|、周期化の公式（2π の因子、数値）、<ξ>^s の展開と剰余、補題 homsemi の定数 √5・√2、ν(T) の補題、d+d^* と √2(∂̄+∂̄^*) のシンボルのユニタリ性、T^2 の P+c の核・余核、D_reg の評価と √2、D_toep(b) の核・余核と回転数、wind の加法性、2 項係数（fractions で厳密）。

## 不確かな点・統合時の注意
- 楕円型は古典的な作用素についてだけ扱った（非古典的な場合は注意 D:rem:noncl で言及のみ）。
- back.tex の「次に読む巻」の一般化幾何の行は内容が未確定なので目安として書いた。
- back.tex の記号表・【文献】一覧は A・B の内容を grep で拾って作った。C の新しい記号（座標変換の記号など）や C の引用があれば追加が必要。
- main_D.tex は solA.tex・solB.tex も入れている（A・B のラベルの解決のため）。
