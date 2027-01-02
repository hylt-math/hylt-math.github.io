---
layout: post
date: 2027-01-02 16:05:10 +0900
title: "Chow の定理：射影空間の閉じた解析的部分集合は、代数的である"
short_title: "Chow の定理"
series: "教材：幾何学を支える定理"
series_order: 13
status: textbook
tags: [教材, 複素幾何, 代数幾何, 射影空間]
abstract: "射影空間の閉じた解析的部分集合が、同次多項式の共通零点であることを、2通りに証明する。錐の頂点を埋めて冪級数を読む短い証明と、射影を使って方程式を書き下す証明で、後のほうからは、次数 d の集合なら d 次の方程式で足りることも分かる。3次のねじれ曲線の計算と、仮定を弱めると崩れる例も入れる。問題3問と全問の解答つき。"
pdf: /assets/pdf/chow-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（7ページ）。前提は、射影空間と正則関数の初歩（<a href="{{ '/2026/11/29/kiso-02-complex-manifolds/' | relative_url }}">基礎2</a>）です。<strong>解析的集合の局所理論の事実は引用で、Remmert–Stein の定理と固有な射影の補題は、同じシリーズの <a href="{{ '/2027/01/02/remmert-proper-mapping-theorem/' | relative_url }}">Remmert の固有写像定理</a> で証明したものを引きます</strong>。ほかに、Hilbert の基底定理、陰関数定理、Sard の定理を使います。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Chow">
$$\mathbb{CP}^n$$ の閉じた解析的部分集合は、有限個の同次多項式の共通零点である。とくに、$$\mathbb{CP}^n$$ の閉じた複素部分多様体は、代数的である。
</div>

- §1 定理と、成り立たない例：$$y=e^x$$ と、コンパクトな実解析的曲線 $$\cosh x+y^2=2$$
- §2 1つ目の証明：錐の頂点を埋める
- §3 2つ目の証明：射影して、$$d$$ 次の方程式を書く（3次のねじれ曲線の図と計算）
- §4 使われる所：射影多様体、正則写像、GAGA、増大度による判定
