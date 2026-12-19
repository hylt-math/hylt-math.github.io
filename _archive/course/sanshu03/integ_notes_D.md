# 担当 D（§6〜§7・solD・back）統合メモ

## 進捗
- [x] brief・前の巻の番号の確認、check_D.py（sympy 検算、全項目 True）
- [x] partD.tex §6（6.1 交叉形式 / 6.2 添加公式 / 6.3 RR / 6.4 Noether / 6.5 爆発 / 6.6 例と応用 / 要点・つまずき・問題 4 問）— wD でビルド済み（エラー 0、Overfull 0、未定義は他担当分のみ）
- [x] partD.tex §7（7.1 押し出し / 7.2 GRR と射影束 / 7.3 線織面 / 7.4 χ_y / 7.5 統合論文 / 要点・つまずき・問題 2 問）— wD でビルド済み
- [x] solD.tex（全 6 問、途中式つき）
- [x] back.tex（参考文献、前提の巻の番号一覧（D の分。A〜C の分は % A〜C: の印の場所に統合で追記）、【文献】一覧、指数定理1 に頼ったもの、シリーズのまとめ、次のシリーズへの橋渡しの表）
- [x] ビルド（wD/、他担当の part・sol・front は空）：エラー 0・Overfull 0・D の未定義 0・多重定義 0。Underfull 10（許容）。main_D.pdf 29 頁（D の分 約 28 頁）。check_D.py 全 103 項目 True。

## ラベル一覧（担当 D）
- §6：D:sec6、D:ss:intersection、D:def:int、D:lem:restrict、D:ex:int、D:rem:hodgeindex、D:ss:adj、D:thm:adjsurf（固定）、D:ex:adj、D:ss:RR、D:lem:pushC、D:lem:seq、D:lem:va、D:thm:RRsurf（固定）、D:rem:RRgeneral、D:cor:hilb、D:ss:noether、D:cor:noether（固定）、D:rem:signature、D:ss:blowup、D:prop:blowupchi（固定）、D:fig:blowup、D:ss:examples、D:lem:segre、D:ex:surfaces（固定）、D:cor:HRRsurf、D:ex:applications。
- 問題（§6）：pr:D_adj（★基本）、pr:D_ci、pr:D_blowup、pr:D_abelian。
- §7：D:sec7、D:ss:pushforward、D:eq:groth、D:def:pistar、D:lem:pistar、D:ex:pistarpt、D:ss:GRR、D:lem:relT、D:thm:GRR（固定）、D:ex:GRRpt、D:rem:liftHRR、D:ss:ruled、D:lem:ruledpos、D:prop:ruled、D:ex:hirzebruch、D:ss:chiy、D:def:chiy、D:prop:chiy（固定）、D:ex:hodgehyp、D:rem:chiysig、D:ss:bridge、D:prop:altchi。
- 問題（§7）：pr:D_ruled、pr:D_chiy（★標準）。計 6 問・★2（★は D_adj、D_chiy）。
- 追加：D:rem:blowupHRR（爆発での HRR の両辺。三種の神器2 の橋渡しの表の約束）。

## マクロ（partD.tex 冒頭で \providecommand）
- \Sym（\operatorname{Sym}）、\ord（\operatorname{ord}）。

## 確かめた前の巻の番号（ref テキスト・aux で確認済み）
- 基礎2：命題 5.11（超曲面の法束・添加公式 K_Y=(K_X⊗L)|_Y）、例 5.12（射影超曲面 K_Y=O(d−n−1)）、定義 5.22（因子と O(D)、局所定義関数）、系 2.12（Hartogs）、命題 5.10（Euler 列）、定理 5.18。
- 基礎3：定理 4.1（長完全列）、定義 4.5・例 4.6(2)（A^0 加群の層は細層）、定理 4.7、定理 4.10（非輪状分解）、定理 5.10（Dolbeault）、命題 6.16、系 6.5、定理 7.15。
- 基礎4：系 6.8（有限性）、定理 6.10（Serre 双対）。
- 三種の神器1（sanshu01.aux）：系 5.12（RR）、系 5.13（deg K=2g−2）、定義 5.22（直線束の次数）、系 5.23（(b) deg=∫c_1、(d) χ(L)=deg L+1−g）、定理 5.27（ベクトル束の RR）、命題 6.10（平面曲線の種数）、定理 6.2（b_1=2g）。
- 三種の神器2（sanshu02.aux）：定理 4.2（Hodge 分解）、系 4.4（h^{p,q} 対称性、b_k=Σh^{p,q}、h^{p,p}≥1）、系 5.10（曲面の Hodge 指数定理、σ=2+2h^{2,0}−h^{1,1}）、命題 6.1（正の直線束の性質、(a) Kähler、(d) L^m⊗M 正）、系 6.9（Kodaira の消滅）、定理 6.20（Lefschetz 超平面）、例 6.21、補題 7.12（爆発の上の正の直線束）、命題 7.8（爆発の基本性質、(b) K）、例 7.7（Bl_p CP^2）、例 7.9（E·E=−1）、定理 7.14（Kodaira 埋め込み、m≥m_0 のすべて）、例 7.3（Veronese）、定理 7.20（トーラスと Riemann の条件、c_1(L_H)=(i/2)ΣH dz∧dz̄）。back.tex の橋渡しの表「三種の神器3」の列：χ_y、Noether と符号数・p_1、Kodaira 消滅で h^0(K⊗L)=χ、Hilbert 多項式、爆発で χ(O) 不変、アーベル多様体 χ(L_H)^2=det E、（2 次曲面≅CP^1×CP^1：三種の神器2 の【文献】一覧で「三種の神器3 で示す予定」）。
- 指数定理1：定理 4.3（GBC）、定理 4.6（符号数定理）、定理 4.8（HRR、Kähler）、命題 2.15（K3 の特性数）。
- 統合論文（/tmp/ron/ron_cond.aux で番号確認、sec*.tex は _archive と同一）：§2.1 の表（HRR の行）、§4.1 定理 22、注意 23、§4.2 定理 25、系 26、§10.1 定理 92、§10.2 の表、§10.4 予想 94。

## 他担当の主張の使い方（表の範囲）
- A:thm:axioms（Whitney、自然性）、A:thm:splitting（分解原理）、A:prop:dual（c_1(K)=−c_1(X)、テンソル積の Chern 根）、A:thm:LH（押し出しの定義）。A の規約メモ（Grothendieck の関係式 Σc_k ζ^{r−k}=0、O(−1)⊂π^*E）と一致する形で §7 を書いた。
- B:def:td（Td の展開）、B:prop:chring、B:thm:zero（c_1(O(C))=PD[C]）、B:prop:adj（完全交叉の c(TX)、e）、B:thm:gbc、B:prop:pont（p_1=c_1^2−2c_2）。
- C:prop:chiadd（χ の加法性・Serre 双対）、C:thm:bertini（**横断的**な超平面切断として使う）、C:thm:ci（完全交叉の χ(O_X(k))）、C:thm:cpncoh、C:thm:HRRstate、C:cor:curves。

## 自信のない箇所
- C:thm:bertini を「一般の超平面切断は**横断的**（零点集合の上で切断の微分が 0 でない）」の形で使った（補題 D:lem:va）。C の主張が「滑らか」だけなら、統合のとき「横断的」まで述べてもらうか、D 側で一言補う。
- 補題 D:lem:pushC（i_* の細層分解）と D:lem:seq（0→L(−C)→L→L|_C→0）は C の §5（簡約定理の証明）にも同じ補題があるはず。統合で一本化してよい（D は自前で証明済み）。
- 例 D:ex:hirzebruch で「F_1=Bl_pCP^2 は §\ref{A:sec2} の例」と書いた（A の規約メモ (iii) による）。A が例にしていなければ、三種の神器2 例 7.7 と A のメモの計算を引く形に直す。
- 命題 D:prop:chiy(a)、例 D:ex:hodgehyp の 3 次元の行、D:prop:altchi(b) は指数定理1 定理 4.8 に頼る（\tP を付けていない）。
- 定理 D:thm:GRR(a) の出典の章（Fulton 第 15 章、Hirzebruch の本の Borel–Serre 付録）は記憶による（\tQ）。
- 注意 D:rem:signature の CP^2#CP^2 の交叉形式は位相の事実として\tC（三種の神器2 でも認めた）。

## 三種の神器2 の橋渡しの表（「三種の神器3」の列）の約束の果たし方
- χ_y 種数：命題 D:prop:chiy、例 D:ex:hodgehyp。
- Noether の公式、符号数と p_1：系 D:cor:noether(c)、注意 D:rem:signature。
- Kodaira の消滅で h^0(K⊗L)=χ(K⊗L)：系 D:cor:hilb(b)。
- Hilbert 多項式 h^0(L^m)：系 D:cor:hilb(c)。
- 爆発の Chern 類、χ(O) の不変性の HRR による確認：命題 D:prop:blowupchi、注意 D:rem:blowupHRR。
- アーベル多様体 χ(L_H)^2=det E：例 D:ex:applications(3)（n=2 は証明、一般 n は指数定理1）、問 D_abelian。
- 2 次曲面 ≅ CP^1×CP^1（三種の神器2 の【文献】一覧で予告）：補題 D:lem:segre。
- 一般の Chern 類と Chern–Weil：担当 A。

## front への申し送り
- ★問題：D_adj（§6、★基本）、D_chiy（§7、★標準）。
- 「この巻で証明する範囲」の枠に入れてほしい D の項目：曲面の RR（射影的、完全）、Noether ⟺ HRR（完全）、Noether の成立（CP^2、CP^1×CP^1、完全交叉曲面、アーベル曲面、それらの爆発で完全；一般の Kähler 曲面は指数定理1）、GRR（主張は【文献】、射影束 O(k) の特性類の等式は完全、順像の計算は【文献】）、χ_y（y=−1,0 と曲面は完全、一般は指数定理1）。
