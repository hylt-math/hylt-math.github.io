---
layout: post
date: 2027-01-02 08:45:00 +0900
title: "Newlander–Nirenberg の定理：3つの証明"
short_title: "Newlander–Nirenberg の定理"
series: "教材：幾何学を支える定理"
series_order: 1
status: textbook
tags: [教材, 複素幾何, 概複素構造, 楕円型方程式, L2評価, 可積分性]
abstract: "可積分な概複素構造は複素構造から来る、という Newlander–Nirenberg の定理を、考え方の違う3つの方法で最後まで証明する。よい座標を選んで実解析的にする Malgrange の方法、座標を少しずつ直す Webster の速い反復、重みつきの L² 評価で線形の方程式を解く Hörmander の方法を、まず実2次元で試し、それから高い次元で証明する。最後に3つを比べ、正則ベクトル束の版も証明する。問題20問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/newlander-nirenberg-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（51ページ）。<a href="{{ '/2026/11/29/kiso-02-complex-manifolds/' | relative_url }}">基礎2</a> の定理3.20 では引用だけにした定理を、3通りに証明します。前提は基礎1・2 と、Hilbert 空間の初歩です（§5 では基礎4 の Sobolev の埋め込みも使います）。<strong>証明なしで使う一般論は、球の Dirichlet 問題、Newton ポテンシャルの Hölder 評価、Banach 空間の陰関数定理と、関数解析の基本的な定理です</strong>。この定理に固有の部分は、すべて本文で証明しています。§1 と §2 のあとは、3つの証明のどれから読んでもかまいません。問題は<strong>★印の8問だけ解けば十分</strong>です（全20問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Newlander–Nirenberg">
滑らかな概複素構造 $$J$$ の Nijenhuis テンソルが $$N_J=0$$ をみたすなら、各点の近くに、$$J$$ が標準形になる複素座標がある。
</div>

## この冊子の内容（全6節）

- §1 何を示すか：標準の複素構造からのずれ $$\varphi$$、方程式 $$\bar\partial\varphi=\frac12[\varphi,\varphi]$$、座標のとれない例、3つの道の地図
- §2 実2次元で、3つの道を試す：楕円の場と等温座標
- §3 Malgrange：複素化して葉をたどる、ゲージ固定、楕円型、解の実解析性
- §4 Webster：ホモトピー公式、領域を縮めながら速い反復
- §5 Hörmander：縁で急に落ちる重み、基本の等式、稠密性、方程式を解く
- §6 比べる：$$N_J=0$$ の使い所、滑らかさ、正則ベクトル束の版、平滑化の要る問題との違い

3つの証明は、何を動かすかが違います。Malgrange は座標を1回だけ選び、$$\varphi$$ を楕円型の方程式の解にします。Webster は座標を何度も直し、ずれを毎回2乗の小ささにします。Hörmander は何も動かさず、$$\bar\partial_J u=\bar\partial_J z^j$$ の小さい解 $$u^j$$ を見つけて、$$z^j-u^j$$ を座標にします。

<div class="theorem" data-name="局所正則枠">
$$\alpha$$ を、$$0\in\mathbb C^n$$ の近くの滑らかな $$(0,1)$$ 形式の正方行列で、$$\bar\partial\alpha+\alpha\wedge\alpha=0$$ をみたすとする。$$0$$ の近くに、滑らかで可逆な行列 $$g$$ で、$$\bar\partial g+\alpha g=0$$ となるものがある。
</div>

この定理も、§4 のホモトピー公式と同じ反復で証明します。
