# 担当 D（§7・solD・back）統合メモ

## 進捗（中断したらここから再開）
- [x] brief・前の巻の番号の確認（基礎1 §6.6・§8.4・§8.7・§9.2・§9.4・§9.5・§10.7、基礎4 注意 3.20・§7.4）
- [x] 設計（下の「設計判断」）
- [x] check_D.py（sympy 検算。`python3 -W ignore check_D.py`、約 10 分、37 項目すべて OK、最後に ALL OK）
- [x] §7.1 局所の解析（近平坦な計量、弱解の ε 正則性）
- [x] §7.2 除去可能特異点
- [x] §7.3 パッチ
- [x] §7.4 コンパクト性と量子化（泡）
- [x] §7.5 理想 instanton とコンパクト化、S⁴ の k=1
- [x] §7.6 注意（Yang–Mills 一般・高次元・FU）、第2巻への予告
- [x] 要点・つまずき・問題 5 問（★2）
- [x] solD.tex（5 問、途中式つき）
- [x] back.tex（参考文献、前提の巻の番号（D の分）、【文献】一覧（D の分）、次の巻への橋渡しの表。A〜C の分は `% A〜C:` の印の場所に統合で追記）
- [x] ビルド（wD/、front・他担当の part/sol は空、main_D.tex に \setcounter{section}{6} と \input{back.tex} を加えた）：エラー 0・Overfull 0・Underfull 12・D の未定義参照 0・多重定義 0。27 頁（§7 本文 約 22 頁、解答 約 3 頁、巻末 約 2 頁）。図 3 枚は目視で確認済み。

## ラベル一覧（担当 D）
- 表の固定ラベル（すべて定義済み）：D:sec7、D:thm:removable、D:lem:patch、D:thm:compact、D:thm:quant、D:def:ideal、D:thm:compactif、D:ex:s4。
- 表にない追加ラベル：
  - §7.1：D:ss:local、D:def:nearflat（近平坦な計量の族）、D:lem:rescale（閉多様体の座標球）、D:lem:coer（強圧評価 ‖∇a‖²=‖d*a‖²+2‖d⁺a‖²）、D:prop:epsreg（ε 正則性：近平坦・弱解）、D:lem:gaugebound（ゲージ変換の正則性と評価）、D:cor:local（局所の Coulomb ゲージ）、D:rem:local（§6 との関係）。
  - §7.2：D:ss:removable、D:fig:cyl、D:lem:cyl（円柱への共形写像）、D:lem:csslice（球面上の CS 汎関数）、D:rem:flow（勾配流）、D:lem:iso（S³ の等周不等式）、D:rem:bundle（束の言葉で）、D:rem:ymremovable。
  - §7.3：D:ss:patch。§7.4：D:ss:compact、D:fig:bubble、D:rem:bubbletree、D:rem:s4seq。
  - §7.5：D:ss:ideal、D:rem:metriz、D:fig:s4。§7.6：D:ss:remarks、D:rem:ym、D:rem:highdim、D:rem:fu、D:ss:preview。
  - 式の番号は \tag{D1}〜\tag{D4}（ラベルなし）。
- 問題：pr:D_cyl（★基本）、pr:D_bubble（★標準）、pr:D_inv（標準）、pr:D_strata（標準）、pr:D_dim5（発展）。計 5 問・★2。

## マクロ（partD.tex 冒頭で \providecommand。統合で pre_gauge01.tex へ）
- \Sym（\operatorname{Sym}）、\dist（\operatorname{dist}）、\csn（\operatorname{cs}：S³ 上の CS 汎関数の値 cs(B)=∫CS(B)。\CS は形式の方）、\IM（\mathrm{I}\cM：理想 instanton の空間）、\cE（\mathcal E、エネルギー。pre に既にあるので providecommand は無害）、\cD、\cN（\mathcal N）。
- \mathfrak D（可算な座標球の族）、\mathfrak G（近平坦な計量の族）は amssymb の \mathfrak でマクロ不要。

## 確かめた前の巻の番号（ref テキストで本文を確認）
- 基礎1（course-01-v3-ja.txt）：定理 1.16（ODE の存在・一意性・滑らかな依存）、定理 4.22（Stokes）、系 4.24（閉多様体上の完全形式の積分は 0）、命題 6.11(ii)（(Δα,α)=‖dα‖²+‖δα‖²）、補題 6.16（平坦トーラスの d, δ, Δ）、§6.6 の式 (17)（α∧α=(|α⁺|²−|α⁻|²)vol）、定理 8.10（平行移動）、命題 8.26（平坦接続とホロノミー表現：単連結なら自明）、§9.2 の式 (32) と直後の文（コサイクルから主束を復元）、命題 9.6（局所接続形式の変換則 A_β=g⁻¹A_αg+g⁻¹dg とその逆）、定義 9.12（ゲージ群）、§10.2（Chern–Weil 形式。解答 D_dim5 で自然性に言及）。
- 基礎4（kiso-04-v2-ja.txt）：注意 3.20（ゲージ理論の変形複体の予告）、§7.4（同）。予告の小節 D:ss:preview と back の表でだけ引く。
- 基礎2 は D では引いていない（back の基礎2 の行は A〜C の分の受け皿）。

## 他担当の固定ラベルの使い方（使った仮定を正確に）
- **C:thm:uhlenbeck**：§7.1 の (U) として次の形でだけ使う。「定数 ε_U, C_U があり、B̄ の近傍で滑らかな接続形式 A で ‖F_A‖_{L²(B)}<ε_U（平坦な計量）なら、B̄ 上滑らかな u:B̄→SU(2) で Ã=u·A が d*Ã=0（平坦な d*）、‖Ã‖_{L²_1(B)}≤C_U‖F_A‖_{L²(B)} をみたすものがある」。境界条件 Ã(ν)=0 は使わない。**u が滑らか**であることを仮定（C のメモでは連続法を滑らかなゲージ変換の集合で行うので成り立つはず）。C が u∈L²_2 しか述べない場合は、D:cor:local では補題 D:lem:gaugebound(b) で内部の滑らかさが出るが、定理 D:thm:removable 第 7 段の F_{Ã_m}=u_m⁻¹F u_m に一言補足が要る。
- **C:prop:sob**：(S1) 球 B_r（r∈[½,1]）で ‖f‖_{L⁴}≤C_S‖f‖_{L²_1}、(S2) L²_m(B_r)⊂C^{m−3}(B_r)（L²_2⊂L^p と L^p_1⊂C⁰ の反復）、(S3) Rellich L²_1(B_r)→L²(B_r) とコンパクト、C^∞(B̄_r) の L²_1 での稠密性。
- **C:prop:confnorm**：(S4) 拡大で 1 形式の L⁴ ノルム、2 形式の L² ノルム、‖∇a‖_{L²} が不変。
- **C:thm:epsreg、C:cor:curvbound**：入力としては使わない。D は命題 D:prop:epsreg を差分商で独立に証明した（近平坦な計量の族で一様な定数、L²_1 の弱解）。注意 D:rem:local で「平坦・滑らかな場合は C:thm:epsreg・C:cor:curvbound そのもの」と書いた。弱解の正則性は定理 D:thm:removable 第 7 段で必要（C の a priori 評価の形では足りない）。統合で重複を減らすなら、C 側に「近平坦な計量・弱解でも成り立つ」を足して D の証明を短くするか、D をそのまま残すかを選ぶ。
- **A:def:cs**（dCS(A)=tr(F∧F)）、**A:prop:csgauge**（CS(g·A)−CS(A)=⅓tr((g⁻¹dg)³)+完全形式）、**A:thm:degree**（(1/24π²)∫_{S³}tr((g⁻¹dg)³)=±deg g）：補題 D:lem:csslice(b) で「cs のゲージによる変化は 8π²Z」の形でだけ使う（符号によらない）。
- **A:thm:cw**：c_2=(1/8π²)∫tr(F∧F) が整数（極限束・泡の c_2）。**A:thm:clutch**：D:def:ideal の注意（P を固定した ℳ_j と同じ）と注意 D:rem:s4seq（S⁴ で c_2=0 の束は自明）。D:thm:compact は束が n によってよい形で述べ、A:thm:clutch に依存しないようにした。**A:prop:stab**：予告でだけ。A:sec1・A:sec2 は参照のみ。
- **B:prop:conf**：ASD と |F|²dvol が共形不変（共形な微分同相による引き戻し：拡大、円柱への写像 Φ、反転 y↦y⁻¹ に使う）。**B:thm:energy**：ASD なら ℰ=8π²k、k≥0。
- **B:def:bpst・B:thm:bpst**：5 径数族 A_{a,λ} と S⁴ への延長。S⁴=ℝ⁴∪{∞} の第 2 の座標を **y=x⁻¹（四元数の逆元、向きを保つ）** として書いた（定理 D:thm:quant(b) の延長、例 D:ex:s4、解答 D_bubble(d)）。B が x/|x|² や x̄/|x|² を使っている場合は、向きの注意（反転・共役はそれぞれ向きを逆にする。check [4b][4d][4e]）を合わせること。
- **B:thm:adhm**：\tC の部分（S⁴ の k=1 の ASD 接続は 5 径数族で尽きる）を例 D:ex:s4(1) で使う。B:sec3・B:sec4 は参照のみ。

## 検算（check_D.py）で確かめたこと
- 標準 instanton：ASD、|F|²=48λ⁴/(λ²+|x|²)⁴、ASD で tr(F∧F)=|F|²dvol（brief の規約）、E(r)=8π²r⁴(r²+3λ²)/(r²+λ²)³、小さい r で ~24π²r⁴/λ⁴、vol(S⁴)=8π²/3、問 D_cyl(c) の極限 1/(e⁴−e⁻⁴) と指数 α≈2.01。
- ∫_{S_r}CS(A)=E(r)（外向き法線を先にする向きでの Stokes の符号の確認）。
- 特異ゲージ h·A=−λ²/(λ²+|x|²)dg g⁻¹、|dg g⁻¹|=√6/|x|、ASD。
- 反転：λ²+|y⁻¹−a|² の恒等式、Jacobi 行列式 |y|⁻⁸>0、密度の変換 (a',λ')、共役と y/|y|² は向きを逆にする。
- Cayley 写像 Φ：1−|Φ|²=4λ/D、逆写像 λ=(1−|w|²)/((1−w5)²+|w'|²)、**a=2w'/((1−w5)²+|w'|²)**、Φ∘逆＝恒等（数値 20 点）、境界での振る舞い。
- 円柱：x=e^sθ の Jacobi 行列式 e^{4s}>0、計量 e^{2s}(ds²+g_{S³})、|F|²dvol 不変、½>1/e・3/2<e。
- 等周の定数 tan(r/2)、tan(3π/8)=1+√2。指数的減衰の反復、強圧評価の定数（1/(1−√2/4)<2、√2/(1−√2/4)<3）。
- 層の次元、5 次元の例のエネルギー。
- **符号の注意（統合で A と照合）**：純ゲージ a=g⁻¹dg では CS(a)=−⅓tr(a³)。g=x/|x|（S³ は境界の向き）で ⅓∫_{S³}tr((g⁻¹dg)³)=−8π²、∫CS(g⁻¹dg)=+8π²=E(∞)。したがってこの規約では、x/|x| の写像度を +1 とすると (1/24π²)∫tr((g⁻¹dg)³)=−deg g。A:thm:degree の符号を決める際の参考に（D はこの符号を使わない）。

## 設計判断
- **局所の解析は D で証明し直した**（命題 D:prop:epsreg）。理由：(i) 閉多様体の小さい球は拡大すると「平坦に近い」計量しか持たず、集中点の個数の評価と泡の解析には、近平坦な計量の族で一様な閾値・定数が要る、(ii) 除去可能特異点の最後で、構成した L²_1 の弱解の正則性が要る。証明は補題 D:lem:coer（‖∇a‖²=‖d*a‖²+2‖d⁺a‖²、基礎1 補題 6.16・命題 6.11 でトーラスに埋めて）と差分商、非線形項の吸収。C の (U) と Sobolev の事実だけを使う。
- **除去可能特異点**（DK 第 4 章の方針）：円柱 ℝ×S³ への共形写像（補題 D:lem:cyl。ASD＝CS の勾配流は注意として）、エネルギー＝球面の cs の差（補題 D:lem:csslice）、S³ の等周不等式（補題 D:lem:iso：極座標ゲージを 2 極から作り、貼り合わせ関数の対数で一つにする。dist(cs,8π²Z)≤Cη²）、ε 正則性による各点評価から E(r)≤C(E(er)−E(r/e))、したがって E(r)≤Cr^α、時間方向のゲージで B(s) が一様収束、極限を消すゲージを正規化した列の極限として作る（C¹ でしか収束しないので、滑らかな補間 W を作る）、|A₂|≤C|x|^{−1+α/2}、原点を越える弱微分、軟化 → (U) → 弱極限で Coulomb な L²_1 の弱解 → D:prop:epsreg。平坦な計量だけでなく、近平坦な計量（したがって任意の滑らかな計量）で証明した。
- **束の自明性**：S³ 上の SU(2) 束の自明性（ホモトピー論）は注意で触れるだけで、本文では使わない。コンパクト性の証明では、極限の束が球面上で自明であることを、パッチの補題の同型と元の束が球の上で自明であることから出した。
- **量子化は位相的に証明**（定理 D:thm:compact の第 5 段＝定理 D:thm:quant(a)）：球面上の二つの自明化の差の写像度で cs が 8π²Z ずれること。泡（D:thm:quant(b)）は別に、尺度の選び方 Q_n(λ_n)=ε/2、中心 z_n→0、拡大列の局所収束、反転で S⁴ に延長、の順に完全に証明。泡の木は注意だけ。
- **コンパクト性定理は束が n によってよい形**で述べ、収束は「集中点を避けた各コンパクト集合の近傍での同型」で述べた（大域的な同型の列は作らない。理想 instanton の位相もこの形で定義）。
- **Uhlenbeck の位相**：基本近傍で定義し、基底であることと点列収束の特徴づけを本文で確かめた。定理 D:thm:compactif は点列コンパクト性と極限の一意性（\tP）。距離づけ可能性は DK 第 4 章\tQ を認めるとして注意に置いた（これでコンパクト Hausdorff）。
- **S⁴ の k=1**：密度が (a,λ) を決めることで単射、B:thm:adhm（\tC）で全射。泡と無限遠の泡は定理 D:thm:compactif の一意性で極限を同定（問 D_bubble では特異ゲージで直接確かめる）。Cayley 写像 Φ で ℳ̄₁≅B̄⁵（点列の収束を保つ全単射）。
- **FU について**：FU の章番号は確信がないので\tQ。「FU は除去可能特異点とコンパクト性を Uhlenbeck の論文を引いて述べ、重心は横断性と Taubes の構成による端の記述」とだけ書いた。
- **第 2 巻への予告**（1 頁）：変形複体（基礎4 注意 3.20・§7.4）、次元公式 [AHS]、可約接続、横断性、Taubes の構成、対角化定理の筋書き（負定値、可約接続＝e²=−1 の類の組、錐の近傍、コボルディズムと符号数、格子の議論）。

## 引用（\tC）にしたものと出典
- ホモトピックな貼り合わせ写像は同型な束を与える（S³ 上の SU(2) 束の自明性）：ホモトピー論の初歩。注意 D:rem:bundle（言及のみ）。
- Yang–Mills 一般の除去可能特異点：Uhlenbeck [U1]（Comm. Math. Phys. 83 (1982) 11–29）。注意 D:rem:ymremovable、D:rem:ym。
- Yang–Mills 一般のコンパクト性：[U1][U2]（同 31–42）、Wehrheim [We]（章は\tQ）。
- Uhlenbeck の位相の距離づけ可能性：DK 第 4 章\tQ。注意 D:rem:metriz。
- 高次元：Tian [Ti]（Ann. of Math. 151 (2000) 193–268）。注意 D:rem:highdim。
- 第 2 巻の内容：[AHS]（Proc. Roy. Soc. London A 362 (1978) 425–461）、[Ta]（J. Differential Geom. 17 (1982) 139–170）、[Do]（J. Differential Geom. 18 (1983) 279–315）、DK 第 4・7・8 章\tQ、FU。
- back の文献の書誌事項は確信のあるものだけを書いた（DK 1990、FU 1984/1991、Lawson CBMS 58 1985、Atiyah Lezioni Fermiane 1979、Wehrheim EMS 2004、ADHM・BPST・Gilbarg–Trudinger）。章番号はすべて\tQ。

## front への申し送り
- ★問題：D_cyl（★基本、§7）、D_bubble（★標準、§7）。
- 「この巻で証明する範囲」に入れてほしい D の項目：近平坦な計量・弱解の ε 正則性（完全）、除去可能特異点（ASD、任意の滑らかな計量で完全。Yang–Mills 一般は\tC）、パッチの補題（完全）、Uhlenbeck のコンパクト性と量子化・泡（完全）、Uhlenbeck のコンパクト化の点列コンパクト性と極限の一意性（完全。距離づけ可能性は\tC）、S⁴ の k=1 で ℳ̄₁≅B̄⁵（B:thm:adhm の\tC の部分を使う）。第 2 巻に送るもの：変形複体・次元公式・横断性・Taubes・対角化定理。
- DK・FU との対応（短く）：§7 は DK 第 2 章 §2.3・第 4 章 §4.4 に対応（\tQ）。

## 統合で知っておくべきこと・未解決
1. 命題 D:prop:epsreg は C:thm:epsreg と内容が重なる（D の方が一般：近平坦・弱解）。どちらを残すかは統合で判断（D の議論は C の内部の証明に依存しない）。
2. (U) の u が B̄ 上滑らかであることを仮定（上記）。
3. B:thm:bpst の S⁴ の第 2 座標が y=x⁻¹ であることを前提にした書き方（上記）。
4. 頁数は目標 24 頁に対し 27 頁（§7 本文 22 頁）。削るなら注意 D:rem:bubbletree・D:rem:s4seq・小節 D:ss:remarks を短くできる。
5. back.tex の文献・前提番号・【文献】一覧は D の分だけで、A〜C の分は `% A〜C:` の印の場所に統合で追記する。
6. wD/main_D.tex では \setcounter{section}{6} で §7 として番号づけた（統合の main.tex では不要）。
