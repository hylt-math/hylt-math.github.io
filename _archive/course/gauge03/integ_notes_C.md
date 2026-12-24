# 担当 C（§5 partC・solC、§7 partE・solE）統合メモ

## 進捗（中断したらここから再開）
- [x] brief・前の巻の番号の確認、設計（下の「設計判断」）
- [x] partC.tex §5.1 U(1) 束と h（C:ss:h）
- [x] §5.2 定義と不変性（C:ss:def）
- [x] §5.3 性質（C:ss:props）
- [x] §5.4 b_+=1 と部屋（C:ss:chamber）
- [x] §5.5 壁越え公式（C:ss:wall）、図
- [x] §5.6 連結和と blow-up（C:ss:sum）
- [x] §5 要点・つまずき・問題 3 問、solC.tex
- [x] partE.tex §7.1 対角化（C:ss:diag）
- [x] §7.2 随伴不等式（C:ss:adj）、図
- [x] §7.3 Thom 予想（C:ss:thom）、図
- [x] §7.4 エキゾチックな構造（C:ss:exotic）、§7.5 Witten の予想と予告（C:ss:preview）
- [x] §7 要点・つまずき・問題 3 問、solE.tex
- [x] check_C.py
- [x] ビルド wC/ と目視

ビルド：`wC/sync.sh`（正本を wC/ に写し、section カウンタを 4・6 に合わせた main_C.tex を作ってビルド）。エラー 0・Overfull 0・Underfull 12・C のラベルの未定義 0・多重定義 0。27 頁（§5 本文 13、§7 本文 11、解答 3）。図 3 枚は目視で確認。`python3 -I check_C.py` は ALL OK。

## ラベル一覧（担当 C）
- 表の固定ラベル（すべて定義済み）：C:sec5、C:def:sw、C:thm:inv、C:thm:props、C:thm:wall、C:thm:consum、C:thm:blowup、C:sec7、C:thm:adj、C:thm:thom、C:thm:diag、C:cor:exotic、C:ss:preview。
- 追加（§5）：C:ss:h、C:ss:def、C:ss:props、C:ss:chamber、C:ss:wall、C:ss:sum、C:eq:u1、C:def:h、C:lem:h（h の意味、O(1)）、C:rem:homotopy、C:def:good（良い組）、C:rem:open、C:rem:compare、C:ex:first、C:rem:simple、C:def:chamber（w_𝔰(g,η)）、C:lem:wall、C:def:swpm（SW^±）、C:eq:nonempty、C:lem:lightcone、C:ex:small、C:fig:wall、C:eq:global、C:lem:redreg（可約解で D^+ が全射）、C:lem:cone（CP^{N-1} 上の錐）、C:eq:tq、C:eq:cok、C:cor:other（一方の部屋で空なら他方で解あり）、C:ex:cp2、C:rem:liliu、C:rem:negdef。
- 追加（§7）：C:ss:diag、C:lem:char、C:thm:elkies（\tC）、C:rem:diag、C:ss:adj、C:lem:l2、C:fig:neck、C:lem:neck（首の評価）、C:eq:upper、C:cor:curve、C:rem:adjnext、C:ss:thom、C:thm:km（Kervaire–Milnor \tC）、C:eq:cS、C:eq:period、C:eq:omR、C:fig:cone、C:rem:thom、C:ss:exotic、C:cor:minimal、C:rem:surfaces、C:conj:witten、C:thm:furuta（10/8、\tC）。
- 問題：C_dim（★基本）、C_s2s2（標準）、C_model（発展）、E_lattice（★標準）、E_genus（標準）、E_s2s2（発展）。計 6 問・★2。

## マクロ（冒頭で \providecommand。統合で pre_gauge03.tex へ）
\cP（摂動の空間。B と同じ）、\Met（B と同じ）、\cQ、\cT、\fD（\mathbf D、Donaldson 級数）、\cN。

## 確かめた前の巻の番号
- ゲージ2：定義 1.1、例 1.2、補題 3.14、定理 4.3、補題 4.4、補題 5.12、命題 5.19、注意 5.20、定理 7.8、注意 7.10・7.14、定義 7.18、定理 7.19、命題 7.22、定理 7.24、系 7.25、§7.8・§7.9。
- 指数定理1：命題 7.14、例 4.7、定理 4.14。基礎1：定理 4.22、問 59。基礎4：定理 4.14、定理 5.13、系 6.4。三種の神器2：命題 7.8(b)、補題 7.12（2 点までの爆発で述べてある）。

## 設計判断
- **h の符号**：作用 [A,φ]·z=[A,z^{-1}φ] の同伴束 [p·z,w]=[p,zw] をとると、CP^{N-1} の上で O(1)、∫h^{N-1}=+1。
- **壁越え**：計量は固定し η だけを動かす。摂動 ζ_t は ω_g に直交する方向だけに動かし、壁を横切る時刻（t=0 の 1 点）を変えない。それでも既約解での全射性が出る（余核の ω 成分 κ は、χ=0 の後で ψ の変分と c(iω)²=2|ω|² から消える）。補題 C:lem:redreg では coclosed な a だけを動かすので、完全形式の方向は D_A(ifψ)=c(i df)ψ で補う（brief の計算 3・4 の補足）。
- **錐の向く側**は一般には決まらず、t=q(ψ) の q は不定値でもよい（問 C_model で説明）。±1 の符号は決めない（注意 C:rem:liliu）。
- **SW(\bar 𝔰) の符号**：H^1・H^0・H^+ から (−1)^{1−b_1+b_+}=1、D_A から (−1)^N、h から (−1)^{d/2}。積は (−1)^{(χ+σ)/4}。
- **首の評価**を補題 C:lem:neck に独立させ、右辺を max(2g−2,0) とした（g=0 では s_-=0）。随伴不等式と Thom 予想の両方で使う。副産物として、b_+≥2・SW≢0 なら自己交点数が正の球面はない（C:thm:adj(b)）。
- **Thom 予想**：d≤2 自明、d=3 は Kervaire–Milnor、d≥4 は brief の計算 9。第 3 段は c·y_R=3−Σx_i、y_R·Σ̃=d−Σx_i から直接 c·y_R→3−d（光錐の補題は極限の説明と問 E_s2s2 で使う）。図は周期の球（Klein 模型）で、壁が中心から 3/d。
- **系 C:cor:minimal**（極小一般型曲面は Y#CP̄² と微分同相でない）を加えた。blow-up 公式を使わず、E↦−E の微分同相と D:thm:gentype だけで証明。
- 10/8 定理をゲージ2 の予告から別シリーズへ移したことは §7.5 でことわった。
- 計量は §5 では g、種数と紛れる §7 では \mathsf g。
- 用語「良い組」は B の「良い摂動」（B:thm:trans）に合わせた。

## 他担当の主張をどう使ったか
- B:thm:trans（径数つきの形を含む。B の partB では道の形は B:thm:path）、B:prop:reducible（道が可約解を避けること。B では B:lem:wallfn・B:thm:path(b)）→ 統合で C:thm:inv(a) の引用を B:thm:path に差し替えると正確になる。
- B:thm:compact（η∈L²_m、径数つき）、B:prop:orient（道の方向の向きと境界は (c) に入っていることを確認ずみ）、B:prop:finite、B:cor:psc、B:prop:gauge(d)（大域 Coulomb ゲージ）、B:thm:local。
- C:lem:cone(i) は B:prop:redmodel(b) と重なる。C は t つきの場合 (ii) と h の計算をまとめて示しているので残した。
- A:lem:cliffiso、A:lem:sigma（dσ_φ、|σ|²）、A:prop:lich、A:prop:conj、A:prop:spinc、A:prop:index。
- D:prop:kahlersol（c_1(L)·ω>0 で解があれば K−E が切断をもち (K−E)·ω≥0）、D:thm:taubes（SW(𝔰_can)=±1）、D:thm:gentype（基本類は ±K、K3 は 0 で SW=±1）。

## 引用（\tC）と出典
連結和の消滅（Witten 1994、Morgan、Nicolaescu 第 4 章\tQ、Donaldson 1996）、blow-up 公式（Fintushel–Stern 1995）、一般の壁越え（Li–Liu 1995）、Elkies 1995、Kervaire–Milnor 1961（PNAS 47。**back の文献に追加が必要**）、psc の連結和（Gromov–Lawson 1980、Schoen–Yau 1979）、一意接続性（Aronszajn 1957）、シンプレクティック Thom（Ozsváth–Szabó 2000、Morgan–Szabó–Taubes 1996）、複素曲面の微分同相型（Friedman–Morgan 1997、Friedman–Qin 1995\tQ、Gompf–Stipsicz\tQ）、結び目手術（Fintushel–Stern 1998、**文献に追加**）、Donaldson 不変量の blow-up 公式（Fintushel–Stern 1996\tQ）、Witten の予想の状況（Pidstrigach–Tyurin、Feehan–Leness、Göttsche–Nakajima–Yoshioka、範囲は\tQ）、Furuta 2001、Bott–Tu 第 2 章\tQ、Hilbert 空間の球面の可縮性、b_1>0 の手術（Morgan\tQ）。

## front への申し送り
- ★問題：C_dim（★基本、§5）、E_lattice（★標準、§7）。
- 完全に証明：不変性、性質（有限性・電荷共役の符号・psc）、壁越え公式（b_1=0）、対角化定理（Elkies を引用）、首の評価と随伴不等式（Σ²=0。Σ²>0 は blow-up 公式を引用）、Thom 予想（d=3 だけ Kervaire–Milnor）。引用：連結和、blow-up、10/8、Witten の予想。
