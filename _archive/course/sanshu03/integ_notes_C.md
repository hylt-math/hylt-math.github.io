# 担当 C 統合メモ（三種の神器 第3巻 §4〜§5、solC）

## 進捗
- [x] §4.1 Euler 標数の加法性と Serre 双対（C:ss:chi）
- [x] §4.2 Laurent 展開と円板・円環の積の上の ∂̄（C:ss:laurent）
- [x] §4.3 CP^n の O(k) のコホモロジー（C:ss:cpncoh、図 C:fig:monomials）
- [x] §4.4 HRR の主張（C:ss:HRR、この巻で証明する範囲の表）
- [x] §4.5 CP^n での確認と Todd の特徴づけ（C:ss:HRRcpn）
- [x] §4 要点・つまずき・問題（C_cpnchi★、C_cech、C_todd）
- [x] §5.1 完全交叉と Koszul（C:ss:koszul）
- [x] §5.2 Bertini（C:ss:bertini）
- [x] §5.3 曲線（C:ss:curves）
- [x] §5.4 簡約定理（C:ss:reduction）
- [x] §5 要点・つまずき・問題（C_ci★、C_tangent、C_quadric）
- [x] solC（全 6 問、途中式つき）
- [x] ビルド点検（wC/、他担当の part・sol・front は空）：エラー 0、Overfull 0、自分の未定義 0（未定義は A:・B:・D: のラベルだけ）、多重定義 0、25 頁（front 空のとき。partC 約 21 頁＋solC 約 4 頁）
- [x] check_C.py（sympy）全項目 OK（実行に約 3 分）

## ラベル一覧
固定ラベル：C:sec4、C:sec5、C:prop:chiadd、C:thm:cpncoh、C:thm:HRRstate、C:prop:HRRcpn、C:thm:ci、C:thm:bertini、C:thm:reduction、C:cor:curves。

その他（§4）：C:ss:chi、C:lem:dual、C:rem:symm、C:ex:cp1、C:ss:laurent、C:lem:laurent、C:lem:dbarprod、C:ss:cpncoh、C:lem:sectUI、C:eq:cechdelta、C:lem:simplex、C:eq:homotopy、C:eq:sgnid、C:cor:chicpn（χ(CP^n,O(k))=P_n(k)）、C:fig:monomials、C:rem:cpncoh、C:ss:HRR、C:rem:HRR、C:ss:HRRcpn、C:lem:formalres、C:prop:toddchar、C:rem:genera。
その他（§5）：C:def:ci、C:lem:normalci、C:ss:koszul、C:lem:koszul、C:ex:ci、C:prop:cihilb、C:ss:bertini、C:def:veryample、C:rem:bertini、C:ss:curves、C:rem:curves、C:ss:reduction、C:lem:deltarestr、C:lem:veryample、C:ex:restrcpn、C:cor:redsurf、C:rem:reduction。
問題キー：pr:C_cpnchi（★基本）、pr:C_cech、pr:C_todd、pr:C_ci（★標準）、pr:C_tangent、pr:C_quadric（発展）。

## 担当 D への主張の形（D が \ref で使う）
- **C:thm:bertini**（定理）：X⊂CP^N はコンパクト連結な複素部分多様体、n=dim X≥1。双対射影空間の点 a に超平面 H_a、s_a∈H^0(X,O_X(1))、D_a=X∩H_a。B:={s_a が D_a に沿って横断的でない a}。(a) B は測度 0 の閉集合、a∉B なら D_a は (n−1) 次元のコンパクト複素部分多様体で O_X(1) の横断的な切断の零点集合。(b) すべての a で D_a≠∅。(c) n≥2、a∉B なら D_a は連結。
  直後の定義 C:def:veryample：A が非常に豊富 ⟺ 埋め込み ι:X→CP^N で A≅ι^*O(1)；X が射影的 ⟺ そういう A がある；「|A| の滑らかな元 D」＝A の横断的な切断の零点集合（D∈|A| とも書く）。本文で「非常に豊富な A には滑らかな D∈|A| がいくらでもあり、n≥2 なら連結にとれる。N_D≅A|_D、c_1(A) は D の Poincaré 双対」と注記。
- **C:thm:reduction**（定理）：X は n≥1 次元のコンパクト連結な射影的複素多様体、δ_X(E):=χ(X,E)−∫ch(E)Td(X)（§5 冒頭の「記号」で定義）。
  (a) 仮定 (H)「X 上の任意の非常に豊富な A と任意の滑らかな D∈|A| について、D 上のすべての正則直線束 M で χ(D,M)=∫_D ch(M)Td(D)」のもとで、すべての正則直線束 L で χ(X,L)−∫ch(L)Td(X)=χ(X,O_X)−∫Td(X)。とくに直線束の HRR ⟺ χ(O_X)=∫Td(X)。
  (b) 非常に豊富な H を固定し、ある滑らかな D∈|H| 上で直線束の HRR が成り立てば、δ_X(L⊗H^m)=δ_X(L)（すべての L、m∈Z）。
- **C:cor:redsurf**（系、固定ラベル外だが D 向け）：X がコンパクト連結な射影的曲面なら、すべての直線束 L で δ_X(L)=δ_X(O_X)（(H) は C:cor:curves で成り立つ）。CP^N の滑らかな完全交叉曲面ならすべての直線束で HRR。
- **C:lem:deltarestr**（補題）：A の横断的な切断の零点集合 D（連結とは限らない、空でもよい）について δ_X(E)−δ_X(E⊗A^{−1})=δ_D(E|_D)（任意のベクトル束 E）。D が曲面の RR の証明で 0→O(−C)→O→O_C→0 を使うなら、この補題を引いてもよい。
- **C:cor:curves**（系）：X は種数 g のコンパクト連結 Riemann 面、E は階数 r：Td(X)=1+c_1(X)/2、∫c_1(X)=2−2g、χ(E)=∫ch(E)Td(X)=∫c_1(E)+r(1−g)=deg E+r(1−g)。連結でないコンパクト 1 次元複素多様体でも χ(E)=∫ch(E)Td(X)（成分ごとの和）。
- **C:thm:ci**：滑らかな完全交叉 X⊂CP^N（定義 C:def:ci：s=(s_1,…,s_c)∈H^0(⊕O(d_i)) が X に沿って横断的、n=N−c）で、すべての k について χ(X,O_X(k))=Σ_I(−1)^{|I|}P_N(k−d_I)=∫_{CP^N}e^{kh}Td(CP^N)Π(1−e^{−d_ih})=∫_X e^{kh}Td(X)。例 C:ex:ci：CP^3 の d 次曲面で χ(O_X)=1+binom(d−1,3)（K3 で 2、χ(O_X(k))=2k^2+2；2 次曲面 (k+1)^2；3 次曲面 3k(k+1)/2+1）。D の例（K3、3 次曲面）の χ(O) はここを引ける。
- **C:cor:chicpn**：P_n(k)=(k+1)…(k+n)/n!、χ(CP^n,O(k))=P_n(k)。

## 確かめた前の巻の番号（ref テキストと aux で確認済み）
- 基礎1：定理 2.14（Sard。一般次元は\tC と本文で明記）。
- 基礎2：系 2.5（冪級数）、系 2.6（Weierstrass）、系 2.10（最大値原理）、命題 3.7（正則な陰関数定理）、補題 4.9（Cauchy–Pompeiu）、系 4.11（パラメータつき 1 変数 ∂̄）、定理 4.12（∂̄-Poincaré。(1) の証明 (ii)(iii) をなぞる）、付録 定理 A.1（C^n 全体の ∂̄。証明をなぞる）、命題 5.8、命題 5.10（Euler 列）、命題 5.11（法束・添加公式）、例 5.12、定理 5.18、補題 5.19。
- 基礎3：§3.1（交代的 Čech 余鎖）、定理 3.11（Leray）、系 3.14、定理 3.15、注意 3.16(1)(4)、注意 3.17（ここで完全に証明）、§4.4（H^p:=Ȟ^p）、定理 4.1、定理 5.10、系 5.11、定理 6.2、命題 6.16、定理 7.15。
- 基礎4：系 6.8、定理 6.10(c)、系 6.12(b)。
- 指数定理1：定理 4.8（HRR、Kähler。熱核）。
- 三種の神器1（sanshu01.aux）：補題 3.12、定理 5.3、補題 5.8、系 5.13、定義 5.22、系 5.23、定理 5.27(a)、命題 6.10。
- 三種の神器2（sanshu02.aux）：命題 6.1(b)(d)(f)、定理 6.16、補題 6.18(a)、定理 6.20、定義 7.1、定理 7.14。

## 他担当の主張の使い方（表の範囲で）
- A:thm:axioms：自然性、Whitney 和公式（短完全列についても）、直線束の c_1。
- A:thm:splitting：旗束への引き戻しが単射、フィルトレーションの商 L_i の c_1 が Chern 根（C:lem:dual）。
- A:prop:dual：c_k(E^*)=(−1)^k c_k(E)、c_1(det E)=c_1(E)、c_1(L⊗L')=c_1(L)+c_1(L')。
- A:thm:cw：Grothendieck の c_1 と Chern–Weil の c_1 の一致（C:cor:curves で基礎3 命題 6.16 を使うため）。
- B:def:ch・B:def:td：Chern 根で ch=Σe^{x_i}、Td=ΠQ(x_i)、Q(x)=x/(1−e^{−x})；**Td は短完全列について乗法的**（B にあることを仮定。なければ「Whitney 和公式と分解原理から」と言い換える）。
- B:prop:chring：ch の加法性（短完全列）・乗法性（テンソル積）。
- B:prop:cpn：h=c_1(O(1))、**∫_{CP^n}h^n=1**、Td(CP^n)=Q(h)^{n+1}、c_1(TCP^1)=2h。（∫h^n=1 が B の命題になければ、B:thm:zero を O(1)^{⊕n} の切断 (z_1,…,z_n) に使う一文を足す。）
- B:prop:pont：CP^2 の p_1=3h^2、L 類（問 C_todd(c)、注意 C:rem:genera）。
- B:thm:zero：横断的な正則切断の零点集合 Z について ∫_Z i^*α=∫_X α∧c_r(V)（閉形式 α）。r=1 で c_1(O(D))=PD[D]。
- B:prop:adj：c(TX)=c(TCP^N)|_X/Π(1+d_ih)。補題 C:lem:normalci で Td 版を確かめ直している。
- B:thm:gbc：注意 C:rem:curves で触れるだけ。
- D:sec6、D:sec7、D:thm:RRsurf、D:cor:noether：§4.4 の表と注意で参照するだけ。

## マクロ（partC.tex 冒頭で \providecommand）
- \tdual{α}（= α^∨、H^{ev} の対合）、\Cs（= \C^×）。ほかに \Hdol \PP \cO \cA \cK \Res を念のため \providecommand（pre_sanshu03.tex に既にあるので実害なし）。\check\PP を双対射影空間に使用。
- \Cech の直後は \Cech{} と書いた。

## 設計判断
- 基礎3 注意 3.17 の約束（CP^n の Čech 計算）は完全に証明。Leray のために重なり C^a×(C^×)^b で H^q(O)=0 が要り、基礎2 は多重円板（C^n を含む）までなので、Laurent 展開（C:lem:laurent）と、基礎2 定理 4.12(1)・A.1 の証明を開集合の積・円環に延ばす補題（C:lem:dbarprod）を書いた（約 2 頁）。
- Čech 複体は単項式ごとに単体の複体 C_N^•（N＝負の指数の集合）に分かれ、ホモトピー h の収束を別に示した（定理の第 2 段）。図 C:fig:monomials（CP^2、k=2 と k=−5）。
- HRR(CP^n) と Todd の特徴づけは形式的留数の変数変換（C:lem:formalres）1 つで示す。B:def:td に同じ特徴づけがあれば重複する（統合時にどちらかを参照に変えてよい）。
- 簡約定理：brief の形（|mH| だけ）では任意の直線束まで届かないので、(a) を「任意の非常に豊富な A の滑らかな元で (H)」、(b) を |H| の形（H の冪について）に分けた。L=A_1⊗A_2^{−1}⊗H^{−m} に Kodaira の埋め込みと φ_L^*O(1)≅L（C:lem:veryample(a) で証明）を使う。
- 完全交叉の切断はすべて多項式から来ること（C:prop:cihilb）を Koszul の副産物として加えた（問 C_ci(b) はその特別な場合）。

## 自信のない箇所
- 他担当ラベルの主張の細部（B:def:td の乗法性、B:prop:cpn の ∫h^n=1・c_1(TCP^1)=2h）。入っていなければ上の言い換えで対応できる。
- 注意 C:rem:HRR の文献（Atiyah–Singer III 1968、Borel–Serre 1958、Hirzebruch 第 4 章）と注意 C:rem:bertini（Hartshorne II.8.18、III.7.9）は\tQ を付けた。
- §4.4 の表の曲面の行は D:thm:RRsurf・D:cor:noether を引いている（D の主張が変われば表の文言を直す）。
- 補題 C:lem:dbarprod(a) は基礎2 定理 4.12(1) の証明 (ii)(iii) を開集合の積でたどり直したもの（一段の操作は全文を書いた）。基礎2 系 4.11 が C の任意の開集合で成り立つことに依存（ref で確認済み）。
