# integ_notes_C（担当 C：§5 座標変換と多様体上の擬微分作用素）

## ファイル
- partC.tex（§5、先頭 `\setcounter{section}{4}`、追加マクロは `\providecommand{\Os}`、`\Opt`、`\cD` のみ）
- solC.tex（§5 の解答 4 問）
- main_C.tex（partA・partB・partC と solA・solB・solC を \input）
- check_C.py（検算、fractions と numpy のみ）
- build_C/（ビルド出力）

## 分量
- §5：main_C.pdf の p.48〜68（約 21 頁）＋解答 約 3 頁。
- 問題 4 問（★2）：C_lin（基本）、C_d2（★基本）、C_comm（★基本）、C_torus（標準）。
- 図 1 枚：C:fig:kuranishi（(x,z) 平面の対角線の帯と対角線から離れた部分）。

## ラベル（D がそのまま使うもの）
- C:thm:coord（座標変換。(a) 存在・一意 (b) 線形・セミノルム評価 (c) 展開 b_α (d) 古典的・主シンボルの変換則）
- C:def:psidoM（(i) 台の離れた切り落としで平滑化、(ii) すべてのチャート・ψ1,ψ2 で局所シンボル a∈S^m）、Ψ^m_cl、Ψ^{-∞}
- C:prop:psidoMalg（(a) 包含 (b) 微分作用素 ∈Ψ^k_cl (c) 合成 (d) 形式的随伴）
- C:prop:kernelM（(a) Ψ^{-∞}=平滑化作用素⊂Ψ^m_cl (b) 対角線の外の核 K_A）
- C:def:prsymb（σ_m(A)∈S^{(m)}(M;E,F)、T^*M∖0 上の m 次斉次切断）、C:lem:prsymbwd、C:lem:prsymblocal
- C:thm:symbexact（(a) 核=Ψ^{m-1}_cl (b) Op_𝔇 が線形な右逆、|q_a(σ)|_k≤C‖σ‖_(k) (c) 積・随伴 (d) 基礎4 定義 3.3 と一致）
- C:def:sobM（データ 𝔇 による ‖u‖_s、Γ(E) の完備化）、C:thm:sobM（(1) データ不変 (2) 基礎4 §2.6 式 (7) と全実数 s で同値 (3) 包含・H^0=L^2 (4) Rellich (5) 埋め込み (6) 双対性）
- C:thm:bddM（(a) H^s→H^{s-m} (b) 平滑化はコンパクト (c) 低階はコンパクト (d) 合成・随伴）
- C:prop:normdep（(a) ‖Σ Op_{φa}(q_a,g_a)+R‖≤C(Σ|q_a|^{(m)}_k+‖K_R‖_(j))、k=2K(n)+n+1+⌈|s−m|⌉、j=⌈s−m⌉_+ + ⌈−s⌉_+ (b) ‖Op_𝔇σ‖≤C‖σ‖_(k) (c) 連続な族→作用素ノルムで連続）
- 補助：C:lem:clpoint, C:lem:homR, C:lem:offdiag, C:lem:linsubst, C:lem:regiter, C:rem:hormander, C:ex:d2,
  C:def:smoothing, C:lem:smoothloc, C:lem:chartchange, C:prop:localop, C:lem:opker, C:lem:localadj,
  C:prop:structure（局所化のデータ 𝔇=(U_a,φ_a,τ_a,ρ_a,χ_a) の定義もここ）, C:lem:compsmooth,
  C:eq:symbtrans, C:lem:smoothbd, C:lem:pullback, C:lem:locnorm, C:fig:kuranishi
- 記号：Op_φ(q,g)u := [Op(q)((gu)_φ)]^φ、局所表示 A^φ_{ψ1,ψ2}f := (ψ1A(ψ2 f^φ))_φ、m_φ（密度）、H_E,H_F（計量）。

## 他担当への参照（REF コメント）
- なし（D のラベルは参照していない）。A・B のラベルは \ref で直接参照（ビルドで未定義 0）。

## 引用（\tC・\tQ）
- (L7)（非線形の変数変換、Folland 第2章）\tC：定理 C:thm:coord の証明第 4 段、補題 C:lem:pullback。
- 方針と出典の段落：Hörmander III §18.1、Shubin 第I章 §4、Grigis–Sjöstrand 第4章、Kumano-go 第2章（\tQ：節番号未確認）。
- 注意 C:rem:hormander：Hörmander III 定理 18.1.17（\tQ、本文では使わない）。
- 基礎1 定理 2.29（1 の分割）、基礎4 定義 3.1・3.3・3.5、§2.6 式 (7)：番号は kiso-04-v2-ja.txt で確認済み。

## 検算（check_C.py、全項目 OK）
- Φ(x,x)=κ'(x)（厳密な有理数）。
- C_d2：a=ξ² で定理 C:thm:coord(c) の b_0,b_1,b_2 が連鎖律の結果 κ'²η²−iκ''η に一致（b_2=0）。多項式 κ、厳密計算。
- a=ξ³ でも b_0..b_3 が D³(f∘κ)=κ'³D³f−3iκ'κ''D²f−κ'''Df に一致（展開の剰余 0）。
- 連鎖律 (f∘κ)'' の確認。
- C_lin：アフィン変換の公式を数値積分で確認（誤差 1.6e-13）。
- 主シンボルの変換 σ(x,ᵗκ'η)（2 次元の非線形写像、有限差分、相対誤差 3.7e-4）。
- C_torus：トーラス上の掛け算の評価（乱数で 100 例）、Peetre の不等式（整数格子）。
- ビルド：xelatex 2 回、エラー 0、Overfull 0、未定義参照 0（main_C.pdf 75 頁）。

## 図の確認
- C:fig:kuranishi：pdftoppm -r 150 で p.52 を目視。帯・点線・ラベル・引き出し線に重なりなし。上の引き出し線は帯の中、下の引き出し線は帯の外を指す。

## 自信のない箇所
- 補題 C:lem:offdiag(b) のセミノルム指数 M'（命題 B:prop:kernel(a) の条件 M>m+|δ|+n から決めたが、偶数性など B の証明の細部とのずれがありうる）。
- 定理 C:thm:coord 第 3 段・補題 C:lem:smoothloc のセミノルム指数 j の式（B:lem:smoothker の証明の式から導いた）。
- 補題 C:lem:chartchange は一意性を主張しない（Op_{φ'}(q',g) は g_{φ'}≠0 の範囲でしか q' を決めない）。
- 定理 C:thm:sobM(6) の全射性は Riesz の表現定理と逆向きの評価による議論で、やや簡潔。
- 補題 C:lem:compsmooth(b) の核の滑らかさは、1 の分割と補題 C:lem:opker による議論でやや簡潔。
- 定理 C:thm:symbexact(b) の定数（|η|≥1/2 での比較）は粗い。
