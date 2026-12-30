---
layout: post
title: "教材 ゲージ理論 第1巻　主束・Yang–Mills・instanton"
short_title: "ゲージ理論 第1巻：主束・Yang–Mills・instanton"
series: "教材：ゲージ理論"
series_order: 1
series_label: "ゲージ理論 1"
status: textbook
tags: [教材, ゲージ理論, Yang-Mills, instanton, 反自己双対接続, Chern-Simons, Uhlenbeckのコンパクト性]
abstract: "主束の接続の空間とゲージ群、安定化部分群と可約性、instanton 数と Chern–Simons 形式、写像度の公式 $$\\frac1{24\\pi^2}\\int_{S^3}\\mathrm{tr}((g^{-1}dg)^3)=-\\deg g$$ と $$S^4$$ 上の束の分類を証明する。Yang–Mills 汎関数のエネルギー下限 $$\\mathrm{YM}(A)\\ge8\\pi^2\\lvert k\\rvert$$ と反自己双対（ASD）方程式、Kähler 曲面での言い換え、標準（BPST）instanton・'t Hooft の仮設・ADHM 構成を計算する。後半は 4 次元の Sobolev 空間、球の上の Gaffney の不等式、Uhlenbeck のゲージ固定定理（連続法）、ε 正則性、ASD 接続の除去可能特異点、Uhlenbeck のコンパクト性とエネルギーの量子化、理想 instanton によるコンパクト化までを完全に証明する。問題21問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/gauge-01-v1-1-ja.pdf
pdf_version: "v1.1"
updated: 2026-12-30
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（104ページ）。前提は<a href="{{ '/course/' | relative_url }}">基礎シリーズ</a>の第1・2・4巻です（主束・接続・Chern–Weil に基礎1、Kähler 曲面の節に基礎2、Sobolev 空間と楕円評価に基礎4 を使います）。<strong>Uhlenbeck のゲージ固定、ε 正則性、ASD 接続の除去可能特異点、Uhlenbeck のコンパクト性は完全に証明しています。</strong>引用にとどめたのは、球の上の Sobolev の埋め込みと Neumann 問題の境界正則性、Hopf の写像度定理、ADHM 構成の完全性（$$\mathcal M_1(S^4)\cong B^5$$）、Donaldson–Uhlenbeck–Yau の定理などで、本文中でどこが引用かを示しています。Donaldson–Kronheimer と Freed–Uhlenbeck のうち、接続・Coulomb ゲージ・ADHM の例・コンパクト性の部分はこの巻で、変形複体・次元公式・横断性・対角化定理は第2巻で扱います。問題は<strong>★印の8問だけ解けば十分</strong>です（全21問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査、計算での検算、表記の点検を行いました。確認できていない出典は PDF 中で【要確認】と示しています。
</div>

## この巻の内容（全7節）

- §1 主題と地図：Maxwell 方程式から Yang–Mills へ、エネルギーの下限と反自己双対方程式、標準 instanton、主定理と証明の地図
- §2 主束・接続・ゲージ群・instanton 数：接続の空間とゲージ群、安定化部分群とホロノミー、自由な作用と基点つきゲージ群、SU(2)・SO(3)・U(2) 束の特性形式、Chern–Simons 形式とゲージ変換、写像度の公式、$$S^4$$ 上の束の分類
- §3 Yang–Mills 汎関数と反自己双対方程式：第1変分、4 次元の $$\Lambda^\pm$$ と共形不変性、エネルギー等式と下限、可約な ASD 接続と調和形式、Kähler 曲面上の ASD 方程式（正則構造と Hermite–Einstein）
- §4 instanton の例：四元数による記述、標準 instanton と 5 径数族、$$S^4$$ への延長、't Hooft の仮設、ADHM 構成
- §5 Sobolev 空間と Coulomb ゲージ：4 次元の埋め込みと乗法、拡大で不変なノルムと臨界次元、$$L^2_2$$ のゲージ群、Coulomb ゲージ条件と Neumann 問題、Gaffney の不等式
- §6 Uhlenbeck のゲージ固定と ε 正則性：動径ゲージと拡大の族、a priori 評価、連続法、ε 正則性
- §7 Uhlenbeck のコンパクト性：近平坦な計量での局所の解析、除去可能特異点、局所ゲージの貼り合わせ、コンパクト性定理とエネルギーの量子化、理想 instanton と Uhlenbeck のコンパクト化、第2巻への予告

<div class="theorem" data-name="Uhlenbeck のコンパクト性（この巻で証明する形）">
$$X$$ を向きづけられた閉 4 次元 Riemann 多様体、$$P\to X$$ を $$c_2(P)=k$$ の主 SU(2) 束とする。$$P$$ の ASD 接続の列 $$A_n$$ は、部分列をとると、有限個の点 $$x_1,\dots,x_l$$ と、$$c_2=k'\le k$$ の束の ASD 接続 $$A_\infty$$ があって、ゲージ変換を除いて $$X\setminus\{x_1,\dots,x_l\}$$ の上で $$C^\infty$$ 収束し、エネルギー密度は測度として
$$|F_{A_n}|^2\,d\mathrm{vol}\to|F_{A_\infty}|^2\,d\mathrm{vol}+8\pi^2\sum_i n_i\,\delta_{x_i}$$
（$$n_i\ge1$$ は整数、$$\sum_in_i=k-k'$$）に収束する。
</div>

## 検査の状況

- 4人の査読者が独立に §1〜§2、§3〜§4、§5〜§6、§7 と巻末を、誤りだけでなく証明に飛躍や省略がないかまで検査しました。重大な誤りは見つからず、直したのは Chern–Simons 形式の変換の符号の書き違い、除去可能特異点の証明での減衰の指数、吸収の定数、コンパクト化の一意性の証明の補い、乗法の評価の極限の議論の補いなど約20件です。
- 計算は各担当と査読者が Python で記号計算しました（Chern–Simons 形式の変換則と写像度の公式の符号、標準 instanton と 't Hooft・ADHM の解の曲率と反自己双対性、エネルギー積分、Kähler 曲面の型分解、拡大の指数、Gaffney の境界項、問題の解答）。
- 表記は、記号の統一、文中の式の割れ、図のラベル、相互参照を点検し、全ページを画像で確認しました。
- 【要確認】：参考文献の章・節番号の一部。

## 改訂履歴

- 2026-12-30：v1.1（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません。[前の版（v1）]({{ '/assets/pdf/gauge-01-v1-ja.pdf' | relative_url }})

- 2026-12-22：v1 公開（104ページ、問題21問・★8問）。
