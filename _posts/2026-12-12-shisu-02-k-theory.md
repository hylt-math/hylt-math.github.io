---
layout: post
title: "教材 指数定理 第2巻　K 理論と Bott 周期性"
short_title: "指数定理 第2巻：K 理論と Bott 周期性"
series: "教材：指数定理"
series_order: 2
series_label: "指数定理 2"
status: textbook
tags: [教材, 指数定理, K理論, 位相幾何]
abstract: "コンパクト空間上の複素ベクトル束から位相的 $$K$$ 理論を組み立て、Bott 周期性 $$\\widetilde K(X)\\cong\\widetilde K(\\Sigma^2X)$$ を Atiyah–Bott の初等的な方法で完全に証明する。6項完全列、$$K(\\mathbb{CP}^n)$$、射影束の定理、分裂原理、Koszul 類と Thom 同型、コンパクト台の Chern 指標まで。問題17問（★必須7問）と全問の解答つき。"
pdf: /assets/pdf/shisu-02-v1-2-ja.pdf
pdf_version: "v1.2"
updated: 2026-12-29
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（109ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1・3・4巻（§7 で基礎2 の Grassmann 多様体を一か所だけ使う）と、指数定理 第1巻の §2・§7 です。指数定理1 §7 で引用にとどめた $$K$$ 理論の事実を、<strong>この巻ですべて証明しています</strong>（基礎1 では引用だった Fejér の定理も §4 で証明）。引用しているのは位相の初歩と、§7 の有理同型の部分で使う特異コホモロジー・Chern 類の公理・de Rham の Thom 同型・Grassmann 多様体のコホモロジーだけです。問題は<strong>★印の7問だけ解けば十分</strong>です（全17問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全7節）

- §1 動機と地図：Toeplitz 作用素の指数から $$K$$ 群へ、$$S^2$$ 上の直線束と clutching、Bott 周期性の予告
- §2 ベクトル束の位相：コンパクト Hausdorff 空間上の束、同型の延長、計量と補束、ホモトピー不変性、clutching、滑らかな束との比較
- §3 $$K$$ 群：Grothendieck 群、相対 $$K$$ 群、懸垂と長完全列、$$K^{-1}$$ と Toeplitz 作用素、外積、コンパクト台の $$K$$ 群、差の三つ組
- §4 Bott 周期性（Atiyah–Bott の初等的証明）：Fejér の定理と Laurent 多項式による近似、1次式への帰着と分解、逆写像の構成、周期性の各形
- §5 周期性の帰結と射影束：6項完全列、Mayer–Vietoris 完全列、トーラス、$$K(\mathbb{CP}^n)=\mathbb Z[H]/(H-1)^{n+1}$$、射影束の定理、分裂原理
- §6 Thom 同型とコンパクト台の $$K$$ 群：Koszul 類 $$\lambda_E$$、Thom 同型、$$K_c(\mathbb C^n)=\mathbb Z\beta^n$$
- §7 Chern 指標：Chern–Weil による定義と連続な束への拡張、コンパクト台と奇数次の Chern 指標、$$\int_{\mathbb C}\operatorname{ch}\beta=-1$$、$$\operatorname{ch}(\lambda_E)$$ と Todd 類の関係、有理係数での同型

## 検査の状況

- 4人の査読者が独立に §1〜§3、§4、§5〜§6、§7 を、誤りだけでなく証明に飛躍や省略がないかまで検査しました。主定理（Bott 周期性、射影束の定理、Thom 同型）の証明に誤りはありませんでした。直したのは、Laurent 多項式の定義の誤記1件と、証明の小さな欠落（長完全列で基点を保たない写像の扱い、Thom 同型で使う計量、$$K_c(E)$$ の二つの同一視が一致すること、$$\operatorname{ch}(\lambda_E)$$ の公式の一般階数への拡張）です。
- 統合の段階で、Bott 元の向き $$\beta=[\mathbb C,\mathbb C,z]=[L]-1$$（$$L=\mathcal O(-1)$$）と、$$S^1\wedge S^1\cong S^2$$ の同一視を全節で統一しました。
- 計算は各担当と査読者が Python で検算しました（clutching 関数の行列計算、$$K(\mathbb{CP}^n)$$ とトーラスの計算、Chern 指標の係数、問題の解答の数値）。
- 表記と図は全ページ・全図を点検しました。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-29：v1.2（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません（110ページから109ページになりました）。[前の版（v1.1）]({{ '/assets/pdf/shisu-02-v1-1-ja.pdf' | relative_url }})

- 2026-12-25：v1.1。教材の計画の組み直し（gerbe を一般化幾何から独立したシリーズにした）に合わせて、gerbe と twisted K 理論の巻への案内を新しいシリーズ名と巻番号に直しました。数学の内容、定理などの番号、ページ数は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/shisu-02-v1-ja.pdf' | relative_url }})。

- 2026-12-12：v1 公開（110ページ、問題17問・★7問）。
