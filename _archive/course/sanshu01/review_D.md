# 査読 R-D（partD.tex・solD.tex・back.tex、§7）

検算：`python3 rv_D.py` → ALL OK（独立に書いたもの。著者の check_D.py も再実行して ALL OK）。
ビルド：rvD/（全 .tex の最新版）でエラー 0、Overfull 0、未定義参照 0、多重定義 0、102 頁（Underfull 47 は元のビルドと同数）。

## 1. 読んだ範囲と確かめたこと（誤りは見つからなかった箇所）
- 線形系：定義 D:def:phiL（枠によらないこと、|D|↔P(L(D))）、命題 D:prop:criterion（(c) の微分の計算、最後の主張で基点なしを導く部分）、定理 D:thm:embed（N=deg L−g、像が部分多様体、超平面に含まれない）、例 D:ex:smallg、注意 D:rem:kodaira（Serre 双対による消滅の読み替え）。
- 標準写像：補題 D:lem:ellp、定理 D:thm:canonical（(b) の RR の書き換え、(c) の ℓ(K−F_t) の挟み込み、ψ の連続性 ψ^{-1}(W)=π(φ_K^{-1}(W))、除去可能特異点、ψ^*O(1)≅O(g−1)、引き戻しの単射性と次元比較）、例 D:ex:g23、定理 D:thm:genus0。
- 周期：補題 D:lem:pos（η∧η̄=−2i Reη∧Imη）、D:lem:Phi（well-defined、Φ の同型は転置、ρ の単射性で η=∂f̄−∂f が正則）、D:lem:discrete（(b) の Γ/Γ' の有限性と自由性）、D:lem:mult（両向き）、D:lem:segment（主値対数の跳び L_+−L_-=2πi、Stokes の境界の向き、半円の寄与 O(ε|log ε|)、優収束）、D:lem:chain（(b) の局所形、(c) の除去可能特異点）、D:lem:level（前半の符号 A_σ=−ρ[α]、後半の Stokes の係数 −(1−2ε)P_ε、測度の収束、離散性から P_ε が一定）、命題 D:prop:lattice。
- 符号：Φ[γ_c]=−2πiA_c を一般の線分・一般の正則 1 形式（f=1+z+z²/2）で 2 次元の数値積分により確認（rv_D.py 1）。補題 D:lem:level の P_ε→−ρ[α] を C/(Z+Zτ) で手計算（ρ[α1](dz)=−τ、rv_D.py 2）。C:rem:dolb(a) の ∫ω∧α_μ=2πi⟨μ,ω⟩ と同じ符号の流儀で、「定数倍 2πi を除いて一致」という D の記述と整合。
- Abel・Jacobi：定理 D:thm:abel（両向き）、系 D:cor:abel、補題 D:lem:Lbeta（(a) の同型が掛け算であること、(b) の dlog の留数、(c) の層の同型）、定理 D:thm:jacobi（(a) の全射性の Φ の計算、(b)、(c) の核 Π^{0,1} と像 −Φ[β]、基礎3 との一致：e_i=e^{2πiu_i}、e_j=e_i exp(2πi c_ij)、基礎3 §6.2 の e_j=e_i g_ij・e(f)=exp(2πif)、命題 5.12(a) の c_ij=u_j−u_i を ref で確認）。注意 D:rem:kiso3(iii) の L_a≅L_{a'} の条件を 基礎4 例 6.15 の Λ' と照合（2πiΠ^{0,1}=Λ'[dz̄] になる）。
- 種数 1：定理 D:thm:genus1、補題 D:lem:wp（(b) の評価 10R/|λ|³、(c) の二重和、(d) の係数、(e) の重根の排除と判別式）、(b)(c) の証明（E_Λ の滑らかさ、L(3[0]) の基底、像の全射性）、定理 D:thm:tori、系 D:cor:pic0torus、注意 D:rem:theta（ϑ の関数等式を基礎2 命題 5.21 の j_τ と照合、ϑ((1+τ)/2)=0 を数値でも）。
- 予告：命題 D:prop:logdeg・D:prop:logchi。統合論文の引用（定理 9・補題 13・定理 25・予想 94 (I1)(I2)、§2.1、§10.4）は paper_cond_ja の原文と照合し、通し番号は環境を数え直して一致（rv_D.py 7）。予想にだけ \tK。
- 問題 5 問と解答：すべて正しく、★2 問（D_genus2、D_abel）は本文で解ける。D_wp(b) の係数、D_aut(b) の被覆半径 √2/2・1/√3 と ρ=ζ−1、D_genus2(c) の無限遠での位数を検算。
- 他担当のラベル：A:thm:degree・A:thm:normal・A:prop:merommap・A:ex:hyperell、B:prop:ODline・B:cor:degprin・B:lem:sky・B:prop:ellbound、C:cor:meromsec・C:thm:hodge1・C:cor:degK・C:prop:planegenus・C:thm:RH・C:thm:serre の実際の主張を読み、D の使い方がその範囲内であることを確認。
- 前の巻の番号：§7 で引くものすべてを ref テキストで確認（基礎1 定理 2.14 は一般次元が【文献】であることを D も明記している）。

## 2. 見つけた問題と直したこと
1. 【欠落・軽微】§7 冒頭の「この節で使う前の巻の番号」に、本文で使っている 基礎2 命題 3.7（定理 D:thm:embed の証明）・定理 5.18（例・定理 D:thm:canonical(c)）、基礎3 命題 5.15（注意 D:rem:kiso3(iii)）・命題 6.16、基礎4 例 6.15 がなかった → 追加（基礎3 の並びも番号順に直した）。
2. 【軽微・出典】Chow の定理の出典「Griffiths–Harris 第1章 §5」→「第1章 §3\tQ」（partD の注意 D:rem:kodaira と back.tex の [GH]）。GH 第1章は §2 消滅定理・§4 Kodaira の埋め込み（統合論文 sec02 もこの節番号で引いている）で、§3 が代数多様体（Chow の定理）。記憶によるので \tQ を付けた。
3. 【不明瞭】折れ線の鎖は「線分の形式和」と定義されていたが、Abel の定理 (⇐) で c−σ（負の係数）を使う → 定義の段落に「−S は b から a への線分と読む。c−c' もこの意味で折れ線の鎖」を追記。
4. 【不明瞭】注意 D:rem:kiso3(ii)「平坦 U(1) 接続の同値類が H^1_dR(X;R)/Π と一致」は証明なしで、一般の（自明でないかもしれない）束も含むように読めた → 「自明な束の平坦 U(1) 接続 d+2πiα のゲージ同値類」と限定し、g:X→U(1) で α↦α+(1/2πi)g^{-1}dg、逆に整数周期の実閉形式はすべてこの形（補題 D:lem:mult の E）という 1 文の論拠を補った。
5. 【欠落】back.tex の「前提の巻」「【文献】一覧」「参考文献」が担当 D の分だけで、「統合時に合併する」のコメントが残っていた → A〜C の分を合併（本文・front から番号を抽出し、integ_notes_A〜C と突き合わせ、全番号が ref テキストに存在し題名が合うことを確認）。参考文献に [Ch] Chern 1955（等温座標）、[Fu] Fulton（Bézout）、[At] Atiyah 1957 を加え、[FK] に第IV章（一意化）、[Do] に等温座標・一意化、[Ha] IV.5 に Clifford を追記。【文献】一覧に「等温座標・一意化」「曲面の分類」「Clifford の等号・Bézout・Atiyah の束」を加え、見出しの「（§7 の分）」を外した。

数学の主張の意味を変えた箇所はない。ラベルは変えていない。

## 3. 統括の判断が要る点
- front.tex は「定理番号は書かず、章までにとどめた」と書くが、partC（Clifford の等号の場合）は「Hartshorne IV 定理 5.4」と定理番号を書いている（担当外。どちらかにそろえる）。
- 補題 D:lem:level は「コンパクトな 1 次元多様体は円周の有限和」を Milnor から \tC で引いている。brief の「引用してよい範囲」（位相：曲面の分類・三角形分割・被覆の初歩）に明示はない。標準的で証明の本筋に影響しないので残したが、許容するかの判断が要る（避けるなら、正則値の等位集合の各成分を閉路として扱う部分を書き直す必要がある）。
- 文献の章・節番号（Forster §14/§16/§17/§20/§21、GH 第2章 §2、Miranda 第VII・VIII章、Donaldson、FK 第III・IV章）は記憶によるもので \tQ のまま。手元の目次で確かめられれば \tQ を外せる。
- back.tex の A〜C 分の番号一覧は、査読 R-A〜R-C が番号を増減した場合に同期が要る。front.tex の §1〜§2 の前提一覧とも重複するが、体裁上は問題ない。
