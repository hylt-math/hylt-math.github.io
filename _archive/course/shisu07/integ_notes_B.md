# integ_notes_B.md — 担当 B（§3 Mellin 変換と重みつき b Sobolev 空間、§4 Fredholm 性）

## 成果物
- `partB.tex`（§3・§4 本文）、`solB.tex`（解答 6 問）、`check_B.py`（数値確認、`python3 check_B.py` で ALL OK）、`build_B.sh`（main_B.tex → build_B/）。
- ビルド（main_B = front + A + B）：errors 0、overfull 0、undefined refs 0、multiply 0、57 頁。
- 頁（main_B での位置）：§3 = p.28–37（10 頁）、§4 = p.38–50（13 頁）、B の解答 = p.53–57（約 5 頁）。計 約 28 頁。
- 問題 6 問（★3）：§3 `B_gamma`[基本]、`B_noncpt`[★標準]、`B_Hb`[標準]；§4 `B_agmon`[★標準]、`B_blap`[★標準]、`B_jordan`[標準]。

## ラベル一覧（すべて \ref 可）
§3: B:sec3, B:ss:mellin, B:prop:planch（Mellin Plancherel：(a) 等長・全単射、(b) 反転、(c) 帯で正則・境界値）, B:prop:PW（Paley–Wiener：(a) x>1 で 0 なら上半平面 Imλ>−α で正則、(b) 逆）, B:ss:Hb, B:def:Hb（H^k_b は完全な b 計量での完備化、x^αH^k_b、‖u‖_{α,k}=‖x^{-α}u‖）, B:eq:snorm（‖v‖_{s,ξ}）, B:eq:binom, B:lem:Yspec, B:prop:Hbcyl（(a) 直積公式、(b) B:eq:Mnorm Mellin–固有展開ノルム＋逆、(c) 𝓜(I(P)u)=I(P,λ)𝓜u）, B:eq:Mnorm, B:prop:Hbbasic（(a) 掛け算 C^k_b、(b) 包含、(c) Diff_b 有界、(d) 襟の X と Z）, B:ss:loc, B:eq:pou, B:eq:transplant, B:fig:pieces, B:eq:almostorth, B:def:Hneg（負の階数 = 双対）, B:lem:loc（区切りごとのノルム (a)(b)(c)）, B:ss:cpt, B:prop:cpt（α'>α, k'>k でコンパクト）。
§4: B:sec4, B:ss:param, B:lem:paramnorm, B:prop:agmon（パラメータつき楕円評価）, B:eq:Qeta, B:eq:Nprime, B:thm:specb（(a) |Reλ|≥R で一様可逆、(b) I(P,λ)^{-1} 有理型・Laurent 主要部は有限階数で値域滑らか、(c) spec_b 離散・帯ごとに有限）, B:eq:Iinv, B:ss:model, B:prop:model（模型 I(P) の逆、許される重み）, B:fig:line, B:ss:reg, B:lem:mult, B:lem:int, B:lem:unif, B:prop:reg（b 楕円正則性：u∈x^αH^j_b（j 負可）, Pu∈x^αH^k_b ⇒ u∈x^αH^{k+m}_b＋評価）, B:ss:fred, B:thm:fred（Fredholm ⇔ 許される重み、核 ⊂ x^αH^∞_b、余核 ≅ Ker_{−α}P^*、指数は k によらない）, B:eq:apriori, B:cor:const（(a) 許される区間内で核・余核・指数が一定、(b) ind_{−α}P^*=−ind_αP）, B:ss:bcalc（\tC 概観、証明に不使用）。
問題キー：pr:B_gamma, pr:B_noncpt, pr:B_Hb, pr:B_agmon, pr:B_blap, pr:B_jordan。

## 確認した前巻の番号（/home/claude/ref で照合）
- 基礎4：定理 2.14(2)(4)(5)(6)、定理 4.14（楕円評価・任意整数 s）、定理 4.15（楕円正則性）、§5.1 (F2) 開写像定理・(F4) Riesz（単位球コンパクト⇒有限次元）、定理 5.8(b)(c)、定理 5.13（楕円作用素の Fredholm 性）、付録 補題 A.9（補間）、定理 A.13（固有値分解）。
- 指数定理3：定理 2.8（反転）、定理 2.9(b)(c)（Plancherel）、定義 2.15、命題 2.16(a)(c)。
- 指数定理6：補題 3.1 の証明 第 1 段・第 2 段（直積の円柱の共変微分）。
- A から使用：A:lem:Mellin, A:lem:Pj, A:prop:IP(a)(b)(d), A:prop:indfam(d)(e)(f), A:lem:Diffb(a)(c), A:prop:bT(b), A:prop:cylend(b), A:prop:specb(d), A:prop:dualw, A:lem:xpow, A:ex:dirac, A:ex:blap, A:ex:bops, A:def:allowed。

## 設計上の判断
1. H^k_b は「完全な b 計量（襟 {x<1/2} で dt²+g_Y）と直積型の束・接続」による完備化で定義。重みは x^{-α} を掛けて測る。
2. 負の階数は双対 x^αH^{-l}_b := (x^{-α}H^l_b)^*（共役線形）で定義し、すべて 𝒟'(X°) に入れて扱う。P は超関数に (Pu,φ)=(u,P^*φ) で作用。
3. 正則性は「区切り」：t∈[T,T+2] の切り落とし χ_T を閉多様体 N=(ℝ/8ℤ)×Y に平行移動（u^{♯T}(s)=u(T+1+s)）し、N の上の作用素 \tilde P^{(T)}=I^♮+R_T（|R_T| = O(e^{-T})）の一様楕円評価で各区切りを処理し、ほぼ直交性で足す。T_0 は §3 では「≥4 の任意の整数」で、§4 で作用素に応じて大きくとり直す（補題 B:lem:loc の定数は T_0 による）。内部は Q=ρP^*P+(1−ρ)(1+Δ)^m の楕円評価。
4. spec_b の離散性：Agmon の方法（S¹×Y の上の Q_η）で |Reλ| 大での一様可逆性 → A:prop:specb(d) の仮定 spec_b≠ℂ を確保 → 有限階摂動 F と det M(λ) による解析的 Fredholm 理論（連結性の議論で det M≢0）。Laurent 係数の値域の滑らかさは I·I^{-1}=1 の負冪係数比較＋楕円正則性。
5. Fredholm の必要性は Weyl 列 u_n=x^{iλ_0}n^{-1/2}φ(t/n)v_0（n=4^l で台が交わらない）。
6. 新マクロ（partB.tex 冒頭で \providecommand）：\Zc (=Z), \Nc (=N), \Cb (=C_b), \Ib (=I^♮)。統合時に pre_shisu07.tex に移してよい（A のマクロも \providecommand で重ねてある）。

## C（§5）への引き継ぎ
- 漸近展開の積分路移動には B:prop:PW(a)（x>1 で 0 の関数の Mellin 変換は Imλ>−α で正則）と B:prop:planch(c)（帯での正則性と境界値）、残りの評価に B:prop:PW(b)。
- I(P,λ)^{-1} の有理型性・Laurent 主要部の有限階数・値域の滑らかさは B:thm:specb(b)。各帯で有限個は (c)。|Reλ|≥R での一様評価 ‖I^{-1}f‖_{s+m,Reλ}≤C‖f‖_{s,Reλ} は (a)（積分路の縦の辺の処理や Mellin 側の L² 評価に使える）。
- Mellin 側のノルム同値 B:eq:Mnorm と 𝓜(I(P)u)=I(P,λ)𝓜u は B:prop:Hbcyl(b)(c)（x^αH^k_b(Z) の元に対して）。
- 模型の逆 B:prop:model、正則性 B:prop:reg（重みは改善しないことを §4 本文で注意済み）、Fredholm B:thm:fred、指数の区間内一定 B:cor:const。相対指数定理（跳び = 形式解の空間の次元）は C の仕事として本文で予告（% REF C:thm:relind。ラベル名は仮）。
- 問 B_blap(c) は「跳び 2r ⇒ dim Ker_{−ε}Δ = r」を §5 に予告。問 B_jordan は Jordan 型の 2 位の極と log 型の形式解の例（§5 の 𝓕(P,λ) の次元 2）。C の例として再利用可。
- (log x)χu ∈ x^{α−ε}H^k_b（問 B_Hb(c)）は log 項の重みの損失の基本事実。

## D（§6〜§7）への引き継ぎ
- Dirac 型 D^+=σ(x∂_x+A) の Fredholm 性は B:thm:fred を A:ex:dirac の spec_b に当てはめればよい（重み 0 で Fredholm ⇔ Ker A=0、0<|α|<δ で常に Fredholm）。余核の同定は B:thm:fred(b) と D^-=(D^+)^*。
- 問 B_agmon(c)：模型の逆のノルム = 1/dist(−α, spec A)。

## 統合時の注意
- front.tex の §3〜§4 に関する % REF は、上のラベルで解決できる（B:sec3, B:sec4 など）。
- B の本文には C・D のラベルへの \ref はない（% REF コメントのみ：C:sec5 ×5、C:thm:asym ×1、C:thm:relind ×3、D:sec6 ×1）。C・D の実際のラベル名に合わせて本文の「§5」「§6」の言及を \ref に置き換えるとよい。
- ★問題：B_noncpt、B_agmon、B_blap。
- B:ss:bcalc の Melrose の本の章番号には \tQ（記憶に基づく）を付けてある。
- pre_shisu07.tex、front.tex、partA.tex、solA.tex は変更していない。A への指摘：特になし（A:prop:specb(d) の仮定は B:thm:specb(a) で確保した旨を §4 本文に記載）。
