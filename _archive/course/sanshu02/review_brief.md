# 三種の神器 第2巻 数学の査読（分担）
作業ディレクトリ /home/claude/hylt-math.github.io/_archive/course/sanshu02/（正本）。brief.md（とくに「完全な証明」の基準、規約、固定ラベル表、引用してよい範囲、前の巻の約束）と integ_notes_A〜D.md（各担当の記録。brief から変えた点、他担当の主張の使い方、自信のない箇所）を最初に読む。4 担当は並行に書いたので、**他担当の固定ラベルを使う箇所が、そのラベルの実際の主張の範囲内か**を必ず確かめる（grep でラベルの主張を読む）。統合でマクロは pre_sanshu02.tex に集約した。
1. 担当範囲を節ごとに区切って読み、すべての主張と証明を一行ずつ検査する：誤り、証明の飛躍・省略（「同様に」で済ませた箇所、各点の計算から大域への移り方、極限・収束、well-defined 性、次元の数え方、定数や m の一様性）、循環論法、隠れた仮定（Kähler・コンパクト・正値性がどこで使われるか）、符号・係数（ω=i g_{j\bar k}dz^j∧dz̄^k、L・Λ・H、Kähler 恒等式、Weil の公式、Hodge–Riemann、曲率と c_1 の規約、Nakano の恒等式）、引用が brief.md で許された範囲か、前の巻（/home/claude/ref/*.txt、第1巻は ../sanshu01/build/sanshu01.aux）の番号と主張が正しいか。4 担当は並行に書いたので、他担当の固定ラベルを使う箇所がそのラベルの実際の主張の範囲内かを必ず grep で確かめる。
2. 問題：主張が正しいか、★問題が本文で解けるか、解答が完全で正しいか（必要なら Python（fractions/sympy）で検算。スクリプトは rv_X.py）。
3. 見つけた誤り・欠落は担当ファイルを直接、最小限の編集で直す（ラベルは変えない。主張の意味を変えたら記録）。担当外の問題は直さず記録。
4. ビルドは自分専用のコピーで：`rm -rf rvX && mkdir rvX && cp *.tex build.sh rvX/ && cd rvX && ./build.sh`（担当ファイルの最新版をコピーし直してから）。メインのディレクトリではコンパイルしない。エラー 0・Overfull 0・未定義参照 0。
5. 記録 review_X.md：見つけた問題（重さ：誤り／欠落／不明瞭／軽微）、直した内容、統括の判断が要る点（担当外の問題を含む）。
6. git、_posts、assets、pre_*.tex、main*.tex は触らない（マクロが要るなら記録に書く）。mcp__hearthbot__ のツールは使わず、ユーザーに連絡しない。パッケージのインストールはしない。ファイルは区切って読み、同じ部分を読み直さない。利用上限に当たりそうなら review_X.md を先に書く。最後に 15 行以内で報告。
7. 担当の割り当て：R-A＝front.tex・partA.tex・solA.tex（§1–2）、R-B＝partB.tex・solB.tex（§3–4）、R-C＝partC.tex・solC.tex（§5–6）、R-D＝partD.tex・solD.tex・back.tex（§7）。
8. 各担当の要所：
   - R-A：sl_2 関係の符号（[L,Λ]=H、H の固有値）、sl_2 表現の分類の証明の完全性、各点の Lefschetz 分解と (p,q) 型の両立、Weil の公式の符号と係数（A:thm:weil・A:prop:starprim）、各点の Hodge–Riemann（A:prop:HRpt）の符号；n=1,2,3 で具体的に確かめる。§1 の主張が他担当の実際の主張と一致するか。front の前提番号。
   - R-B：Kähler 恒等式の符号（基礎4 定理 7.1 の規約 ω=i g dz∧dz̄、[Λ,∂̄]=−i∂^*）と、正規座標への帰着の論法（1 階の作用素であること、計量の 1 階微分だけが効くこと）の完全性；束係数の恒等式と Nakano の恒等式（正規化した枠 H=I+O(|z|²) の取り方、曲率の符号）；Hodge 分解の各同一視；∂∂̄ 補題；Frölicher の退化（基礎3 §7.5 の記号）；Lefschetz (1,1)（指数完全列の符号 e(f)=exp(2πif)、c_1 の (1/2π)iF の規約）；Hodge 数の例。
   - R-C：強 Lefschetz（調和形式への sl_2 の作用が well-defined か）、Hodge–Riemann（コホモロジー版の符号）、曲面の指数定理の符号；曲率項 ⟨[iF,Λ]u,u⟩ の計算（同時対角化、(p,q) 形式での固有値の和、p+q>n での正値性）、KAN の両方の主張（L^{-1} の場合は Serre 双対から）、Nakano 正と Griffiths 正の定義と E⊗L^m の正値性（m の一様性）、Serre 型消滅、Lefschetz 超平面（2 つの完全列と次数の数え方）。B:thm:BKN の使い方が B の実際の主張と一致するか。
   - R-D：爆発の構成（Hausdorff・コンパクト、座標の貼り合わせ）、K の公式、O(E)|_E、切断の対応（Hartogs）；正の計量の構成（m を点によらずとる議論、2 点版）；分離の論法（どの層の H^1 が消えればよいか、K_{\tilde X} の扱い、C:cor:kodaira の仮定が満たされるか）；埋め込みの 4 段；Hodge 多様体（Lefschetz (1,1) の使い方）；トーラスの Riemann 条件（両方向、Appell–Humbert を使わずに済んでいるか、テータ関数の収束）；統合論文の引用が原文どおりか（../../2026-11-22/paper_cond_ja/）。back.tex の前提の巻の番号一覧に A〜C の分も合併する（R-D の担当）。
