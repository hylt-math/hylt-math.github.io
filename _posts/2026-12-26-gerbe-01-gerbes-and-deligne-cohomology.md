---
layout: post
date: 2026-12-26 20:00:00 +0900
title: "教材 gerbe 第1巻　gerbe と Deligne コホモロジー"
short_title: "gerbe 第1巻：gerbe と Deligne コホモロジー"
series: "教材：gerbe"
series_order: 1
series_label: "gerbe 1"
status: textbook
tags: [教材, gerbe, Deligne コホモロジー, Dixmier–Douady 類, ホロノミー, Courant 代数, ねじれたベクトル束]
abstract: "直線束が H²(M;ℤ) を表すように、H³(M;ℤ) を幾何的に表すものが gerbe である。直線束だけを使う bundle gerbe の定義から始め、Dixmier–Douady 類による分類、接続と3形式の曲率、Deligne コホモロジー、閉曲面に沿うホロノミーを、証明をつけて説明する。続いて、束の持ち上げの障害とねじれた Chern 指標を扱い、最後に、一般化幾何の H と B 変換を gerbe の言葉で説明する。問題20問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/gerbe-01-v1-1-ja.pdf
pdf_version: "v1.1"
updated: 2026-12-30
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（46ページ）。全2巻のシリーズ「gerbe」の第1巻で、前提は<a href="{{ '/course/' | relative_url }}">基礎1・3</a>です（最後の §7 では一般化幾何2 も使います）。gerbe を一度学んだことのある人が、証明を追いながら思い出せるように書きました。<strong>H³(M;ℤ) による分類、接続と curving の存在、整数的な閉3形式がすべて曲率になること、Deligne コホモロジーの2つの完全列、接続つきの gerbe の分類、ホロノミーの Stokes の公式と局所公式、持ち上げの障害、ねじれた Chern 指標、exact Courant 代数との対応は、本文で証明しています</strong>。引用だけのものは、球面などの整係数コホモロジー、普遍係数定理、2次のホモロジー類が閉曲面で表されること（ホロノミーが gerbe を決めることの証明で使います）、Cheeger–Simons の微分指標との一致、閉曲線の空間の上の線束、捩れの類に有限階数の加群があること（Serre）、無限次元の射影ユニタリ群の束の分類（Dixmier–Douady）です。圏としての gerbe（stack）、正則な gerbe、同変な gerbe は扱いません。問題は<strong>★印の8問だけ解けば十分</strong>です（全20問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

## この巻の内容（全7節）

- §1 主題と地図：直線束から gerbe へ、gerbe が現れる場所、符号の方針
- §2 gerbe と Dixmier–Douady 類：bundle gerbe、例、自明化、安定同型と分類
- §3 接続と曲率：curving、3形式 $$H$$、局所データ、$$S^3$$ と $$S^1\times N$$ の例
- §4 Deligne コホモロジー：定義、2つの完全列、接続つきの gerbe の分類
- §5 ホロノミー：Stokes の公式、局所公式、ホロノミーが gerbe を決めること、$$\mathrm{SU}(2)$$ の例
- §6 持ち上げの gerbe とねじれたベクトル束：$$\mathrm{PU}(n)$$、加群、ねじれた Chern 指標、無限次元の場合
- §7 Courant 代数との関係とまとめ：curving と分解、$$B$$ 変換、Lie 群の例、第2巻と非可換幾何へ

<div class="theorem" data-name="gerbe の分類">
gerbe が自明化をもつための必要十分条件は、Dixmier–Douady 類が 0 であることである。多様体 $$M$$ の上の gerbe は、安定同型を除いて $$H^3(M;\mathbb{Z})$$ と 1 対 1 に対応する。
</div>

<div class="theorem" data-name="曲率と整数性">
接続つきの gerbe の局所データを $$b_i,a_{ij},f_{ijk}$$ とすると、曲率は $$H=db_i$$ で、

$$
b_j-b_i=da_{ij},\qquad a_{jk}-a_{ik}+a_{ij}=-df_{ijk}
$$

が成り立つ。$$H$$ の類は Dixmier–Douady 類の実係数の像である。閉 3 形式が gerbe の曲率になるための必要十分条件は、その類が整数的であることである。
</div>

<div class="theorem" data-name="Deligne コホモロジー">
接続つきの gerbe は、接続つきの安定同型を除いて、3次の Deligne コホモロジー $$\hat H^3(M)$$ で分類される。次の列は完全である。

$$
0\to H^2(M;\mathbb{R}/\mathbb{Z})\to\hat H^3(M)\to\Omega^3_{\mathbb{Z}}(M)\to0
$$

ここで $$\Omega^3_{\mathbb{Z}}(M)$$ は整数的な閉 3 形式の全体で、右の写像は曲率である。
</div>

<div class="theorem" data-name="ホロノミー">
向きづけられたコンパクトな3次元多様体 $$V$$ からの写像 $$\Phi$$ について、境界に沿うホロノミーは

$$
\mathrm{Hol}(\partial V)=\exp\Bigl(2\pi i\int_V\Phi^*H\Bigr)
$$

である。すべての閉曲面に沿うホロノミーが等しい2つの接続つきの gerbe は、接続つきで安定同型である。
</div>

<div class="theorem" data-name="ねじれた Chern 指標">
階数 $$n\ge1$$ の加群（ねじれたベクトル束）をもつ gerbe の Dixmier–Douady 類は、$$n$$ 倍すると 0 になる。加群 $$E$$ の Chern 指標は底空間の上の形式になり、

$$
(d-H\wedge)\,\mathrm{ch}_{\mathcal{G}}(E)=0
$$

をみたす。
</div>

全体を通しての考え方：直線束の理論を1段ずつ上げる。貼り合わせの関数は貼り合わせの直線束に、接続の1形式は2形式に、閉曲線のホロノミーは閉曲面のホロノミーに替わる。どの段でも、Čech–de Rham の複体の同じ計算が働く。符号と $$2\pi i$$ の置き方は、前の巻と、続く第2巻「twisted K 理論と T 双対」で同じ式が使えるように決めた。

## 検査の状況

- 3人の査読者（執筆とは別の AI）が独立に §1〜§3、§4・§5、§6・§7 と巻末を、解答も含めて検査しました。主な定理の結論に誤りは見つかりませんでした。本文の符号と双対の取り方の誤り2件と、証明の説明が足りないところを直しました。
- 3次元球面と3次元トーラスの例の積分、ホロノミーの局所公式、$$\mathrm{SU}(2)$$ の3形式の定数は、計算機でも確かめました。全ページを画像で確認しました。
- 証明を確かめたのは AI だけなので、注意して読んでください。
- 参考文献の題名・掲載誌・年は、公開の目録などと照らし合わせました。引いた主張を公開されている版で確かめたのは、巻末で（*）をつけたものの、そこに書いた範囲だけです。Brylinski の本、Cheeger–Simons、Dixmier–Douady、Giraud、Grothendieck の原典は確かめていません。

## 改訂履歴

- 2026-12-30：v1.1（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません。[前の版（v1）]({{ '/assets/pdf/gerbe-01-v1-ja.pdf' | relative_url }})

- 2026-12-26：v1 公開（46ページ、問題20問・★8問）。
