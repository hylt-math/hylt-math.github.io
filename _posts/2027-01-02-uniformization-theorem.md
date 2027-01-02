---
layout: post
date: 2027-01-02 19:10:00 +0900
title: "一意化定理：単連結な Riemann 面は、球面、平面、円板の3つしかない"
short_title: "一意化定理"
series: "教材：幾何学を支える定理"
series_order: 15
status: textbook
tags: [教材, Riemann 面, 複素幾何, 等角写像]
abstract: "単連結な Riemann 面が CP¹、C、円板のどれかと双正則であることを証明する。面の上に流れを作り、流線を水平な直線に写すと、面は切れ目を1つ入れた球面になる。切れ目を開いて円板にし、円板を大きくしていく。回転面の上の流線を計算で描いた図と、3つの世界のタイル張りの図も入れる。問題3問と全問の解答つき。"
pdf: /assets/pdf/uniformization-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（8ページ）。前提は、1変数の関数論、微分形式と de Rham コホモロジー（<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎1</a>）、Riemann 面の初歩（<a href="{{ '/2026/11/29/kiso-02-complex-manifolds/' | relative_url }}">基礎2</a>、<a href="{{ '/2026/12/19/sanshu-01-riemann-roch/' | relative_url }}">三種の神器1</a>）です。<strong>証明なしで使うのは、縁が滑らかなコンパクト曲面の上の Dirichlet 問題、曲面の Poincaré 双対、Sard の定理、1変数の関数論の標準的な定理です</strong>。Koebe の増大度の評価は、問題の中で証明します。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Koebe、Poincaré">
単連結な Riemann 面は、$$\mathbb{CP}^1$$、$$\mathbb{C}$$、単位円板 $$\{\vert z\vert<1\}$$ のどれか1つと双正則である。
</div>

- §1 定理と、証明の中心になる図：流線を水平に写し、切れ目を開く
- §2 穴を埋めながら広げる：コンパクトな面の列で、内側から埋める
- §3 切れ目の入った球面に写す：Dirichlet 問題と偏角の原理
- §4 円板を大きくしていく：極限が平面か円板になる
- §5 使われる所：Riemann の写像定理、すべての Riemann 面の分類、定曲率の計量、小さい Picard の定理
