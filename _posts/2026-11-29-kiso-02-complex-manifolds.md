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
pdf: /assets/pdf/kiso-02-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（71ページ）。前提は<a href="{{ '/2026/11/22/course-01-manifolds/' | relative_url }}">基礎 第1巻</a>です。冒頭に「この巻で分かるようになること」「最短で読むなら」があり、問題は<strong>★印の11問だけ解けば十分</strong>です（全28問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記と図の点検を行いました。確認できていない出典・記述は PDF 中で【要確認】と示しています。全体の構成は<a href="{{ '/course/' | relative_url }}">教材ページ</a>にあります。
</div>

## この巻の内容（全7節）

- §1 複素線形代数の続き：$$V^{1,0}, V^{0,1}$$、$$(p,q)$$ 形式、$$(g,J,\omega)$$ の三つ組、正の $$(1,1)$$ 形式
- §2 多変数の正則関数（必要最小限）：Cauchy 積分公式、一致の定理、Hartogs の現象
- §3 複素多様体：$$\mathbb{CP}^n$$、複素トーラス、射影超曲面、コンパクトなら正則関数は定数、概複素構造と Nijenhuis テンソル
- §4 $$\partial,\bar\partial$$ と Dolbeault コホモロジー：$$\bar\partial$$-Poincaré 補題、$$\mathbb{CP}^1$$ と複素トーラスの例
- §5 正則ベクトル束：$$\mathcal O(k)$$、標準束、添加公式、$$\bar\partial$$ 作用素による特徴づけ、$$H^0(\mathbb{CP}^n,\mathcal O(k))$$、テータ関数
- §6 Hermite 計量と Chern 接続：存在と一意性、$$F=\bar\partial\partial\log h$$、Fubini–Study、$$\int_{\mathbb{CP}^1}c_1(\mathcal O(1))=1$$、正の直線束
- §7 Kähler 多様体入門：局所ポテンシャル、正則正規座標、Levi-Civita＝Chern、Ricci 形式と $$c_1(X)$$

規約は基礎 第1巻を引き継いでいます（Chern 接続も $$\nabla=\mathrm d+A$$）。

## 検査の状況

- 2人の査読者が独立に、定義・定理・証明・全問の解答・図・出典を検査しました。数学的な誤りで結論が変わるものはなく、証明中の符号の入れ替わり1件（命題3.19、結論は不変）、主張の条件の不足（Hopf 多様体は $$n\ge2$$）、説明の不足（定理5.15・命題7.16・系7.15・問18(b)）、規約表の添字の規約の明記などを直しました。
- 計算は各担当と査読者が別実装の Python で検算しました（規約の係数、Fubini–Study 計量とその Ricci 曲率、テータ関数、$$K_{\mathbb{CP}^n}$$ の局所枠の符号など）。基礎 第1巻の規約（$$\int c_1(\mathcal O(-1))=-1$$ など）との整合も確認しました。
- 表記と図は全ページ・全図を点検しました（添字の上下の不整合8件、図の不一致2図などを修正）。
- 引用のみ（本文で証明していないもの）：多変数の $$\bar\partial$$-Poincaré 補題（骨格のみ）、Newlander–Nirenberg の定理、Hartogs の延長定理、階数2以上での定理5.15。
- 【要確認】：参考文献（Huybrechts、Griffiths–Harris、Voisin、Demailly など）の章・節番号。

## 改訂履歴

- 2026-11-29：v1 公開（71ページ、問題28問・★11問）。
