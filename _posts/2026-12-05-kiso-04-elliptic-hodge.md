---
layout: post
title: "教材 基礎 第4巻　楕円作用素と Hodge 理論"
short_title: "基礎 第4巻：楕円作用素と Hodge 理論"
series: "教材：基礎"
series_order: 4
series_label: "基礎 4"
status: textbook
tags: [教材, 解析, 複素幾何]
abstract: "Sobolev 空間、微分作用素のシンボルと楕円性、楕円評価と正則性、Fredholm 作用素と指数、楕円複体の Hodge 理論（de Rham・Dolbeault、Poincaré 双対、Serre 双対、$$\\chi(X,E)$$ を指数として読むこと）を、問題26問（★必須11問）と全問の解答つきでまとめた基礎シリーズ第4巻（最終巻）。"
pdf: /assets/pdf/kiso-04-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（67ページ）。前提は<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎 第1巻</a>〜<a href="{{ '/2026/11/30/kiso-03-sheaves/' | relative_url }}">第3巻</a>です。解析の細部には深入りせず、<strong>トーラス上の定数係数の場合は完全に証明し、一般の閉多様体・変数係数の場合は「係数の凍結＋1の分割」の骨格と出典</strong>で示す方針です。問題は<strong>★印の11問だけ解けば十分</strong>です（全26問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行いました。確認できていない出典・記述は PDF 中で【要確認】と示しています。全体の構成は<a href="{{ '/course/' | relative_url }}">教材ページ</a>にあります。
</div>

これで基礎シリーズ（全4巻）がそろいました。

## この巻の内容（全7節）

- §1 動機と見取り図：一般の閉多様体の Hodge の定理になぜ解析が要るか
- §2 トーラス上の Fourier 解析と Sobolev 空間：Sobolev の埋め込み、Rellich の補題（証明つき）、閉多様体上の $$H^s$$
- §3 微分作用素とシンボル、楕円性：Laplacian、$$\mathrm d+\mathrm d^*$$、$$\bar\partial+\bar\partial^*$$、楕円複体、形式的随伴
- §4 楕円評価と正則性：定数係数で完全な証明、Gårding の不等式、変数係数（凍結による証明）
- §5 Fredholm 作用素と指数：Atkinson の定理、指数の安定性、Toeplitz 作用素の指数＝$$-$$回転数、閉多様体上の楕円作用素は Fredholm、非コンパクトでは楕円性だけでは足りない例
- §6 Hodge 理論：楕円複体の Hodge 分解、調和形式 $$\cong$$ de Rham コホモロジー、Poincaré 双対、Dolbeault 版と有限次元性、Serre 双対、$$\chi(X,E)=\operatorname{ind}(\bar\partial_E+\bar\partial_E^*)$$
- §7 橋渡しと展望：Kähler の場合（三種の神器2）、熱核と McKean–Singer の公式（指数定理1）、境界・非コンパクトと統合論文の指数予想（一般化幾何4）、ゲージ理論の変形複体

## 検査の状況

- 2人の査読者が独立に検査しました。直した数学の誤りは、例3.7 の $$\delta$$ の次数のずれ（奇数次元で符号が逆）、解答12(c) の符号、定理5.13 の証明で Rellich の補題を当てはめる空間の誤り、統合論文の定理22・25 の証明の道筋の誤った記述（統合時に発見、原文に合わせて修正）などです。変数係数の楕円評価（定理4.13）は定数の追い方まで確認し、誤りはありませんでした。
- 執筆時に記憶に頼った式（Kähler 恒等式 $$[\Lambda,\bar\partial]=-i\partial^*$$ の符号、$$\bar\partial_E^*$$ の公式、符号数作用素の正規化、ASD 接続のモジュライの次元）は、数値計算または手計算で確認しました。
- 表記と図は全ページ・全図を点検しました（記号の衝突の解消、Hodge 星の記号の統一、図のキャプションの修正など）。
- 引用のみ（本文で証明していないもの）：閉多様体上の Sobolev 空間の基本性質、APS の指数定理、熱核の漸近展開、Cartan–Serre の有限性（連接層一般）。
- 【要確認】：参考文献（Folland、Taylor、Donaldson–Kronheimer など）の章・節番号の一部。

## 改訂履歴

- 2026-12-05：v1 公開（67ページ、問題26問・★11問）。
