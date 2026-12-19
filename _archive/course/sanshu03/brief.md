# 教材「三種の神器 第3巻　特性類と Hirzebruch–Riemann–Roch」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：複素幾何：三種の神器」（全3巻）の最終巻。1 Riemann 面と Riemann–Roch（../sanshu01）→ 2 Kähler 多様体と Kodaira の定理（../sanshu02）→ **3 特性類と Hirzebruch–Riemann–Roch**。統合論文（../../2026-11-22/paper_cond_ja/）の三種の神器の 1 つ目 HRR（sec02.tex の表）と、Euler 標数の章（sec04.tex）・Riemann–Roch 型の公式（sec10.tex）への土台。
- 読者は森（元博士課程）。**本文の主張はすべて完全な形で証明する**（../PLAN_v3.md 追記 2026-12-06）。証明しないのは「引用してよい範囲」のものだけで、\tC と出典（書名と章、または前の巻の番号）を付ける。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja＝基礎1、kiso-02-v2-ja＝基礎2、kiso-03-v2-ja＝基礎3、kiso-04-v2-ja＝基礎4、shisu-01-v1-1-ja＝指数定理1）。三種の神器1・2 の原稿は ../sanshu01・../sanshu02（番号は build/sanshu01.aux・build/sanshu02.aux の \newlabel で確かめる。\ref はできないので「三種の神器2 定理 6.4」のように番号で引く）。**引く番号は必ず確かめる**。

## 重複の扱いと、HRR をどこまで証明するか（この巻の方針）
- **指数定理1 との関係**：指数定理1 §2 は Chern–Weil で特性類を導入し、§4.5 定理 4.8 で HRR（Kähler）を熱核の指数定理から証明済み。指数定理1 の対応表は、三種の神器3 を「HRR の層の側からの証明と Grothendieck–Riemann–Roch の入口」と予告している。基礎1 は「特性類の公理的特徴づけ、分解原理、切断の零点集合の双対が Chern 類」を三種の神器3 に予告している。
- そこでこの巻は：
  1. **特性類**は、射影束 P(E) と Leray–Hirsch（de Rham で証明）による Grothendieck の定義で独立に構成し、公理・一意性・分解原理・Chern–Weil（基礎1 定義 10.1）との一致を証明する。指数定理1 §2 は「同じものの別の導入」として対照するだけ（前提にしない）。
  2. **HRR** は、層の側から次の範囲で完全に証明する：(i) CP^n の O(k)、(ii) CP^n の滑らかな完全交叉 X の O_X(k)（Koszul 分解と添加公式）、(iii) 曲線（三種の神器1 と照合）、(iv) 射影的な X について「直線束の HRR ⟺ Todd 種数＝算術種数 χ(O_X)=∫Td(X)」という超平面切断による簡約定理（滑らかな因子の上の HRR を仮定した帰納の形）、(v) 曲面：直線束の Riemann–Roch χ(L)=χ(O)+L·(L−K)/2 を曲線の場合から完全に証明し、HRR ⟺ Noether の公式 χ(O)=(K²+e)/12 を示す。Noether の公式は CP^2、CP^1×CP^1、完全交叉、爆発の下での不変性で確かめる。
  3. **一般の場合**（任意のコンパクト Kähler 多様体と任意の正則ベクトル束での HRR、とくに一般の Todd 種数＝算術種数）は、指数定理1 定理 4.8 を引く（\tC ではなく「指数定理1 定理 4.8（熱核による証明）」と番号で）。層の側だけの一般の証明（Hirzebruch の同境理論による原証明、Grothendieck の GRR）は\tC で概観する。この区別を §1 と front で明確に書く。
- 前提は **基礎1〜4・三種の神器1・2**（_data/course.yml の「基礎1〜3」から変わる：高次元の χ の有限性に基礎4 系 6.8、Serre 双対に基礎4 定理 6.10、射影的であることに三種の神器2 の Kodaira の埋め込み、曲面で Hodge 対称性に三種の神器2 を使うため）。指数定理1 は一般の場合の引用にだけ使う。

## 前の巻の約束（ref テキストで文脈を確かめてから果たす）
- 基礎1：4109 行付近「ベクトル束の切断の零点集合の双対が Chern 類（c_k …）」、4188 行付近「Chern 類を H^{2k}(M;Z) の元として」、7100 行付近「自明でないのに特性類が全て消える束」（例を挙げる。証明できなければ\tC）、7463 行付近「splitting principle とともに Chern 類の公理的特徴づけ」、7494 行付近「Pontryagin 類 p_k(E)=(−1)^k c_{2k}(E⊗C)、Euler 類」、9567 行付近の表（Whitney、HRR）。
- 基礎2：表 4762 行付近（§6 の Chern 接続と c_1、§7.7 → HRR）。
- 基礎3：定理 7.15（超コホモロジーの Euler 標数＝加法性）→ χ の加法性；注意 3.17（CP^n の Čech 計算の主張だけ）→ この巻で完全に証明；Koszul 列・Euler 列（1691 行付近「この型の列は三種の神器シリーズで」）。
- 基礎4：2762 行付近（χ(X,E)=∫ch(E)Td(X)、三種の神器3）、系 6.12(b) χ(X,E)=ind(∂̄+∂̄^*)。
- 三種の神器2：back.tex の橋渡しの表の「三種の神器3」の列（χ(O) が爆発で不変、Hodge 数と Chern 数など）。../sanshu02/back.tex を読んで、約束された項目を扱う。

## 引用してよい範囲（これ以外は証明する）
- 基礎1〜4、三種の神器1・2 の主張（番号を引く）。とくに 基礎1 定理 5.10（Mayer–Vietoris）・Poincaré 双対・定義 10.1・定理 10.2・命題 10.12・定理 10.10、基礎2 命題 5.10（Euler 列）・命題 5.11（超曲面の法束）・定理 5.18・例 5.12、基礎3 定理 5.10（Dolbeault）・定理 6.2（c_1）・定理 7.15、基礎4 系 6.8・定理 6.10、三種の神器2 の Kodaira の埋め込み・Hodge 分解・Lefschetz 超平面。番号はすべて ref / aux で確認。
- 指数定理1 定理 4.3（Gauss–Bonnet–Chern）と定理 4.8（HRR）は、一般の場合の引用としてだけ使う（主張と番号を明記し、この巻で証明したものと区別する）。
- 良い被覆の存在、多様体の三角形分割、Sard の定理（基礎1 定理 2.14）、H^*(X;Z) から H^*(X;R) への写像と捩れ（整数係数の Chern 類の存在は c_1 以外\tC でよい）、Thom の同境理論、Hirzebruch の原証明、GRR の一般の証明は\tC。
- Bertini の定理は、三種の神器2 の Kodaira の埋め込みと Sard から証明する（滑らかな超平面切断の存在と連結性で使う形だけ）。

## 規約（全担当共通。A が front の規約表に書く）
- X はコンパクト複素多様体（n 次元）、E は複素（正則）ベクトル束（階数 r）。コホモロジーは de Rham（実または複素係数）H^*(X)、積は ∧、∫_X は向き（複素構造から決まる）での積分。
- Chern 類の正規化は基礎1 定義 10.1（c(E,∇)=det(1+(i/2π)F)）と同じで、c_1(O_{CP^n}(1))=h は ∫_{CP^1}h=1 の生成元（基礎3 系 6.5 と整合）。全 Chern 類 c(E)=1+c_1+…+c_r、Chern 根 x_1,…,x_r（分解原理）。
- ch(E)=Σe^{x_i}、Td(E)=Πx_i/(1−e^{−x_i})、Td(X)=Td(T^{1,0}X)。c_n(TX) と位相的 Euler 標数 e(X)。
- 射影束 P(E)＝E の直線の族（P(E)→X、タウトロジー直線束 O_{P(E)}(−1)⊂π^*E、ζ=c_1(O_{P(E)}(1))）。**Grothendieck の関係式の符号**は A が確定し規約表に書く（ζ^r+c_1(E)ζ^{r−1}+…+c_r(E)=0 の形か、E^* を使う形か。基礎1 の c の正規化と一致させ、CP^n=P(C^{n+1}) で確かめる）。
- χ(X,E)=Σ(−1)^q h^q(X,E)。HRR は χ(X,E)=∫_X ch(E)Td(X)。
- 曲面の交叉数 D·D'=∫c_1(O(D))c_1(O(D'))、K=K_X、e=c_2(TX)=χ_top。

## 主定理と固定ラベル（4 担当は並行に書く。他担当のラベルはこの表の名前で \ref してよい（主張は表の範囲で）。表にないものは `% REF` コメントつきで文章で）
| ラベル | 担当 | 主張 |
|---|---|---|
| A:sec1 / A:sec2 | A | §1 主題と地図 / §2 射影束と Chern 類 |
| A:thm:LH | A | Leray–Hirsch：P(E) の de Rham コホモロジーは H^*(X) 上 1,ζ,…,ζ^{r−1} を基底とする自由加群（良い被覆と Mayer–Vietoris で完全に） |
| A:def:chern | A | Grothendieck の Chern 類（P(E) の関係式の係数） |
| A:thm:axioms | A | Chern 類の公理（自然性、Whitney 和公式、直線束で c_1、正規化）と一意性 |
| A:thm:splitting | A | 分解原理：旗束 Fl(E)→X で引き戻しが単射、E が直線束の和（フィルトレーション）に分かれる |
| A:thm:cw | A | Grothendieck の Chern 類と Chern–Weil の Chern 類（基礎1 定義 10.1）の一致 |
| A:prop:dual | A | 双対・テンソル積・行列式の Chern 類（c_k(E^*)=(−1)^k c_k(E)、c_1(det E)=c_1(E) など） |
| B:sec3 | B | §3 特性類の計算 |
| B:def:ch / B:def:td | B | Chern 指標と Todd 類、乗法的な列（Hirzebruch の冪級数による特徴づけ） |
| B:prop:chring | B | ch は加法的・乗法的（K 群から H^{ev}(X;Q) への環準同型の形で、ただし K 群は定義だけ） |
| B:prop:pont | B | 実ベクトル束の Pontryagin 類、p_k=(−1)^k c_{2k}(E⊗C)、L 類と Â 類（定義と CP^n の値まで） |
| B:thm:zero | B | 正則（または滑らかな横断的）切断 s の零点集合 Z について、c_r(E) は Z の Poincaré 双対（局所の Thom 形式と基礎1 の Poincaré 双対で完全に）；直線束では c_1(O(D))=PD[D] |
| B:prop:cpn | B | c(TCP^n)=(1+h)^{n+1}（Euler 列）、ch・Td・∫Td(CP^n)=1 |
| B:prop:adj | B | 超曲面・完全交叉の Chern 類（添加公式 c(TX)=c(TP^n)|_X/Π(1+d_ih)）、χ_top の計算、K3・3 次曲面などの例 |
| B:thm:gbc | B | ∫_X c_n(TX)=χ_top(X)（一般の場合は指数定理1 定理 4.3 を引く；CP^n と完全交叉では Lefschetz 超平面（三種の神器2）と B:prop:adj から直接確かめる） |
| C:sec4 / C:sec5 | C | §4 Euler 標数と HRR の主張 / §5 射影空間・完全交叉と超平面切断による簡約 |
| C:prop:chiadd | C | χ の加法性（短完全列）と Serre 双対による χ(E)=(−1)^nχ(E^*⊗K)、HRR の右辺も同じ対称性をもつこと |
| C:thm:cpncoh | C | H^q(CP^n,O(k)) の完全な計算（Čech と単項式。基礎3 注意 3.17 の約束） |
| C:thm:HRRstate | C | HRR の主張（一般の場合は指数定理1 定理 4.8 による、と明記） |
| C:prop:HRRcpn | C | CP^n で χ(O(k))=∫e^{kh}Td(CP^n)=binom(n+k,n)（留数による計算） |
| C:thm:ci | C | 滑らかな完全交叉 X⊂CP^n で χ(X,O_X(k))=∫_X e^{kh}Td(X)（Koszul 分解と B:thm:zero・B:prop:adj から） |
| C:thm:bertini | C | Bertini：射影的 X⊂CP^N で一般の超平面切断は滑らか（Sard）、dim≥2 なら連結（Lefschetz 超平面・三種の神器2） |
| C:thm:reduction | C | 簡約定理：射影的 X と非常に豊富 H について、滑らかな D∈|mH|（m≥1）の上で直線束の HRR が成り立つなら、X 上の直線束の HRR は「χ(O_X)=∫Td(X)」と同値 |
| C:cor:curves | C | 曲線の HRR（三種の神器1 の RR と ∫Td=1−g の一致）；ベクトル束でも |
| D:sec6 / D:sec7 | D | §6 曲面の Riemann–Roch / §7 Grothendieck–Riemann–Roch の入口と統合論文 |
| D:thm:adjsurf | D | 曲面上の滑らかな曲線 C の添加公式 2g(C)−2=C·(C+K) |
| D:thm:RRsurf | D | 曲面の Riemann–Roch χ(L)=χ(O)+L·(L−K)/2（完全な証明：L=O(C_1−C_2) と曲線の RR） |
| D:cor:noether | D | 曲面の HRR ⟺ Noether の公式 χ(O)=(K²+e)/12 |
| D:prop:blowupchi | D | 爆発で χ(O)、K²、e がどう変わるか（h^{p,0} の双有理不変性は Hartogs で、h^{0,q}=h^{q,0} は三種の神器2）→ Noether は爆発で保たれる |
| D:ex:surfaces | D | CP^2、CP^1×CP^1、完全交叉曲面（K3、3 次曲面）、爆発での Noether の確認 |
| D:thm:GRR | D | GRR の主張（\tC）と、X→点・射影束 P(E)→X での確認（π_*O(k) の計算ができる範囲）、HRR との関係 |
| D:prop:chiy | D | χ_y 種数と Hodge 数（一般の場合は指数定理1 による）、超曲面の Hodge 数の計算 |

## 構成（全7節）と担当
4 担当は**並行に**書く。上の表のラベル名と規約を守り、他担当の結果は表の主張の範囲でだけ使う。各担当は integ_notes_X.md に、自分のラベル一覧、確かめた前の巻の番号、設計判断、他担当の主張の使い方、進捗を書く。**原稿は小節ごとにファイルへ書き足して保存し、integ_notes の進捗欄を更新する**（利用上限で止まっても続けられるように）。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 28 頁、問題 5 問・★2）
- front.tex：../sanshu02/front.tex と同じ体裁（表紙「教材：複素幾何：三種の神器」「第 3 巻」「特性類と Hirzebruch–Riemann–Roch」「全 7 節／全問に途中式つきの解答」「執筆：Claude ／ 企画：森」「2026 年 12 月 20 日（v1）」と注意の枠）。「この巻で分かるようになること」（5 項目）、「前提と読み方」（前提は基礎1〜4・三種の神器1・2。指数定理1 は一般の場合の引用だけ。使う番号の一覧、最短で読むなら、★問題の一覧（仮でよい））、**「この巻で証明する範囲」の枠**（上の方針 2・3 を表で）、全 7 節の地図、目次、規約の表。
- §1 主題と地図：曲線の RR（三種の神器1）から、χ(CP^n,O(k)) の二項係数、曲面の RR、HRR の一般形へ。Todd 類が出る理由（CP^1 で 1+h/2、指数関数の生成関数）、主定理（C:thm:ci、C:thm:reduction、D:thm:RRsurf、D:cor:noether、A:thm:axioms）と方針（何を層の側で証明し何を指数定理1 に頼るか）、統合論文 sec02・sec04・sec10 との関係、証明の地図（依存の図 1 枚）。
- §2 射影束と Chern 類：P(E) の構成とタウトロジー束、A:thm:LH（局所自明化での Künneth 型の計算と Mayer–Vietoris の帰納法で完全に）、A:def:chern、A:thm:axioms（一意性まで）、A:thm:splitting、A:thm:cw（分解原理と c_1 の一致（基礎3 定理 6.2・基礎1 定義 10.1）から）、A:prop:dual、例（CP^n の O(k)、TCP^1）、整係数の類の注意（c_1 は基礎3、一般は\tC）、基礎1 の約束（自明でないのに特性類が全て消える束の例：\tC でもよい）。
- 問題 5 問（★2）。

### 担当 B：§3（partB.tex）、solB.tex（約 24 頁、問題 5 問・★2）
- §3 特性類の計算：B:def:ch、B:def:td（乗法的な列と冪級数、Todd の特徴づけ「∫_{CP^n}Td=1 がすべての n で成り立つ唯一の冪級数」も証明できれば）、B:prop:chring、B:prop:pont、B:thm:zero（Thom 形式の局所構成と、横断的な切断での Poincaré 双対。r=1 の c_1(O(D))=PD[D] は基礎3 命題 6.16 との整合も）、B:prop:cpn、B:prop:adj（超曲面・完全交叉、Chern 数、χ_top、例：CP^3 の 4 次曲面（K3）で c_2=24、3 次曲面 e=9）、B:thm:gbc（一般の場合は指数定理1、例での直接確認）。
- 問題 5 問（★2）。

### 担当 C：§4〜§5（partC.tex）、solC.tex（約 30 頁、問題 6 問・★2）
- §4 Euler 標数と HRR の主張：C:prop:chiadd（長完全列、基礎3 定理 7.15、基礎4 定理 6.10）、C:thm:cpncoh（Čech 複体の単項式による完全な計算。CP^1 は基礎3 定理 3.15）、C:thm:HRRstate、C:prop:HRRcpn（∫_{CP^n}e^{kh}(h/(1−e^{−h}))^{n+1} を留数で計算）、Todd 類が「正しい」ことの確認（CP^n で全ての k で一致すること＝ Todd の冪級数の特徴づけ（B:def:td））。
- §5 射影空間・完全交叉と超平面切断による簡約：Koszul 列の完全性（局所正則列）、C:thm:ci（Σ(−1)^{|I|}χ(O(k−d_I)) と Π(1−e^{−d_ih}) の項ごとの一致）、C:thm:bertini、C:thm:reduction（短完全列 0→L(−D)→L→L|_D→0 と添加公式 Td(X)|_D=Td(D)Td(O(D)|_D) から δ_X(L)−δ_X(L(−D))=δ_D(L|_D)、非常に豊富な束で L を動かす）、C:cor:curves（三種の神器1 の RR と照合、ベクトル束の場合も三種の神器1 の定理を引いて）。
- 問題 6 問（★2）。

### 担当 D：§6〜§7（partD.tex）、solD.tex、back.tex（約 26 頁、問題 6 問・★2）
- §6 曲面の Riemann–Roch：交叉形式、D:thm:adjsurf、D:thm:RRsurf（滑らかな曲線 C で 0→O(−C)→O→O_C→0 と曲線の RR、一般の L は L⊗H^m が非常に豊富になる H を使い L=O(C_1−C_2)（C_i は Bertini で滑らか））、D:cor:noether（HRR の右辺を展開して比べる）、D:prop:blowupchi、D:ex:surfaces（CP^2、CP^1×CP^1、K3、3 次曲面、爆発）、応用（多重種数の評価、K3 の χ(O)=2 など）。三種の神器2 の Hodge 指数定理との関係を注意で。
- §7 Grothendieck–Riemann–Roch の入口と統合論文：D:thm:GRR（主張は\tC、射影束 P(E)→X の O(k) での確認を完全に：π_*O(k)=Sym^kE^* と R^iπ_*=0 は CP^{r−1} の計算から（基礎3 の層の順像の初歩の範囲で、必要なら\tC））、HRR が GRR の X→点の場合であること。D:prop:chiy（χ_y 種数の公式、一般の場合は指数定理1 定理 4.8 から、超曲面の Hodge 数の計算例）。最後に統合論文 sec04（全 Euler 標数、対数 de Rham 複体の Euler 標数）・sec10（Riemann–Roch 型の公式、指数予想）への橋渡し（主張は論文の文言どおり、予想なら\tK、1〜2 頁）。
- back.tex：参考文献（Hirzebruch『Topological Methods in Algebraic Geometry』、Bott–Tu 第IV章、Fulton『Intersection Theory』第3・15章、Griffiths–Harris 第3・4章、Hartshorne 付録 A・V 章、Huybrechts 第4・5章、Milnor–Stasheff など。章までで\tQ）、前提の巻の番号一覧（A〜D の分。D の分＋% コメントでよい）、シリーズ全体のまとめと次のシリーズ（一般化幾何、指数定理）への橋渡しの表。
- 問題 6 問（★2）。

## 分量・体裁
- 全体 100〜115 ページ。問題は全体で 22 問、★必須 8 問。全問に途中式つきの解答。図は必要なところだけ（依存の地図、射影束、零点集合と Poincaré 双対、爆発、Hodge ダイヤモンドなど）。
- 各節の冒頭に「この節で使う前の巻の番号」、末尾に「要点」（keybox）、「つまずきやすい点」、「問題」。
- 体裁は ../sanshu02 と同じ（pre_course.tex、pre_sanshu03.tex、probl/soll、\hint、\tC/\tP/\tQ、\emph{第 N 段：…。}、文中の写像の式は `{}` で括る、小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}、定理には\tP か\tC、節は \section{…}\label{X:secN}、Čech は \Cech）。\Delta_\dbar は \Delta_{\dbar} と括弧で書く。
- マクロは pre_sanshu03.tex にあるもの（\PP \ch \Td \cO \CP \Hdol \Bl \tK など）を使い、足りなければ自分のファイル冒頭で \providecommand し integ_notes に書く。
- ビルド：自分専用のディレクトリ wX/ に pre*.tex・front.tex（無ければ空）・自分の part と sol・main_X.tex・build_X.sh をコピーし、**他担当の part・sol は空ファイルにして**ビルドする（他担当の作業途中のファイルでビルドが止まるのを避ける）。他担当の未定義参照は数えない。自分の分はエラー 0・Overfull 0・未定義 0・多重定義 0。メインのディレクトリではコンパイルしない。
- 各担当は計算（Chern 類、Todd 類の係数、二項係数、Euler 標数、Hodge 数、交叉数）を Python（fractions / sympy）で検算し、check_X.py に残す。
