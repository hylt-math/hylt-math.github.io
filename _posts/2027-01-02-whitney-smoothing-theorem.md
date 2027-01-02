---
layout: post
date: 2027-01-02 15:40:10 +0900
title: "Whitney の定理：C¹ 級の多様体に入る滑らかな構造"
short_title: "Whitney の定理（C¹ 級の多様体の滑らかな構造）"
series: "教材：幾何学を支える定理"
series_order: 7
status: textbook
tags: [教材, 多様体, 微分構造, 平滑化]
abstract: "座標変換が $$C^1$$ 級の多様体は、座標近傍を選び直して $$C^\\infty$$ 級にできる。できた多様体は、微分同相を除いて1つに決まる。この2つを、コンパクト性を仮定せずに最後まで証明し、$$C^0$$ 級ではどこで崩れるかを見る。問題3問と全問の解答つき。"
pdf: /assets/pdf/whitney-smoothing-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（7ページ）。前提は、多様体の定義（<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎1</a> §2）と平滑化です。<strong>証明なしで使うのは、1の分割、逆関数定理、軟化子による平滑化の収束です</strong>。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Whitney、存在">
$$1\le k<\infty$$ とする。$$C^k$$ 級の多様体には、両立する $$C^\infty$$ 構造がある。
</div>

<div class="theorem" data-name="一意性">
$$1\le k<\infty$$ とし、$$M$$、$$N$$ を $$C^\infty$$ 級の多様体とする。$$C^k$$ 級の微分同相 $$M\to N$$ があれば、$$C^\infty$$ 級の微分同相もある。
</div>

- §1 定理：線分と半円をつないだ曲線、$$\mathbb R$$ の3つの座標
- §2 2つの道具：恒等写像に $$C^1$$ で近い写像、縁で消える近似
- §3 存在の証明：座標近傍を1枚ずつ足す
- §4 一意性の証明：微分同相を少しずつならす
- §5 $$C^0$$ 級では成り立たない
- §6 使われる所
