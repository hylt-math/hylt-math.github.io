---
layout: post
date: 2027-01-02 15:41:20 +0900
title: "Lie の第3定理：どの有限次元の実 Lie 代数にも、Lie 群がある"
short_title: "Lie の第3定理"
series: "教材：幾何学を支える定理"
series_order: 11
status: textbook
tags: [教材, Lie群, Lie代数, Levi分解, 中心拡大]
abstract: "有限次元の実 Lie 代数には、それを Lie 代数とする単連結な Lie 群がある。Lie 代数を行列で書ける部分と、1次元ずつ積める部分に分けて（Levi 分解、証明つき）、群を組み立てる。群がいつできるかを、群の上の2形式を球面で積分して見る方法と、無限次元では成り立たない例も入れる。問題3問と全問の解答つき。"
pdf: /assets/pdf/lie-third-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（10ページ）。前提は、<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎1</a> の Lie 群と Frobenius の定理、被覆空間です。Ado の定理は使いません。<strong>証明なしで使うのは、Lie 群の普遍被覆が Lie 群であること、葉が第2可算であること、跡についての Cartan の判定条件です。幾何的な別証明では $$\pi_2(G)=0$$、無限次元の例では Kuiper の定理と、準同型の積分の Banach 版も引用します</strong>。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Lie の第3定理">
どの有限次元の実 Lie 代数 $$\mathfrak g$$ についても、$$\mathfrak g$$ を Lie 代数とする単連結な Lie 群が、同型を除いてただ1つある。
</div>

- §1 定理と、組み立ての設計図
- §2 3つの道具：部分代数には部分群がある、準同型の積分、半直積の積分
- §3 定理の証明
- §4 Levi 分解の証明：Whitehead の第2補題
- §5 幾何で見る：中心の方向は、面積を測る（Heisenberg 群）
- §6 無限次元では成り立たない：球面の上の積分の値が稠密になる例
- §7 使われる所と、注意：無限小の作用から群の作用へ、Ado の定理との関係
