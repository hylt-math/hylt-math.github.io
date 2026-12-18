# 担当 D 統合メモ（三種の神器 第1巻 §7・solD・back）

## ファイル
- partD.tex（§7、約 21 頁）、solD.tex（約 3 頁）、back.tex（約 2.5 頁）、check_D.py（`python3 check_D.py` → ALL OK）。
- 単独ビルド（A〜C 空）：26 頁、エラー 0、Overfull 0、D の未定義・多重定義 0。A〜C の途中稿を入れた全体ビルドでも未定義参照 0・Overfull 0・多重定義 0（102 頁、wDf/）。

## 自分のラベル（すべて partD.tex）
- 節・小節：D:sec7、D:ss:linsys、D:ss:canonical、D:ss:genus0、D:ss:jac、D:ss:abel、D:ss:jacobi、D:ss:genus1、D:ss:preview
- 固定ラベル（brief の表）：D:thm:embed、D:thm:canonical、D:thm:genus0、D:thm:genus1、D:thm:tori、D:thm:abel、D:thm:jacobi
- 表にないもの：D:eq:RR、D:eq:RRlarge、D:eq:dropone、D:def:phiL、D:prop:criterion、D:ex:smallg、D:rem:kodaira、D:def:hyperell、D:lem:ellp、D:ex:g23、D:lem:pos、D:lem:Phi、D:lem:discrete、D:lem:mult、D:lem:segment、D:eq:jump、D:fig:seg、D:lem:chain、D:lem:level、D:prop:lattice、D:def:jac、D:rem:homology、D:cor:abel、D:lem:Lbeta、D:rem:kiso3、D:lem:wp、D:fig:wp、D:cor:pic0torus、D:rem:theta、D:prop:logdeg、D:prop:logchi
- 問題（5 問、★2）：pr:D_genus2（★基本）、pr:D_abel（★標準）、pr:D_wp、pr:D_aut、pr:D_deg2。front の★一覧には D_genus2・D_abel を。

## 引いた前の巻の番号（/home/claude/ref の txt で確認済み）
- 基礎1：定理 2.14（Sard。一般の場合は基礎1 で【文献】）、命題 2.15（局所標準形 (a) 沈め込み (b) はめ込み）、定理 4.22（Stokes）、命題 5.9 の証明 (a)〜(c)（連続曲線に沿う閉 1 形式の積分、ホモトピー不変性、原始関数）、例 8.29・問 70（「Jacobi 多様体・Picard 多様体（三種の神器1）の実数版のモデル」の約束）。
- 基礎2：例 3.6（「Eτ と Eτ' が双正則 ⟺ SL(2,Z)」【文献】（三種の神器1 で扱う）→ 定理 D:thm:tori）、命題 3.7、例 3.8（「平面 3 次曲線（非特異）は 1 次元の複素トーラスと双正則【文献】（三種の神器1）」→ D:thm:genus1(c)）、定理 3.13、定理 4.12（∂̄-Poincaré）、注意 5.2（楕円曲線上の滑らかに自明だが正則に非同型な束 → 系 D:cor:pic0torus(ii)）、定理 5.18、命題 5.21（テータ関数）と直後の「L_Θ^{⊗3} の 3 つの切断が X を CP^2 の 3 次曲線として埋め込む（三種の神器1）」→ 例 D:ex:smallg(ii)・注意 D:rem:theta、§5.7（L≅O(div s)）、例 6.8（∫c1(L_Θ)=1）。
- 基礎3：定理 3.5・系 3.9、定理 3.15、定理 5.10、命題 5.12（c_ij=u_j−u_i の規約）、命題 5.15、§6.2（e(f)=exp(2πif)、e_j=e_i g_ij）、§6.4 の (26) と命題 6.9、定理 6.10（Pic(CP^1)≅Z）、例 6.11（「複素多様体としての構造まで込めた同一視は【文献】、三種の神器1」→ 定理 D:thm:jacobi(c)・系 D:cor:pic0torus）、命題 6.16、系 6.17、問 25（群としての Pic^0(Eτ)≅Eτ）。
- 基礎4：例 6.15（L_a と「a mod Λ' が Pic^0 の点にあたる【文献】」→ 注意 D:rem:kiso3(iii)）。
- 指数定理7 §7：予告で言及のみ。
- 統合論文 paper_cond_ja（環境の通し番号を sec01〜sec12 で数えて確認。shisu07 の引用と整合）：定理 9（thm:main1）、補題 12（lem:iso）、補題 13（lem:res）、定理 22（thm:E）、定理 25（thm:K1）、定理 92（thm:K）、予想 94（conj:index）。§2.1 = subsec:classical。予想 94 の (I1)(I2) と定理 25 の主張は原文の文言どおりに引用（\tK は予想のみ）。

## A・B・C の主張の使い方（使った形）
- A:thm:degree「定数でない正則写像は全射・有限で Σ_{f^{-1}(q)} e_p が一定（次数）」：有理型関数の次数＝極の個数、次数 1 の写像は双正則、全射性（genus1(a)）。
- A:thm:normal（局所正規形 z↦z^k）：次数 1 ⇒ 分岐指数 1 ⇒ 局所双正則。
- A:prop:merommap「有理型関数 ＝ CP^1 への正則写像」。A:ex:plane、A:ex:hyperell（y^2=f(x)、x が 2 枚の分岐被覆、deg f=2g+2 で無限遠に 2 点）。
- B:prop:ODline「O(D)≅O(D') ⟺ D∼D'」、B:cor:degprin「deg(f)=0、deg は線形同値類で決まる」、B:lem:sky の H^0 部分 0→L(D−p)→L(D)→C、B:prop:ellbound「deg D<0 なら ℓ(D)=0」、B:thm:residue「Σ Res_p ω=0」、B:def:genus「g:=dim H^1(X,O)」。
- C:cor:RR「ℓ(D)−ℓ(K−D)=deg D+1−g」、C:thm:RR「χ(O(D))=deg D+1−g」、C:cor:degK「h^0(K)=g、deg K=2g−2」、C:cor:meromsec「(a) 任意の正則直線束は有理型切断 s をもち L≅O((s))、(b) deg L=∫c1」、C:thm:hodge1「(a) i∫η∧η̄>0、(c) b_1=2g」、C:thm:serre（D=0 の場合として言及。D の証明は Φ の同型を直接示し、h^0(K)=g・h^{0,1}=g の次元だけ使う）、C:thm:RH「2g_X−2=n(2g_Y−2)+Σ(e_p−1)」、C:prop:planegenus「(a) deg O(1)|_X=d、K_X≅O(d−3)|_X、g=(d−1)(d−2)/2」。
- 表にないもの：C の C:rem:dolb（Čech 側と Dolbeault 側の対の一致、定数 2πi）を「§C:sec5 の注意」として文章で参照（% REF コメントつき）。証明には使わない。

## 記号の決定
- V:=H^0(X,K)^*、Λ_X（閉路の周期の群）、Jac(X):=V/Λ_X、u=u_{p0}（Abel–Jacobi 写像）、A(D)（次数 0 の因子の像）、A_c（曲線 c の積分の汎関数）。
- Φ:H^{0,1}(X)→V、Φ[β](ω)=∫_X ω∧β。ρ:H^1_dR(X;R)→V、ρ[α]=Φ[α^{0,1}]。
- Π ⊂ H^1_dR(X;R)：整数周期の類、Π^{0,1}={[α^{0,1}]}。L_β：∂̄s=βs の解の層の直線束（滑らかには自明）。h_S、γ_S=∂̄h_S/h_S（線分）、h_c、γ_c（折れ線の鎖）。
- 鍵の符号：∫_X ω∧γ_c = −2πi∫_c ω（check_D.py 5 で数値確認）。Pic^0 ← H^{0,1}：[β]↦L_{2πiβ}（基礎3 の e(f)=exp(2πif)・e_j=e_i g_ij・命題 5.12 の c_ij=u_j−u_i と一致することを本文で確認）。Pic^0→Jac は [β]↦−Φ[β]。
- ℘：G_k=Σ'λ^{-k}、g2=60G4、g3=140G6、Ψ=[℘:℘':1]、E_Λ={y^2w=4x^3−g2xw^2−g3w^3}（斉次座標 [x:y:w]。w は A〜C の z と衝突しないよう w にした）。
- マクロ：\providecommand{\dR}、\Aut、\SL を partD.tex 冒頭で定義（pre_sanshu01.tex に集約してよい。\dR は pre の注記で「未使用なので置かない」とされていたが、D で使う）。\Jac \Sym \Div \Res \ord \tK は既存のものを使用。

## 証明の設計（統合・査読のため）
- 埋め込み・標準写像：命題 D:prop:criterion（φ_L(x)=「x で消える切断の超平面」）と RR だけ。超楕円の (c) は ψ の正則性を除去可能特異点で、ψ^*O(1)≅O(g−1) を基礎3 定理 6.10 で。
- 周期の格子性：正値性（Re η 完全 ⇒ η=0）から Λ_X が V を張る。離散性は Π の離散性（有限個の閉路で検出）と Λ_X⊂ρ(Π)。逆の包含 ρ(Π)⊂Λ_X は u=∫α mod Z の正則値の等位集合で Stokes（Sard は基礎1 定理 2.14【文献】を引用）。
- Abel：Forster §20 型。線分ごとに h_S=(z−b)/(z−a)（近傍）を切り落として作り、Φ[γ_c]=−2πiA_c。主因子 ⟺ ∂̄u=γ_c u が C^× 値で解ける ⟺ [γ_c]∈2πiΠ^{0,1}。H_1(X;Z) は使わない（注意で言及のみ）。
- Jacobi：全射性は L_β（局所自明は ∂̄-Poincaré）と C:cor:meromsec、deg L_β=0 は dlog の留数。逆問題は RR で ℓ(D0+g p0)≥1。
- 種数 1：Abel–Jacobi 写像は局所双正則＋単射（Abel と ℓ(p)=1）。℘ は (a) 格子和の収束から (e) 半周期まで証明し、Ψ は L(3[0]) の線形系＝定理 D:thm:embed の場合。トーラスの同型は F^*dz'=a dz から（被覆空間論を使わない）。

## 自信のない箇所
- 文献の章番号（Forster §14/16/17/20/21、Griffiths–Harris 第2章 §2、Miranda 第VII・VIII章、Hartshorne IV.3–IV.5、Farkas–Kra 第III章）は記憶によるもので\tQ を付けた。Forster の Abel の証明が本文の「線分の関数」と同じ方式であることも記憶による（back.tex で「書き直したもの」と記述）。
- 補題 D:lem:level で、正則値の逆像（コンパクト 1 次元多様体）を円周の和として閉路とみなす点は Milnor を【文献】として引いた。X_ε の測度の収束は「u^{-1}(s0) が測度 0」で済ませた。
- 注意 D:rem:kiso3(ii)（平坦 U(1) 接続の同値類が H^1_dR(X;R)/Π と一致）は注意としての記述で、細部（滑らかに非自明な平坦束がないこと）は証明していない。
- 例 D:ex:g23(ii) の「種数 3 の非超楕円曲線の標準像は 4 次曲線」は埋め込みの次数からの帰結として述べた（平面 4 次式で切り出されることは言っていない）。
- back.tex の「前提の巻の番号一覧」「【文献】一覧」は D の分だけ。A〜C の分は統合時に合併する（% コメントで明示）。
