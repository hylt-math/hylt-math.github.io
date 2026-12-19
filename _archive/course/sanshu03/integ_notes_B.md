# 担当 B（§3 特性類の計算、partB.tex・solB.tex）統合メモ

## 進捗（利用上限で止まったときの引き継ぎ用）
- [x] brief・ref（基礎1 §5・§10、基礎2 命題 5.10/5.11/例 5.12、基礎3 命題 6.16、指数定理1 §2・定理 4.3、三種の神器1・2 の aux）を確認
- [x] §3 冒頭（使う番号・記号）
- [x] §3.1 対称式と乗法的な列（B:def:ch、B:def:td、B:prop:chring、B:prop:mult）
- [x] §3.2 零点集合と Poincaré 双対（B:thm:zero、B:lem:zeroset、B:lem:detzero、B:lem:model、B:cor:divisor、図 B:fig:zero）
- [x] §3.3 射影空間（B:prop:cpn、B:lem:res、B:prop:toddchar、B:rem:whytodd）
- [x] §3.4 Pontryagin 類・L 類・Â 類（B:def:pont、B:prop:pont、B:rem:euler）
- [x] §3.5 完全交叉と添加公式（B:def:ci、B:prop:adj、B:ex:ci、表 B:tab:ci）
- [x] §3.6 Gauss–Bonnet–Chern（B:thm:gbc、B:rem:gbcgen、B:prop:gbccheck、B:cor:midbetti）
- [x] §3 末（要点・つまずき・問題 5 問 ★2）
- [x] solB.tex（全 5 問、途中式つき）
- [x] check_B.py（`python3 -W ignore check_B.py` で ALL OK、約 1 分）
- [x] ビルド（wB/、`bash wB/sync.sh`。partA・solA・front は空）：エラー 0、Overfull 0、B の未定義 0、多重定義 0、23 頁（B の分は約 22 頁）。`bash wB/sync.sh front` で A の front.tex 込みでも エラー 0・Overfull 0 を確認（2026-12-19）。

## 確かめた前の巻の番号
- 基礎1（course-01-v3-ja.txt）：定理 1.14 逆関数定理、§5.5 末尾「部分多様体の双対（予告）…三種の神器3で、ベクトル束の切断の零点集合の双対が Chern 類」（4105 行付近）→ B:thm:zero で果たす。定理 5.24 Poincaré 双対（【文献】、コンパクトは基礎4 定理 6.5）、定理 5.28 Künneth、例 5.31 CP^n（【文献】）、定理 7.21 完全列の分裂、定義 8.12 曲率、補題 8.16 d_∇ の積則、定理 8.17 Bianchi、定義 10.1、定理 10.2（(ii) 超越公式は tr F^k だけ、(iii) c_k の類は接続によらない。任意の接続で）、命題 10.9（Riemann 面の切断の零点の指数）、命題 10.12、式 (33)（ch の Newton 展開）、§10.7 の予告（Pontryagin・Euler・Todd、三種の神器3）。
- 基礎2（kiso-02-v2-ja.txt）：命題 3.7 正則な陰関数定理（命題 5.11 の証明内の引用で確認）、命題 5.8 K_{CP^n}≅O(−n−1)、命題 5.10 Euler 列、命題 5.11 超曲面の法束・添加公式、例 5.12、定理 7.14 Levi-Civita=Chern（Kähler ⇔）。
- 基礎3（kiso-03-v2-ja.txt）：命題 6.16 Riemann 面の因子の次数、定理 6.2（Čech の c_1 と Chern–Weil の c_1）、系 6.5。
- 三種の神器1（aux）：定義 3.4 O(D)（B:def:OD）、系 5.13 deg K=2g−2（C:cor:degK）、定理 6.2(d) χ=2−2g（C:thm:hodge1）、命題 6.10 平面曲線の種数（C:prop:planegenus）。
- 三種の神器2（aux）：例 4.10 Hodge 数（B:ex:hodgepn）、定理 6.20 Lefschetz の超平面（C:thm:lefhyp：正の L の横断的な零点集合 Y、H^k(X)→H^k(Y) は k<n−1 で同型）、例 6.21（C:ex:hypersurf）。
- 指数定理1（shisu-01-v1-1-ja.txt）：定理 4.3 Gauss–Bonnet–Chern（χ(M)=∫e(TM)、e は Levi-Civita の Pfaffian）、命題 2.13(c) e(V_R,∇)=c_m(V,∇)、命題 2.6 の後の注意（Euler 形式の類が接続によらないことは【文献】）、定義 2.9（L・Â）、命題 2.14・2.15（CP^n・K3 の特性数、対照用）。

## ラベル一覧（B が定義）
- 節・小節：B:sec3、B:ss:mult（対称式と乗法的な列）、B:ss:zero（零点集合と PD）、B:ss:cpn（射影空間と Todd の特徴づけ）、B:ss:pont（Pontryagin・L・Â）、B:ss:adj（完全交叉）、B:ss:gbc（Gauss–Bonnet–Chern）
- 固定ラベル（brief の表）：B:def:ch、B:def:td（乗法的な列 K_Q と Todd 類）、B:prop:chring、B:prop:pont、B:thm:zero、B:prop:cpn、B:prop:adj、B:thm:gbc
- 補題：B:lem:sym（対称式の基本定理＋代数的独立）、B:lem:roots（Chern 根による計算）、B:lem:zeroset（横断的な零点集合の局所形・向き）、B:lem:detzero（∇σ=0 なら c_r(∇)=0）、B:lem:model（C^r の模型、∫c_r=1）、B:lem:res（形式的な留数の変数変換。C:prop:HRRcpn でも使える）
- 定義：B:def:rootclass、B:def:transv（横断的な切断）、B:def:pont、B:def:ci（滑らかな完全交叉）
- 命題・系：B:prop:mult（乗法的な列：乗法性、Hirzebruch の対応、Td(E)=e^{c_1}Td(E^*)）、B:prop:toddchar（∫_{CP^n}K_Q=1 ∀n ⇔ Q=x/(1−e^{−x})）、B:prop:gbccheck（CP^n・曲線・積・正則ベクトル場での直接確認）、B:cor:divisor、B:cor:midbetti（完全交叉の中央 Betti 数）
- 例・注意：B:ex:multseq、B:ex:ci、B:rem:welldef、B:rem:rational、B:rem:thom、B:rem:whytodd、B:rem:euler、B:rem:gbcgen
- 式・図・表：B:eq:chexp（ch の 4 次までの展開）、B:eq:tdser、B:eq:tdexp（Td の 4 次までの展開）、B:eq:zerolimit、B:fig:zero、B:tab:ci（完全交叉の特性数の表）
- 問題：pr:B_tdexp（★基本）、pr:B_vf（★標準）、pr:B_ci（標準）、pr:B_pont（標準）、pr:B_hirz（発展）。★2 問。
- マクロ（partB 冒頭で \providecommand、統合時に pre へ）：\PD（operatorname PD）、\chitop（χ_top）、\Fl（旗束、A と重なるなら A の定義を優先）、\adj（余因子行列）

## 主張の正確な形（他担当が使う分）
- **B:thm:zero（C・D が使う）**：X はコンパクトな向きづけられた m 次元多様体（境界なし）、E は階数 r の複素ベクトル束、s は横断的な切断（定義 B:def:transv：Z=s^{-1}(0) の各点で ds_z: T_zX→E_z が実線形写像として全射。正則な E、s では ∂s_z: T^{1,0}_zX→E_z が全射と同値）。Z は余次元 2r の閉部分多様体で、補題 B:lem:zeroset(b) の向き（T_zZ の正の基底のあとに、ds_z で E_z の複素構造の向きの正の基底に写る法方向の基底を並べると T_zX の正の基底）。このとき**すべての閉形式 α∈Ω^{m−2r}(X) について ∫_Z ι^*α = ∫_X c_r(E)∧α**、すなわち c_r(E)=PD[Z]（Z=∅ なら c_r(E)=0）。正則な E・s で ∂s が Z に沿って全射なら Z は余次元 r の複素部分多様体で、向きは複素構造の向き（補題 B:lem:zeroset(d)）。
  - 系 B:cor:divisor：(a) 正則直線束 L の切断 s が滑らかな超曲面 D に沿って 1 位で消えれば c_1(L)=PD[D]、とくに滑らかな D で c_1(O(D))=PD[D]。(b) Riemann 面で ∫c_1(O(D))=deg D（基礎3 命題 6.16 の別証明）。(c) s=(s_1,…,s_k) が E_1⊕…⊕E_k の横断的な切断なら PD[Z]=c_{r_1}(E_1)⋯c_{r_k}(E_k)。
  - PD[S] の定義は基礎1 §5.5 末尾どおり ∫_S ι^*α=∫_M α∧η_S（c_r は偶数次なので左右どちらに掛けても同じ）。記号は \PD（partB 冒頭で \providecommand）。

## 他担当の主張の使い方
- A:def:chern・A:thm:cw：c_k(E)。§3 冒頭の「記号」で「A:thm:cw により基礎1 の Chern–Weil の類と一致するので、Chern 類は滑らかな複素ベクトル束の同型類だけで決まり、短完全列は基礎1 定理 7.21 で滑らかに分裂して Whitney」と書いた。**B は滑らかな（正則でない）複素ベクトル束の Chern 類も使う**（V⊗C、(E_R)⊗C、分解原理で滑らかに分裂させた直和）。A の定義が正則束だけなら、滑らかな束では基礎1 定義 10.1 の類と読めば B の議論は通る（B:thm:zero の主張もその形で書いた）。
- A:thm:axioms：自然性、Whitney 和公式（直和）、直線束の c_1、を使用。
- A:thm:splitting：「f: Fl(E)→X で f^* が単射、f^*E は直線束を商とするフィルトレーションをもつ」の形で使用（B:lem:roots の証明。フィルトレーションは基礎1 定理 7.21 で滑らかに分裂させる）。**滑らかな複素ベクトル束にも使える形を仮定**（B:prop:pont(c) など）。
- A:prop:dual：c_k(E^*)=(−1)^k c_k(E)、c_1(L⊗M)=c_1(L)+c_1(M)、c_1(O(k))=kh を使用。
- A:sec1：B:rem:whytodd で「§1 の『CP^1 で 1+h/2』」と書いた（brief の §1 の内容による）。
- C:prop:chiadd（Serre 双対の対称性）を B:prop:mult(c) の後で、C:thm:cpncoh（χ(CP^n,O)=1）を B:rem:whytodd で、C:prop:HRRcpn を B:lem:res の前で、C:thm:HRRstate を B:ex:multseq で参照（いずれも brief の表の主張の範囲）。C:thm:bertini は参照していない（B:cor:midbetti は途中の X_j の滑らかさを仮定）。
- D:sec6・D:sec7 を節の参照だけで使用。

## 自信のない箇所
- B:thm:zero の証明は管状近傍を使わず、s 自身を法方向の座標にとって（B:lem:zeroset(c)）拡大 S_ε(w,u)=(w,εu) の極限で示した。代表元は ∇^ε=∇+g_εB（B(φ)=−h(φ,s)|s|^{−2}∇s、g_ε=1−ρ(|s|_h^2/ε^2)）の c_r 形式。ε→0 で被積分形式の係数が (ε,w,u) について連続であること（S_ε^*A の du 成分に ε が付く、H_ε(w,u)=H(w,εu)）に依存する。模型の公式 c_r=(r!/π^r) f^{r−1}f' t^{1−r} dV は check_B.py [6] で r=1,2,3 を記号計算で確認済み。
- B:lem:model(c) の極座標の積分で S^{2r−1} の面積 2π^r/(r−1)! を微積分の事実として使った。
- B:thm:gbc は **コンパクト Kähler** で述べた（指数定理1 定理 4.3＋命題 2.13(c)＋基礎2 定理 7.14。Euler 形式の類が計量接続によらないことは指数定理1 自身が【文献】としているため、Kähler なら LC=Chern で形式として一致させて回避）。非 Kähler は注意 B:rem:gbcgen で\tC。brief の「一般の場合は指数定理1 定理 4.3」の範囲内のつもり。
- B:cor:midbetti は三種の神器2 定理 6.20 を完全交叉の各段に使うため、途中の X_j がすべて滑らかであることを仮定した（c=1 なら不要）。表 B:tab:ci の b_n 列の (2,2)・(2,3)・(2,2,2) はこの仮定のもとの値（Bertini で一般の選び方なら成り立つ）。
- B:rem:euler の「一般の向きづけられた実ベクトル束でも e(V)=PD[零点集合]」は Bott–Tu 第II章 §12\tQ（章・節の番号は未確認）。Milnor–Stasheff 付録 C も\tQ。
- 3 章の記号：曲面の K^2=∫c_1^2、e=∫c_2 は brief の規約（e=c_2=χ_top）に合わせた。D と同じ記号か統合時に確認。
