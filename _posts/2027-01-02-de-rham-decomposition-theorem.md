---
layout: post
date: 2027-01-02 15:40:20 +0900
title: "de Rham の分解定理：ホロノミーの分解は、空間の積になる"
short_title: "de Rham の分解定理"
series: "教材：幾何学を支える定理"
series_order: 8
status: textbook
tags: [教材, Riemann幾何, ホロノミー, 平行移動]
abstract: "完備で単連結な Riemann 多様体は、ホロノミー群が接空間の直交分解を保てば、Riemann 積に分かれる。さらに、ユークリッド空間と既約な多様体への分解は、順序を除いて1つしかない。この2つを最後まで証明する。仮定を落とすと崩れる例と、問題3問と全問の解答つき。"
pdf: /assets/pdf/de-rham-decomposition-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（9ページ）。前提は、Levi-Civita 接続、平行移動、測地線、被覆空間です。<strong>証明なしで使うのは、Frobenius の定理、平行移動、測地線が近くでは最短であること（証明は「<a href="{{ '/2027/01/02/good-covers/' | relative_url }}">よい被覆の存在</a>」にあります）、Hopf–Rinow の定理、普遍被覆です</strong>。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="de Rham の分解定理">
$$M$$ を完備で単連結な Riemann 多様体とし、$$T_pM=V\oplus W$$ を、ホロノミー群で保たれる直交分解とする。完備で単連結な $$M_1$$、$$M_2$$ があって、$$M$$ は Riemann 積 $$M_1\times M_2$$ と等長で、$$V$$、$$W$$ は各因子の接空間に対応する。
</div>

<div class="theorem" data-name="既約分解とその一意性">
完備で単連結な Riemann 多様体は、$$\mathbb R^m\times M_1\times\dots\times M_k$$（$$M_i$$ は既約で2次元以上）と分かれる。この分解は、$$M_i$$ の順序を除いてただ1つである。
</div>

- §1 定理：$$S^2\times\mathbb R$$ の平行移動
- §2 近くでは積になる
- §3 長方形を箱で埋める
- §4 大域的な分解の証明
- §5 仮定を落とすと：正三角形の格子のトーラスと、開いた円板
- §6 既約分解の一意性
- §7 使われる所
