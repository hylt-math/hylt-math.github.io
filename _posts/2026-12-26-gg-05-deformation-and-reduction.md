---
layout: post
title: "教材 一般化幾何 第5巻　変形と簡約"
short_title: "一般化幾何 第5巻：変形と簡約"
series: "教材：一般化幾何"
series_order: 5
series_label: "一般化幾何 5"
status: textbook
tags: [教材, 一般化幾何, 一般化複素構造, 変形理論, Maurer–Cartan 方程式, Kuranishi 空間, 簡約, モーメント写像, Courant 代数, 正則 Poisson 構造]
abstract: "一般化複素構造の近くにはどんな構造があるか（変形）、対称性で割った商に構造は残るか（簡約）を扱う巻。前半では、Maurer–Cartan 方程式を導き、コンパクトな多様体の小さい変形がすべて有限次元の空間で表されること（Kuranishi の定理）を証明して、射影空間やシンプレクティック多様体の変形を決める。後半では、Courant 代数、Dirac 構造、一般化複素構造を群の作用で割り、射影空間の正則 Poisson 構造を平坦な空間の簡約として作る。問題21問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/gg-05-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（45ページ）。全6巻のシリーズ「一般化幾何」の第5巻で、前提は<a href="{{ '/course/' | relative_url }}">基礎4 と、一般化幾何1・2</a>です（§4 で三種の神器2 の、射影空間の直線束のコホモロジーを使います。主張だけ知っていれば読めます）。第3巻と第4巻、統合論文は読んでいなくてもかまいません。前半（§2〜§4、変形）と後半（§5〜§7、簡約）は、ほぼ独立に読めます。<strong>変形の方程式、Kuranishi の定理と完備性、Courant 代数・Dirac 構造・一般化複素構造の簡約、Kähler 商の定理は、本文で証明しています</strong>。引用だけのものは、3 次元射影空間の正則 Poisson 構造が 6 つの成分からなること、stable な一般化複素構造の変形、Hitchin の定理、射影空間の Poisson 構造の 2 次の持ち上げ（一般の次元）、トーリック多様体の Delzant の構成です。自由でない作用や、モーメント写像の正則値でない所での簡約は扱いません。問題は<strong>★印の8問だけ解けば十分</strong>です（全21問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

## この巻の内容（全7節）

- §1 主題と地図：近くにある構造、対称性で割る、2 つの話が出会うところ
- §2 Maurer–Cartan 方程式：横断的な組とグラフ、スピノルの分解、閉じる条件、複素多様体の場合、障害
- §3 小さい変形の空間：Sobolev 空間での準備、Kuranishi の族、完備性、族から判定する方法
- §4 変形の例：射影空間、シンプレクティック多様体と複素トーラス、$$\mathcal{J}_\sigma$$ の変形、2 重点の類
- §5 群の作用と Courant 代数の簡約：モーメント写像、拡大された作用、商の 3 形式
- §6 Dirac 構造と一般化複素構造の簡約：シンプレクティック簡約、Poisson 簡約、型の変わる例
- §7 Kähler 商と $$\mathcal{J}_\sigma$$：射影空間、変形と簡約の関係

<div class="theorem" data-name="Maurer–Cartan 方程式（Liu–Weinstein–Xu）">
$$L$$ を一般化複素構造の $$+i$$ 固有束とする。$$L$$ に近い部分束は、$$\varepsilon\in\Gamma(\Lambda^2L^*)$$ のグラフ $$L_\varepsilon=\{x+\iota_x\varepsilon\}$$ として書ける。$$L_\varepsilon$$ が括弧で閉じることは

$$
d_L\varepsilon+\tfrac12[\varepsilon,\varepsilon]=0
$$

と同値である。
</div>

<div class="theorem" data-name="小さい変形の空間（Kuranishi、Gualtieri）">
コンパクトな多様体の上の一般化複素構造 $$\mathcal{J}$$ に対し、$$H^2(L)$$ の $$0$$ の近傍で定義された解析的な写像 $$\Phi$$（値は $$H^3(L)$$）があって、$$\mathcal{J}$$ に十分近い一般化複素構造は、どれも、$$\Phi(t)=0$$ となる点 $$t$$ に対応する構造と同値である。
</div>

<div class="theorem" data-name="一般化複素構造の簡約（Bursztyn–Cavalcanti–Gualtieri）">
コンパクトな連結群 $$G$$ の作用と、$$G$$ が自由に作用する不変な部分多様体 $$N$$ から決まるイソトロピックな部分束を $$K$$ とする。不変な一般化複素構造 $$\mathcal{J}$$ は、$$N$$ の上で $$\mathcal{J}K\cap K^\perp\subset K$$ が成り立ち、$$K\cap\mathcal{J}K$$ の階数が一定なら、商 $$N/G$$ の一般化複素構造を定める。
</div>

<div class="theorem" data-name="射影平面での 2 つの見方">
$$\mathbb{CP}^2$$ の複素構造に近い一般化複素構造は、どれも、3 次斉次式 $$F$$ の定める正則 Poisson 構造 $$\sigma_F$$ の $$\mathcal{J}_{\sigma_F}$$ と同値である。これは、$$\mathbb{C}^3$$ の 2 次の Poisson 構造

$$
\beta_F=\tfrac13\Bigl(\frac{\partial F}{\partial z_0}\partial_1\wedge\partial_2+\frac{\partial F}{\partial z_1}\partial_2\wedge\partial_0+\frac{\partial F}{\partial z_2}\partial_0\wedge\partial_1\Bigr)
$$

の定める一般化複素構造を、$$S^1$$ で簡約したものである。
</div>

全体を通しての考え方：変形も簡約も、接束と余接束の直和の中の部分束 $$L$$ についての問いに直す。変形では、$$L$$ の近くの部分束を $$L$$ の上の 2 形式で表す。簡約では、作用のベクトル場とモーメント写像の微分を合わせた部分束 $$K$$ で割る。どちらの計算も、第1巻と第2巻で作った道具でできる。小さい変形をすべて尽くすことの証明（§3）だけは、基礎4 の解析を使う。

## 検査の状況

- 3人の査読者（執筆とは別の AI）が独立に §1・§2・§4、§3、§5〜§7 と巻末を、解答も含めて検査しました。主な定理の主張と符号に誤りは見つかりませんでした。仮定の書き落としと、証明や例の説明が足りないところを直しました。
- Maurer–Cartan 方程式の符号、$$\mathbb{CP}^2$$ の 3 次曲線の表、$$\beta_F$$ が Poisson 構造で $$\sigma_F$$ に移ること、球面から射影空間への簡約、トーラスの例などは、計算機でも確かめました。全ページを画像で確認しました。
- 証明を確かめたのは AI だけなので、注意して読んでください。
- 参考文献のうち、公開されている版で内容を確かめたのは、巻末で（*）をつけたものの、そこに書いた範囲だけです。Kuranishi、Marsden–Weinstein などの原論文は、引いた内容を原本と照合していません。

## 改訂履歴

- 2026-12-26：v1 公開（45ページ、問題21問・★8問）。
