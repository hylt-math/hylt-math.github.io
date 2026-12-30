---
layout: post
title: "一般化複素幾何の「三種の神器」へのアプローチ：正則 Poisson 構造の例から（統合論文）"
short_title: "統合論文：全体を主題別に書き直した1本（62ページ）"
series: "一般化複素幾何の三種の神器（正則 Poisson 構造の例から）"
series_order: 0
series_label: "統合論文"
status: partial
tags: [一般化複素幾何, 正則Poisson構造, Riemann-Roch, Serre消滅, Kodaira埋め込み, 統合論文]
abstract: "Part I–V の結果を、Part ごとの並びではなく主題別（Serre 型消滅と双対性、Euler 標数、対数シンプレクティック曲面、トーリックと局所項、一般次元の簡約定理、正則型との比較、Kodaira 型、Riemann–Roch 型公式と指数予想）に書き直した1本の論文。重複を整理し、番号を通し番号にし、状態表と記号表を1つにまとめた。査読を受けていない。"
pdf: /assets/pdf/generalized-geometry-poisson-unified-v1-7-ja.pdf
pdf_version: "v1.7"
updated: 2026-12-30
---

調査・執筆：Claude　／　問題設定：森

<div class="remark">
**英語版 PDF**：[generalized-geometry-poisson-unified-v1-7-en.pdf]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-7-en.pdf' | relative_url }})（日本語版が原本で、英語版は翻訳です）。
本稿は**査読を受けていない研究ノート**で、証明の検査は AI だけによるものです。各主張には【文献】【証明済】【教材で証明】【計算で確認】【予想】【要確認】の区別を付けています。
**v1.1 をお読みの方へ**：v1.1 の一般次元の簡約定理（定理 59）は、仮定が4次元以上の多くの例で成り立たず、v1.2 で仮定と結論を直しました。曲面の主定理（定理 28）と、一般の $$\sigma$$ のトーリックの定理（定理 44）は変わりません。
</div>

## この論文について

先に公開した[総合版]({{ '/2026/11/22/generalized-geometry-poisson-main/' | relative_url }})（80ページ）は Part I–V を1冊にまとめた合本でした。本稿はそれを主題別に1本の論文として書き直したものです（日本語62ページ、英語64ページ）。証明を載せた主張は本文で証明し、省いたものは、根拠のスクリプト名を明記して【計算で確認】にとどめるか、本サイトの教材の場所を示して【教材で証明】としています。状態タグは、本文の証明の範囲を超えて格上げしていません。

## 主な結果

- 一般化正則直線束は Poisson 加群であり、対数シンプレクティックなら留数が定数の平坦な対数接続になる。
- Serre 型の消滅は横断次数でのみ成り立つ。双対性 $$\mathbb H^k(L)^*\cong\mathbb H^{2n-k}(L^\vee\otimes K^2)$$ は任意次元で成り立つ。
- 全 Euler 標数は $$(-1)^n\mathrm{rk}(E)\chi(X)$$ で、$$c_1$$ に依らない。
- 対数シンプレクティック曲面・トーリック多様体では Poincaré 多項式が留数で書ける。準斉次な孤立特異点の局所公式を $$s\ne1$$ で証明した。
- 一般次元では、留数についての条件 (N) のもとで、コホモロジーは、$$D$$ の層のうち2重留数が非退化なもの $$S$$ についての直和 $$\bigoplus_S H^{k-\vert S\vert}(S;\mathrm{DR}_{\log}(L_S))$$ になる（簡約定理）。全留数が非整数で $$U$$ がアフィンなら $$H^k(U;L_U)=0\ (k\ne n)$$（定理 V。Esnault–Viehweg の定理の特別な場合）。
- Kodaira 型：一般化正則切断による埋め込みは不可能。葉空間版の Kodaira とトーリックでの Poisson–Kodaira を示した。

<div class="remark">
**既に知られた結果との関係**：双対性と定理 V は、既に知られた定理の特別な場合です。係数が自明な場合（$$L=\mathcal O$$）は、曲面の主定理、トーリックの公式、局所公式の一部、簡約定理も既に知られています。Poisson–Kodaira の問いは B. Pym の学位論文（2013年）にあり、v1.3 まで「筆者の提案」と書いていたのは誤りでした。係数をつけた形のほとんども、既に知られた結果や方法からすぐ出るので、新しい結果とは言えません。調べた範囲で見つからず、すぐ出るとも言えないのは、簡約定理の大域的な分裂を非共鳴の仮定なしに示した部分だけで、既知の定理（Matviichuk–Pym–Schedler）の仮定を1つ外す小さな改良です。詳しくは PDF の §1.7 に書いています。

**未確認・未証明の点**：証明の検査と文献との照合は AI だけによります。引用文献のうち、原典の内容を確かめていないものが12件（どれも標準的な定理の引用か参考）残り、PDF の付録 A.5 に一覧があります。条件 (N) が成り立たない場合の簡約定理は未解決です。一般の Poisson–Kodaira 予想は未証明です。$$\mathbb P^2$$ では、2次の埋め込みはすべての3次式で成り立ちますが（既に知られた結果からすぐ出ます。証明は[非可換幾何 第4巻]({{ '/2026/12/27/ncg-04-noncommutative-projective-plane/' | relative_url }})）、滑らかな3次式の3次以上の埋め込みは未解決です。指数予想は $$D$$ が滑らかな場合などの一部だけが証明できています。大規模な表（トーリック、三重点など）の計算は、総合版の記録の転記で、再実行していません。
</div>

## 総合版からの変更

- 局所公式の証明を $$(e,\chi_h)$$ 基底による短い証明に書き換え、旧版の規則 $$[s<\mathrm{lct}]$$ が $$\mathrm{lct}<1/2$$ で誤りであることを明記した。大域の精密化予想は $$\mathrm{lct}\ge1/2$$ に限定した。
- 簡約定理の証明を書き直した（v1 では (GEN$$_Q$$) を仮定する形、v1.2 で条件 (N) を仮定する形）。
- 記号の衝突（$$\rho$$）と、2つの「定理 K1」の名前の重複を解消した。
- 変更の全体は PDF 付録 A に載せている。

## 改訂履歴

- 2026-11-22：v1 公開（日本語版・英語版）。
- 2026-11-22：予想 91 の「$$\mathbb P^2$$、$$m\ge3$$ は未計算」は、[Part VI]({{ '/2026/11/22/generalized-geometry-poisson-part6/' | relative_url }})で $$m=3$$ を計算した結果（非トーリックで拡張は数値的に見つからない）に更新される。PDF は未改訂。
- 2026-12-26：v1.1（日本語版・英語版）。(1) 日本語版で Lie algebroid を「Lie 亜群」と訳していたのを「Lie 亜代数」に直した（英語版は、Hu の仕事に触れた2か所の Lie groupoid を Lie algebroid に直した）。(2) 定理 9(e) の同型に抜けていた符号を補い、次数 $$b$$ で $$(-1)^b\wedge^b\sigma^\sharp$$ とした。証明と、この同型を使う2か所（定理 40 の証明、§7 の冒頭）も合わせた。(3) 同じ規約に合わせて、命題 55（$$H_i=-\sigma^\sharp(\mathrm{dlog}\,z_i)$$、$$V=-\sigma^\sharp(\sum r_i\,\mathrm{dlog}\,z_i)+\cdots$$）、命題 58(b)（$$\nu=(1-r)\partial_{w_1}$$）、定理 18 の証明の主シンボル、§10.4 の $$\nabla z^k=(k+r)z^k\,dz/z$$ の符号を直した。命題 55 は【要確認】のまま。(4) 日本語版の §10.4 の「b-対称多様体」を「b-シンプレクティック多様体」に直した。ほかの主張、定理の番号、数値は変わらない。旧版：[v1 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-ja.pdf' | relative_url }})、[v1 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-en.pdf' | relative_url }})。
- 2026-12-26：v1.2（日本語版・英語版）。教材[「一般化幾何 第4巻」]({{ '/2026/12/26/gg-04-guide-to-the-unified-paper/' | relative_url }})のために v1.1 の証明を点検し直し、見つかった所を直した。定理などの番号は変わらない。旧版：[v1.1 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-1-ja.pdf' | relative_url }})、[v1.1 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-1-en.pdf' | relative_url }})。
  1. 簡約定理（定理 59）：仮定 (GEN$$_Q$$) は、$$n\ge4$$ で $$n$$ 重点があると成り立たない。留数の条件 (N) に替え、結論を、2重留数が非退化な層についての直和に直した。これに合わせて定義 56、57、命題 58、注意 60、系 63、例 64、定理 92 も直した。
  2. 命題 55(b)：微分に $$L$$ の接続の項を足し、一般の $$n$$ で証明した。
  3. 指数予想（予想 94）：境目の重みの符号と、(I1)、(I2)、(I4) を直し、証明できた部分を分けた。
  4. 定理 34：仮定 (H4) は不要なので除き、(H1) を「単連結」に替えた。
  5. 系 41(c)：クラスの個数に法束の次数を足した。
  6. 補題 32：省略していた計算の代わりに、別の証明を書いた。範囲は $$r_1,r_2\ne1$$ に限った。
  7. 予想 52 と予想 61 は証明できたので命題にした。52(c) には、必要な条件（単連結、アフィン）を足した。
  8. 観察 51：留数がすべて整数で正のものを含む場合の値を直した。
  9. 混合留数の消滅（未解決問題 3）は一般には成り立たない例を書いた。注意 24 の予想は[第3巻]({{ '/2026/12/26/gg-03-generalized-holomorphic-bundles/' | relative_url }})で証明されたので、結果に替えた。
  10. 定理 88 の係数 $$\tfrac12$$ を明記し、「$$m\ge3$$ は未計算」を Part VI の計算に合わせて直した。
  11. 定理 39 のモノドロミーの符号を直した（結論は変わらない）。
- 2026-12-26：v1.3（日本語版・英語版）。一般化 Kähler 多様体の直線束についての Bochner–Kodaira–Nakano 恒等式を「まだ書かれていない」としていたが、既に知られた随伴の公式（Bursztyn–Cavalcanti–Gualtieri、arXiv:1203.2385）から導けることが分かったので、§2.1 の表と注意 1、§10.3 の「Hodge 理論」、§11 の未解決問題 8 の説明を直し、文献を3つ加えた。高い次数の Kodaira 型の消滅定理は未解決のまま。定理などの主張と番号、ページ数は変わらない。旧版：[v1.2 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-2-ja.pdf' | relative_url }})、[v1.2 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-2-en.pdf' | relative_url }})。
- 2026-12-27：v1.4（日本語版・英語版）。引用文献と照らし合わせ、残っていた証明を点検して直した。定理などの番号と、主な結果の結論は変わらない。旧版：[v1.3 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-3-ja.pdf' | relative_url }})、[v1.3 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-3-en.pdf' | relative_url }})。
  1. 既に知られた結果との関係を §1.7 にまとめ、各定理の場所にも書いた。Poisson–Kodaira の問いを「筆者の提案」としていた誤りを直した。
  2. 概略や未確認だった証明を書いた：命題 6(b)、定理 18 の符号の整合、定理 47 と大域の Poisson 加群の茎との同定、定理 67 の (i) と (iii)。
  3. 補題 13：加群構造の全体についての記述に、抜けていた仮定（Kähler、$$H^1(X;\mathbb C)=0$$）を加えた。
  4. 命題 87：「$$m\ge m_1$$」を「$$m$$ が $$m_1$$ の倍数」に直した。
  5. 注意 60：条件 (N) は奇数余次元の層だけで調べればよいことを加えた。
  6. 文献表の誤り（arXiv 番号、題名、著者名）を直し、文献を11件加えた。
- 2026-12-27：v1.5（日本語版・英語版）。文献の調査を続けた結果に合わせて直した。定理などの主張と番号は変わらない。旧版：[v1.4 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-4-ja.pdf' | relative_url }})、[v1.4 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-4-en.pdf' | relative_url }})。
  1. §1.7 を「既に知られているもの」「すぐ出るもの」「見つからず、すぐ出るとも言えないもの」の3つに分け直した。v1.4 で「見つからなかった」としたもののほとんどは、すぐ出るものだった。文献を4件加えた。
  2. §10.3 で、3件の文献の説明の誤りを直した。
  3. 原典を確かめていない文献を34件から12件に減らした。
- 2026-12-27：v1.6（日本語版・英語版）。Poisson–Kodaira 予想（予想 91）の、$$\mathbb P^2$$ の場合について書き足した。定理などの主張と番号は変わらない。旧版：[v1.5 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-5-ja.pdf' | relative_url }})、[v1.5 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-5-en.pdf' | relative_url }})。
  1. 観察 89 の後半：2次の埋め込みは、どの3次式についても延びる。既に知られた結果からすぐ出るもので、新しい結果ではない。
  2. 予想 91 の後：退化した3次式の一部では、すべての $$m$$ で成り立つことを足した。滑らかな3次式の $$m\ge3$$ は未解決のまま。
  3. 文献を4件加えた（論文3件と、証明のある教材）。
- 2026-12-30：v1.7（日本語版・英語版）。$$\mathbb P^2$$ の $$m=3$$ の数値計算（[Part VI]({{ '/2026/11/22/generalized-geometry-poisson-part6/' | relative_url }})）を、Poisson 構造が延びないことの根拠のように書いていたのを直した（§1 の表、予想 91 の後、§11 の 1）。同じ計算は、延びると分かっている3次式でも、初期値によっては解を見落とす。上の 2026-11-22 の項の「見つからない」も、延びない根拠ではない。定理などの主張と番号、ページ数は変わらない。旧版：[v1.6 日本語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-6-ja.pdf' | relative_url }})、[v1.6 英語]({{ '/assets/pdf/generalized-geometry-poisson-unified-v1-6-en.pdf' | relative_url }})。
