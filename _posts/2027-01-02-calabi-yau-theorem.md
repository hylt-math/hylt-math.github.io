---
layout: post
date: 2027-01-02 19:10:10 +0900
title: "Calabi–Yau の定理：c₁ = 0 なら、各 Kähler 類に Ricci 平坦な計量がただ1つある"
short_title: "Calabi–Yau の定理"
series: "教材：幾何学を支える定理"
series_order: 16
status: textbook
tags: [教材, 複素幾何, Kähler 幾何, Ricci 曲率, 偏微分方程式]
abstract: "コンパクト Kähler 多様体の Ricci 曲率についての Calabi 予想を、Yau の方法で証明する。問題を複素 Monge–Ampère 方程式に直し、解の分かる場合から少しずつ動かして解く。C⁰、C²、C³ の3つの評価はすべて証明する。方程式を数値で解いて網の変形として描いた図、江口・Hanson 空間の図、c₁ < 0 の場合（問題）も入れる。問題3問と全問の解答つき。"
pdf: /assets/pdf/calabi-yau-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（10ページ）。前提は、Kähler 多様体の初歩（<a href="{{ '/2026/11/29/kiso-02-complex-manifolds/' | relative_url }}">基礎2</a> §7）と、閉多様体の上の楕円型作用素（<a href="{{ '/2026/12/05/kiso-04-elliptic-hodge/' | relative_url }}">基礎4</a>）です。<strong>証明なしで使うのは、Sobolev の不等式、線形の方程式についての Schauder の評価、Banach 空間の陰関数定理です</strong>。$$\partial\bar\partial$$ 補題と線形の方程式の可解性は、<a href="{{ '/2026/12/20/sanshu-02-kahler-kodaira/' | relative_url }}">三種の神器2</a>と基礎4 で証明したものを引きます。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Calabi–Yau">
コンパクト Kähler 多様体 $$X$$ で $$c_1(X)=0\in H^2(X;\mathbb{R})$$ なら、どの Kähler 類にも、Ricci 平坦な Kähler 計量がただ1つある。より一般に、$$2\pi c_1(X)$$ を代表するどの閉 $$(1,1)$$ 形式も、各 Kähler 類の、ただ1つの Kähler 計量の Ricci 形式である。
</div>

- §1 定理と、複素 Monge–Ampère 方程式 $$(\omega+i\partial\bar\partial\varphi)^n=e^F\omega^n$$ への言い換え（方程式を解いて描いた図）
- §2 解き方：少しずつ動かす（連続法）
- §3 $$C^0$$ 評価：部分積分と Sobolev の不等式のくり返し
- §4 $$C^2$$ 評価：最大値原理で固有値を抑える
- §5 $$C^3$$ 評価と、その先
- §6 使われる所：K3 曲面、$$c_1>0$$ なら単連結であること、Kähler–Einstein 計量、江口・Hanson 空間
