---
layout: post
title: "教材 三種の神器 第1巻　Riemann 面と Riemann–Roch"
short_title: "三種の神器 第1巻：Riemann 面と Riemann–Roch"
series: "教材：三種の神器"
series_order: 1
series_label: "三種の神器 1"
status: textbook
tags: [教材, 三種の神器, Riemann面, Riemann-Roch, Serre双対, Abelの定理]
abstract: "コンパクト Riemann 面の上の正則直線束とベクトル束のコホモロジーを、有限次元性から完全に証明して、Riemann–Roch の定理 $$\\chi(\\mathcal O(D))=\\deg D+1-g$$ と、留数による Serre 双対 $$H^1(X,\\mathcal O(D))^*\\cong H^0(X,\\Omega(-D))$$ を導く。種数の3つの意味（$$\\dim H^1(X,\\mathcal O)$$、正則 1 形式の次元、位相的種数）の一致、Riemann–Hurwitz、$$\\deg\\ge 2g+1$$ での射影埋め込み、標準写像と超楕円曲線、種数 0・1 の分類と平面 3 次曲線、Abel の定理と Jacobi の逆問題までを扱う。統合論文の「三種の神器」（HRR・Serre・Kodaira）の 1 次元版。問題21問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/sanshu-01-v1-2-ja.pdf
pdf_version: "v1.2"
updated: 2026-12-28
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（100ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1〜3巻です（基礎4 の楕円理論は使わず、有限性定理と Serre 双対は Forster の方法で Riemann 面の上だけで証明します）。<strong>定理として述べた主張はすべて完全に証明しています</strong>。引用にとどめたのは、一意化定理、滑らかな計量の等温座標、曲面の分類などの標準的な事実だけで、使う箇所に【文献】の印を付けています。問題は<strong>★印の8問だけ解けば十分</strong>です（全21問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全7節）

- §1 主題と地図：$$\mathbb{CP}^1$$ とトーラスの Riemann–Roch、Mittag-Leffler 問題と $$H^1$$、主定理と証明の地図、統合論文の三種の神器との対応
- §2 Riemann 面と正則写像：例（$$\mathbb{CP}^1$$、複素トーラス、滑らかな平面曲線、超楕円曲線、Fermat 曲線）、局所正規形と分岐、正則写像の次数、有理型関数と有理型 1 形式
- §3 因子・直線束・留数：因子と層 $$\mathcal O(D)$$、次数と $$c_1$$、留数定理、摩天楼層の完全列、主要部の空間 $$\mathcal{ML}(D)$$ と $$H^1(X,\mathcal O(D))$$
- §4 有限性定理：2乗可積分な正則切断と Schwarz 型の評価による $$\dim H^1(X,E)<\infty$$（ベクトル束係数まで）、種数の定義 $$g=\dim H^1(X,\mathcal O)$$
- §5 Riemann–Roch と Serre 双対：Riemann–Roch の定理、留数の対による Serre 双対、$$h^0(K)=g$$・$$\deg K=2g-2$$、有理型切断の存在、ベクトル束の Riemann–Roch
- §6 種数と応用：$$H^1_{\mathrm{dR}}=H^{1,0}\oplus\overline{H^{1,0}}$$ と $$b_1=2g$$、Gauss–Bonnet との整合、Riemann–Hurwitz、平面曲線と超楕円曲線の種数
- §7 線形系・射影埋め込み・Abel–Jacobi：$$\deg\ge2g+1$$ での埋め込み、標準写像と超楕円曲線、種数 0・1 の分類、$$\wp$$ 関数と平面 3 次曲線、トーラスの同型と $$\mathrm{SL}(2,\mathbb Z)$$、Abel の定理、Jacobi の逆問題と $$\mathrm{Pic}^0(X)\cong\mathrm{Jac}(X)$$、統合論文への予告

<div class="theorem" data-name="Riemann–Roch と Serre 双対">
$$X$$ をコンパクト Riemann 面、$$g=\dim H^1(X,\mathcal O)$$、$$D$$ を因子、$$K$$ を標準因子とすると

$$\dim H^0(X,\mathcal O(D))-\dim H^0(X,\mathcal O(K-D))=\deg D+1-g .$$

さらに $$g$$ は正則 1 形式の空間の次元、位相的種数 $$b_1/2$$ とも一致し、$$\deg K=2g-2$$ である。
</div>

## 検査の状況

- 4人の査読者が独立に §1〜§2、§3〜§4、§5〜§6、§7 を、誤りだけでなく証明に飛躍や省略がないかまで検査しました。数学の誤りは見つからず、直したのは証明の欠落の補い（Euler 標数の計算での因子の取り方、$$\ell(D)=\deg D+1$$ から $$X\cong\mathbb{CP}^1$$ を出す議論、$$\check H^1\to H^1$$ の単射性、次数 0 の束の $$c_1$$）、参照先の誤り、出典の章番号の訂正など21件です。
- 計算は各担当と査読者が Python で検算しました（次数と分岐指数、種数、Fermat 曲線の展開、$$\wp$$ 関数の Laurent 係数と微分方程式、Abel の定理の符号の数値積分、問題の解答）。検算で見つかった Fermat 曲線の展開の符号の誤りは直してあります。
- 表記は、記号の統一（主要部の空間、Dolbeault コホモロジー、Abel–Jacobi 写像など）、文中の式の割れ、図の矢じりとラベル、相互参照を点検し、全ページを画像で確認しました。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-28：v1.2（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません（101ページから100ページになりました）。[前の版（v1.1）]({{ '/assets/pdf/sanshu-01-v1-1-ja.pdf' | relative_url }})

- 2026-12-26：v1.1。§7.8 の統合論文の指数予想（予想 94）の紹介を、統合論文 v1.2 に合わせました。数学の内容は変わっていません。定理などの番号とページ数は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/sanshu-01-v1-ja.pdf' | relative_url }})。

- 2026-12-19：v1 公開（101ページ、問題21問・★8問）。
