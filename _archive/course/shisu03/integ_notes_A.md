# 担当 A 統合メモ（front.tex、§1〜§2、solA.tex）

## ファイル
- front.tex：表紙、goalbox、前提と読み方（最短で読むなら・★問題一覧）、タグ・難易度、7 節の表、目次、この巻の規約（表 `A:tab:conv`）
- partA.tex：§1 動機と地図（`A:sec1`）、§2 R^n 上の Fourier 解析と Sobolev 空間（`A:sec2`）
- solA.tex：`\subsection*{§1〜§2 の解答}`（A_resolv, A_delta, A_peetre, A_sign, A_rellich）
- main_A.tex：担当 A 単独ビルド用（pre_shisu03.tex を読み込むだけ。main.tex・build.sh は未変更）
- check_A.py：数値・厳密検算（numpy, fractions のみ）。最終実行 ALL OK

## 分量（単独ビルドの印刷ページ）
| 範囲 | ページ | 問題（★） | 図 |
|---|---|---|---|
| front | 1–4 | – | – |
| §1 | 5–9 | 1（★1：A_resolv） | 1（`A:fig:map`） |
| §2 | 10–24 | 4（★1：A_delta） | 1（`A:fig:rellich`） |
| 解答 | 25–27 | – | – |
ビルド：エラー 0、Overfull 0、Underfull 11（中程度）、欠字 0。未定義参照は他担当ラベルのみ。

## 統合時に必ずやること
1. **\dslash の欠字**：pre_shisu03.tex の `\dslash`（`\mathchar'26`）は operators フォント（Noto Serif CJK）の U+0016 を引くので字が出ない（Missing character 多数）。main_A.tex で次の 3 行で直した。pre_shisu03.tex へ移すこと（全担当に影響）：
   ```
   \DeclareSymbolFont{cmrbar}{OT1}{cmr}{m}{n}
   \DeclareMathSymbol{\dslashbar}{\mathord}{cmrbar}{"16}
   \renewcommand{\dslash}{{\dslashbar\mkern-12mu \mathrm d}}
   ```
2. **\Szego マクロ**：Noto に ő が無いので `\providecommand{\Szego}{Szeg{\Lat ő}}` を front.tex と partA.tex の先頭に置いた。pre_shisu03.tex に集約可（他担当が Szegő を書くなら同じものを使う）。節見出しでは `\texorpdfstring{\Szego{}}{Szegő}`。
3. **front.tex の★問題一覧**：`［§3〜§7 の★問題：統合時に記入］` を B/C/D の★問題キーの `\ref` で置き換える（`% REF-B/C/D` コメント付き）。
4. front.tex の「最短で読むなら」・規約表は B/C/D の brief 名ラベル（B:def:symbol, B:thm:comp, C:def:psidoM, D:thm:fred など）を \ref している。ラベル名が brief から変わったら合わせる。

## 他担当への参照（REF コメント、partA.tex 行番号）
- REF-B：B:prop:kernel（39, 167）、B:thm:comp（67, 97）、B:prop:borel（74）、B:prop:elliptic-param（75）、B:cor:Hs（77, 559）
- REF-C：C:thm:bddM（98）、C:thm:symbexact（113）、C:prop:normdep（160）、C:def:sobM（737）
- REF-D：D:thm:param（76）、D:ex:toeplitz（93）、D:prop:orderred（111）、D:thm:htpy・D:cor:indsym（115）
- 本文の \ref 先（未定義のもの）：B:cor:Hs B:def:op B:def:osc B:def:symbol B:prop:borel B:thm:L2 B:thm:adj B:thm:amplitude B:thm:comp C:def:prsymb C:def:psidoM C:def:sobM C:thm:bddM C:thm:coord C:thm:symbexact D:cor:indsym D:ex:toeplitz D:prop:indprop D:thm:fred D:thm:htpy D:thm:param
- 任意ラベル B:prop:garding、D:prop:compactop は使っていない。

## 提供ラベル（他担当が参照してよい）
節：A:sec1, A:sec2, A:ss:kiso4, A:ss:szego, A:ss:htpy, A:ss:map, A:ss:cite, A:ss:schwartz, A:ss:fourier, A:ss:tempered, A:ss:sobolev, A:ss:rellich, A:ss:interp, A:ss:torus
式・補題：A:eq:resolvent, A:eq:Op（左量子化 Op(a)u=∫e^{ix·ξ}a û đξ）, A:eq:leibniz, A:lem:leibniz（P Op(q)=Op(Σ (1/α!)∂_ξ^α p D_x^α q)、P は多項式係数の微分作用素）
§2：A:lem:jpint, A:def:schwartz（p_N(u)=max_{|β|≤N} sup⟨x⟩^N|∂^β u|）, A:lem:seqcont, A:prop:Sbasic, A:lem:Fdiff, A:prop:FS（p_N(û)≤C p_{2N+n+1}(u)）, A:lem:gauss, A:thm:fourier, A:thm:plancherel, A:def:tempered（双線形ペアリング）, A:lem:inj, A:prop:Sprime, A:ex:delta, A:lem:supp, A:def:sobolev, A:prop:sobbasic（(a)–(g)：Λ^μ=Op(⟨ξ⟩^μ) の等長性、(f) 整数 k の微分での同値ノルム、(g) ⟨u,φ⟩=∫û(ξ)φ̂(−ξ)đξ）, A:lem:peetre（⟨ξ+η⟩^s≤2^{|s|/2}⟨ξ⟩^s⟨η⟩^{|s|}）, A:prop:dualsob, A:prop:multsob（(a) f∈S は任意実 s、(b) C_b^∞ は整数 s）, A:rem:multCb, A:thm:sobemb, A:lem:cptsupp, A:thm:rellich, A:prop:interp, A:prop:fourierseries（トーラス比較、因子 (2π)^{n/2}）
その他：A:tab:conv, A:fig:map, A:fig:rellich

## 引用（【文献】）
- Folland『Real Analysis』第2章（(L1)〜(L3)、(L6)：優収束・Fubini/Tonelli・L^p の基本）、第6章（(L4)）、第8章（(L5)）。§2.1（A:ss:cite）で列挙し、§2 の各証明で番号で参照。
- 前巻・基礎の番号は ref/*.txt で照合済み：基礎1 定理 2.29、定義 7.1、定理 7.8、7.19；基礎4 補題 2.1、命題 2.2、定義 2.3、2.10、定理 2.11、2.13、2.14（§2.6）、定義 3.3、命題 3.4、定理 4.14、4.15、付録 A（定理 A.3、補題 A.4–A.10）、§5.1 (F1)–(F4)、定理 5.7、5.8、補題 5.11、定理 5.12、5.13、系 5.14；指数定理1 命題 3.16(a)、定理 7.6；指数定理2 定義 3.23、定理 3.25。

## 検算（check_A.py）
Gauss の Fourier 変換、畳み込み、Plancherel、⟨ξ⟩ 展開（厳密）、Leibniz 補題（Q(i) 係数多項式で厳密）、A_resolv (a)–(d)、Peetre（乱数＋4/3 の厳密例）、A_delta、A_sign、multsob、補間不等式、トーラス比較、Rellich の反例、Szegő の h(k)、Toeplitz の有限階差。すべて OK。

## 自信のない箇所・設計判断
- C_b^∞ 関数の掛け算の実数 s 版は §2 で整数 s のみ証明し、一般の s は §4（B:cor:Hs）に回した（A:rem:multCb で予告）。B が B:cor:Hs でこれを扱うことを確認してほしい。
- A:prop:fourierseries の述べ方（supp ⊂ K⊂(−π,π)^n、a_u(m)=(2π)^{-n}û(m)）が C の H^s(M) 定義（C:def:sobM）の使い方と合うか要確認。
- Rellich は Arzelà–Ascoli を使わず、切り落とし P_R と立方体上の有限階近似で証明した。
- Peetre の定数は 2^{|s|/2}（≤2^{|s|} として使っても可）。
