# 担当 C（§5 漸近展開と相対指数定理）統合メモ

## 成果物
- partC.tex（§5 本文、PDF の 50〜66 頁、約 16.5 頁）、solC.tex（解答、73〜77 頁、約 4.5 頁）。
- 問題 5 問（★2）：C_formal［基本］、C_twoend［★標準］、C_blap［★標準］、C_frob［標準］、C_adj［標準］。
- build_C.sh（main_C.tex・build_C/）：エラー 0、Overfull 0、未定義参照 0、多重定義 0（Underfull 40、うち C の分は軽いもの 11）。
- check_C.py：数値・有理数の検算 87 件すべて通過（Mellin・留数の符号、(5.1) の公式、Hankel 階数、各問の数値）。

## ラベル一覧（C:）
C:sec5, C:ss:formal, C:lem:Ilog, C:eq:Ilog, C:def:formal, C:eq:formaleq, C:def:tau, C:lem:tau,
C:prop:formal, C:ss:asym, C:def:Ecal, C:lem:smooth, C:cor:Ecal, C:lem:indep, C:lem:xQ,
C:lem:model, C:fig:contour, C:thm:asym, C:ex:shift, C:rem:kerexp, C:ss:relind, C:thm:relind,
C:cor:split, C:ss:ex, C:ex:dirac, C:ex:blap, C:ex:jordan。問題は pr:C_formal ほか。
- B が `% REF` で予告した C:thm:asym、C:thm:relind、C:sec5 はこの名前で定義済み。統合時に \ref に置き換えてよい。
- D のラベルへの \ref はない（`% REF D:thm:bAPS` 1 か所、C:ex:dirac の末尾）。

## 確かめた前の巻の番号（/home/claude/ref で確認）
- 基礎4：定義 5.1（Fredholm・代数的余核）、補題 5.2（値域は閉）、例 5.3（有限次元）、定理 5.8(b)（コンパクト摂動）、定理 4.15（閉多様体の楕円正則性）。
- 指数定理6：定義 2.21（拡張 L² 解・極限値）、定理 3.18(d)（h∞(D̂+)+h∞(D̂−)=h）、命題 7.9（極限値の空間は半分の次元）。

## 新しいマクロ（partC.tex 冒頭の \providecommand。pre_shisu07.tex へ集約するなら）
\cF（\mathcal F）、\Res、\pp（主要部）、\Hank（\mathbf H）。\cE は pre に既存のものを使用。

## 設計上の判断
1. 形式解の空間 𝓕(P,λ0) は「x^{iλ0}Σ(log x)^k v_k 型の I(P) の解」で定義し、留数写像 τ = −i Res(x^{iλ}·) で
   主要部の空間 𝒫(P,λ0) と同型（C:prop:formal）。次元は Laurent 係数の block Hankel 行列の階数。
2. brief の漸近展開の形（和は帯の指標根だけ、余りは x^β）は β ≤ α+1 でのみ正しい。β−α>1 では xQ が指数を −i ずつ
   ずらした項（Σ_α(P) の点）と、ずれた指数が指標根と重なるときの log x を生む（C:ex:shift、問 C_frob）。
   そこで C:thm:asym は (a) β≤α+1（形式解の和）と (b) 一般の β∉−Im Σ_α(P)（Σ_α の点を指数とする展開）に分けた。
3. C:thm:relind は brief の「Green の公式（境界対）」ではなく、D={u∈x^αH^m: Pu∈x^βL²}=x^βH^m⊕χ𝓕（β≤α+1）と
   コンパクト摂動（基礎4 定理 5.8(b)）で証明した。境界対の方法は【文献】の注意として触れただけ。
4. 符号：ind_α − ind_β = Σ_{−β<Imλ<−α} dim𝓕（α<β）。A の予告（integ_notes_A の形）と一致。修正不要。

## 他の担当との整合（直す必要なし、確認のみ）
- A:ex:blap の dim𝓕(Δ,0)=2 dim Ker Δ_Y：C:ex:blap で確認。ind_{−ε}Δ = r（B_blap(c) の予告どおり）。
- A:ex:twoend の予告 ind_α = #{α<λ_j<−α} − #{−α<λ_j<α}：問 C_twoend(c) で導いた。
- B_jordan：dim𝓕(P,ik0)=2 を C:ex:jordan と問 C_formal(c) で Hankel 階数から確認。
  solB の B_jordan(c) 解答末尾「(b) の極の位数・階数の和（NΠ と −iΠ）と対応」は、この例では 1+1=2 で合うが、
  一般には dim𝓕 は階数の和ではなく Hankel 行列の階数（命題~C:prop:formal(b)）。統合時に「§5 の命題 C:prop:formal(b)
  の Hankel 行列の階数」と言い換えるとよい（任意）。
- 問 B_gamma(b)（e^{−x} の Taylor 展開）は C:ex:shift から参照。

## D への申し送り
- Dirac 型（C:ex:dirac）：dim𝓕(D^+, iμ) = dim V_μ（極は 1 位）、ind_{−ε}D^+ − ind_εD^+ = h = dim Ker A
  （0<ε<A の 0 でない固有値の絶対値の最小）。§6 の ind_{±ε} = ∫ − (η ± h)/2 の差と合う。
- u∈Ker_{−ε}D^+ は u = χφ_0 + w（φ_0∈Ker A、w∈x^εH^∞_b）（C:thm:asym(a)）。φ_0 が指数定理6 の「極限値」。
  C:cor:split(a) を D^+、D^- に使うと h∞(D^+) + h∞(D^-) = h（指数定理6 定理 3.18(d) の b 版）。
- 形式的に自己随伴な P では ind_{−ε}P = −ind_εP = d/2（C:cor:split(b)）。
- 一般の核の元の展開は C:rem:kerexp、展開係数の一意性は C:lem:indep。
- 切り落とし関数 χ（x≤1/8 で 1、x≥1/4 で 0）は §5 を通して固定している。
