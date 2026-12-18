# 三種の神器1 担当 A 統合メモ（front.tex・partA.tex（§1〜§2）・solA.tex）

## 状態
- front.tex、partA.tex、solA.tex、check_A.py 完成。
- ビルド（wA/ で `./build_A.sh`）：errors 0 / overfull 0 / multiply 0 / rerun 0、underfull 16（目に見える崩れなし）、28 頁（main_A.pdf）。
  undef refs 141 はすべて B:・C:・D: の固定ラベル（表の名前どおり）。A: と pr:A_ の未定義は 0。
- `python3 check_A.py` → ALL OK（270 項目）。
- 問題 5 問：A_cp1rr［★基本］、A_torusL［標準］（§1）、A_degree［★標準］、A_rational［標準］、A_hypinf［発展］（§2）。★2。
- front「前提と読み方」の §3〜§7 の★問題は文章で「6 問、全 8 問」とだけ書き、`% REF` を付けた。統合時に pr:B_…・pr:C_…・pr:D_… を列挙する。
- \kisoprobtotal は front の「問題のレベル」で使用。

## 定義したラベル（すべて A: で始まる）
front: A:tab:conv（この巻の規約表）
§1: A:sec1, A:ss:cp1, A:eq:cp1coh, A:ex:cp1L, A:eq:cp1serre, A:ss:torus1, A:ex:torusL, A:ss:count, A:eq:obML,
    A:prop:riemineq, A:eq:MLseq, A:ss:main, A:ss:paper, A:tab:paper, A:ss:map, A:fig:map
§2: A:sec2, A:ss:def, A:def:rs, A:ex:cp1, A:ex:torus（固定）, A:ex:plane（固定）, A:ex:fermat,
    A:ss:normal, A:lem:identity, A:thm:normal（固定）, A:cor:open,
    A:ss:degree, A:thm:degree（固定）, A:prop:degprops, A:ex:degex, A:ex:proj,
    A:ss:conn, A:lem:meet, A:prop:planeconn,
    A:ss:hyper, A:ex:hyperell（固定）, A:fig:hyper,
    A:ss:merom, A:def:ord, A:prop:merommap（固定）, A:cor:nonconst, A:def:merom1, A:lem:pullback, A:ex:forms, A:ex:hyperforms,
    A:ss:unif, A:thm:isotherm, A:thm:unif
問題: A_cp1rr, A_torusL, A_degree, A_rational, A_hypinf

### B・C・D が使えそうな表外のラベル（使うなら `% REF` で）
- A:def:ord（有理型関数の位数 ord_p f、(f) の定義。B の因子の定義で引ける）
- A:def:merom1（有理型 1 形式、ord_p ω、(ω)、Ω=Ω^1=O(K_X)）
- A:lem:pullback（ord_p f^*ω = e_p ord_{f(p)} ω + e_p − 1。C の Riemann–Hurwitz の証明の骨格。本文に「deg(f^*ω) = deg f·deg(ω) + Σ(e_p−1)」まで書いた）
- A:prop:degprops（deg の乗法性、deg 1 ⇔ 双正則、写像度との一致・∫f^*β = deg f ∫β）
- A:cor:open（開写像、R_f の離散性、コンパクトなら全射）
- A:ex:proj（平面 d 次曲線の点 o∉X からの射影：次数 d、e = y の根の重複度、分岐点は f=f_y=0）
- A:ex:hyperforms（超楕円曲線の ω_k = x^k dx/y が k≤g−1 で正則、一次独立、deg(ω_0)=2g−2、dim H^0(K) ≥ g。
  ∞ での位数：n=2g+2 で各 2 点 g−1−k、n=2g+1 で 1 点 2(g−1−k)）。C の超楕円曲線の種数・h^0(K)=g の確認、D の標準写像・超楕円の判定で使える。
- A:cor:nonconst（Riemann の不等式から、p にだけ高々 g+1 位の極をもつ定数でない f、次数 ≤ g+1 の写像 X→CP^1。g=0 なら X≅CP^1）。
  C §6 の「すべてのコンパクト Riemann 面は CP^1 の分岐被覆」と、D の D:thm:genus0 の一方向と重なる。重複が気になれば C・D は引用で済ませてよい。
- A:prop:riemineq（有効因子 D で 0→C→L(D)→P(D)→H^1(X,O) 完全、ℓ(D) ≥ deg D+1−g）。B:thm:finite を先取りして使う（循環なし：B は A の §1 を使わない前提）。
- A:lem:meet（CP^2 の 2 曲線は交わる、掛け算の行列式による初等的証明）。

## 引いた前の巻の番号（/home/claude/ref/*.txt で確認済み）
- 基礎1：定理 2.40（コンパクト曲面の分類、【文献】）、系 5.30（χ(Σg)=2−2g、b=(1,2g,1)）、定義 5.17（写像度）、定理 5.18（正則値による計算）、系 6.5 は基礎3。§10.4 は使っていない。
- 基礎2：命題 2.3（正則な逆関数定理）、系 2.8（一致の定理：開集合で 0 なら 0）、命題 3.2（向き）、定義 3.3、例 3.5（CP^n）、例 3.6（複素トーラス、E_τ、τ'=(aτ+b)/(cτ+d) の予告）、例 3.8（射影超曲面）、例 3.9（Riemann 面、一意化・等温座標の予告）、命題 3.7（陰関数）、定理 3.13（コンパクト連結なら O(X)=C）、例 5.5（標準束）、例 5.7（K_{CP^1}≅O(−2)）、例 5.9（トーラスの dz）、問 9（2 次曲線 ≅ CP^1）、§7.7（一意化定理の段落：「g≥2 は円板の商」の予告）。
- 基礎3：定理 3.15（H^q(CP^1,O(k))）、注意 3.16 の 3・4・5（dz/z と留数、χ=k+1、h^1(O(k))=h^0(O(−k−2))）、命題 3.7(2)（Ȟ^1 の単射）、定理 5.10（Dolbeault）、命題 5.15 と問 19（トーラスの H^{0,1}、n=1 で dim H^1(E_τ,O)=1）、系 6.5（∫c1(O(k))=k）、定義 6.12（因子、div(f)）、命題 6.16・系 6.17（∫c1(O(D))=deg D）、命題 6.18（楕円曲線の Mittag-Leffler：留数の和 0）、§1 の (b)（Mittag-Leffler 問題の Čech 定式化）、§6.5（障害 ob(π) ∈ H^1(X,O)、主要部が解ける ⇔ ob=0）。
- 統合論文 sec02.tex の subsec:classical（HRR・Serre・KAN・Kodaira 埋め込みの表と 4 点の役割分担）を §1.5 で紹介（\tK は使っていない）。

### 約束の果たし方（A の分）
- 基礎2 例 3.9「一意化定理」：定理 A:thm:unif として \tC で述べた（Farkas–Kra 第 IV 章、Donaldson、章番号 \tQ）。
- 基礎2 例 3.9／§3.4「Riemann 計量 → 複素構造（等温座標）」：定理 A:thm:isotherm として \tC（Chern 1955、Donaldson \tQ）。実解析的な場合の証明は書いていない。
- 基礎2 §7.7「g≥2 は円板の商」：定理 A:thm:unif の中で \tC。
- 基礎2 例 3.9「平面曲線は Riemann 面」：連結性を命題 A:prop:planeconn で完全に証明。
- 基礎3 注意 3.16 の 3・5 は §1.1 で引用・言及（証明は C の Serre 双対）。

## 規約で決めたこと（B・C・D が知るべきこと。front の表 A:tab:conv に書いた）
- 滑らかな (p,q) 形式の層は基礎3 の記号 **\cA^{p,q}**（brief の E^{p,q} は使わない）。E 値は \cA^{p,q}(E)。
- 層：\cO、\cM（有理型関数）、\Om=\Om^1=\cO(K_X)。
- 因子：D=Σn_p p、deg D、(f)（基礎3 の div(f) を (f) と書く）、(ω)、D≥0、D∼D'。O(D)(U)={f∈M(U):(f)+D≥0 on U}∪{0}。L(D)=H^0(X,O(D))、ℓ(D)。Ω(D)：(ω)+D≥0 の有理型 1 形式（Serre 双対は H^0(X,Ω(−D))）。
- 位数 ord_p f、ord_p ω（A:def:ord・A:def:merom1）。
- 種数 g:=dim H^1(X,O)。h^q(E)、χ(E)=h^0−h^1。
- 留数 Res_p ω = (1/2πi)∮ω（正の向き）。
- 分岐指数 e_p(f)=e_p。**分岐点 = e_p≥2 の p ∈ X、分岐値 = その像 f(p)**。R_f（分岐点の集合）、B_f=f(R_f)（分岐値の集合）。deg f。
- 格子 Λ=Zω1⊕Zω2、E_τ=C/(Z⊕Zτ)。
- 超楕円曲線：y^2=f(x)、deg f=n∈{2g+1,2g+2}、相異なる根、h(u)=u^{2g+2}f(1/u)、無限遠の座標 u=1/x、v=y/x^{g+1}、写像 x: X→CP^1（次数 2、分岐値 2g+2 個）、超楕円対合 ι。g≤1 も「超楕円曲線」と呼ぶ（D で g≥2 に限るなら注意を）。
- 平面曲線の射影：o=[0:0:1]∉X、ϖ([z0:z1:z2])=[z0:z1]、f(x,y)=F(1,x,y)。
- Fermat 曲線 X_d = {z0^d+z1^d+z2^d=0}。
- マクロ：partA.tex 冒頭で \providecommand{\cP}{\mathcal P}（主要部の空間 \cP(D)）、\providecommand{\ob}{\operatorname{ob}}（Mittag-Leffler の障害）。統合時に pre_sanshu01.tex へ。他は pre_sanshu01.tex の既存マクロ（\CP \Om \cO \cM \cA \Res \Coker \Sym \Jac \Pic \Ran \GL \dbar \Cech など）だけを使用。

## 他担当の主張の使い方
- §1 で表の範囲だけを引用：B:def:div、B:def:OD、B:prop:ODline、B:def:genus、B:thm:finite、B:lem:sky、B:thm:residue、B:cor:degprin、B:prop:ellbound、C:thm:RR、C:thm:serre、C:cor:RR、C:cor:degK、C:thm:RRvb、C:thm:hodge1、C:thm:RH、C:prop:planegenus、D:thm:embed、D:thm:canonical、D:thm:genus0、D:thm:genus1、D:thm:tori、D:thm:abel、D:thm:jacobi。
- 命題 A:prop:riemineq は B:thm:finite（H^1(X,O) 有限次元）を使う。系 A:cor:nonconst もそれに依存。
- §1.3 の注意で「B:lem:sky の長完全列で Coker ob ≅ H^1(X,O(D))」と述べた（B の B:prop:ML の内容と同じ趣旨。B:prop:ML は表にないので \ref していない）。
- §1.5 の表で Serre の消滅を「C:thm:serre と B:prop:ellbound から」と書いた。
- 主定理 (II) の留数ペアリングを ⟨[π],ω⟩=Σ_p Res_p(π_p ω) と書いた。C の記号と違えば統合時に合わせる。

## 自信のない箇所・統合で見てほしい点
- 定理 A:thm:isotherm・A:thm:unif の出典の章（Donaldson の章、Farkas–Kra 第 IV 章）は \tQ。Chern の論文（Proc. AMS 6 (1955)）は書誌のみ記憶。
- 図 A:fig:map の矢印 §2→§6 が §3→§5 の矢印と交差する（読めるが、統合時に気になれば配置を変える）。
- 補題 A:lem:meet の第 3 段で「同伴行列の固有多項式 = モニック多項式」「上三角化」を有限次元線形代数として引用した。
- 命題 A:prop:planeconn の証明で Newton の恒等式と Cauchy の評価を使う（学部の内容として引用）。
- §1.5 の「Kodaira の正 ⇒ deg L>0」は ∫c1(L)=deg L（基礎3 命題 6.16）と正の曲率形式の積分が正であることによる、1 行の議論で済ませた。
- 問題の数 5（★2）は brief どおり。
