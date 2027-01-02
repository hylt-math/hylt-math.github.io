---
layout: post
date: 2027-01-02 15:40:00 +0900
title: "Myers–Steenrod の定理：距離を保つ写像の滑らかさと、等長変換群"
short_title: "Myers–Steenrod の定理"
series: "教材：幾何学を支える定理"
series_order: 6
status: textbook
tags: [教材, Riemann幾何, 等長変換, Lie群]
abstract: "Riemann 多様体の間の距離を保つ写像は、連続かどうかさえ仮定しなくても滑らかで、計量を保つ。連結な Riemann 多様体の等長変換の全体は Lie 群になり、作用は滑らかである。この2つを最後まで証明する。仮定を落とすと崩れる例と、問題3問と全問の解答つき。"
pdf: /assets/pdf/myers-steenrod-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（9ページ）。前提は、Riemann 計量、Levi-Civita 接続、平行移動、測地線と指数写像です。<strong>証明なしで使うのは、測地線が近くでは最短であること（証明は「<a href="{{ '/2027/01/02/good-covers/' | relative_url }}">よい被覆の存在</a>」にあります）、常微分方程式の解の滑らかな依存とベクトル場の流れ、逆関数定理、Ascoli–Arzelà の定理、Lie 群の間の連続な準同型が滑らかなことです</strong>。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Myers–Steenrod、その1">
$$M$$、$$N$$ を連結な Riemann 多様体とし、写像 $$F:M\to N$$ が $$d(F(x),F(y))=d(x,y)$$ をみたすとする。このとき $$F$$ は滑らかで、計量を保つ。$$F$$ が全射なら、微分同相である。
</div>

<div class="theorem" data-name="Myers–Steenrod、その2">
$$n$$ 次元の連結な Riemann 多様体 $$M$$ の等長変換群は、コンパクト開位相について Lie 群で、$$M$$ への作用は滑らかである。次元は $$\frac12n(n+1)$$ 以下で、$$M$$ がコンパクトなら、群もコンパクトである。
</div>

- §1 距離を保つ写像は滑らかである：最短線は最短線に移る。折り紙と、最大値ノルムの平面で崩れる例
- §2 等長変換群は Lie 群である：1点の枠の行き先が全体を決める。枠束の中の軌道が、閉じた部分多様体になることを示す
- §3 使われる所：固定部分群、固有な作用、商多様体、等質空間
