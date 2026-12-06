# 指数定理 第1巻 統合記録（integ.md）

日付：2026-12-06　担当：統合

## ファイル
- `main.tex`：`\input{pre_shisu01.tex}` → front → partA（§1–4）→ partB（§5）→ partC（§6）→ partD（§7）→ `\clearpage` + 「問題の解答」（solA, solB, solC, solD）→ back
- `solD.tex`（新規）：solB.tex にあった §7 の解答（D_koszul〜D_unified）を切り出したもの。solB のままだと解答の順が §5→§7→§6 になり問題の順と食い違うため。solB.tex は §5 の解答だけになった。
- `build.sh`：基礎4 と同じ形式。xelatex 2 回（Rerun 警告が残るときだけ 3 回目）、`build/` に出力し `shisu01.pdf` をコピー。エラー・Overfull・Underfull・未定義参照・多重定義・Rerun・ページ数を表示。
- `check_integ.py`：問題と解答の対応（キーと順序）、★の集合と front の★一覧、全ラベル参照の実在・重複ラベル、節ごとの問題数、REF コメントの残り、図表の数。
- `orig/`：統合前の front/partA–D/solA–C/back/pre_shisu01 のバックアップ
- `pages/`：pdftoppm -r 50 の全ページ画像（p-001〜p-100）と 8 ページずつの一覧（sheet_00〜12）
- v1draft/、wA/、Bsrc/、buildA–C/、check_A–C.* は使っていない。

## 最終ビルド
- エラー 0、Overfull 0、未定義参照 0、多重定義 0、Rerun 0（Underfull 69 は `\sloppy` による行の伸び。目視で問題なし）
- 全 100 ページ（PDF）。表紙（番号なし）＋前付け 1–4、規約 5、本文 §1–§7 は 6–84（79 ページ）、解答 85–94（10 ページ）、巻末 95–99
- 節ごとの開始ページ（印刷の番号）：§1 6、§2 9、§3 16、§4 29、§5 36、§6 58、§7 73
- 問題 20 問（★7、[発展] 2）。§1 1(★0)、§2 3(★1)、§3 3(★1)、§4 2(★1)、§5 3(★2)、§6 4(★2)、§7 4(★0)。解答 20、キーと順序が問題と完全一致。front の★一覧（\ref 7 個）と★付き問題の集合・順序が一致。
- 図 3（A：巻の地図、B：$S^2$ の熱トレース、D：$T^*S^1$ 上のシンボル）、表 7。
- 【要確認】（\tQ）は各担当の記載のまま：front 2、partA 6、partB 1、partD 6、back 21（多くは出典の章番号）。

## プリアンブルとマクロの集約
- front・partA・partB・partC・partD・solA 冒頭の `\providecommand` をすべて削除し、`pre_shisu01.tex` に集約：\Ahat \Lcl \Spin \Spinc \Cl \Clc \qc \cS \cK \inda \indt（\newcommand）、\scal \Ric \Pf \str \gr（\DeclareMathOperator。各担当の `\operatorname{...}` と同じ）。
- 定義の食い違い：なし（\str \Ahat \scal \Ric \Pf \Cl は A・B・C・D で同一定義、C の \rk は pre の \renewcommand と同一）。
- 未使用だった \Fol（A）、\grad \divg（C）、pre の \cF \cM \dR \jb は置かなかった。
- 外積の記号用に `\ext`（$\mathrm{ext}$）を追加（下記）。

## 整合（確認と修正）
### REF コメントの \ref 化（全 33 箇所、残り 0）
- partB（10）：∇*∇ の定義 → §A:ss:lich、$D^2$ の形 → 定義 A:def:cliffmod・定理 A:thm:lich（B が「§3 の Bochner--Weitzenböck の公式」と呼んでいたのを A の名前「一般化された Lichnerowicz の公式」に合わせ、別名として併記）、次数作用素とカイラリティ → 定義 A:def:cliffmod・補題 A:lem:relstr・定義 A:def:chirality、Dirac 型作用素の条件 → 命題 A:prop:diracbasic・定理 A:thm:lich、局所指数定理 → 定理 C:thm:local、Landau の例 → 例 A:ex:spinmod・定理 A:thm:lich・定理 A:thm:AS、Mehler → 定理 C:thm:mehler、Euler 形式 → 定義 A:def:euler・命題 A:prop:euler(d)・定理 A:thm:gbc、正規座標の小節 → §C:ss:normal。
- partC（16）：本文はすでに \ref 済みのものがほとんど。残っていた「§2」「§4」「§5 の Landau 準位の例」を定義 A:def:mult、定理 A:thm:gbc・A:thm:sign、例 B:ex:landau に。曲率の組の対称性の根拠（旧「補題 A:lem:lichalg の仮定、基礎1 §8.9」）を **補題 A:lem:curvsym(d)** に差し替えた。放射状の枠の滑らかさの根拠を **補題 B:lem:ptrans**（Levi-Civita 接続の平行移動、計量を保つので正規直交）に差し替えた（旧 B:lem:normal(d) はまとめの補題で、TM への適用は ptrans の方が直接的）。つまずきの計量の展開 → 命題 B:prop:metricexp、$a_1$ → 命題 B:prop:a1。
- partD（5）：Chern 指標の加法性・乗法性・Todd の乗法性 → 命題 A:prop:chtdprop、分解原理 → §A:ss:split、§4 の主張 → 定理 A:thm:AS・系 A:cor:ahatint、spin$^c$ の指数 → 定義 A:def:spinc と §A:ss:statement の読み方 (2)、Lichnerowicz → 定理 A:thm:lich。
- solB（1）：$\sqrt2(\dbar+\dbs)$ → 命題 A:prop:dolbeault。solC（1）：本文は \ref 済み。
- コメント自体は `%` だけ残して削除（行の継続を変えないため）。
- 参照先が無かった図・表：表 A:tab:four（§3.9 の本文から参照）、図 D:fig:TS1（§7.3 の本文から参照）を追加。
- §4 の「証明の流れ」(1)(2) を B・C の定理番号で書き直し（定理 B:thm:kernel・B:thm:smooth・B:thm:asym・B:thm:mks、定理 C:thm:local）、(3)「系 C:cor:main で完成。特殊化（§4.2 以降）は主証明に使わない」を追加。旧版は McKean--Singer を基礎4 定理 7.3 で引いていたが、この巻では B が熱核について確かめ直しているので B:thm:mks を主に引く。

### 記号
- **次数作用素 $\varepsilon_E$ と外積 $\varepsilon_v$ の衝突**：外積を全ファイルで $\ext_v$（$\mathrm{ext}_v$）に変更。partA（§3.1 の $c(v)=\ext_v-\iota_v$、命題 A:prop:cliffbasis の証明、命題 A:prop:forms の証明 (a)(d)(e)）、partC（§6.2、式 (24)、表 6）、solC（解答 13 (b)(d)）。A の Fock 模型の複素外積 $\epsilon_v$、$\epsilon_v^*$、$\epsilon_k$、$\epsilon_J$（グリフ違いの ε で紛らわしい）も同じ $\ext$ に統一（同じ「$v\wedge$」なので）。補題 A:lem:module の証明の行列単位 $\epsilon_{ab}$ は外積ではないので残した。B の固有切断の符号 $\epsilon_j=\pm1$ は $\varepsilon_E$ の固有値そのものなので残した。規約表の Clifford の行と記号表に $\ext_v$、$\iota_v$ を追加。
- §5・§6 の添字のない $\varepsilon$、$\iota$（正規座標の半径、B で 50 箇所以上）は、添字つきの $\varepsilon_E$、$\iota_v$ と添字の有無で区別できるので変えず、規約表のカイラリティの行と記号表に「添字のない $\varepsilon$、$\iota$ は正規座標の半径」と注記した。
- **カイラリティ $\Gamma$ と $\Gamma(E)$**：規約表の注記（「切断の空間 $\Gamma(E)$ とは引数の有無で区別する」）を確認。Christoffel 記号 $\Gamma^k{}_{ij}$（B §5.2、C 命題 6.11 の証明）も現れるので「添字で区別」を追記（C は本文でも断っている）。
- **曲率の符号規約**：A・C は $R_{ijkl}:=\langle R(e_k,e_l)e_j,e_i\rangle$（$K(e_k,e_l)=R_{klkl}$、球面で $R_{1212}=+1$）。B は $R_{abcd}:=g(R(\partial_a,\partial_b)\partial_c,\partial_d)$ で、**同じ添字の並びでは符号が逆の量**（$w=0$ で $R^B_{abcd}=R^A_{dcab}=-R^A_{abcd}$、球面で $R^B_{1212}=-1$）。どちらも基礎1 の $R(X,Y)$ と $K=g(R(X,Y)Y,X)$ を使っていて曲率そのものは一致、違うのは添字の並べ方だけ。B の内部（計量の展開 $g_{ij}=\delta_{ij}-\frac13\sum R^B_{iklj}w^kw^l$、球面での確認）は正しい。同じ記号で符号が逆なのは危険なので、B の量を **$\mathcal R_{abcd}$**（A の補題 A:lem:curvsym の $\mathcal R(X,Y,Z,W)=\langle R(X,Y)Z,W\rangle$ の成分）に改名し（partB の約 30 箇所、back 1 箇所）、§5.2 冒頭に「$\mathcal R_{abcd}=R_{dcab}$、$\mathcal R_{abab}=-R_{abab}$、$K(e_a,e_b)=\mathcal R_{abba}=R_{abab}$」を明記。B の対称性の根拠も「基礎1 §8.9」から補題 A:lem:curvsym に。命題 B:prop:metricexp の注記を「§3 の記号では $g_{ij}=\delta_{ij}-\frac13\sum R_{ikjl}w^kw^l$」に書き換えた（$\mathcal R_{iklj}=R_{jlik}=R_{ikjl}$）。C の §6.1 にも $R_{abkl}=\mathcal R_{klba}$ を注記、C のつまずきの $g_{jk}=\delta_{jk}-\frac13\sum R_{jlkp}w^lw^p$ は A の規約で正しいことを確認。規約表の曲率の行にも追記。
- **$\ch(E/S)$、$\str_{E/S}$、$c(F^{E/S})$**：front 規約表・A（命題 A:prop:relcurv、補題 A:lem:relstr(c)、定義 A:def:relch、§3.6 の $c(F)$）・B（例 5.30 の $c(F)=\sum_{k<l}c(e_k)c(e_l)F(e_k,e_l)$、§5.8 の局所指数定理の予告）・C（式 (22)、§6.1 の箇条、定理 6.1）・solC（解答 15）で、$F^{E/S}=F^E-\frac14\sum\langle R(\cdot,\cdot)e_i,e_j\rangle c_ic_j$、$\str_{E/S}=2^{-m}\str_E(\Gamma\,\cdot)$、$\ch(E/S)=\str_{E/S}\exp(\frac i{2\pi}F^{E/S})$、$c(F)=\sum_{k<l}c_kc_lF(e_k,e_l)$ が一致。C の $\Omega^a{}_b=\langle R e_b,e_a\rangle$ と A §2.4・命題 A:prop:formsch の $R e_i=\sum_je_j\Omega_{ji}$ も一致。
- 巻末の記号表：「$L(M)$」「$x_j$ は Pontryagin 根」を本文の $\Lcl(M)$、$y_j$ に。§6 の記号（$\sigma$・$\qc$、$\Clc^{(k)}$・$\gr_k$、$\delta_\lambda$、$\cB$、$\omega$・$\Omega_{ab}$、$\cS_p$・$\eta_i$、$\cK$、$\mathcal M_u$）、$R_{ijkl}$、$\ext_v$・$\iota_v$ の行を追加。節の欄の「§5.2」などの数字をすべて \ref に。「持ち出す最小セット」の Lichnerowicz を $+c(F^{E/S})$ つきに、$L$ を $\Lcl$ に。

### C:lem:ahatcw の証明の差し替え
- 旧証明は「共役不変なべき級数は固有値で決まる（§2 の命題）」で $\Ahat$ と $\det^{1/2}$ を比べていたが、$X=\frac i{2\pi}\Omega$ は成分が $\Lambda^2$ の冪零元の行列で、§2 の分解原理（命題 A:prop:splitgl・系 A:cor:splitso）をそのまま当てはめるには一言要る。A の定義 A:def:mult が $\Ahat=\exp(\frac12\tr\log f(\frac i{2\pi}\Omega))$ と、C の $\det^{1/2}f(X)$ の定義そのままの形で与えているので、「定義の一致」として証明を書き直した（Pontryagin 根による表示は確認として残した）。

### ★問題（8 → 7）
- ★を外したもの：問 19（D_moduli、§7 のモジュライの次元）。§7 は front で「初読で飛ばしてよい（主証明に使わない）」とされており、★問題が飛ばしてよい部分に依存していた。主証明の理解にも寄与しない。
- 残りの★7 問の依存先：A_todd（§2.3）、A_cliff（§3.1–3.4）、A_hrr（§4、定義 A:def:spinc）、B_S2heat（§5.10 と命題 B:prop:a1）、B_transport（§5.3–5.4）、C_symb（§6.2–6.3）、C_radial（§6.4）。どれも「飛ばしてよい」（補題 A:lem:symm・命題 A:prop:pf の証明、補題 A:lem:lichalg の証明 (iii)、Rokhlin の背景、§7）に依存しない。
- front の「最短で読むなら」を新構成と照合して修正：
  - 「主張と使い方」に §3.3（命題 A:prop:rho。スピノル束の接続に要る）、§3.7・§3.8 の命題と定義 A:def:spinc（§4 の特殊化と★A_hrr(d) で使う）を追加。
  - 「証明」で §6 が使う §2・§3 の結果を、旧「補題 A:lem:relstr と命題 A:prop:relcurv」から、実際に使う 8 つ（定義 A:def:mult、命題 A:prop:cliffbasis、補題 A:lem:module、命題 A:prop:rho、補題 A:lem:curvsym、補題 A:lem:relstr、命題 A:prop:relcurv、定理 A:thm:lich）に。§5.9–5.10 の例（★問 10 で使う）と §6.7 は主証明の論理に使わないことを明記。
  - ★一覧を 7 問に（「の 7 問」と明記）。

## 主証明の依存関係（§4 の主張 → §5 → §6 → §4 の特殊化）
各行の結果が使うもの（この巻の中）。基礎1〜4 からの引用は右端。循環なし（§4 の主張 A:thm:AS は §5・§6 のどの結果にも使われず、§6 の系 C:cor:main で初めて証明される。§4 の特殊化 A:thm:gbc 以降は §5・§6 から使われない：B の例 5.31・表、C の表 7 での言及は確認の比較だけ）。

| 段 | 結果 | 使うもの（この巻） | 基礎・引用 |
|---|---|---|---|
| §2 | 定義 A:def:mult（$\Ahat=f[\Omega]$） | 命題 A:prop:cw | 基礎1 定理 10.2 |
| §3 | 命題 A:prop:cliffbasis（記号写像） | 普遍性 | — |
| §3 | 定理 A:thm:clend、補題 A:lem:module | A:prop:cliffbasis | — |
| §3 | 命題 A:prop:chirality、A:prop:str | A:thm:clend | — |
| §3 | 命題 A:prop:rho | A:lem:comm、A:prop:str、A:thm:clend | — |
| §3 | 補題 A:lem:curvsym | — | 基礎1 §8.5（テンソル性） |
| §3 | 命題 A:prop:diracbasic | 定義 A:def:cliffmod | 基礎4 定理 5.13(c)、§3.2 |
| §3 | 補題 A:lem:relstr | A:lem:module、A:prop:chirality、A:prop:str | — |
| §3 | 命題 A:prop:relcurv、定義 A:def:relch | A:prop:rho、A:lem:curvsym(b)、A:lem:relstr | — |
| §3 | 定理 A:thm:lich | A:prop:relcurv、A:lem:lichalg、A:lem:curvsym | — |
| §4 | **定理 A:thm:AS（主張）** | A:def:cliffmod、A:def:mult、A:def:relch | 証明は C:cor:main |
| §5 | 補題 B:lem:ellnorm、B:lem:semigroup | （S1)–(S3) | 基礎4 定理 2.14、4.14、§7.2（【文献】の解析的事実） |
| §5 | 補題 B:lem:geod〜B:lem:normal（正規座標・平行移動） | A:lem:curvsym（B:prop:metricexp） | 基礎1 定理 1.14、1.16、3.13、§8 |
| §5 | 命題 B:prop:formal、B:prop:a1 | B:lem:qcalc、B:lem:product、B:lem:radial、B:lem:normal | — |
| §5 | 補題 B:lem:gauss〜B:lem:approx、命題 B:prop:duhamel、補題 B:lem:riemann、定理 B:thm:kernel | B:prop:formal、B:lem:semigroup | 基礎4 定理 2.14 |
| §5 | 定理 B:thm:smooth、B:thm:unique | B:thm:kernel、B:lem:hstrace、B:lem:ellnorm | — |
| §5 | **定理 B:thm:asym（`B:thm:asym`、§6 との接続）** | B:thm:kernel、B:prop:formal、B:prop:a1、B:lem:gauss | — |
| §5 | **定理 B:thm:mks（McKean--Singer）**、系 B:cor:t0 | B:thm:smooth、A:prop:diracbasic、A:thm:lich（$D^2$ は一般化 Laplacian） | 基礎4 定理 5.13(c) |
| §6 | 補題 C:lem:qc、命題 C:prop:filt、式 (25) | A:prop:cliffbasis、A:prop:rho | — |
| §6 | 命題 C:prop:str | A:lem:module、A:lem:relstr(d) | — |
| §6 | 補題 C:lem:radial、C:lem:cliffgauge、式 (27)(28) | B:lem:ptrans、A:eq:cliffconn、A:prop:rho、A:prop:relcurv、A:lem:curvsym(d) | 基礎1 §8 |
| §6 | 補題 C:lem:Sfilt、命題 C:prop:Hsymb | C:lem:cliffgauge、C:lem:radial、B:lem:normal(b)(c)、A:thm:lich | — |
| §6 | 定理 C:thm:order | B:prop:formal（輸送方程式と一意性）、C:prop:Hsymb、C:lem:Sfilt | — |
| §6 | 定理 C:thm:mehler | C:thm:order(b)（一意性） | — |
| §6 | 補題 C:lem:scaling、C:lem:ahatcw | A:def:mult | — |
| §6 | **定理 C:thm:local（局所指数定理）** | C:thm:order、C:prop:str、C:thm:mehler、C:lem:scaling、C:lem:ahatcw、B:thm:asym | — |
| §6 | **系 C:cor:main（＝定理 A:thm:AS）** | C:thm:local(c)、B:thm:mks | — |
| §4 | 命題 A:prop:formsch | A:prop:forms、A:cor:splitso、A:prop:pf | — |
| §4 | 定理 A:thm:gbc、A:thm:sign、A:thm:hrr、系 A:cor:ahatint | A:thm:AS（＝C:cor:main）、A:prop:formsch、A:prop:indsign、A:prop:dolbeault、A:prop:realif、A:ex:spinmod | 基礎4 系 6.12、定理 6.11 |

確認した点：
- 「主定理の証明は §5・§6 と §2・§3 の結果だけ」は成り立つ（§6.7 の熱核の再スケーリング極限 C:thm:rescale、命題 C:prop:rescaleop は主証明の流れでは使われない：C:thm:local の証明は C:thm:order と C:thm:mehler から直接。C 自身も「局所指数定理の証明には必要ない」と書いている）。
- §5 と §6 の接続：C は B の `B:thm:asym`（剰余 $O(t^{N+1-n/2})$、$(y,w)$ について一様）を $N=m$ で使い $O(t)$ を得る。B の定理は $C^l(M\times M)$ ノルムの評価なので一様性は満たされる。C の (H1) の $\Psi_i$ と B の $\Psi_i$・$\Xi_i$ の定義が一致（$\tilde H\Psi_{i-1}=\Xi_{i-1}$）。
- 小さな穴を 1 つ埋めた：B §5.8 は $D^2=\nabla^*\nabla+\mathcal F$ の $\mathcal F$ が各点で自己随伴であることを仮定しているが、A の定理 A:thm:lich は自己随伴性を述べていなかった → B に「$\mathcal F=D^2-\nabla^*\nabla$ は形式的自己随伴な 0 階の作用素なので各点で自己随伴」を追記。
- 基礎4 の【文献】扱いの解析的事実（Sobolev、楕円評価、自己随伴楕円型作用素の固有値分解）だけが外部からの引用で、brief_v2 の例外の範囲内。位相的な引用（$w_2$、Bott 周期性、K 理論）は主証明の表に現れない。

## 体裁の修正（目視、全ページ）
- 規約表がフロートで次ページに送られ、「この巻の規約」の見出しと 3 行だけのページができていた → 表を \footnotesize・行間 1.12・列幅 2.1/7.2/6.0cm にして見出しと同じページに収めた（全 101→100 ページ）。
- §1.3「巻の地図」の見出しがページ末に孤立し、図が次ページに送られていた → 見出しの前に `\Needspace*{8\baselineskip}`。
- §3.9 の見出しと 1 文がページ末にあり、表 3 が次ページの頭に送られていた → 見出しの前に `\Needspace*{14\baselineskip}`（見出し・本文・表が同じページに）。
- 残したもの：p.27 下部の 1/4 ほどの空き（上の修正による）、§5 の問題のページ（p.57）下半分の空き（§6 は新しいページから）、p.4 目次の後の空き。空白ページ・図の溜まり・はみ出しはなし。

## 未対応・報告事項
- 問題数 20 は brief_v2 の目安（14〜18 問）より多い（★は 7 で目安どおり）。問題の削除は統合の範囲外としてしていない。
- 数学の内容の全面的な再検査はしていない（規約・参照・依存関係の照合と、上記の C:lem:ahatcw の証明の差し替え、B の $\mathcal F$ の自己随伴性の一文のみ）。
