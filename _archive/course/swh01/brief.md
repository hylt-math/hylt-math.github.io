# 教材「Seiberg–Witten 理論とホモトピー論 第1巻　安定ホモトピー論と同変 K 理論」構成案
- 読者は森。これまでの巻と同じ作り方・体裁（柱は完全証明、長い部分は要点＋出典、対応表は作らない）。約90〜100頁、全問に解答、★8。
- 前提：基礎1・4（多様体、横断性・Fredholm・Toeplitz）、指数定理2（K 理論）。位相幾何の初歩（CW 複体、特異ホモロジー、ホモトピー群の基本定理）は §2 冒頭に一覧にして引用。
- 目的：第2巻（有限次元近似、Bauer–Furuta、10/8）と第3巻（Pin(2) 同変 Floer）の道具。10/8 の証明そのもの（Pin(2) 写像の定理）は第2巻に残し、この巻では問題（Z/4 のおもちゃ）と予告だけ。
- ファイル：partA（§1 地図、§2 安定ホモトピー群）partB（§3 スペクトラム、§4 K 理論と Adams 演算）partC（§5 同変ホモトピー論）partD（§6 同変 K 理論と Bott 周期性）partE（§7 局所化と写像度）、sol*、front、back。
## 規約
- S^V=V∪{∞}（基点∞）、S(V) 単位球面、D(V) 円板。G はコンパクト Lie 群。λ_V=[Λ^ev,Λ^odd,ext_v+ι_v]∈K_G(V)（指数定理2 定義 6.3 と同じ）。e(V)=Σ(-1)^k[Λ^kV]=i^*λ_V。
- 同変写像度 a_f：f:S^V→S^W、f^*λ_W=a_f·λ_V。a_f(g)·det(1−g|V'_g)=d(f^g)·det(1−g|W'_g)。
- 錐・懸垂は簡約。余ファイバー列 A→X→C_f→ΣA。{X,Y}=colim[Σ^kX,Σ^kY]。
- 反正則な Hardy 空間 H(V)（\bar z の多項式の閉包）を使うと α(λ_V)=+1。
- Pin(2)=S^1∪jS^1⊂Sp(1)、R(Pin(2))=Z[c~,h]/(c~²−1,c~h−h)、j は \tilde R に −1。
## 柱（完全証明）
Freudenthal（道の空間のホモロジー）、余ファイバー列の両側の完全性、Pontryagin–Thom、π_1^s=Z/2、有限スペクトラムの双対、Adams 演算と Hopf 不変量 1、e 不変量、同変 Whitehead・同変懸垂定理、Z/p の写像度の合同、S^1 の球面の間の安定写像＝CP の安定コホモトピー、R(Pin(2))、同変 Bott 周期性（Toeplitz 作用素による Atiyah の証明）、Thom 同型、局所化定理、写像度の公式、Borsuk–Ulam 型の定理。
## 引用
CW・ホモロジー・相対 Hurewicz、G 多様体の G-CW 構造（Illman）、Peter–Weyl、Brown 表現、安定ホモトピー圏の構成、tom Dieck 分裂、Atiyah–Segal 完備化、π_k^s の表。
