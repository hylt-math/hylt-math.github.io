---
layout: post
title: "教材 指数定理 第1巻　Atiyah–Singer の指数定理"
short_title: "指数定理 第1巻：Atiyah–Singer の指数定理"
series: "教材：指数定理"
series_order: 1
series_label: "指数定理 1"
status: textbook
tags: [教材, 指数定理, 微分幾何]
abstract: "Clifford 加群上の Dirac 型作用素について Atiyah–Singer の指数定理 $$\\operatorname{ind}D^+=\\int_M\\hat A(M)\\operatorname{ch}(E/S)$$ を述べ、熱核と Getzler の再スケーリングによって完全に証明し、Gauss–Bonnet–Chern・符号数定理・Hirzebruch–Riemann–Roch・$$\\hat A$$ 種数を導く。問題20問（★必須7問）と全問の解答つき。"
pdf: /assets/pdf/shisu-01-v1-2-ja.pdf
pdf_version: "v1.2"
updated: 2026-12-25
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（102ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1〜4巻だけで、特性類（Chern 指標・Todd 類・$$\hat A$$ 類・L 類・Euler 類）はこの巻の中で導入します。<strong>主定理は熱核の方法で完全に証明しています</strong>（この巻と基礎1〜4 の結果だけから、評価・収束・極限の正当化まで省略なく）。引用しているのは、基礎4 が前提とする関数解析の基本事実と、主証明に使わない事実（スピン構造の存在判定、K 理論など）だけです。問題は<strong>★印の7問だけ解けば十分</strong>です（全20問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全7節）

- §1 動機：指数は位相的に決まる（Toeplitz 作用素、Riemann–Roch、Gauss–Bonnet）
- §2 特性類の道具：分解原理（証明つき）、Chern 指標、Todd 類、Pontryagin 類、$$\hat A$$ 類、L 類、Euler 類、$$\mathbb{CP}^n$$・K3 の計算
- §3 Clifford 代数・スピノル・Dirac 型作用素：Fock 模型、Clifford 加群 $$E\cong S\otimes W$$、相対曲率 $$F^{E/S}$$、超トレースの公式、曲率テンソルの対称性、一般化された Lichnerowicz の公式、spin$$^c$$ と Kähler 多様体
- §4 Atiyah–Singer の指数定理：Clifford 加群の形での主張と、4つの特殊化（Gauss–Bonnet–Chern、Hirzebruch の符号数定理、HRR（Kähler の場合）、$$\hat A$$ 種数と Rokhlin の定理）の導出
- §5 熱核の構成と漸近展開：正規座標（指数写像・Gauss の補題・計量の展開）、輸送方程式、パラメトリクス、Duhamel の公式による熱核の構成、漸近展開の剰余評価、McKean–Singer の公式、$$S^2$$ での数値例
- §6 Getzler の再スケーリングと局所指数定理：量子化写像と Clifford 代数のフィルトレーション、放射状ゲージ、Getzler 次数、Mehler の公式の証明、局所指数密度 $$[\hat A(M)\operatorname{ch}(E/S)]_{(n)}$$、主定理の証明の完成
- §7 K 理論による別の見方（概観、主証明には使わない）と展望：族の指数定理、APS、ゲージ理論での次元計算、統合論文の指数予想

## 検査の状況

- 3人の査読者が独立に、§1〜§4、§5（熱核）、§6（Getzler）と §7 を、誤りだけでなく「証明に飛躍や省略がないか」まで一行ずつ検査しました。主証明の核心（Getzler 次数の数え方、Mehler の公式、最終的な密度の符号と係数）に誤りはありませんでした。直したのは、spin$$^c$$ 構造の定義の符号に関わる条件の欠落、熱半群の評価の誤り2件、証明の穴（平行移動の滑らかな依存、輸送方程式の導出、Γ の自己共役性・平行性、曲率項の自己共役性など）です。
- 統合の段階で、§1〜§4 と §5 で曲率テンソルの添字の並べ方が逆になっていたのを統一し、主証明の定理の依存関係（§4 の主張 → §5 → §6 → 主定理）に循環や欠落がないことを確認しました。
- 計算は各担当と査読者が別実装の Python で検算しました（Bianchi 恒等式をみたす乱数の曲率で局所指数密度が $$\mathrm{Pf}(\Omega/2\pi)$$ と $$\tfrac13 p_1$$ に一致すること、Mehler の公式、超トレースの公式、正規座標での計量の展開、$$S^2$$ の熱トレース、$$\mathbb{CP}^n$$・K3 の特性数など）。
- 表記と図は全ページ・全図を点検しました。
- Hirzebruch–Riemann–Roch を完全に証明したのは Kähler 多様体の場合です（一般のコンパクト複素多様体は引用）。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-25：v1.2。教材の計画の組み直し（gerbe を一般化幾何から独立したシリーズにした）に合わせて、gerbe と twisted K 理論の巻への案内を新しいシリーズ名と巻番号に直しました。数学の内容、定理などの番号、ページ数は変わっていません。v1.1 の PDF は[こちら]({{ '/assets/pdf/shisu-01-v1-1-ja.pdf' | relative_url }})。

- 2026-12-12：v1.1。基礎1〜4 の補筆に合わせて、基礎1・2 の番号が変わった参照3か所を直しました。これまで出典を挙げていた楕円作用素の固有値分解などの解析の事実は、基礎4 の付録 A（定理 A.13 など）で証明された結果として引用する形にしました。数学の内容は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/shisu-01-v1-ja.pdf' | relative_url }})。

- 2026-12-06：v1 公開（102ページ、問題20問・★7問）。
