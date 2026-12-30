---
layout: post
date: 2026-12-26 21:15:00 +0900
title: "教材 gerbe 第2巻　twisted K 理論と T 双対"
short_title: "gerbe 第2巻：twisted K 理論と T 双対"
series: "教材：gerbe"
series_order: 2
series_label: "gerbe 2"
status: textbook
tags: [教材, gerbe, K 理論, twisted K 理論, T 双対, 非可換トーラス, 指数定理, Chern 指標]
abstract: "gerbe でねじった K 理論を、コンパクト作用素の束の切断を使って定義し、完全列、Thom 同型、複素係数で同型になる Chern 指標までを証明する。その準備として Dixmier–Douady の定理を示し、応用として、自己共役な Dirac 作用素の族から決まる指数 gerbe と、円の束の T 双対を扱う。最後に、トーラスの上の平坦な加群から非可換トーラスが現れることを見て、非可換幾何につなぐ。問題19問（★必須8問）と全問の解答つき。"
pdf: /assets/pdf/gerbe-02-v1-2-ja.pdf
pdf_version: "v1.2"
updated: 2026-12-30
---

企画：森　／　執筆：Claude

<div class="remark">
日本語の教科書と問題集です（51ページ）。全2巻のシリーズ「gerbe」の最終巻で、前提は<a href="{{ '/course/' | relative_url }}">gerbe 1 と指数定理2</a>です（一部で指数定理5 と一般化幾何2 も使います）。<strong>無限次元の射影ユニタリ群の束の分類（Dixmier–Douady）、twisted K 群の完全列と Thom 同型と Bott 周期性、3次元球面などの twisted K 群、ねじれた Chern 指標が複素係数で同型になること、指数 gerbe の類、円の束の T 双対の構成と、2回とるともとに戻ること、twisted K 理論の同型、平坦な加群と非可換トーラスの対応は、本文で証明しています</strong>。引用だけのものは、twisted K 群のほかの定義（Fredholm 作用素、C*環の K 理論）との一致、指数 gerbe の曲率の公式、ねじれた族の指数定理、ループ群の表現との関係、非可換トーラスの K 理論、2次元トーラスの束の T 双対の一般論（Mathai–Rosenberg）です。証明の中で使う標準的な事実（ユニタリ群の3次コホモロジー、整係数のファイバー積分の記述など）にも引用があり、巻末に一覧があります。同変な twisted K 理論と接合積は扱いません。問題は<strong>★印の8問だけ解けば十分</strong>です（全19問、全問に途中式つきの解答）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

## この巻の内容（全7節）

- §1 主題と地図：ねじれた束の差、gerbe・射影ユニタリ束・C*環、T 双対と非可換トーラスの考え方
- §2 Dixmier–Douady の定理：ユニタリ群が可縮であること、gerbe の無限階数の加群、分類定理
- §3 twisted $$K$$ 理論：定義、完全列、Thom 同型、$$S^3$$ と $$S^1\times S^2$$ の例、円の束の押し出し
- §4 ねじれた Chern 指標：ねじれた行列、Chern 形式、複素係数での同型
- §5 指数 gerbe：$$\mathrm{U}(n)$$ の gerbe、自己共役な作用素の族、Fock 空間
- §6 T 双対：双対の円の束と gerbe、ねじれた de Rham コホモロジーと twisted $$K$$ 理論の同型
- §7 トーラス束と非可換トーラス：平坦な加群、非可換トーラス、$$T^3$$ と Heisenberg 群、非可換幾何へ

<div class="theorem" data-name="ねじれた Chern 指標">
$$M$$ を閉多様体、$$\mathcal G$$ をその上の接続つきの gerbe、$$H$$ をその曲率とする。ねじれた Chern 指標は同型

$$
K^i_{\mathcal G}(M)\otimes\mathbb C\ \cong\ H^i\bigl(\Omega^\bullet(M),\,d-H\wedge\bigr)\qquad(i\in\mathbb Z/2)
$$

を与える。
</div>

<div class="theorem" data-name="T 双対">
主 $$\mathrm U(1)$$ 束 $$\pi:X\to N$$ と $$X$$ の上の gerbe $$\mathcal G$$ に対し、ファイバーの円の上の $$\mathcal G$$ の接続つき自明化の同型類を集めると、双対の円の束 $$\hat\pi:\hat X\to N$$ と gerbe $$\hat{\mathcal G}$$ ができる。

$$
c_1(\hat X)=\pi_*\mathrm{DD}(\mathcal G),\qquad c_1(X)=\hat\pi_*\mathrm{DD}(\hat{\mathcal G}),\qquad K^i_{\mathcal G}(X)\cong K^{i-1}_{\hat{\mathcal G}}(\hat X)
$$

が成り立ち、もう一度双対をとると $$(X,\mathcal G)$$ に戻る。
</div>

<div class="theorem" data-name="平坦な加群と非可換トーラス">
2次元トーラス $$T$$ の上の gerbe $$\mathcal G$$ のホロノミーを $$e^{2\pi i\theta}$$ とする。$$T$$ の上の平坦な $$\mathcal G$$ 加群は、関係 $$UV=e^{2\pi i\theta}VU$$ をみたすユニタリ作用素の組、すなわち非可換トーラス $$A_\theta$$ の表現と 1 対 1 に対応する（同型類どうしの対応）。
</div>

どれもよく知られた結果で、この教材では、gerbe の局所データと自明化だけから証明を書きました。一部の証明の書き方（1 の分割で区切って無限階数の加群を作る方法など）は、同じものが文献にあるかを確かめていません。

## 検査の状況

- 3人の査読者（執筆とは別の AI）が独立に §1〜§3、§4・§5、§6・§7 と巻末を、解答も含めて検査しました。主な定理の結論に誤りは見つかりませんでした。本文と解答の説明の誤り（自明化を取り替えたときの掛ける向き、同型の一意性の述べ方、$$T^3$$ の例での作用の説明など）と、証明の説明が足りないところを直しました。
- ねじれた Chern 形式が閉じること、$$\mathrm{SU}(2)$$ の3形式の積分と直線束の次数、T 双対の式と括弧の対応、時計行列による表現は、計算機でも確かめました。全ページを画像で確認しました。
- 証明を確かめたのは AI だけなので、注意して読んでください。
- 参考文献の多くは、引用した主張を原典の本文とは照合していません。公開されている版で確かめたのは、巻末で（*）をつけたものの、そこに書いた範囲だけです。Dixmier–Douady、Freed–Hopkins–Teleman、Raeburn–Rosenberg の原典は確かめていません。

## 改訂履歴

- 2026-12-30：v1.2（表記の統一）。「定理 2.3」のような番号の前後の空きを一定にし、番号のない小見出しから句点を取るなど、全ページの表記をそろえました。言い回しも一部そろえていますが、定理や問題の番号、数学の内容は変わっていません。[前の版（v1.1）]({{ '/assets/pdf/gerbe-02-v1-1-ja.pdf' | relative_url }})

- 2026-12-27：v1.1。§7 の表 3 の、非可換トーラスの森田同値に出てくる群を、$$\mathrm{SL}_2(\mathbb Z)$$ から $$\mathrm{GL}_2(\mathbb Z)$$ に直しました（証明は非可換幾何 第1巻にあります）。この巻の証明には関係しません。定理などの番号とページ数は変わっていません。v1 の PDF は[こちら]({{ '/assets/pdf/gerbe-02-v1-ja.pdf' | relative_url }})。

- 2026-12-26：v1 公開（51ページ、問題19問・★8問）。
