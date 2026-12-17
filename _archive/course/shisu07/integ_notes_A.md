# 指数定理7 担当 A 統合メモ（front.tex・partA.tex（§1〜§2）・solA.tex）

## 状態
- front.tex、partA.tex、solA.tex、check_A.py、build_A.sh 完成。
- `./build_A.sh`：errors 0 / overfull 0 / undef refs 0 / multiply 0 / rerun 0、underfull 14（目に見える崩れなし）、31 頁（main_A.pdf）。
- `python3 check_A.py` → ALL OK（38 項目）。
- 問題 6 問：A_mellin［基本］、A_halfline2［★標準］、A_bdf［基本］、A_cone［★標準］、A_bLap［標準］、A_dbar［標準］。★2。
- 「前提と読み方」の ★問題一覧と 7 節の地図（表・図）の §3〜§7 部分は文章＋`% REF` のまま。統合時に \ref と ★問題名を入れる。
- \kisoprobtotal は front の「問題のレベル」で使用（pre_shisu07 の定義に従う）。

## 定義したラベル（すべて A: で始まる）
front: A:tab:conv（この巻の規約表）
§1: A:sec1, A:ss:toy, A:eq:conj, A:lem:ode, A:prop:line, A:eq:twoweight, A:prop:halfline, A:fig:halfline,
A:ss:euler, A:def:Mellin, A:lem:Mellin, A:fig:mellin, A:prop:cyl, A:rem:shisu6, A:ex:twoend, A:ss:why, A:ss:main, A:ss:map, A:fig:map
§2: A:sec2, A:ss:bdf, A:def:bdf, A:lem:bdf, A:ss:Vb, A:def:Vb, A:prop:Vb, A:def:bT, A:prop:bT, A:eq:framechange, A:def:bTs, A:eq:dxx,
A:ss:bmetric, A:def:bdens, A:lem:muY, A:lem:xpow, A:def:bmetric, A:prop:cylend, A:rem:hatX, A:tab:corr,
A:ss:bdiff, A:def:Diffb, A:eq:Plocal, A:lem:Diffb, A:prop:bsymb, A:def:belliptic, A:ex:bops,
A:ss:indicial, A:lem:restr, A:def:indfam, A:prop:indfam, A:lem:Pj, A:def:indop, A:prop:IP,
A:ss:specb, A:lem:invC, A:def:specb, A:prop:specb, A:def:allowed, A:prop:dualw, A:ex:dirac, A:ex:blap, A:ex:cone, A:ex:discdbar
問題: A_mellin, A_halfline2, A_bdf, A_cone, A_bLap, A_dbar

## 確かめた前の巻の番号（/home/claude/ref/*.txt で確認）
- 基礎1 補題 3.2(c)（Hadamard）
- 基礎4 定義 3.1・3.3・3.5・3.8、命題 3.4(1)（主シンボル：t^k の係数、σ(∂)=iξ）、命題 3.6、定理 2.14、4.14、4.15、定義 5.1、補題 5.2、定理 5.7、5.8、5.13、命題 5.17（d/dx+a(x) の指数 ½(sgn a_+ − sgn a_-)）、付録 補題 A.8、A.15、定理 A.13
- 指数定理3 §2 の Fourier 規約 ŵ(ξ)=∫e^{-itξ}w、定理 2.8、2.9、定義 2.15、命題 2.16(f)
- 指数定理6 表 1（規約）、例 1.6・1.7、問 3（A_halfcyl ★）、問 4（A_cyl ★：平坦な円柱、余核 h(a)）、定義 2.1、命題 2.3、定理 2.10、命題 2.11、補題 2.16・2.19、命題 2.20、定義 2.21、系 2.22、注意 2.23、定理 3.14、定理 3.18
- 論文 sec10 の予想 conj:index (I1)〜(I4)（§1 A:ss:why で \tK つきで言及）

## 規約（§2 冒頭の keybox と front の表 A:tab:conv に同じものを書いた）
- 境界定義関数 x、襟 [0,1)_x×Y（x に合わせた襟）。t=−log x、∂_t=−x∂_x。境界は t→+∞。
- Mellin：𝓜u(λ)=∫_0^∞ x^{−iλ} u dx/x = ∫ e^{iλt} u(e^{−t}) dt（指数定理3 の Fourier で ŵ(−λ)）。
  𝓜(x∂_x u)=iλ𝓜u、𝓜(x^γ u)(λ)=𝓜u(λ+iγ)、‖x^{−α}u‖²_{L²_b}=(1/2π)∫_{Imλ=−α}|𝓜u|²。
- 指標族 I(P,λ)=(x^{−iλ} P x^{iλ})|_Y、I(x∂_x,λ)=iλ。I(P)(x^{iλ}v)=x^{iλ}I(P,λ)v。
- specb(P)={λ: I(P,λ) 非可逆}。x^{iλ}(log x)^k v ∈ x^α L²_b（境界付近）⇔ −Imλ>α。
- 許される重み α ⇔ α ∉ −Im specb(P)。α が P で許される ⇔ −α が P^* で許される。specb(P^*)=conj specb(P)、I(P^*,λ)=I(P,λ̄)^*。
- 指数定理6 との対応（表 A:tab:corr）：x=e^{u−1}、t=1−u、∂_u=x∂_x、円柱端 Z_- は x→0。D^+=σ(x∂_x+A)、D^-=(−x∂_x+A)σ^{−1}、specb(D^+)={iμ: μ∈spec A}、許されない重み = −spec A、重み 0 が許される ⇔ Ker A=0。

## 設計判断
- 襟の存在（補題 A:lem:bdf）は \tC（Hirsch 第4章§6 を引用）。境界定義関数の比は正の滑らかな関数。
- 「完全な b 計量」（定義 A:def:bmetric）は襟の上で dx²/x² + g_Y（積型）と定義。一般の b 計量は A_bLap で扱う。
- §1 は半直線・直線・円柱の常微分方程式で、重み・指標根・指数の跳びを先に見せる構成。命題 A:prop:halfline が相対指数公式の最小の例。
- 例 A:ex:twoend：両端の重み α_+=α、α_-=−α で指数 #{α<λ<−α}−#{−α<λ<α}。α=ε>0 で −dim Ker A（指数定理6 問 4 の −h(a) と一致）。
- \tK（【予想】赤字）は front.tex・partA.tex で \providecommand。pre_shisu07.tex は変更していない。他に \Vb, \bT, \bTs, \Diffb, \Mel, \specb, \Lb, \Hb, \sigb, \bdd も \providecommand（両ファイル冒頭）。

## 後の担当への申し送り
### B（§3〜§4：b 計算・Fredholm）
- 本文中の `% REF B:thm:fred B:cor:const`（Fredholm ⇔ 許される重み）、`% REF B:sec3`・`B:sec4` を前提に書いた。B:thm:fred の主張は「P が b 楕円型で α が許される重み ⇔ P: x^α H^m_b → x^α L²_b が Fredholm」（コンパクト X）。
- Plancherel は Y 値（L²(Y) 値）で使う想定。H^k_b の定義は B に任せた（§2 では \Hb マクロだけ用意、x^α H^m_b の記法）。
- 命題 A:prop:indfam(e)：実数 ξ で I(P,ξ) の (ξ,η) についての最高次の部分は b 主シンボル σ_b(P)(y;ξ dx/x+η)。よって P が b 楕円型なら I(P,ξ) はパラメータ ξ つきで楕円型（虚部が有界な帯への拡張とパラメータつき評価は B で示す）。I(P,λ)^{−1} の評価に使う。
- 命題 A:prop:specb(d) は specb(P)≠ℂ を仮定している。B で「b 楕円型なら specb は離散」（A:ss:main の (I)）を示すこと。
- 命題 A:prop:dualw（双対の重み）と命題 A:prop:IP(b)（P=I(P)+xQ、xQ は重みを 1 上げる）を §4 の余核の同定・パラメトリクスで使う想定（本文に `% REF B:sec4` の注あり）。
### C（§5：漸近展開・相対指数）
- `% REF C:thm:asym`、`C:thm:relind`：相対指数 ind_α − ind_β = Σ_{−β<Imλ<−α} dim 𝓕(P,λ)（α<β）。符号・向きはこの形で予告した。
- 例 A:ex:blap で「dim 𝓕(Δ_g,0)=2 dim Ker Δ_Y」と予告済み（§5 で確かめると書いた）。𝓕(P,λ) の定義は C に任せた（x^{iλ}(log x)^k 型形式解の空間）。
- 問 A_halfline2 が相対指数の最小の例（指標根 ±im、跳び 1、m=0 で 2 重根・跳び 2）。
### D（§6〜§7：b-APS・対数接束）
- `% REF D:thm:bAPS`：ind_ε D^+ = ind D^+_APS、ind_{±ε} = ∫Âch − (η ± h)/2 と予告（§1 A:ss:main (V)、注意 A:rem:shisu6）。
- 指数定理6 との対応は表 A:tab:corr と例 A:ex:dirac を引けばよい。
- 例 A:ex:discdbar：平坦接続の ∂̄、P_a=z̄∂_z̄−a/2=½(x∂_x−A_a)、指標根 −i(k+a)、許されない重み a+ℤ、形式解 x^a z^k。§7（対数接束・留数）で使える。問 A_dbar も同じ。
- §1 A:ss:why で論文の予想（I1: Fredholm ⇔ すべての r_i∉ℤ）を \tK つきで引用。§7 で受けるなら表記を合わせること。
### 統合時
- front の ★問題一覧（現在 A_halfline2・A_cone のみ）と 7 節の地図（表・図 A:fig:map）の §3〜§7 を \ref に直す。
- \tK、b 記号マクロを pre_shisu07 に移すなら、front/partA の \providecommand はそのままで害はない。
