---
layout: post
title: "教材 三種の神器 第2巻　Kähler 多様体と Kodaira の定理"
short_title: "三種の神器 第2巻：Kähler 多様体と Kodaira の定理"
series: "教材：三種の神器"
series_order: 2
series_label: "三種の神器 2"
status: textbook
tags: [教材, 三種の神器, Kähler多様体, Hodge分解, 強Lefschetz, Kodairaの消滅定理, Kodairaの埋め込み定理]
abstract: "コンパクト Kähler 多様体の Hodge 理論と、正の直線束についての Kodaira の消滅定理・埋め込み定理を完全に証明する。各点の $$\\mathfrak{sl}_2$$ 表現と Weil の公式から、Kähler 恒等式 $$[\\Lambda,\\bar\\partial]=-i\\partial^*$$、$$\\Delta_d=2\\Delta_{\\bar\\partial}$$、Hodge 分解 $$H^k(X,\\mathbb C)=\\bigoplus_{p+q=k}H^{p,q}$$、強 Lefschetz と Hodge–Riemann の双線形関係、Lefschetz の (1,1) 定理を導く。Nakano の恒等式から Kodaira–Akizuki–Nakano の消滅 $$H^q(X,\\Omega^p\\otimes L)=0\\ (p+q>n)$$、Serre 型の消滅、Lefschetz の超平面定理を示し、1 点の爆発の上の消滅を使って Kodaira の埋め込み定理と、複素トーラスが射影的になる Riemann 条件を証明する。問題22問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/sanshu-02-v1-3-ja.pdf
pdf_version: "v1.3"
updated: 2026-12-28
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（99ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1〜4巻です（基礎4 の Hodge の定理と Serre 双対を使います）。三種の神器1 は曲線の場合との照合にだけ使います。基礎4 §7.1 で引用にとどめた Kähler 恒等式と Hodge 分解は、この巻で完全に証明しています。<strong>定理として述べた主張はすべて完全に証明しています</strong>。引用にとどめたのは Chow の定理、Lefschetz の超平面定理のホモトピー版、曲面の分類的な事実など、言及だけのものです。問題は<strong>★印の8問だけ解けば十分</strong>です（全22問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全7節）

- §1 主題と地図：曲線での Hodge 分解・消滅・埋め込み、高次元で Kähler 条件が効く理由（Hopf 曲面）、統合論文の「古典の三種の神器」の表、主定理と証明の地図
- §2 Kähler 多様体の線形代数：$$L,\Lambda,H$$ と $$\mathfrak{sl}_2$$ の関係、$$\mathfrak{sl}_2$$ の有限次元表現の分類、各点の Lefschetz 分解、Weil の公式、各点の Hodge–Riemann、Kähler 多様体の例と正規座標
- §3 Kähler 恒等式：$$\mathbb C^n$$ での計算と正規座標への帰着、$$\Delta_d=2\Delta_\partial=2\Delta_{\bar\partial}$$、正則 Hermite 束係数の Kähler 恒等式と Nakano の恒等式
- §4 Hodge 分解とその帰結：Hodge 分解と Hodge 対称性、$$\partial\bar\partial$$ 補題、Frölicher のスペクトル系列の退化、Hodge 数の例、Lefschetz の (1,1) 定理
- §5 強 Lefschetz と Hodge–Riemann：調和形式の上の $$\mathfrak{sl}_2$$、強 Lefschetz、Hodge–Riemann の双線形関係、曲面の Hodge 指数定理
- §6 消滅定理：正の直線束、曲率項の正値性、Kodaira–Akizuki–Nakano、Kodaira の消滅、Nakano 正の束、Serre 型の消滅、Lefschetz の超平面定理
- §7 爆発と Kodaira の埋め込み定理：線形系、1 点の爆発と例外因子、正の計量の構成、埋め込み定理、Hodge 多様体、複素トーラスの Riemann 条件、統合論文への橋渡し

<div class="theorem" data-name="Kodaira の消滅定理と埋め込み定理">
$$X$$ をコンパクト Kähler 多様体、$$L$$ を正の正則直線束とすると、$$q>0$$ で $$H^q(X,K_X\otimes L)=0$$ である。さらに、十分大きい $$m$$ について $$L^m$$ の切断が定める写像 $$X\to\mathbb{CP}^N$$ は埋め込みであり、$$X$$ は射影的である。
</div>

## 検査の状況

- 4人の査読者が独立に §1〜§2、§3〜§4、§5〜§6、§7 を、誤りだけでなく証明に飛躍や省略がないかまで検査しました。数学の誤りは見つからず、直したのは証明の欠落の補い（$$\mathfrak{sl}_2$$ の表現論を調和形式に使うときの随伴の条件、交叉形式の向きの場合分け）、爆発の座標計算の書き方、引用先の訂正（Frölicher の退化で使う基礎3 の番号）、解答の行列成分の誤記など16件です。
- 計算は各担当と査読者が Python で記号計算しました（$$n=2,3$$ での $$\mathfrak{sl}_2$$ 関係・Weil の公式・各点の Hodge–Riemann、平坦でない Kähler 計量での Kähler 恒等式と Nakano の恒等式、曲率項の正値性、交叉形式の符号、爆発の標準束、問題の解答）。
- 表記は、記号の統一、添字の上下、文中の式の割れ、図の矢印とラベル、相互参照を点検し、全ページを画像で確認しました。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-28：v1.3（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません（100ページから99ページになりました）。[前の版（v1.2）]({{ '/assets/pdf/sanshu-02-v1-2-ja.pdf' | relative_url }})

- 2026-12-27：v1.2。§7.8 で、統合論文 §9.4 の Poisson–Kodaira の問いを「筆者の提案による定式化」と紹介していましたが、同じ問いが B. Pym の学位論文（トロント大学、2013年）§7.3 にあると分かったので、そのように直しました（統合論文 v1.4 に合わせた直し）。数学の内容、定理などの番号、ページ数は変わっていません。v1.1 の PDF は[こちら]({{ '/assets/pdf/sanshu-02-v1-1-ja.pdf' | relative_url }})。

- 2026-12-26：v1.1。§7.8 で、統合論文の予想 91 が古典の Kodaira の定理に一致する場合の説明に、「加群の構造も自明なら」という条件を足しました（統合論文 v1.2 に合わせた直し）。数学の内容は変わっていません。定理などの番号とページ数は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/sanshu-02-v1-ja.pdf' | relative_url }})。

- 2026-12-20：v1 公開（100ページ、問題22問・★8問）。
