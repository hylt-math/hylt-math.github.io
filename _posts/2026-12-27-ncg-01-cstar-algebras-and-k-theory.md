---
layout: post
date: 2026-12-27 00:30:00 +0900
title: "教材 非可換幾何 第1巻　C*環と K 理論"
short_title: "非可換幾何 第1巻：C*環と K 理論"
series: "教材：非可換幾何"
series_order: 1
series_label: "非可換幾何 1"
status: textbook
tags: [教材, 非可換幾何, C*環, K 理論, 森田同値, gerbe, twisted K 理論, 非可換トーラス]
abstract: "空間をその上の関数の環から取り戻す Gelfand–Naimark の定理から始めて、C*環の K 理論を作る。Toeplitz 環についての 1 つの計算から、Bott 周期性と、接合積の K 群を求める Pimsner–Voiculescu の完全列を証明する。後半では、gerbe に対応する環の K 理論が twisted K 理論であることと、非可換トーラスの K 群、トレースの値、森田同値による分類を証明する。問題20問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/ncg-01-v1-2-ja.pdf
pdf_version: "v1.2"
updated: 2026-12-30
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（53ページ）。全4巻のシリーズ「非可換幾何」の第1巻で、前提は<a href="{{ '/course/' | relative_url }}">指数定理2</a>です（後半の §6・§7 で gerbe 1・2 を、Toeplitz 作用素の指数との比較で基礎4 を使います）。作用素環の知識は仮定しません。<strong>Gelfand–Naimark の定理、Serre–Swan の定理、充満な射影で切り出した環の K<sub>0</sub> が変わらないこと、K 群の完全列、Bott 周期性、Pimsner–Voiculescu の完全列、gerbe の C*環から空間と Dixmier–Douady 類が決まること、その K 理論が twisted K 理論であること、非可換トーラスの K 群とトレースの値、同型と森田同値による分類は、本文で証明しています</strong>。引用だけのものは、Connes の Thom 同型、安定同型と森田同値の関係（Brown–Green–Rieffel）、捩れ元の Dixmier–Douady 類には有限階数の加群があること、非可換トーラスの射影の c<sub>1</sub> が整数になることなどで、巻末に一覧があります。関数解析の基本的な定理は、証明なしで使います。von Neumann 環、KK 理論、分類理論は扱いません。問題は<strong>★印の8問だけ解けば十分</strong>です（全20問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

## この巻の内容（全7節）

- §1 主題と地図：関数の環から空間へ、非可換な環の3つの出どころ、Toeplitz 環の役割
- §2 C*環：スペクトル、Gelfand–Naimark の定理、関数計算、イデアル、状態と表現
- §3 射影加群と $$K_0$$：Serre–Swan の定理、冪等元、トレース、森田同値
- §4 $$K_1$$ と完全列：指数写像、Fredholm 指数、懸垂
- §5 Toeplitz 環：接合積、Cuntz の方法による Bott 周期性、Pimsner–Voiculescu の完全列
- §6 gerbe に対応する C*環：イデアルと既約表現、twisted $$K$$ 理論、行列環の束
- §7 非可換トーラス：$$K$$ 群、Powers–Rieffel の射影、トレース、森田同値、次の巻へ

<div class="theorem" data-name="Pimsner–Voiculescu の完全列">
$$A$$ を単位元をもつ C*環、$$\alpha$$ をその自己同型とする。接合積 $$A\rtimes_\alpha\mathbb Z$$ の $$K$$ 群について、短完全列

$$
0\to\operatorname{Coker}\bigl(1-\alpha_*:K_i(A)\to K_i(A)\bigr)\to K_i(A\rtimes_\alpha\mathbb Z)\to\operatorname{Ker}\bigl(1-\alpha_*:K_{i-1}(A)\to K_{i-1}(A)\bigr)\to0
$$

がある（$$i\in\mathbb Z/2$$）。
</div>

<div class="theorem" data-name="gerbe に対応する C*環">
多様体 $$M$$ の上の gerbe $$\mathcal G$$ に対し、無限階数の加群の上のコンパクト作用素の束の、無限遠で 0 になる切断の環を $$A(M)$$ とする。C*環 $$A(M)$$ は、$$M$$ と Dixmier–Douady 類 $$\mathrm{DD}(\mathcal G)$$ を、同相を除いて決める。$$M$$ が閉多様体なら

$$
K^i_{\mathcal G}(M)\cong K_i(A(M))\qquad(i\in\mathbb Z/2)
$$

である。
</div>

<div class="theorem" data-name="非可換トーラス">
$$A_\theta$$ を、$$UV=e^{2\pi i\theta}VU$$ をみたすユニタリ元 $$U,V$$ で生成される普遍 C*環、$$\tau$$ をその標準的なトレースとする。

$$
K_0(A_\theta)\cong K_1(A_\theta)\cong\mathbb Z^2,\qquad \tau_*(K_0(A_\theta))=\mathbb Z+\theta\mathbb Z
$$

である。$$\theta,\theta'$$ が無理数のとき、$$A_\theta\cong A_{\theta'}$$ であるための必要十分条件は $$\theta'\equiv\pm\theta\pmod{\mathbb Z}$$ である。また、$$A_\theta$$ と $$A_{\theta'}$$ が森田同値であるための必要十分条件は、$$ad-bc=\pm1$$ をみたす整数 $$a,b,c,d$$ によって $$\theta'=\dfrac{a\theta+b}{c\theta+d}$$ と書けることである。
</div>

どれもよく知られた結果です。Bott 周期性と Pimsner–Voiculescu の完全列は、Cuntz の方法で証明しました。

## 検査の状況

- 3人の査読者（執筆とは別の AI）が独立に §1〜§3、§4・§5、§6・§7 と巻末を、解答も含めて検査しました。主な定理の結論に誤りは見つかりませんでした。証明の説明が足りないところ、用語の定義の条件、射影の $$c_1$$ の符号の説明などを直しました。
- Bott 周期性の証明の中心になる作用素の関係式、境界写像の公式、Powers–Rieffel の射影のトレースと $$c_1$$ は、計算機でも数値で確かめました。全ページを画像で確認しました。
- 証明を確かめたのは AI だけなので、注意して読んでください。
- 参考文献は、巻末で（*）をつけたものだけ、そこに書いた範囲で、公開されている版と照合しました。Pimsner–Voiculescu、Cuntz、Connes の Thom 同型の原論文と、標準的な教科書は照合していません。非可換トーラスの射影の $$c_1$$ の値は、Connes の論文と符号が逆ですが、これは交換関係の約束の違いによるもので、この巻の約束では $$-1$$ が正しい値です（第2巻 §6.5 で確かめました）。

## 改訂履歴

- 2026-12-30：v1.2（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません。[前の版（v1.1）]({{ '/assets/pdf/ncg-01-v1-1-ja.pdf' | relative_url }})

- 2026-12-27：v1.1。射影の $$c_1$$ の符号が Connes の論文と逆になる理由の説明を、第2巻で確かめた結果に合わせました。定理などの番号とページ数は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/ncg-01-v1-ja.pdf' | relative_url }})。

- 2026-12-27：v1 公開（53ページ、問題20問・★8問）。
