---
layout: post
title: "教材 基礎 第2巻　複素多様体と正則ベクトル束"
short_title: "基礎 第2巻：複素多様体と正則ベクトル束"
series: "教材：基礎"
series_order: 2
series_label: "基礎 2"
status: textbook
tags: [教材, 複素幾何]
abstract: "複素線形代数、多変数の正則関数、複素多様体、$$\\partial,\\bar\\partial$$ と Dolbeault コホモロジー、正則ベクトル束、Hermite 計量と Chern 接続、Kähler 多様体の入門を、問題28問（★必須11問）と全問の解答つきでまとめた基礎シリーズ第2巻。"
pdf: /assets/pdf/kiso-02-v2-1-ja.pdf
pdf_version: "v2.1"
updated: 2026-12-28
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（76ページ）。前提は<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎 第1巻</a>です。冒頭に「この巻で分かるようになること」「最短で読むなら」があり、問題は<strong>★印の11問だけ解けば十分</strong>です（全28問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行いました。確認できていない出典・記述は PDF 中で【要確認】と示しています。全体の構成は<a href="{{ '/course/' | relative_url }}">教材ページ</a>にあります。
</div>

## この巻の内容（全7節と付録）

- §1 複素線形代数の続き：$$V^{1,0}, V^{0,1}$$、$$(p,q)$$ 形式、$$(g,J,\omega)$$ の三つ組、正の $$(1,1)$$ 形式
- §2 多変数の正則関数（必要最小限）：Cauchy 積分公式、一致の定理、Hartogs の現象
- §3 複素多様体：$$\mathbb{CP}^n$$、複素トーラス、射影超曲面、コンパクトなら正則関数は定数、概複素構造と Nijenhuis テンソル
- §4 $$\partial,\bar\partial$$ と Dolbeault コホモロジー：$$\bar\partial$$-Poincaré 補題、$$\mathbb{CP}^1$$ と複素トーラスの例
- §5 正則ベクトル束：$$\mathcal O(k)$$、標準束、添加公式、$$\bar\partial$$ 作用素による特徴づけ、$$H^0(\mathbb{CP}^n,\mathcal O(k))$$、テータ関数
- §6 Hermite 計量と Chern 接続：存在と一意性、$$F=\bar\partial\partial\log h$$、Fubini–Study、$$\int_{\mathbb{CP}^1}c_1(\mathcal O(1))=1$$、正の直線束
- §7 Kähler 多様体入門：局所ポテンシャル、正則正規座標、Levi-Civita＝Chern、Ricci 形式と $$c_1(X)$$
- 付録 A：多変数の $$\bar\partial$$-Poincaré 補題、Hartogs の延長定理、可積分な $$\bar\partial$$ 作用素の正則枠の存在の証明

規約は基礎 第1巻を引き継いでいます（Chern 接続も $$\nabla=\mathrm d+A$$）。

## 検査の状況

- 2人の査読者が独立に、定義・定理・証明・全問の解答・図・出典を検査しました。数学的な誤りで結論が変わるものはなく、証明中の符号の入れ替わり1件（命題3.19、結論は不変）、主張の条件の不足（Hopf 多様体は $$n\ge2$$）、説明の不足（定理5.15・命題7.16・系7.15・問18(b)）、規約表の添字の規約の明記などを直しました。
- 計算は各担当と査読者が別実装の Python で検算しました（規約の係数、Fubini–Study 計量とその Ricci 曲率、テータ関数、$$K_{\mathbb{CP}^n}$$ の局所枠の符号など）。基礎 第1巻の規約（$$\int c_1(\mathcal O(-1))=-1$$ など）との整合も確認しました。
- 表記と図は全ページ・全図を点検しました（添字の上下の不整合8件、図の不一致2図などを修正）。
- 引用のみ（本文で証明していないもの）：Newlander–Nirenberg の定理、Riemann の延長定理、Hartogs の分離正則性、Chow の定理、正則領域と擬凸性、Kodaira の埋め込み定理（予告のみ）。
- 【要確認】：参考文献（Huybrechts、Griffiths–Harris、Voisin、Demailly など）の章・節番号。

## 改訂履歴

- 2026-12-28：v2.1（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません（78ページから76ページになりました）。[前の版（v2）]({{ '/assets/pdf/kiso-02-v2-ja.pdf' | relative_url }})

- 2026-12-12：v2（証明の補筆、78ページ）。付録 A を新設して、多変数の $$\bar\partial$$-Poincaré 補題、Hartogs の延長定理、可積分な $$\bar\partial$$ 作用素をもつ束に正則な局所枠があること（定理5.15 の階数2以上の場合）を証明しました。本文には Weierstrass の定理、Euler 列、正則部分束・商束・行列式束、添加公式、商束の曲率公式の証明を補いました。補った部分は、執筆とは別の AI が独立に査読し、表記も点検しました。§2 に系 2.6（Weierstrass の定理）が加わったため、旧 2.6〜2.13 は番号が1つずつ増え、注意 5.10 は命題 5.10 になりました。v1 の PDF は[こちら]({{ '/assets/pdf/kiso-02-v1-ja.pdf' | relative_url }})。

- 2026-11-29：v1 公開（71ページ、問題28問・★11問）。
