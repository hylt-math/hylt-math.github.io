# 教材「三種の神器 第2巻　Kähler 多様体と Kodaira の定理」執筆指示書（構成案）

## 位置づけと読者
- シリーズ「教材：複素幾何：三種の神器」（全3巻）の第2巻。1 Riemann 面と Riemann–Roch（../sanshu01、前提 基礎1〜3）→ **2 Kähler 多様体と Kodaira の定理（前提 基礎1〜4）** → 3 特性類と Hirzebruch–Riemann–Roch。統合論文（../../2026-11-22/paper_cond_ja/）の「三種の神器」のうち Serre（型）の消滅と Kodaira の埋め込み、および Hodge 理論（sec02.tex §「古典の三種の神器」の表、sec09.tex §「古典の Kodaira の埋め込み定理：どこで何を使うか」）。
- 読者は森（元博士課程）。**本文の主張はすべて完全な形で証明する**（../PLAN_v3.md 追記 2026-12-06）。証明しないのは「引用してよい範囲」のものだけで、\tC と出典（書名と章）を付ける。
- 前提の巻の本文テキスト：/home/claude/ref/*.txt（course-01-v3-ja＝基礎1、kiso-02-v2-ja＝基礎2、kiso-03-v2-ja＝基礎3、kiso-04-v2-ja＝基礎4、shisu-01-v1-1-ja＝指数定理1）。第1巻の原稿は ../sanshu01/（partA〜D.tex。ラベルは A:/B:/C:/D: だが別の巻なので \ref はできない。「三種の神器1 定理 5.3」のように番号で引く：番号は ../sanshu01/build/sanshu01.aux か PDF で確かめる）。**引く番号は必ず確かめる**（基礎の番号に合わせることを森が望んでいる）。
- 基礎4 §7.1 は Kähler 恒等式（定理 7.1）と Hodge 分解（定理 7.2）を\tC で述べ「三種の神器2 で証明」と約束している。この巻で完全に証明する。指数定理1 §3.8（Kähler と spin^c）とは重ならないが、必要なら番号で引いてよい（前提にはしない）。

## 前の巻の約束（ref テキストで文脈を確かめてから果たす）
- 基礎4：定理 7.1（Kähler 恒等式、符号は [Λ,∂̄]=−i∂^*、[Λ,∂]=i∂̄^*、Δ_d=2Δ_∂̄=2Δ_∂。基礎2 注意 7.12・命題 7.11（正規座標）に帰着する証明が予告されている）、定理 7.2（Hodge 分解、h^{p,q}=h^{q,p}=h^{n−p,n−q}）、「CP^n で h^{p,p}=1、ほか 0」、強 Lefschetz、Bochner–Kodaira–Nakano の恒等式、Kodaira の消滅 H^q(K⊗L)=0。§7.1 末の Frölicher の退化（基礎3 §7.5 の予告）。
- 基礎2：§6 の正の直線束（定義 6.12、系 6.15 射影多様体の O(1) は正、命題 6.16）→ Kodaira の消滅・埋め込み；「トーラスは Riemann 条件のときに限り射影的（アーベル多様体）」（基礎2 3416 行付近。→ D）；h^{p,q}(CP^n)；強 Lefschetz（基礎2 3772 行付近）；Hörmander の L^2 評価の記法（2980 行付近。触れるだけでよい）。
- 基礎3：Lefschetz の (1,1) 定理（基礎3 で引用扱い。→ B で証明）；Frölicher（→ B）；c_1 の像の条件（基礎3 (26) 付近）。
- 基礎1：Hodge 理論（Kähler での Δ_d）の続き（9563 行付近の表）。
- 三種の神器1：曲線の場合（deg L>0 ⟺ 正、deg≥2g+1 で埋め込み）はこの巻の一般論の 1 次元版として対照する。

## 引用してよい範囲（これ以外は証明する）
- 基礎1〜4 と三種の神器1 の主張（番号を引く）。とくに 基礎4 定理 6.2・系 6.4・定理 6.7（Hodge の定理）・系 6.8・定理 6.10（Serre 双対）、基礎2 命題 7.11（Kähler 正規座標）・定理 7.14（Levi‑Civita = Chern）・定理 6.2（Chern 接続）・命題 6.4・定義 6.12・系 6.15・命題 6.16、基礎3 の指数完全列と c_1（定理 6.2 付近）、Dolbeault の定理 5.10。番号はすべて ref で確認すること。
- 有限次元の線形代数・表現論（sl_2 の有限次元表現の分類は**証明する**：短いので A が §2 で証明する）。
- Chow の定理（射影空間の解析的部分集合は代数的）、Lefschetz 超平面定理のホモトピー版、一般の Bertini、Kähler 多様体の分類的な結果（Kodaira の分類など）は\tC（言及だけ）。
- 位相：Poincaré 双対・de Rham の定理（基礎1・3・4 の番号で）。

## 規約（全担当共通。A が front の規約表に書く。符号は基礎2・基礎4 に合わせる）
- X は n 次元コンパクト複素多様体、Hermite 計量 g、基本形式 ω = i g_{j\bar k} dz^j∧dz̄^k（基礎2 §1.3・§7。C^n の標準計量で ω = Σ dx^j∧dy^j = (i/2)Σ dz^j∧dz̄^j）。Kähler ⟺ dω=0（基礎2 定義 7.1）。
- L := ω∧、Λ := L^*（各点の随伴）、H := Σ_k (k−n) Π_k（k 次の部分への射影 Π_k）。[L,Λ]=H、[H,L]=2L、[H,Λ]=−2Λ（A が符号を確定し A:prop:sl2 とする）。
- \cA^{p,q}(X,E)：滑らかな (p,q) 形式（基礎3・4 の記号に合わせる。A が ref で確かめて決める）。Hodge 星 \star（基礎1・4 の規約）。形式的随伴 ∂^*、∂̄^*。Δ_d、Δ_∂、Δ_∂̄（いずれも D D^*+D^* D）。\cH^{p,q}：Δ_∂̄ 調和形式。h^{p,q}=dim H^{p,q}_∂̄(X)=dim H^q(X,Ω^p)。
- Kähler 恒等式の符号：[Λ,∂̄]=−i∂^*、[Λ,∂]=i∂̄^*（基礎4 定理 7.1 と同じ）。
- 正則 Hermite ベクトル束 (E,h)、Chern 接続 ∇=∇^{1,0}+∂̄_E、曲率 F_E（基礎2 定理 6.2・命題 6.4 の規約）。直線束 L が正 ⟺ iF_L が正の (1,1) 形式（基礎2 定義 6.12。c_1(L) の代表 (i/2π)F_L との関係も基礎2 に合わせる）。
- 爆発 \Bl_x X、例外因子 E（D 担当）。

## 主定理と固定ラベル（4 担当は並行に書く。他担当のラベルはこの表の名前で \ref してよい（主張は表の範囲で）。表にないものは `% REF` コメントつきで文章で）
| ラベル | 担当 | 主張 |
|---|---|---|
| A:sec1 / A:sec2 | A | §1 主題と地図 / §2 Kähler 多様体の線形代数 |
| A:prop:sl2 | A | 各点で [L,Λ]=H、[H,L]=2L、[H,Λ]=−2Λ（Λ^•V^* 上） |
| A:thm:sl2rep | A | sl_2 の有限次元表現の分類と、それから出る事実（H の固有値 k−n、L^k:Λ^{n−k}→Λ^{n+k} が同型、原始的分解） |
| A:thm:lefdec | A | 各点の Lefschetz 分解 Λ^k=⊕ L^r P^{k−2r}、原始的な形式 P^k=Ker Λ∩Λ^k（k≤n）、(p,q) 型と両立 |
| A:prop:starprim | A | 原始的な (p,q) 形式 α（p+q=k）について \star L^r α = (−1)^{k(k+1)/2} i^{p−q} (r!/(n−k−r)!) L^{n−k−r} α（符号・係数は A が確定する。Weil の公式） |
| A:prop:HRpt | A | 各点の Hodge–Riemann：原始的な (p,q) 形式 α≠0 に対し i^{p−q}(−1)^{k(k−1)/2} α∧ᾱ∧ω^{n−k} は正の体積形式の正数倍 |
| A:ex:cn / A:ex:fs | A | C^n、トーラス、CP^n（Fubini–Study）、射影多様体（部分多様体への制限）、積、が Kähler |
| B:sec3 / B:sec4 | B | §3 Kähler 恒等式 / §4 Hodge 分解とその帰結 |
| B:thm:kid | B | Kähler 恒等式 [Λ,∂̄]=−i∂^*、[Λ,∂]=i∂̄^*、[L,∂̄^*]=…（4 つ） |
| B:cor:lap | B | Δ_d=2Δ_∂=2Δ_∂̄、Δ は L・Λ・型の射影と可換 |
| B:thm:BKN | B | 正則 Hermite 束 (E,h) の Nakano の恒等式：Δ_∂̄_E − Δ_{∇^{1,0}} = [iF_E, Λ]（Kähler、E 係数）、および E 係数の Kähler 恒等式 [Λ,∂̄_E]=−i(∇^{1,0})^* |
| B:thm:hodgedec | B | Hodge 分解 H^k(X,C)=⊕_{p+q=k}H^{p,q}、\overline{H^{p,q}}=H^{q,p}（基礎4 定理 7.2 の完全な証明） |
| B:cor:hsym | B | h^{p,q}=h^{q,p}=h^{n−p,n−q}、b_k=Σh^{p,q}、奇数次の Betti 数は偶数、正則形式は閉 |
| B:lem:ddbar | B | ∂∂̄ 補題 |
| B:cor:frolicher | B | Frölicher のスペクトル系列は E_1 で退化（基礎3 §7.5 の予告）、または同値な次元の等式 |
| B:ex:hodgepn | B | CP^n の Hodge 数（h^{p,p}=1、ほか 0）、トーラスの Hodge 数、曲線（三種の神器1 との照合） |
| B:thm:lef11 | B | Lefschetz の (1,1) 定理：H^2(X,Z) の類が c_1 で表される ⟺ 像が H^{1,1} に入る |
| C:sec5 / C:sec6 | C | §5 強 Lefschetz と Hodge–Riemann / §6 消滅定理 |
| C:thm:hardlef | C | 強 Lefschetz：L^k:H^{n−k}(X,R)→H^{n+k}(X,R) は同型、原始コホモロジーの分解 |
| C:thm:HR | C | Hodge–Riemann の双線形関係（コホモロジー版） |
| C:cor:index | C | 曲面の Hodge 指数定理（交叉形式の符号 (2h^{2,0}+1, h^{1,1}−1)）、符号数 σ=Σ(−1)^p h^{p,q} の曲面の場合 |
| C:thm:KAN | C | Kodaira–Akizuki–Nakano：L 正なら H^q(X,Ω^p⊗L)=0（p+q>n）、H^q(X,Ω^p⊗L^{-1})=0（p+q<n） |
| C:cor:kodaira | C | Kodaira の消滅 H^q(X,K_X⊗L)=0（q>0） |
| C:thm:nakano | C | Nakano 正の束 E について H^q(X,K_X⊗E)=0（q>0）、Griffiths 正と Nakano 正の定義と関係（直線束とのテンソルでの扱い） |
| C:thm:serrevan | C | Serre 型の消滅：L 正、E 任意の正則ベクトル束なら、m≥m_0 で H^q(X,E⊗L^m)=0（q>0） |
| C:thm:lefhyp | C | Lefschetz の超平面定理（コホモロジー版、Kodaira–Nakano から）：Y∈|L| 滑らかな因子、L 正なら H^k(X,C)→H^k(Y,C) は k<n−1 で同型、k=n−1 で単射 |
| D:sec7 | D | §7 爆発と Kodaira の埋め込み定理 |
| D:def:blowup | D | 1 点（有限個の点）の爆発 \Bl_x X、例外因子 E≅CP^{n−1} |
| D:prop:blowup | D | K_{\tilde X}=π^*K_X⊗O((n−1)E)、O(E)|_E=O_{CP^{n−1}}(−1)、π_* の切断の対応（Hartogs：基礎2 §2.4） |
| D:lem:pos | D | L 正なら m≫0 で \tilde X 上の π^*L^m⊗O(−kE)（k=1,2）が正の計量をもつ（局所的な構成を完全に） |
| D:thm:embed | D | Kodaira の埋め込み定理：正の直線束 L があれば m≫0 で φ_{L^m}:X→CP^N は埋め込み（X は射影的） |
| D:cor:hodge | D | Hodge 多様体（[ω] が有理類の Kähler）は射影的；曲線はすべて射影的（三種の神器1 と照合） |
| D:thm:abelian | D | 複素トーラス C^n/Λ が射影的 ⟺ Riemann 条件（正定値 Hermite 形式で虚部が Λ 上整数値）をみたす |

## 構成（全7節）と担当
4 担当は**並行に**書く。上の表のラベル名と規約を守り、他担当の結果は表の主張の範囲でだけ使う。各担当は integ_notes_X.md に、自分のラベル一覧、確かめた前の巻の番号、設計判断、他担当の主張の使い方を書く。

### 担当 A：front.tex、§1〜§2（partA.tex）、solA.tex（約 26 頁、問題 5 問・★2）
- front.tex：../sanshu01/front.tex と同じ体裁（表紙「教材：複素幾何：三種の神器」「第 2 巻」「Kähler 多様体と Kodaira の定理」「全 7 節／全問に途中式つきの解答」「執筆：Claude ／ 企画：森」「2026 年 12 月 19 日（v1）」と注意の枠）。「この巻で分かるようになること」（5 項目）、「前提と読み方」（使う前の巻の番号の一覧、最短で読むなら、★問題の一覧（仮でよい）、4 つのタグ）、全 7 節の地図、目次、規約の表（上の規約。とくに ω・L・Λ・Kähler 恒等式の符号）。
- §1 主題と地図：曲線（三種の神器1）で Hodge 分解・Serre 双対・消滅（deg>2g−2 で h^1=0）・埋め込み（deg≥2g+1）がどう見えたかから始め、高次元で何が難しくなるか（Kähler 条件の役割、Hopf 曲面（基礎2 例 7.5）は Kähler でない）。主定理（B:thm:hodgedec、C:thm:hardlef、C:thm:KAN、C:thm:serrevan、D:thm:embed）の主張、統合論文 sec02.tex の表（仮定が証明のどこで効くか）と sec09.tex の要点、証明の地図（依存の図 1 枚）。
- §2 Kähler 多様体の線形代数：Hermite ベクトル空間の (p,q) 形式、L・Λ・H と sl_2 関係（A:prop:sl2 を基底での計算で完全に）、sl_2 の有限次元表現の分類（A:thm:sl2rep、完全に）、各点の Lefschetz 分解（A:thm:lefdec）、Hodge 星と原始形式（A:prop:starprim：Weil の公式、少なくとも使う形を完全に）、各点の Hodge–Riemann（A:prop:HRpt）。Kähler 多様体の例（A:ex:cn・A:ex:fs、基礎2 §7 を引く）と Kähler 条件の正規座標（基礎2 命題 7.11）の復習。
- 問題 5 問（★2）。

### 担当 B：§3〜§4（partB.tex）、solB.tex（約 28 頁、問題 6 問・★2）
- §3 Kähler 恒等式：C^n の標準計量で 1 階の作用素の交換関係として計算し（e_j=dz^j∧ と その随伴、∂_j など）、基礎2 命題 7.11 の正規座標で一般の Kähler に帰着（各点で係数の 1 階微分が消えるので、1 階の作用素の恒等式は平坦の場合から従う、という論法を細部まで）。B:thm:kid、B:cor:lap。正則 Hermite 束係数の Kähler 恒等式と Nakano の恒等式 B:thm:BKN（Chern 接続、局所正則枠の正規化 h=1+O(|z|^2) をとって証明）。
- §4 Hodge 分解とその帰結：B:thm:hodgedec（基礎4 系 6.4・定理 6.7 と B:cor:lap）、B:cor:hsym、正則形式は閉、B:lem:ddbar、B:cor:frolicher（基礎3 §7.5 の記号で）、Hodge ダイヤモンド（B:ex:hodgepn：CP^n、トーラス、曲線、超曲面は余裕があれば）、B:thm:lef11（指数完全列（基礎3）と Hodge 分解、Dolbeault 同型の両立を完全に）。Hopf 曲面の非 Kähler の再確認、ベクトル束係数の Hodge 同型 H^q(X,Ω^p⊗E)≅\cH^{p,q}(E)（基礎4 定理 6.7）。
- 問題 6 問（★2）。

### 担当 C：§5〜§6（partC.tex）、solC.tex（約 28 頁、問題 6 問・★2）
- §5 強 Lefschetz と Hodge–Riemann：調和形式は L・Λ と両立（B:cor:lap を使う）ので A:thm:sl2rep の表現論が調和形式の空間に乗る → C:thm:hardlef。原始コホモロジー、C:thm:HR（A:prop:HRpt と調和代表から）、C:cor:index（曲面の交叉形式の符号、σ の Hodge 数による式）。非 Kähler の反例（Kodaira–Thurston 多様体などは\tC で言及）。
- §6 消滅定理：正の直線束（基礎2 定義 6.12）と例（O(1)、系 6.15、L が正なら L|_Y も正、積）。B:thm:BKN から曲率項 ⟨[iF,Λ]u,u⟩ の計算（各点で iF と ω を同時対角化して固有値で書く。p+q>n の正値性を完全に）、C:thm:KAN、C:cor:kodaira、C:thm:nakano（Griffiths/Nakano 正の定義、E⊗L^m の曲率が m≫0 で Nakano 正になること）、C:thm:serrevan（E⊗K^{-1}⊗L^m に Nakano を適用）、C:thm:lefhyp（Kodaira–Nakano と Y の上の層の完全列 0→Ω^p_X⊗L^{-1}→Ω^p_X→Ω^p_X|_Y→0、0→Ω^{p−1}_Y⊗L^{-1}|_Y→Ω^p_X|_Y→Ω^p_Y→0 と Hodge 分解から）。曲線の場合（三種の神器1：deg L>2g−2 ⟹ h^1=0）との照合。
- 問題 6 問（★2）。

### 担当 D：§7（partD.tex）、solD.tex、back.tex（約 24 頁、問題 5 問・★2）
- §7 爆発と Kodaira の埋め込み定理：線形系の写像 φ_L、基点、点と接ベクトルの分離の言い換え（制限写像 H^0(X,L)→L_x⊕L_y、H^0(L)→L_x⊗(O/m_x^2) の全射性）。1 点（2 点）の爆発（D:def:blowup：局所座標で構成、Hausdorff・コンパクト、例外因子）、D:prop:blowup（K の公式、O(E)|_E、切断の対応は基礎2 §2.4 の Hartogs）、D:lem:pos（Fubini–Study 型の計量を E の近傍で貼る）、全射性を \tilde X 上の C:cor:kodaira（K_{\tilde X}^{-1}⊗π^*L^m⊗O(−kE) が正）で示し、D:thm:embed を完全に（単射・はめ込み・コンパクト性から埋め込み、m を一様にとるコンパクト性の議論も）。D:cor:hodge（有理 Kähler 類 → 正の直線束：B:thm:lef11 を使う）。D:thm:abelian（Riemann 条件：Appell–Humbert までは要らない。トーラス上の正の直線束 ⟺ 正定値 Hermite 形式で虚部が整数値、を完全に；テータ関数（基礎2 命題 5.21）の一般化は必要な範囲で）。最後に統合論文 sec09.tex の「古典の Kodaira の埋め込み定理：どこで何を使うか」と sec02.tex の表への橋渡し（主張は論文の文言どおり、予想なら\tK、1 頁以内）。
- back.tex：参考文献（Griffiths–Harris 第0・1章、Huybrechts『Complex Geometry』第3・5章、Voisin『Hodge Theory and Complex Algebraic Geometry I』、Wells、Demailly『Complex Analytic and Differential Geometry』、Kodaira『Complex Manifolds and Deformation of Complex Structures』など。章までで\tQ）、前提の巻の番号一覧（A〜D の分を合わせる。統合で直すので D の分＋% コメントでよい）、次の巻（三種の神器3）・指数定理1 への橋渡しの表。
- 問題 5 問（★2）。

## 分量・体裁
- 全体 100〜115 ページ。問題は全体で 22 問、★必須 8 問。全問に途中式つきの解答（solX.tex）。図は必要なところだけ（依存の地図、Hodge ダイヤモンド、爆発の図、sl_2 の重みの図など）。
- 各節の冒頭に「この節で使う前の巻の番号」、末尾に「要点」（keybox）、「つまずきやすい点」、「問題」。
- 体裁は ../sanshu01 と同じ：pre_course.tex、pre_sanshu02.tex、probl/soll（\begin{probl}{★基本}{A_key} … ）、\hint、\tC/\tP/\tQ、手順の見出しは \emph{第 N 段：…。}、文中の写像の式 ${f:X\to Y}$ は `{}` で括る、問題の小問は (a)(b)(c)、問題・解答の見出しは §\ref*{…}。定理には\tP か\tC。節は \section{…}\label{X:secN}。Čech は \Cech（Č は欠字になる）。
- マクロは pre_sanshu02.tex にあるもの（\cA \cH \Lef \Lam \Prim \Bl \Hdol \dbar \dd \Pic \CP \Ker \tK など）を使い、足りなければ自分のファイルの冒頭で \providecommand し integ_notes に書く。
- ビルド：自分専用のディレクトリ wX/ に全 .tex と build_X.sh をコピーし、無い他担当のファイルは空ファイルにしてビルド（他担当の未定義参照は数えない。自分のラベルの未定義・多重定義 0、エラー 0、Overfull 0）。メインのディレクトリではコンパイルしない。最終のビルドは統合（Claude）が main.tex で行う。
- 各担当は計算（係数、符号、次元、Hodge 数、sl_2 の重み、交叉形式の符号など）を Python（fractions / sympy）で検算し、check_X.py に残す。とくに Kähler 恒等式・Weil の公式・Hodge–Riemann の符号は C^n（n=2,3）で具体的な形式に対して記号計算で確かめること。
