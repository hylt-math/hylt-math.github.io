---
layout: post
date: 2027-01-02 15:41:00 +0900
title: "Kuiper の定理：無限次元のユニタリ群は可縮"
short_title: "Kuiper の定理"
series: "教材：幾何学を支える定理"
series_order: 9
status: textbook
tags: [教材, Hilbert空間, ユニタリ群, ホモトピー, K理論]
abstract: "無限次元の Hilbert 空間のユニタリ群は、作用素ノルムの位相で可縮である。無限個の $$1$$ の中で、作用素とその逆を打ち消し合わせる1枚の図を中心に、最後まで証明する。やさしい強位相の場合との違いと、仮定を変えると崩れる例も入れる。問題3問と全問の解答つき。"
pdf: /assets/pdf/kuiper-theorem-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（8ページ）。gerbe2、指数定理5、SW ホモトピー2 で引用だけにしていた定理の証明です。前提は、Hilbert 空間と有界作用素、ホモトピー、単体複体の初歩です。<strong>証明なしで使うのは、距離空間の上の1の分割と、正の可逆な作用素の −1/2 乗がノルムで連続に決まることです</strong>（例では、ほかにも引用があります）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Kuiper">
$$\mathcal H$$ を無限次元で可分な Hilbert 空間とする。可逆な有界作用素の群 $$\mathrm{GL}(\mathcal H)$$ と、ユニタリ群 $$\mathrm U(\mathcal H)$$ は、作用素ノルムの位相で可縮である。
</div>

- §1 定理と、証明の中心になる図：$$1\oplus1$$ を $$h^{-1}\oplus h$$ に回し、組をずらして戻す
- §2 無限次元の部分空間の上で、恒等写像にする：互いに直交する小部屋と、2回の回転
- §3 球面が縮むことから、全体が縮むことへ
- §4 強位相では、すぐに縮むのに：幅は縮んでも、高さは縮まない
- §5 仮定を変えると：有限次元、コンパクト作用素だけの場合、Calkin 代数
- §6 使われる所：Hilbert 束の自明化、$$K(\mathbb Z,2)$$ と $$K(\mathbb Z,3)$$、Atiyah–Jänich の定理
