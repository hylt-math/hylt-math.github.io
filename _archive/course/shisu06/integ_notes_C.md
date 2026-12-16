# 統合メモ（担当 C：§4・§6）

## 状況
- partC.tex（§4、`% ===== SPLIT: 以下 §6 =====`、`\setcounter{section}{5}`、§6）、solC.tex 完成。
- ビルド：`./build_C.sh` → build_C/main_C.pdf（front＋A＋B＋C＋solC で 70 頁、C の分は約 26 頁＋解答約 5 頁）。エラー 0・Overfull 0・未定義参照 0。
- 検算：check_C.py（持ち上げ族の超接続を Grassmann 代数で計算し、補題 C:lem:famlift (c)(d) の符号・定数と超越公式を数値で確認。有限次元の ∂_rG=(1+2t∂_t)H、Θ の下界、Poisson、S^1 の η(0)=1−2a（Mellin 積分と Hurwitz）、鋸歯状波、erfc 表示、sf の直接計算、Kato の例）。すべて一致。
- 問題：§4 5 問（★2：C_erfc、C_images）、§6 4 問（★2：C_gauge、C_findim）。計 9 問、★4。
- 統合時：`\setcounter{section}{5}` と SPLIT 行を外し、partD の §5 を間に入れる。

## 規約（A に従う）
- n=2m 偶数、dim Y=n−1。m は A と同じく n/2（brief の「m=n−1」ではない）。
- 族：定義 C:def:family。計量と γ を止め、接続 ∇_r=∇+ω_r（ω_r は歪 Hermite、γ と可換）だけ動かす。A_r=A+γ(ω_r)、Ȧ_r=γ(ω̇_r) は Hermite な束の写像。パラメータは r∈I（開区間）。
- 記号：G_r(t)=Tr(A_r e^{-tA_r^2})=Σλe^{-tλ²}、H_r(t)=Tr(Ȧ_r e^{-tA_r^2})=Σ(Ȧφ,φ)e^{-tλ²}、n^c(r)=#{j: 0≤λ_j(r)<c}。
- 複素変数は s（A と同じ）。

## 確かめた前巻の番号
- 指数定理1：定理 3.22、補題 3.17(c)（str_{E/S}）、命題 3.20(c)（F^{E/S}）、定義 3.21（ch(E/S)）、定理 5.23(b)、定理 5.25（a_0=id、C^l 誤差評価）、例 7.13。
- 指数定理5：§6.2 の設定、定義 6.5（φ：k 次に (2πi)^{-⌈k/2⌉}）、定義 6.9・6.10（第 2 基本形式・T）、定義 6.13（Bismut 超接続）、命題 6.21（Duhamel 展開）、命題 6.24（核の滑らかさ）、定義 6.25、補題 6.26(a)（str の巡回性）、定理 6.29(b)（η̃_t=φ str(dB/dt e^{-B²})、∂_t ch=−dη̃）、注意 7.1（非コンパクト底空間）、命題 7.8（‖η̃_t‖_{C^r}≤C）。
- 基礎4：§2.1（Fourier 級数の完全性）。

## ラベル一覧（正確な主張）
- C:def:data, C:rem:data, C:def:family, C:lem:trY, C:lem:lift（M=S^1×Y への持ち上げ、F̂=F⊕F、σ̂(a,b)=(−b,a)、D_φ(a,b)=(−δb+Ab, δa+Aa)、(c) 襟の加群との同一視）。
- C:prop:asym：(a) Tr(Be^{-tA²})=Σβ^B_i t^{i−(n−1)/2}+O(t^{N+1−(n−1)/2})、(b) Tr(Ae^{-tA²})=Σb_i t^{i−(n−1)/2}+O(t^{N+1−n/2})、(c) t≥1 で |Tr(Ae^{-tA²})|≤C'e^{-(t−1)δ²}、0≤Tr e^{-tA²}−h≤C'e^{-(t−1)δ²}。
- C:eq:mellin1：∫_0^∞ t^{(s−1)/2}λe^{-tλ²}dt=Γ((s+1)/2)sgnλ|λ|^{-s}。s=0 で √π sgnλ。
- C:prop:mero：η の有理型接続、極 n−2−2i、留数 2b_i/Γ((n−1)/2−i)；ζ_{A²}(0)=−h。
- C:thm:BF：(a) |Tr(Ae^{-tA²})|≤Ct^{1/2}（0<t≤1）。(b) 族で |∂_r^k G_r(t)|≤Ct^{1/2}（r はコンパクト集合、0<t≤1）、G、H、Tr e^{-tA_r²} は I×(0,∞) で滑らか。(c) ∂_rG_r=(1+2t∂_t)H_r。
- C:lem:famlift（証明の補題：持ち上げ族の熱核の分解、η̃_t=(1/2π)(Θ_φ G dφ − Θ̃_φ H dr)、ch の 2 次の部分 (t/π)Θ_φ H dφ∧dr）、C:eq:strs。
- C:cor:bvanish：b_0=…=b_{m−1}=0。
- **C:cor:etareg**：η_A は Re s>−2 で正則で、そこで η_A(s)=Γ((s+1)/2)^{-1}∫_0^∞ t^{(s−1)/2}Tr(Ae^{-tA²})dt（絶対収束）。とくに η_A(0)=π^{-1/2}∫_0^∞ t^{-1/2}Tr(Ae^{-tA²})dt。
- C:lem:poisson（Θ_a、Θ̃_a の Poisson 表示）、C:lem:saw、**C:prop:S1**：(a) 0<a<1 で η_{A_a}(0)=1−2a、a∈Z で η≡0；(b) ξ_{A_a}=1/2−{a}。
- §6：C:lem:res（レゾルベント摂動、spec の移動は ‖X‖ 以内）、C:lem:pert（(a) 区間 (a,b) の中の固有値の数は一定、(b) S=Σ_{λ∈(a,b)} f(λ) は C^1 で S'=Σf'(λ)(Ȧφ,φ)）。
- **C:thm:var**：(a) β_i(r)=(4π)^{-(n−1)/2}∫tr(Ȧ_r a_i^{(r)}) は i≤m−2 で 0、|t^{1/2}H_r(t)−β_{m−1}(r)|≤Ct；(b) ξ̇_r:=−π^{-1/2}β_{m−1}(r)。±c∉spec A_r（r∈J）なら ξ_{A_r}−n^c(r) は J で C^1、導関数 ξ̇_r；(c) そのような J、c が各点にある。とくに ξ mod Z は C^1。
- C:ex:S1var（A_a で Ȧ=1、β_0=√π、ξ̇=−1）、C:rem:dim1（n=2 で ξ̇=−(1/2π)∫tr Ȧ）。
- C:prop:varloc：ξ̇_r=∫_Y τ_r、τ_r は [Â str_{E_r/S}((i/2π)ω̇_r exp((i/2π)F^{E_r/S}))]_(n−1)（R×Y の直積加群 F̂ の上で）。**証明に定理 A:thm:main(b)（§5 で D が証明）を使う**。円周で ∫τ=−1。
- **C:def:sf**：許容分割 (s_k, c_k)（[s_{k−1},s_k] で ±c_k∉spec）について sf:=Σ(n^{c_k}(s_k)−n^{c_k}(s_{k−1}))。**規約：0 は非負に数える**（[0,c) を数える）。負→非負の横切りが +1。終点 q でちょうど 0 に着いた固有値は +1、始点 p で 0 から負へ出る固有値は −1。C:fig:sf。
- C:lem:sfwd（存在と well-defined）。
- **C:thm:sf**：ξ_{A_q}−ξ_{A_p}=sf(A_r)_{r∈[p,q]}+∫_p^q ξ̇_r dr。
- C:ex:S1sf：sf(A_a)_{[a_0,a_1]}=⌊a_1⌋−⌊a_0⌋=#{j: a_0<j≤a_1}。
- C:rem:cyl：円柱 [0,1]×Y、接続 du∂_u+∇_{ρ(u)}⊕∇_{ρ(u)}（ρ は端の近くで一定、ρ(0)=r_0、ρ(1)=r_1）で ind D^+_APS=sf(A_r)_{[r_0,r_1]}−h(A_{r_1})。主定理＋C:thm:sf＋∫_Xα=−∫ξ̇（C:prop:varloc の証明の第 2 段）から 3 行で出る。円周で例 A:ex:cyl と一致。
- 問題：pr:C_etascale, pr:C_erfc, pr:C_heatS1, pr:C_images, pr:C_reflect, pr:C_sfprop, pr:C_kato, pr:C_gauge, pr:C_findim。

## 担当 D への注意
- §5 の主定理の証明で使えるもの：C:cor:etareg（s=0 の積分表示）、問 C_erfc（η(0)=π^{-1/2}∫_0^T t^{-1/2}G dt+Σsgnλ erfc(√T|λ|)、および T→0 の極限 η(0)=lim Σ sgnλ erfc(√T|λ|)。後者は C:thm:BF(a) による）。必要なら本文で引用して構わない（問題番号でなく内容を再証明してもよい。2 行）。
- §7 の円柱の指数＝スペクトル流：C:rem:cyl に導出の骨格を置いた（核・余核の直接計算はしていない）。符号は円周の例 A:ex:cyl と一致する。§7 ではこれを引くか、詳しく展開してほしい。C:rem:cyl の末尾に `% REF: §7（D）` を置いてある。
- §6 の C:prop:varloc は主定理（§5）を前方参照している（本文に「§5 の主定理を使う」と明記、`% REF: §5 の D:thm:main`）。統合時、A:thm:main の参照を D:thm:main に替えるかは D・統合担当の判断で。

## 統合で直すもの（A・B へは手を入れていない）
- partA.tex の `% REF: §4 の C:cor:etareg`、`% REF: §6 の C:thm:var・C:thm:sf`、`% REF: §4 の S^1 の η の証明` は、それぞれ系~\ref{C:cor:etareg}、定理~\ref{C:thm:var}・\ref{C:thm:sf}、命題~\ref{C:prop:S1} に差し替え可能。
- partA の例 A:ex:cyl は η_{A_a}(0)=1−2a を【文献】としているが、C:prop:S1 で証明したので「§4 の命題~\ref{C:prop:S1} で証明する」に替えられる。
- partB.tex の `% REF:` 行（C:thm:sf）も同様。
