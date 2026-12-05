# 指数定理 第1巻：方針変更（2026-12-05、森の指示）

> 「証明については、方針だけでなく、詳細まで書いて、完全な証明の形で記載してください」

brief.md の「指数定理の証明は2つの考え方の骨格を示し、細部は出典に任せる」「証明の完全さより…を優先」を**撤回**する。この巻の**主定理（Atiyah–Singer の指数定理、Clifford 加群上の Dirac 型作用素の局所指数定理の形）を、熱核による方法で完全に証明する**。分量の上限も撤回（目安：全体 90〜130 ページ。問題数は 14〜18 問、★6〜7 のまま）。

## 「完全な証明」の基準
- 本文の定理・命題・補題は、**この巻と基礎1〜4 で証明済みの結果だけ**から、省略なく証明する（「同様に」「容易に分かる」で飛ばさない。評価の定数の扱い、収束、項の交換、極限の正当化まで書く）。
- 例外として、**基礎4 で【文献】扱いの解析的事実**（閉多様体上の Sobolev 空間の基本性質、楕円正則性の一般形、自己共役楕円作用素のスペクトル分解）と、**位相的な事実のうち主証明で使わないもの**（$w_2$ によるスピン構造の存在判定、Bott 周期性、K 理論の構成）は引用してよい。ただし引用したものは「主証明では使わない」か「基礎4 の〇〇を使う」と明記する。
- 主証明の論理の流れ（§4 の主張 → §5 熱核の構成と漸近展開 → §6 Getzler の再スケーリングと局所指数定理 → §4 の特殊化）に**穴がないこと**を最優先する。

## 新しい節構成（全7節）
- §1〜§4（担当 A、partA.tex・solA.tex・front.tex）：
  - §2 特性類：**分解原理は完全に証明**（不変多項式は対角行列上の値で決まる：対角化可能行列の稠密性と連続性から）。Chern–Weil の性質は基礎1 §10 の証明を参照。
  - §3 Clifford 代数・スピノル：代数的事実（Clifford 代数の構造、スピノル表現、カイラリティ、超トレースの公式 $\operatorname{str}(c_1\cdots c_n)$）を完全に証明。**Clifford 加群（$\Z/2$ 次数付き）と Clifford 接続、Dirac 型作用素**を定義し、局所的には $E\cong S\otimes W$（$W=\operatorname{Hom}_{\mathrm{Cl}}(S,E)$）と書けること、**相対曲率（ねじれ曲率）$F^{E/S}$** の定義と性質を完全に証明。Lichnerowicz の公式（一般化：Bochner–Weitzenböck $D^2=\nabla^*\nabla+\frac{\mathrm{scal}}4+c(F^{E/S})$）を完全に証明。spin$^c$・Kähler で $\sqrt2(\bar\partial+\bar\partial^*)$ が Dirac 型であることを完全に証明。
  - §4：主定理を **Clifford 加群の形**で述べる：$\operatorname{ind}D^+=\int_M\hat A(M)\operatorname{ch}(E/S)$（$\operatorname{ch}(E/S)=\operatorname{str}_W\exp(\frac{i}{2\pi}F^{E/S})$ の規約は §6 担当と一致させる）。証明は §5・§6 で行うと明記。4つの特殊化（Gauss–Bonnet–Chern、符号数、HRR、$\hat A$）は、主定理から**相対 Chern 指標 $\operatorname{ch}(E/S)$ を各場合に計算して完全に導く**（スピンでない多様体でも主定理が使える形なので、局所スピン構造の議論は不要になる）。
- §5（担当 B、partB.tex・solB.tex の §5 部分）：**熱核の構成と漸近展開（完全な証明）**。一般化 Laplacian $H=\nabla^*\nabla+\mathcal F$ に対し：正規座標での形式解（Minakshisundaram–Pleijel の漸化式、$a_j$ の存在と一意性）、切り落としによるパラメトリクス、Volterra 級数（Duhamel）による真の熱核の構成と収束の評価、熱核の一意性と滑らかさ、$e^{-tH}$ のスペクトル表示との一致（基礎4 のスペクトル分解を使う）、漸近展開 $k_t(x,x)\sim(4\pi t)^{-n/2}\sum t^ja_j(x,x)$ の剰余評価、McKean–Singer（基礎4 §7.2 を参照し、Dirac 型作用素に合わせて確認）、系：$\operatorname{ind}D^+=\lim_{t\to0}\int\operatorname{str}k_t(x,x)$。例（$S^1$、$T^2$、$S^2$）は残す。
- §6（担当 C、partC.tex・solC.tex。新規）：**Getzler の再スケーリングと局所指数定理（完全な証明）**。Clifford 代数の対称化写像と次数フィルトレーション、Getzler 次数、正規座標と放射状平行移動による自明化、再スケーリング $\delta_\lambda$ のもとでの $\lambda^2\delta_\lambda H\delta_\lambda^{-1}$ の極限（調和振動子型作用素 $-\sum(\partial_i-\frac14R_{ij}x^j)^2+F^{E/S}$）の計算、**Mehler の公式の証明**、熱核の再スケーリング極限の存在（§5 の漸近展開との対応）、超トレースが最高次の Clifford 成分だけを拾うこと、結論として局所指数密度 $=[\hat A(M)\operatorname{ch}(E/S)]_{n}$（$\frac{i}{2\pi}$ の正規化と向きの符号まで確定）、主定理の証明の完成。
- §7（担当 B、partD.tex、solB.tex の §7 部分）：**K 理論による別の見方（概観、主証明には使わない）**と**展望**（現 partB の §6・§7 を統合して短くまとめ直す）。

## ファイルと規約
- main の順序：front、partA（§1–4）、partB（§5、`\setcounter{section}{4}`）、partC（§6、`\setcounter{section}{5}`）、partD（§7、`\setcounter{section}{6}`）、解答（solA、solB、solC）、back。
- ラベル接頭辞：A:、B:、C:、D:（問題キーは A_、B_、C_、D_）。他担当の参照は「§5 の定理（熱核の漸近展開）」のように書き `% REF-X: ラベル` を付ける。
- **§5 と §6 の接続（B と C で合わせる）**：§5 は「熱核 $k_t$ が存在し、正規座標で $k_t(x,y)\sim q_t(x,y)\sum_j t^j\Phi_j(x,y)$（$q_t$ は Euclid 熱核、剰余評価つき）」という定理を `B:thm:asym` のラベルで述べる。§6 はこの定理だけを使う。C は B の partB.tex を読んで記号を合わせる（B が書く前なら、この記号で書いておき、統合時に合わせる）。
- 旧草稿は v1draft/ に保存してある。表記規約（typo_brief.md、基礎の typo.md）は引き続き守る。
