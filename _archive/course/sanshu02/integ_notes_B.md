# 担当 B（§3〜§4、partB.tex・solB.tex）統合メモ

## 進捗（利用上限で止まったときの引き継ぎ用）
- [x] brief・check_B.py を読んだ
- [x] §3.1 平坦な線形代数（前任）
- [x] §3.2 C^n の標準計量（前任）
- [x] §3.3 一般の Kähler 計量への帰着（B:thm:kid）（前任）
- [x] §3.4 Laplacian（B:cor:lap）
- [x] §3.5 束係数・Nakano（B:thm:BKN）
- [x] §3 末（要点・つまずき・問題 3 問）
- [x] §4.1〜4.6、§4 末（問題 3 問）
- [x] solB.tex
- [x] check_B.py（全項目 True、`python3 -W ignore check_B.py` で約 5 分）
- [x] ビルド（wB/）：エラー 0、Overfull 0、B の未定義 0、多重定義 0（30 頁＝front＋§3〜§4＋解答。B の分は約 25 頁）

（2 人目の執筆者が 2026-12-19 に引き継ぎ。§3.1〜§3.3 は前任の原稿をそのまま使用）

## ビルドの注意
- 2026-12-19 時点で partA.tex が作業中で XeLaTeX エラー（`\cP` 未定義など）が出るため、wB/ では partA.tex・solA.tex を空にしてビルドした（A のラベルの未定義は数えない）。統合時に A が直っていれば問題ない。
- `\Delta_\dbar` は `\dbar=\bar\partial` のため添字にそのまま書くとエラー。partB では `\Delta_{\dbar}`、`\Delta_{\dd}` と括弧で書いた（他担当も注意）。

## ラベル一覧（B が定義）
- 節：B:sec3、B:sec4。小節：B:ss:flatalg、B:ss:flat、B:ss:reduce、B:ss:lap、B:ss:bkn、B:ss:hodgedec、B:ss:hsym、B:ss:ddbar、B:ss:frolicher、B:ss:examples、B:ss:lef11
- 式：B:eq:car、B:eq:adj、B:eq:flatadj、B:eq:dstarloc、B:eq:DpDpp、B:eq:harmpart、B:eq:green
- 補題：B:lem:flatadj、B:lem:flatcomm、B:lem:adjform、B:lem:normframe（正規化された正則枠 H=I+O(|z|^2)）、B:lem:green（Green 作用素の可換性）、B:lem:ddbar
- 命題：B:prop:flatkid（C^n の標準計量での恒等式）
- 定理：B:thm:kid、B:thm:BKN、B:thm:hodgedec、B:thm:lef11
- 系：B:cor:lap、B:cor:hsym、B:cor:frolicher
- 定義：B:def:Hpq（H^{p,q}(X) ⊂ H^{p+q}(X,C) と h^{p,q}）
- 例：B:ex:hodgepn（(1) CP^n、(2) トーラス、(3) 曲線、(4) 曲面）
- 注意：B:rem:H、B:rem:wherekahler、B:rem:dc（d^c=i(∂̄−∂)、[L,d^*]=d^c、[Λ,d]=−(d^c)^*）、B:rem:nonkahlerlap、B:rem:BKN、B:rem:bochner、B:rem:hodgeE、B:rem:hopf
- 図：B:fig:diamond（曲面の Hodge ダイヤモンド）
- 問題：pr:B_cone（★基本）、pr:B_nak1（標準）、pr:B_dc（標準）、pr:B_torus（★標準）、pr:B_ddbar（標準）、pr:B_pic（発展）。★は 2 問。

## 主張の正確な形（他担当が使う分）
- **B:thm:BKN（担当 C が使う）**：X Kähler（コンパクトでなくてよい）、(E,h) 正則 Hermite 束、Chern 接続 ∇ = D' + D''（D' = ∇^{1,0}、D'' = ∂̄_E。共変外微分 d_∇ を型で分けたもの）、曲率 F_E ∈ A^{1,1}(X, End E)。A^{p,q}(X,E) の内積は「形式の内積 ⊗ h」、L・Λ は形式の部分だけに作用、iF_E は「形式部分に iF_E∧、End E 部分を E に作用」。
  - (a) [Λ, ∂̄_E] = −i (∇^{1,0})^*、[Λ, ∇^{1,0}] = i ∂̄_E^*、[L, ∂̄_E^*] = −i ∇^{1,0}、[L, (∇^{1,0})^*] = i ∂̄_E。
  - (b) (∇^{1,0})^2 = 0、∂̄_E^2 = 0、∇^{1,0}∂̄_E + ∂̄_E∇^{1,0} = F_E∧。
  - (c) A^{p,q}(X,E) 上で Δ_{∂̄_E} − Δ_{∇^{1,0}} = [iF_E, Λ] = iF_E Λ − Λ iF_E（両辺とも A^{p,q}(E) を保つ）。Δ_{∂̄_E} = ∂̄_E∂̄_E^* + ∂̄_E^*∂̄_E、Δ_{∇^{1,0}} = ∇^{1,0}(∇^{1,0})^* + (∇^{1,0})^*∇^{1,0}。partC の (C:eq:BKN) と同じ形・同じ符号であることを確認済み。
  - 直線束で h(e,e) = e^{−ψ} なら A = −∂ψ、F_L = ∂∂̄ψ、iF_L = i∂∂̄ψ、c_1(L,h) = (i/2π)∂∂̄ψ（注意 B:rem:BKN(2)）。n=1 で iF_L = cω なら [iF_L,Λ] は (0,0) で −c、(1,0)・(0,1) で 0、(1,1) で +c（問 B_nak1、check [P3]）。
  - Bochner の論法（注意 B:rem:bochner）：Δ''u = 0 なら 0 = ‖D'u‖² + ‖D'^*u‖² + ([iF_E,Λ]u,u)。
- **B:cor:lap**：(a) ∂∂̄^*+∂̄^*∂ = 0、∂̄∂^*+∂^*∂̄ = 0；(b) Δ_∂ = Δ_∂̄、Δ_d = 2Δ_∂̄ = 2Δ_∂；(c) Δ_d は L、Λ、Π^{p,q}、d、∂、∂̄、d^*、∂^*、∂̄^*、複素共役と可換；(d) コンパクトなら 3 つの Laplacian の核は一致し ∂u=∂̄u=∂^*u=∂̄^*u=0 と同値、Π^{p,q}u、ū、Lu、Λu も調和。
- **B:thm:hodgedec**：(a) \cH^k = ⊕ \cH^{p,q}；(b) H^k(X,C) = ⊕ H^{p,q}(X)、H^{p,q}(X) の類はただ 1 つの調和形式で代表され、それは (p,q) 型（h ↦ [h] が \cH^{p,q} ≅ H^{p,q}(X)）；(c) conj(H^{p,q}) = H^{q,p}；(d) [α] ↦ [α]_∂̄ は well-defined な同型 H^{p,q}(X) ≅ H_∂̄^{p,q}(X) ≅ H^q(X,Ω^p)。H^{p,q}(X) は「d 閉な (p,q) 形式で代表される類」（B:def:Hpq）。partC 29 行の書き方と一致。
- **B:cor:hsym**：(a) h^{p,q}=h^{q,p}=h^{n−p,n−q}；(b) b_k = Σ h^{p,q}、奇数次 Betti 数は偶数；(c) 正則形式は閉、H^0(Ω^p) → H^p(X,C) 単射；(d) h^{p,p} ≥ 1、[ω^p] ≠ 0。
- **B:lem:ddbar**：(a) d 閉な (p,q) 形式について d 完全 ⟺ ∂ 完全 ⟺ ∂̄ 完全 ⟺ ∂∂̄β（β ∈ A^{p−1,q−1}）；(b) 実の d 完全な (1,1) 形式は i∂∂̄φ（φ 実）、同じ類の実の閉 (1,1) 形式は i∂∂̄φ だけ違う。c_1(L, h e^{−2πφ}) = c_1(L,h) + i∂∂̄φ。
- **B:cor:frolicher**：(a) d_1 = H^a(d) = 0（Dolbeault 同型のもとで (−1)^a[∂α]）；(b) dim H^k = Σ dim H^a(Ω^b)；(c) E_1 で退化（スペクトル系列の一般論は基礎3 §7.5 の引用）。
- **B:thm:lef11**：X コンパクト連結 Kähler、c ∈ H^2(X,Z)。(i) c = c_1(L) ⟺ (ii) c_C ∈ H^{1,1}(X) ⟺ (iii) H^2(X,O) での像が 0。h^{0,2}=0 なら c_1 全射。後の注意 (2)：c_C が実の閉 (1,1) 形式 η で代表されれば c_1(L,h) = η となる h がとれる（D の D:cor:hodge 用。D は自分でも同じ議論を書いている）。

## 確かめた前の巻の番号（ref テキストで確認）
- 基礎1：§6.2 の内積の行列式、(26)(27)（共変外微分、d_∇(eΦ) = e(dΦ + A∧Φ)）、定義 8.12・問 72（d_∇^2 = F∧）、例 5.31（CP^n の Betti 数、【文献】）、§5 の要点（トーラス b_k）。
- 基礎2：命題 1.9・1.17、定理 6.2（Chern 接続、(10) A = H^{-1}∂H）、注意 6.3（H' = g^*Hg）、命題 6.4（F = ∂̄(H^{-1}∂H)、(1,1) 型）、命題 6.5（双対束の曲率 −F^T）、(11)（直線束 A=∂log h、F=∂̄∂ log h、c_1 = (i/2π)F）、定義 6.12、命題 7.4（[ω^k] ≠ 0）、例 7.5（Hopf）、命題 7.11・注意 7.12。
- 基礎3：定理 5.10（Dolbeault）、§5 の Ψ、定理 6.2（c_1 の de Rham 代表）、(26)、命題 6.9（H^k(X,C)→H^k(X,O) は [ω]↦[ω^{0,k}]）、§6.4 の予告（(1,1) 定理）、§6.4 の定理 6.10 の後（Pic(CP^n) の【文献】）、例 6.11（トーラスの Pic^0）、§7.5（2 つのスペクトル系列）、系 7.9、例 7.13（H^1(d) = −[∂α]）。
- 基礎4：定理 6.2、注意 6.3（Green 作用素）、系 6.4、定理 6.7、定理 6.10(a)（\bar⋆ で \cH^{p,q} ≅ \cH^{n−p,n−q}）、例 6.14（トーラス、(18)）、問 20、定理 7.1・7.2。
- 三種の神器1（../sanshu01/build/sanshu01.aux）：定義 4.9（種数 g = dim H^1(O)）、定理 5.11（Serre 双対）、定義 5.22（deg L）、系 5.23（L ≅ O((s))）、定理 6.2（曲線の Hodge 分解）。

## 他担当の主張の使い方
- A：A:prop:sl2（[L,Λ]=H の照合）、A:ex:fs（CP^n は Kähler）、A:tab:conv（front の規約表、前任から）、A:sec2。
- C：C:sec5、C:sec6、C:thm:lefhyp（超曲面の Hodge 数への言及だけ）。
- D：D:sec7、D:cor:hodge（言及だけ）。

## マクロ
- partB 冒頭で \providecommand：\Dp（D'）、\Dpp（D''）、\dc（d^c）。統合時に pre_sanshu02.tex へ。psmallmatrix（mathtools）を注意 B:rem:hopf で使用。

## 自信のない箇所・【要確認】
- 注意 B:rem:nonkahlerlap：Hopf 曲面の h^{0,1}=1、h^{1,0}=0 の出典（BHPV 第 V 章）は章番号を確認していない（\tQ を付けた）。
- 注意 B:rem:hopf：Iwasawa 多様体の出典を Griffiths–Harris 第 3 章 §5 とした（\tQ）。「コンパクト複素曲面では正則形式は閉」は\tC で出典なし。
- B:cor:frolicher の後：「Iwasawa 多様体の Frölicher は E_2 で退化、E_1 ではしない」は\tC（出典 GH 第 3 章 §5、\tQ）。
- B:cor:frolicher(a) で「細かい分解の間の射がコホモロジーの同型と両立する（基礎3 §5）」と書いた。基礎3 §5 にこの関手性が明示されているかは未確認（例 7.13 は a=1 の直接計算）。統合時に基礎3 の該当番号があれば差し替えたい。
- 問 B_pic(a) の解答で「基礎3 §6.4（定理 6.10 の後）で【文献】としていた主張」と書いた（基礎3 の 2905 行付近）。
- check_B.py の [3] は前任の版が Kähler の場合に False を返していた（記号の簡約の問題と思われる。平坦・単純な計量では True）。1 点のジェットを厳密な有理数で計算する方式に書き直し、True（非 Kähler では False）を確認。[4'] を追加（平坦でない Kähler 計量の一般の点で E 係数の Kähler 恒等式）。
