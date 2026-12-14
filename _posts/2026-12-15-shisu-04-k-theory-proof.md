---
layout: post
title: "教材 指数定理 第4巻　K 理論による指数定理の証明"
short_title: "指数定理 第4巻：K 理論による証明"
series: "教材：指数定理"
series_order: 4
series_label: "指数定理 4"
status: textbook
tags: [教材, 指数定理, K理論, 擬微分作用素]
abstract: "擬微分作用素の本質的ノルムから解析的指数 $$\\operatorname{ind}_a:K_c(T^*X)\\to\\mathbb Z$$ を定義し、切除・乗法性・Bott 類の指数・Thom 同型との整合を示して、Atiyah–Singer の指数定理 $$\\operatorname{ind}_a=\\operatorname{ind}_t$$ を K 理論で完全に証明する。Chern 指標によるコホモロジー形と Toeplitz 作用素・Riemann–Roch の例まで。問題19問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/shisu-04-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（101ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1巻（多様体とベクトル束）と第4巻（Sobolev 空間、Fredholm 作用素、Hodge 理論）、指数定理2（K 理論と Bott 周期性）と指数定理3（擬微分作用素）です。指数定理1 は記号・規約と例で使います。<strong>主張はすべて完全に証明しています</strong>（指数定理1 で【文献】として述べた Atiyah–Singer の指数定理を、前の巻の結果だけから証明します）。問題は<strong>★印の8問だけ解けば十分</strong>です（全19問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全6節）

- §1 主定理と証明の地図：解析的指数と位相的指数、Atiyah–Singer I の方法（規格化・切除・Thom 同型との整合）
- §2 解析的指数と切除：0 階の擬微分作用素の本質的ノルム（主シンボルの上限に等しいこと）、作用素ノルムの閉包 $$\mathcal A$$ と連続なシンボル、$$\operatorname{ind}_a:K_c(T^*X)\to\mathbb Z$$ の定義と切除
- §3 乗法性：積多様体の上の積型の作用素、指数の乗法性、コンパクト Lie 群の作用と同変指数、ファイバー束の上のねじれ積の乗法性
- §4 Bott 類の指数：$$S^1$$ の Toeplitz 作用素から $$\operatorname{ind}(\beta)=1$$、$$O(k)$$ 同変な Bott 類、球面上の $$d+d^*$$ による計算
- §5 Thom 同型との整合と位相的指数：$$T^*V\cong\pi^*(V\otimes\mathbb C)$$、Thom 同型との整合、位相的指数の定義と $$\operatorname{ind}_a=\operatorname{ind}_t$$ の証明
- §6 コホモロジー形と例：Chern 指標による $$\operatorname{ind}P=(-1)^n\int_{T^*X}\operatorname{ch}[\sigma_P]\,\pi^*\operatorname{Td}(T_{\mathbb C}X)$$、Toeplitz 作用素、奇数次元の微分作用素、Riemann–Roch

## 検査の状況

- 4人の査読者が独立に §1〜§2、§3、§4、§5〜§6 を、誤りだけでなく証明に飛躍や省略がないかまで検査しました。直したのは、主張の範囲の誤り（次元の異なる成分を許していた解析的指数の基本性質）、証明の欠落（ねじれ積の well-defined 性での計量のとり方、同変な Bott 類の延長での計量、Thom 同型との整合でのユニタリ性）、前提とする前の巻の番号の書き漏れです。
- 計算は各担当と査読者が Python で検算しました（Toeplitz 作用素の指数と回転数、Bott 類の巻き数、球面上の局所化の符号、コホモロジー形の符号を二つの例で確認、問題の解答）。
- 表記は、記号の衝突（切り落とし関数と階数、部分群の記号など）と書式を点検しました。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-15：v1 公開（101ページ、問題19問・★8問）。
