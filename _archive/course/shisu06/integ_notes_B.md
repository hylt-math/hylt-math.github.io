# 指数定理 第6巻 担当 B（§3 APS 境界問題の Fredholm 性）統合メモ

## 進捗
- §3 は完成：partB.tex（§3.1〜§3.7、つまずきやすい点、問題 5 問）、solB.tex（全問の解答）、check_B.py（numpy のみ、ALL OK）。
- ビルド：`./build_B.sh`（main_B.tex、出力 build_B/B.pdf）。errors 0 / Overfull 0 / 未定義参照 0、48 頁（A 単独 30 頁 → B は約 18 頁、解答込み）。
- 図 B:fig:double（二重の模式図＋切り落とし関数のグラフ）を pdftoppm -r 150 で確認済み（PDF 32 頁目）。
- front.tex・partA.tex・solA.tex は触っていない。

## 確認した前巻の番号（/home/claude/ref/*.txt で grep 済み）
- 基礎4：定理 2.11（トーラスの Rellich）、定理 2.14(1)〜(6)（(2) ∇ ノルムとの同値、(3) 埋め込み s>k+n/2 ⊂ C^k と ∩H^s=Γ、(4) Rellich、(5) 双対、(6) 微分作用素の有界性）、定理 4.14（楕円評価）、定理 4.15（楕円正則性：u∈H^t、Pu∈H^s ⇒ u∈H^{s+k}、弱い意味）、定義 5.1、補題 5.2（像は閉、Coker≅Ker T*）、補題 5.6、定理 5.7（Atkinson）、定理 5.8(a)(b)(c)、系 5.9、定理 5.13（閉多様体上の Fredholm 性、核は滑らか、Im=(Ker P*)^⊥）、§5.1 の (F1)〜(F4)（F2 有界全単射の逆は有界、F3 コンパクト作用素、F4 Riesz）、付録 補題 A.8(1)(2)、定理 A.12（コンパクト自己随伴のスペクトル定理）、定理 A.13、補題 A.15（du Bois-Reymond）。基礎4 は局所正則性を【文献】扱いで使わないので、B は二重 M で閉多様体の結果に帰着させた。
- 指数定理1 定義 3.15（Clifford 加群：c(v)²=−|v|²、c*=−c、奇）。

## ラベル一覧（正確な主張）
- B:def:cond：Π∈{P_{≥0},P_{>0}}、Λ_Π=[0,∞) / (0,∞)。H¹_Π={f∈H¹(E^+):Π(f|_Y)=0}、H¹_{Π*}={g∈H¹(E^-):(1−Π)(σ^{-1}g|_Y)=0}。D^+_Π、D^-_{Π*}。APS の随伴条件は P_{<0}(σ^{-1}g|_Y)=0（記号 H¹_{APS*}、D^-_{APS*}）。(P_{>0})* 条件は P_{≤0}(σ^{-1}g|_Y)=0。
- B:rem:op：E^op（次数を逆に）。σ^op=σ|_{E^-}、A^op(σh)=−σAh、固有値 −λ_j、固有切断 σφ_j。H¹_{Π*}(E^-)=H¹_{Π^op}(E^op) で Π^op は P_{≥0}↔P^op_{>0}、P_{>0}↔P^op_{≥0}。対合的。
- B:lem:ode：K^{λ,b}w(u)=∫_b^u e^{−λ(u−s)}w ds。(b)「b=0, λ≥0」または「b=1, λ≤0」で ||K||≤min(1,1/|λ|)、sup≤||w||、⟨λ⟩||K||≤√2||w||、||(Kw)'||≤2||w||。
- B:prop:model：区間 [0,1] に切った模型の逆 Q_Π（λ_j∈Λ_Π なら b=0、それ以外 b=1）。(a) 𝒩_1≤6||g||²、(b) AC^k→AC^{k+1}、(c) φQ_Πg∈H¹_Π（φ(0)=1）、D^+(φQ_Πg)=φg+φ'σQ_Πg、(d) 一意性。
- B:thm:fred：(a) D^+_Π は Fredholm、(b) ||f||_{H¹}≤C(||D^+f||+||f||)（f∈H¹_Π）、(c) ind D^+_{P>0}=ind D^+_{P≥0}+h、(d) D^-_{Π*} も (a)(b)。
- B:prop:deform：(a) 0 階の摂動で指数不変、(b) 内部（台が X° のコンパクト集合）の 1 階の楕円型を保つ連続族で指数不変。A を動かすことは扱わない（§5〜§7 へ）。
- B:thm:reg：(a) f∈H¹_Π、D^+f∈H^k ⇒ f∈H^{k+1}、||f||_{H^{k+1}}≤C_k(||D^+f||_{H^k}+||f||)。(b) D^+f が境界まで滑らかなら f も。Ker D^+_Π の元は襟の上で Σ_{λ_j∉Λ_Π} c_j e^{−λ_j u}φ_j（A:thm:main(a) の後半）。(c) D^-_{Π*} も同様、核は襟で σΣ_{λ_j∈Λ_Π} c_j e^{λ_j u}φ_j。
- B:prop:adj：(a) Green：(D^+f,g)−(f,D^-g)=−(f|_Y,σ^{-1}g|_Y)（f,g∈H¹）。(b) 弱解の正則性（境界まで滑らかで Π(f|_Y)=0 の f すべてで (D^+f,g)=(f,w) ⇒ g∈H¹_{Π*}、D^-g=w）。(c) T_Π^*=D^- on H¹_{Π*}。(d) Im D^+_Π=(Ker D^-_{Π*})^⊥、Coker≅Ker D^-_{Π*}、ind D^+_Π=dim Ker D^+_Π−dim Ker D^-_{Π*}=−ind D^-_{Π*}。
- B:thm:L2：(a) Ker D^+_APS≅L² 解(D̂^+)、Ker D^+_{P>0}≅拡張 L² 解(D̂^+)、Ker D^-_{APS*}≅拡張 L² 解(D̂^-)、Ker D^-_{(P>0)*}≅L² 解(D̂^-)。(b) ind D^+_APS=h_{L²}(D̂^+)−h_{L²}(D̂^-)−h_∞(D̂^-)。(c) ind D^+_{P>0}=h_{L²}(D̂^+)+h_∞(D̂^+)−h_{L²}(D̂^-)。(d) h_∞(D̂^+)+h_∞(D̂^-)=h、極限値の空間 V_+（f_∞）と V_-（g_∞=σh_∞ の h_∞）で Ker A=V_+⊕V_-（直交和）。
- B:prop:Delta：Dom Δ_1={f∈H¹_Π:D^+f∈H¹_{Π*}}、Δ_1=D^-D^+；Dom Δ_2={g∈H¹_{Π*}:D^-g∈H¹_Π}、Δ_2=D^+D^-。(a) Dom⊂H²、境界条件（f の係数 f_j、g=σk の係数 k_j）：Δ_1：λ_j∈Λ_Π なら f_j(0)=0、λ_j∉Λ_Π なら f_j'(0)+λ_jf_j(0)=0。Δ_2：λ_j∉Λ_Π なら k_j(0)=0、λ_j∈Λ_Π なら −k_j'(0)+λ_jk_j(0)=0。APS では Δ_1 は λ≥0 で Dirichlet・λ<0 で Robin、Δ_2 は λ<0 で Dirichlet・λ≥0 で −k'+λk=0（λ=0 で Neumann）。(b) 正規直交基底 e_k（境界まで滑らか）、0≤μ_1≤μ_2≤…→∞、Dom Δ_1={Σμ_k²|(f,e_k)|²<∞}。(c) Ker Δ_1=Ker D^+_Π、Ker Δ_2=Ker D^-_{Π*}。(d) μ>0 で μ^{-1/2}D^+ は固有空間のユニタリ同型（逆 μ^{-1/2}D^-）。(e) 2N≥K_0 なら Σ(1+μ_k)^{-2N}<∞、||e_k||_{C^l}≤C_l(1+μ_k)^{N_l}。
- B:cor:MS：t>0 で ind D^+_Π=dim Ker Δ_1−dim Ker Δ_2=Σe^{−tμ_k}−Σe^{−tμ'_k}。
- その他：B:lem:Hk、B:lem:approx（係数関数と H^k、トレース、(σ^{-1}D^+f)_j=f_j'+λ_jf_j、(D^-g)_j=−h_j'+λ_jh_j）、B:def:double・B:lem:double（二重 M、P は継ぎ目で σ(∂_u+A)）、B:lem:Spar（M の上のパラメトリクス S）、B:lem:rellich、B:lem:embed（K_l）、B:lem:codim、B:rem:lambda0、B:rem:robin、式 B:eq:sup1d、B:eq:weakmode、B:eq:green、図 B:fig:double。
- 問題キー：pr:B_halfline（基本）、pr:B_mode（標準）、pr:B_cylplus（基本）、pr:B_cigar（★標準）、pr:B_cylXhat（★標準）。5 問、★2。

## A との整合
- 注意 2.23（A:rem:preview）の予告（随伴条件 P_{<0}(σ^{-1}g|_Y)=0、ind=h_{L²}(D̂^+)−h_{L²}(D̂^-)−h_∞(D̂^-)）は B:prop:adj・B:thm:L2(b) でそのまま証明された。食い違いなし。
- 統合時の修正（partA.tex、B は未編集）：例 A:ex:cigar の「余核も 0 であることは §3 の問題で確かめる。」に `（問~\ref{pr:B_cigar}）` を付け、直後の `% REF: §3 の問題…` を消す。
- A:thm:main(a) の「核は滑らか・襟の上の形」は B:thm:reg(b) が証明している。必要なら A 側から \ref{B:thm:reg} を張れる。
- partB.tex の先頭で `\providecommand{\AC}{\mathrm{AC}}` を定義している。統合時に pre_shisu06.tex へ移してもよい。

## 後の担当（C・D）への注意
- partB.tex 内の % REF（3 か所）：§3.3 末（A を動かすと指数がスペクトル流だけ変わる → §5 D:thm:main、§6 C:thm:sf、§7 の円柱）、§3.6 末（符号数定理で V_± を使う場合 → §7）、§3.7（熱核・McKean--Singer → §5）。統合時に C・D のラベルで \ref に置き換える。
- §5 の熱核は B:prop:Delta(b)(e) の固有展開と B:cor:MS をそのまま使える。境界条件の形は B:prop:Delta(a)。
- B:prop:deform は内部の摂動だけ。境界作用素 A を動かしたときの指数の変化は扱っていない。
- 模型は区間 [0,1] で、半円柱全体の逆は使っていない（λ=0 のモードで逆が有界でないため。B:rem:lambda0、問 B_halfline）。

## 設計上の判断
- λ=0 のモードを避けるため、模型の逆を区間 [0,1] で作った（u=1 の人工的な条件は切り落とし φ_1 で消える）。
- 内部は X̂ の有限部分ではなく二重 M（閉多様体）に埋め込み、基礎4 の閉多様体の結果（定理 4.14・4.15・5.13）に帰着させた。
- D^-_{Π*} の結果は E^op の書き換え（B:rem:op）で D^+_Π の結果から得た。
- ラプラシアンは H¹_Π 上の Riesz 表現による Green 作用素 G から作り、基礎4 定理 A.12 で固有展開した。
