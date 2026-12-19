# 担当 A（front・§1〜§2・solA）統合メモ

## 規約の決定（B・C・D が使う。確定）
- **射影束**：P(E)＝E の（複素）直線の族、π:P(E)→X。タウトロジー直線束 S=O_{P(E)}(−1)⊂π^*E、ζ:=c_1(O_{P(E)}(1))=−c_1(S)（c_1 は基礎1 定義 10.1 の Chern–Weil）。
- **Grothendieck の関係式**（E^* は使わない形）：
  ζ^r + π^*c_1(E) ζ^{r−1} + … + π^*c_r(E) = 0  （Σ_{k=0}^r π^*c_k(E) ζ^{r−k}=0）。
  同値な言い方：商束 Q=π^*E/S（階数 r−1）について c(Q)=π^*c(E)·(1−ζ)^{-1}、c_r(Q)=0。
- 符号の確認：(i) r=1：P(L)=X、S=L、ζ=−c_1(L)、関係式 ζ+c_1(L)=0。(ii) CP^n=P(C^{n+1})（点の上）：ζ=h=c_1(O(1))、ζ^{n+1}=0。(iii) E=O⊕O(−1)→CP^1：P(E)=Bl_p CP^2、ζ＝CP^2 の超平面類の引き戻し、関係式 ζ^2=hζ、∫ζ^2=1（=H^2）。
- **押し出し（Segre 類）**：∫_{P(E)} π^*a ∧ ζ^{r−1+j} = ∫_X a ∧ s_j(E)、s(E)=c(E)^{-1}（s_0=1、s_1=−c_1、s_2=c_1^2−c_2）。とくに ∫_{P(E)} π^*a ζ^{r−1}=∫_X a。向きは「底の向き → ファイバーの複素向き」（E 正則なら P(E) の複素向きと一致）。
- 相対 Euler 列：0→O→π^*E⊗O_{P(E)}(1)→T_{P(E)/X}→0（E 正則なら正則な完全列）。c(T_{P(E)})=π^*c(TX)·Σ_k π^*c_k(E)(1+ζ)^{r−k}。
- Chern 類の正規化：基礎1 定義 10.1、c_1(O_{CP^n}(1))=h、∫_{CP^1}h=1、∫_{CP^n}h^n=1（基礎2 問 24）。H^*(CP^n)=R[h]/(h^{n+1})（補題 A:lem:cpn で証明）。
- コホモロジーは実係数の de Rham H^*(X)（複素係数は ⊗C）。Chern 類は H^{2k}(X)（実の類）。
- 分解原理の使い方（B が使う形）：対称な冪級数 P(x_1,…,x_r) は c_1,…,c_r の冪級数で、その値は σ^*（単射）で Chern 根 x_i=c_1(L_i) に代入したものと一致する（系 A:cor:roots）。

## 進捗
- [x] front.tex（表紙・この巻で分かるようになること・前提と読み方・「この巻で証明する範囲」の枠（表 A:tab:scope）・全 7 節の地図・目次・規約の表 A:tab:conv）。★問題の一覧は A の分だけ（問 A_todd・A_blowup）。B〜D の★の番号は統合時に「最短で読むなら」の段落へ追記（% コメントあり）。
- [x] partA.tex §1（§1.1〜§1.7、図 A:fig:map、要点・つまずき・問題 A_todd★・A_hilb）
- [x] partA.tex §2（§2.1〜§2.11、要点・つまずき・問題 A_blowup★・A_tensor・A_nontriv）
- [x] solA.tex（全 5 問、途中式つき）
- [x] check_A.py（sympy、`python3 -I check_A.py` で 85 項目「すべて OK」）
- [x] ビルド（wA/、他担当の part・sol は空）：30 頁、エラー 0、Overfull 0、A の未定義 0・多重定義 0（未定義はすべて B:/C:/D:）、Underfull 12（日本語の行分割。実害なし）

## ラベル一覧（担当 A、番号は wA のビルド）
- 固定表：A:sec1(1)、A:sec2(2)、A:thm:LH(定理 2.5)、A:def:chern(定義 2.7)、A:thm:axioms(定理 2.14)、A:thm:splitting(定理 2.11)、A:thm:cw(定理 2.15)、A:prop:dual(命題 2.16)
- 追加：A:lem:cpn(補題 2.1：H^*(CP^n)=R[h]/h^{n+1}、∫h^n=1)、A:def:proj(2.2)、A:ex:proj(2.3)、A:rem:twist(2.4：P(E)≅P(E⊗L)、ζ_{E⊗L}=ζ_E−c_1(L))、A:ex:groth(2.8 符号の確認)、A:lem:natural(2.9)、A:lem:sumline(2.10)、A:cor:roots(系 2.12 Chern 根)、A:lem:classmap(2.13)、A:prop:releuler(命題 2.17 相対 Euler 列と c(TP(E)))、A:ex:cpnbundles(2.18：O(k)、普遍商束、TCP^n)、A:ex:bl(例 2.19：Hirzebruch 曲面 P(O⊕O(a))、a=−1 で Bl_pCP^2)、A:prop:push(命題 2.20 押し出しと Segre 類)、A:rem:integral(2.21)、A:rem:vanish(2.22)
- 小節：A:ss:curve, A:ss:cpn, A:ss:todd, A:ss:main, A:ss:policy, A:ss:paper, A:ss:map；A:ss:cpncoh, A:ss:proj, A:ss:LH, A:ss:def, A:ss:sumline, A:ss:split, A:ss:axioms, A:ss:cw, A:ss:ops, A:ss:ex, A:ss:int
- 式・図表：A:eq:c1curve, A:eq:curveRR, A:eq:Pn, A:eq:tdcond, A:eq:Qcond, A:eq:surfexp, A:eq:groth, A:tab:scope, A:tab:conv, A:fig:map
- 問題：pr:A_todd（★）、pr:A_hilb、pr:A_blowup（★）、pr:A_tensor、pr:A_nontriv
- マクロ：partA.tex 冒頭で \providecommand に \Fl \Sym \cE（solA.tex でも \Sym）。統合時に pre_sanshu03.tex へ。

## 設計判断
- 特性類は「コンパクトな多様体の上の滑らかな複素ベクトル束」で定義（複素構造は使わない）。c_1 of 直線束は Chern–Weil で入れ、ζ もそれで定義。高次の c_k が Grothendieck。
- H^*(CP^n) は基礎1 例 5.31 で【文献】だったので補題 A:lem:cpn で MV により証明（∫h^n=1 は基礎2 問 24）。
- 良い被覆の存在（任意の開被覆を細分する有限な良い被覆）だけ【文献】（Bott–Tu 第 I 章 §5）。
- 直線束の和の補題は相対コホモロジーを使わず、「V_i で消える代表元」を接続の張り合わせで作る形にした。
- 一意性は (C1)(C2 直和)(直線束で c'_k=0, k≥2)(C4) で。直線束は O(1) の引き戻し（補題 A:lem:classmap）。
- Chern–Weil との一致は一意性から（基礎1 命題 10.12(a)、§10.2 の自然性、基礎2 定理 6.10）。
- 押し出し命題は D の GRR（P(E)→X）用。π_*ζ^{r−1+j}=s_j(E)。

## 他担当へ（B・C・D が使えるもの）
- 規約表（front）に P(E)、Grothendieck の関係式、押し出し、ch/Td、χ、HRR、曲面の交叉数の規約を書いた。B:def:ch・B:def:td・C:thm:HRRstate・D:sec6 を表から参照している。
- B へ：c(TCP^n)=(1+h)^{n+1} は例 A:ex:cpnbundles(3)（相対 Euler 列の X=点）でも出る（B:prop:cpn の「別証明」と書いた）。Chern 根の扱いは系 A:cor:roots(b)(c)。
- D へ：P(E)→X の GRR の確認に命題 A:prop:push（Segre 類）と命題 A:prop:releuler（c(TP(E))）が使える。Bl_pCP^2=P(O⊕O(−1)) の Chern 数（c_1^2=8, c_2=4）は問 A_blowup(d)。
- §1 の主定理の一覧で各担当の固定ラベル（C:thm:ci, C:thm:reduction, C:cor:curves, C:prop:HRRcpn, C:thm:cpncoh, C:prop:chiadd, C:thm:HRRstate, D:thm:RRsurf, D:cor:noether, D:thm:GRR, D:prop:chiy, D:prop:blowupchi, B:thm:zero, B:prop:cpn, B:prop:adj, B:prop:chring, B:def:td, B:def:ch）を主張の範囲で参照。
- §1.3 で「Todd の冪級数の特徴づけ [x^n]Q^{n+1}=1 は §3 で示す（B:def:td）」と書いた。B がこの特徴づけを証明しない場合は文言の調整が要る。

## 確かめた前の巻の番号
- 基礎1：定理 5.5（ホモトピー不変性）、系 5.6（Poincaré の補題）、例 5.13（S^n）、定理 5.10（MV）、定理 5.16（H^n≅R）、定理 5.24（Poincaré 双対・良い被覆の定義）、定理 5.28（Künneth）、補題 A.9（五項補題）、命題 A.10、例 5.31（H^*(CP^n)、【文献】→ この巻で証明）、§7.5（引き戻し等の構成）、例 7.5（O(−1)）、定理 7.19（Hermite 計量の存在）、定理 7.21（完全列は分裂）、定理 8.9（接続の存在）、定義 10.1、定理 10.2、命題 10.12、例 10.4（c_1(O(−1))=−1）、定理 10.10（Gauss–Bonnet）、7096 行付近の自然性・同型不変性。
- 基礎2：定義 6.9・定理 6.10（ω_FS、∫_{CP^1}=1）、問 24（∫_{CP^n}ω_FS^n=1、det G）、命題 1.13・1.17、命題 5.10（Euler 列）、定理 5.18。
- 基礎3：定理 6.2（Čech の c_1＝Chern–Weil、整数類）、系 6.5、命題 6.16、例 6.8、命題 6.14、注意 6.1。
- 基礎4：系 6.8、定理 6.10、系 6.12(b)。
- 指数定理1：§2（命題 2.3 分解原理（gl の場合）、命題 2.6、定義 2.7）、定理 4.3（GBC）、定理 4.8（HRR、Kähler）。
- 三種の神器1：定理 5.3、定理 5.11、系 5.12、系 5.13、系 5.23、定理 5.27、命題 3.13、定理 7.29 等。
- 三種の神器2：定理 7.14（Kodaira 埋め込み）、定理 4.2（Hodge 分解）、定理 6.20（Lefschetz 超平面）、系 5.10（Hodge 指数）。
- 統合論文：§2.1（古典の三種の神器、HRR の行）、定理 22（Euler 標数の定理、§4.1）、定理 25（対数版）、定理 92（RR 型 Poincaré 多項式、§10.1）、予想 94（指数予想、§10.4）。番号は環境を数えて確認（三種の神器2 の「定理 78」「予想 91」と同じ数え方で一致）。

## 自信のない箇所
- §1.3(1) の Künneth（χ(X×Y,E⊠F)=χ(X,E)χ(Y,F)）は動機の説明として【文献】【要確認】（Hirzebruch の本の章）。証明には使っていない。
- 注意 A:rem:vanish の (2)：RP^3 の複素化タウトロジー束の c_1 が捩れの非零元、S^5 上の π_4(U(2))=Z/2 の束は【文献】【要確認】。
- 注意 A:rem:integral の Bott–Tu の節番号（§20–§21）は【要確認】。
- §1.5 の「Hirzebruch が 1954 年に証明」：年は記憶による（著書は 1956 年）。
- 前提の巻の番号はすべて ref テキスト・aux で確認済み（下）。統合論文の番号（定理 22・25・92、予想 94）は sec0x.tex の環境を数えて確認（三種の神器2 の「定理 78・予想 91」と同じ数え方で一致）。
- 問 A_nontriv(d) で H^2(T^2;Z)≅Z（捩れなし）を認めている。
