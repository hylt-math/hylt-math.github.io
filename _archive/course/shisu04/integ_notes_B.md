# integ_notes_B.md（担当 B：§3 乗法性、partB.tex、solB.tex）

## 進み具合
- [1] brief.md・integ_notes_A.md を読んだ。partA.tex・前の巻の番号を確認中。
- [2] §3.1（B:lem:Lambda, B:def:P1, B:lem:P1, B:lem:tensor, B:lem:prodtype）を partB.tex に書いた。
- [3] §3.2（B:rem:prodtype, B:lem:susy, B:thm:mult (a)(b)(c), B:rem:multproof）を partB.tex に書いた。
- [4] §3.3 前半（(G1)–(G4), B:def:Gind, B:lem:Gindbasic, B:prop:Ghtpy, B:lem:conj, B:lem:comm, B:lem:Gcont, B:prop:Gav, B:lem:Gquant）を書いた。
- [5] §3.3 後半（B:def:Gsymb, B:lem:Gsymb, B:def:Gtriple, B:lem:Gtriple, B:thm:Gmult, B:thm:Gexc, B:rem:Gexc）を書いた。
- [6] §3.4（B:def:lift, B:lem:lift, B:lem:vdecomp, B:def:twistprod, B:lem:twistprod, B:thm:twistmult, B:cor:Gfree, B:rem:twistdim0）を書いた。
- [7] §3 のつまずきやすい点・問題 5 問（★2：B_cross、B_Z2）を書いた。
- [8] REF コメント 2 か所（REF-C, REF-D）を追加。補題 B:lem:twistprod に「F 上の G 三つ組 s' による形」、系 B:cor:Gfree に「B∈𝒜 と三つ組 s' の場合」を追加（D が C:cor:Gbott の三つ組の形でもそのまま使えるように）。再ビルド：エラー 0、Overfull 0、未定義参照 0、57 頁。check_B.py：53 項目 ALL OK。

## ファイル一覧
- partB.tex：§3 本文（先頭 `\setcounter{section}{2}`）。§3.1 積型の作用素、§3.2 積の指数、§3.3 同変指数、§3.4 ねじれ積、§3 のつまずきやすい点、§3 の問題。
- solB.tex：`\subsection*{§3 の解答}`（5 問ぶん）。
- main_B.tex：自分用のビルド（pre_shisu04.tex、front.tex、partA.tex、partB.tex、solA.tex、solB.tex を \input）。
- check_B.py：検算（numpy・fractions のみ）。
- build_B/：ビルド出力（main_B.pdf、57 頁）。`TEXINPUTS=.:../shisu03: xelatex -output-directory=build_B main_B.tex` を 2 回。
- 触っていないもの：main.tex、build.sh、pre_shisu04.tex、partA.tex、git、_posts、assets。追加マクロなし（\providecommand も不要だった）。

## 節ごとのページ数・問題数（★）・図の数（main_B.pdf での頁）
- §3 全体：pp.28–53（26 頁）。§3.1 pp.28–33、§3.2 pp.33–37、§3.3 pp.37–46、§3.4 pp.46–52、つまずき p.52、問題 p.53。
- 解答（solB）：pp.56–57（約 2 頁）。
- 問題 5 問（★2）：B_cross（★基本）、B_T2（基本）、B_Z2（★基本）、B_notpsi（標準）、B_klein（標準）。
- 図：0。

## REF コメント一覧（本文は言葉で書き、REF はコメントのみ）
- partB.tex §3.3 冒頭（「次の節以降の Bott 周期性の議論では…G の表現として比べる」の行末）：`% REF-C: C:thm:Gbott`
- partB.tex §3.4 冒頭（「§5 では、実ベクトル束の球面束にこれを当てはめる」の行末）：`% REF-D: D:thm:thomcomp`
- 他担当の主張を証明に使った箇所はない（C・D の主張には依存しない）。

## 使った他担当（A）の主張（書き写し）
- A:def:calA：𝒜(M;E,F) は Ψ^0_cl(M;E,F) の 𝓑(L^2(M;E),L^2(M;F)) での作用素ノルムの閉包。
- A:prop:calA (a) 𝒜 は閉部分空間、積・随伴・直和で閉じ、𝒦⊂𝒜、連続な束写像の掛け算 M_Φ∈𝒜。(b) σ_0 は連続な σ:𝒜→C(S^*M;Hom(π^*E,π^*F)) にただ 1 通りに延び、sup|σ(A)|=‖A‖_ess≤‖A‖、σ は積・随伴・直和と整合、σ(M_Φ)=π^*Φ、全射。(c) Ker σ=𝒦。(d) A Fredholm ⇔ σ(A) がいたるところ可逆。(e) ind A=ind[σ(A)]（指数定理3 系 7.8(b) の写像）。
  - 使い場所：§3.1 の 𝒫^1 と B:lem:prodtype、§3.2 B:lem:susy・B:thm:mult、§3.3 B:lem:Gquant・B:lem:Gsymb、§3.4 B:lem:lift、解答 B_notpsi。
- A:thm:inda (a) inda:Kc(T^*X)→Z は inda[E_0,E_1,σ]_hom=ind[σ]（n≥1）で一意、n=0 は点ごとの和。(b) 楕円型 P∈Ψ^m_cl で inda[σ_P]=ind P（n=0 は [σ_P]:=[E_0]−[E_1]）。(c) すべての元は楕円型 P∈Ψ^0_cl のシンボル類。(d) Fredholm な A∈𝒜 で inda[E_0,E_1,σ(A)]_hom=ind A。
  - 使い場所：B:thm:mult(c)、B:thm:twistmult(b)、B:cor:Gfree。
- A:def:homtriple：[E_0,E_1,σ]_hom:=[π^*E_0,π^*E_1,mσ]、m(x,ξ)=min(|ξ|,1)。
- A:lem:homclass (a) 計量によらない (b) ホモトピー不変 (c) 束の同型で不変 (d) 直和で加法的、[G,G,id]_hom=0、逆で符号 (e) 楕円型 P で [σ_P]=[E_0,E_1,|ξ|^{-m}σ_m(P)]_hom。
  - 使い場所：B:thm:mult、B:lem:twistprod（表示の取り替え (ii)）、B:thm:twistmult。
- A:lem:triplerep (b) Kc(T^*X) の元は [E_0,E_1,σ]_hom の形（E_1 自明にとれる）。(c) [E_0,E_1,σ]_hom=[E_0',E_1',σ']_hom ⇔ 束 G,G' と同型 φ_i:E_i⊕G→E_i'⊕G' があって π^*φ_1∘(σ⊕id)∘π^*φ_0^{-1}≃σ'⊕id。
  - 使い場所：B:def:twistprod（表示）、B:lem:twistprod（well-defined 性）。
- A:prop:indabasic (b) 微分同相で inda 不変 (c) 非交和で加法的。使い場所：B:thm:twistmult、B:thm:Gexc の記述。
- A:lem:homog：λ が −1 次斉次で λ≤1 の点で σ 同型なら [π^*E_0,π^*E_1,σ]=[E_0,E_1,σ_λ]_hom。使い場所：B:lem:Gtriple(e) の証明（同じ変形）。
- A:lem:loc と A:rem:Gloc：作用素の局所性（核・余核が L^2(C) 上の P_C で決まる）。同変版の注意 A:rem:Gloc を B:thm:Gexc 第 5 段で使用。
- A:thm:excision：inda^X(j_*a)=inda^{X'}(j'_*a)。B:thm:Gexc はその証明（第 1〜5 段）を同変にたどり直した。
- A:eq:twistclass：[W]·[E_0,E_1,σ]_hom=[E_0⊗W,E_1⊗W,σ⊗id_W]_hom。B:thm:twistmult(b) の右辺 ([𝒲_+]−[𝒲_−])·a の計算で使用。
- A:lem:zeroext：零延長と三つ組（三つ組の類は非同型点の近くで決まる）。B:thm:Gexc の注意で言及。

## C・D に渡す形（要約）
- C（§4）：B:def:Gind（ind_G T=[Ker T]−[Coker T]∈R(G)）、B:lem:Gindbasic（(a) 部分群への制限、加法性、ホモトピー不変）、B:def:Gsymb と B:lem:Gsymb（G 同変な可逆シンボル σ に対する ind_G(σ)、(d) G 不変な Fredholm A∈𝒜 で ind_G A=ind_G(σ(A))）、B:def:Gtriple・B:lem:Gtriple（G 三つ組の同変指数 ind^X_G）、B:thm:Gmult（(a) 作用素の積 ind_{H×G}=ind_H⊗ind_G、(b) 三つ組の外積版）、B:thm:Gexc（同変な切除）。
- D（§5）：B:def:twistprod（a·b）、B:lem:twistprod（well-defined、準同型、積の場合、三つ組 s' の形 a·s'_c）、B:thm:twistmult（inda^Y(a·b)=inda^X(([𝒲_+]−[𝒲_−])·a)）、B:cor:Gfree（β_P:R(G)→K(X)、ind_G(b)=1 または ind^F_G(s')=1 または ind_G B=1 なら inda^Y(a·b)=inda^X(a)）。

## 引用（【文献】・前の巻）一覧と使い場所
- 【文献】Reed–Simon『Methods of Modern Mathematical Physics I』第II章 \tQ：B:lem:tensor(a)（Hilbert 空間のテンソル積 L^2(Z;E⊠E')=L^2(X;E)⊗̂L^2(F;E')）。
- 【文献】Bröcker–tom Dieck『Representations of Compact Lie Groups』第I章・第II章 \tQ：(G1)〜(G4)（Haar 測度とベクトル値積分、第二種座標、表現の分解と R(G)・指標、isotypic 射影）、不変計量の存在、有限次元表現の滑らかさ（§3.3 冒頭）。
- 【文献】Kobayashi–Nomizu『Foundations of Differential Geometry I』第I章：§3.4 の同伴ファイバー束 Y=P×_G F（\tC）。
- 基礎1 定義 9.1（主束）、§9.3（同伴ベクトル束）：§3.4。
- 基礎4 定理 2.14(2)（Sobolev ノルムの同値）：B:lem:comm、B:lem:Gquant。補題 5.2、定理 5.8(b)(c)（Fredholm の合成・安定性）：B:prop:Ghtpy、B:lem:Gquant、B:lem:susy。定理 A.12（コンパクト自己共役作用素のスペクトル分解）：B:lem:susy。(F2) 開写像定理：B:lem:Gquant(c)。
- 指数定理2 定義 5.6・補題 5.7(a)(c)・命題 5.9・系 5.10・補題 5.11(a)（μ(s,t) と外積）、系 3.27(c)（三つ組のホモトピー）：B:thm:mult、B:thm:Gmult、B:lem:twistprod、B:thm:twistmult。
- 指数定理3 定義 4.5 の後の注意、定義 5.10・5.22、補題 5.28、§6 冒頭、系 6.7、補題 6.9、定理 6.10、命題 7.1、補題 7.6(c)・7.7：B:lem:Lambda、B:lem:P1、B:lem:conj、B:lem:comm、B:prop:Ghtpy、B:lem:Gquant、B:lem:Gsymb。
- 番号はすべて /home/claude/ref/*.txt で grep して確認済み（前回の作業時）。

## 検算した項目（check_B.py、53 項目すべて OK）
- B_cross：ブロック行列 \tilde D の交差項の消去（恒等式）、核の次元と指数 = ind A·ind Q を 4 通りの形で。(c) の小問。
- B:lem:susy の有限次元版：J_λ がユニタリ、Q^*J v=√λ v。
- 指数定理2 補題 5.7(a) の使い方：s 同型 ⇒ μ(s,t) 同型、μ(cs,ct)=cμ(s,t)。
- B_T2：モード切断した A で A^*e_0=0、\tilde D(0,e_0⊗e_0)=0。
- B_Z2：g と A の可換性、核・余核の指標（g=−1 で −2、など）。
- B_notpsi：シンボルの極限 |cos a| と片側微分（滑らかでないこと）。
- B_klein：e^{i(t+2π)/2}=−e^{it/2}。
- B:thm:mult(c) の族 α_r, β_r：|ζ|=1 で m=|ξ| と可逆性。指数の積の展開（有理数）。

## 自信のない箇所
- B:lem:prodtype (d)（役割の入れ替えで (c) から従う、とした部分）の証明が短い。
- B:lem:conj は指数定理3 定義 5.10（チャートによらない定義）に依存して gTg^{-1}∈Ψ^m_cl を言う。A と同じ扱い。
- B:thm:Gexc：平均化したカットオフ（G 不変な φ）の細部。A:thm:excision の各段を同変に直したが、第 2 段の近似を G 平均でとる部分はやや手短。
- B:lem:twistprod の well-defined 性は A:lem:triplerep(c) と表示の取り替え (i)〜(iv) に依存。今回追加した三つ組 s' の形（a·s'_c）は補題 B:lem:Gtriple(e) と系 3.27(c) による 3 行の議論。
- 記号：§3.4 で水平部分束を H と書き、§3.3 の部分群 H（B:thm:Gmult の H×G）と同じ文字。文脈で区別できるが統合時に要確認。
- B_T2・B_notpsi の解答は A=|D| 型の作用素が Ψ^1_cl に入ることを前提にしている（指数定理3 の範囲）。
- ι_λ（縦方向の固有空間の束への埋め込み）の well-defined 性は内在的に論じたが、局所自明化での連続性の記述は短い。
- (G1)〜(G4)（Bröcker–tom Dieck 第I・II章）と Reed–Simon 第II章は \tQ を付けた（章の当てはめを原本で未確認）。Kobayashi–Nomizu I 第I章（同伴束）は \tC。
