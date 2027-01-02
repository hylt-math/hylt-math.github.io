---
layout: post
date: 2027-01-02 15:41:10 +0900
title: "Brown の表現定理：貼り合わせのできる関手は、写像のホモトピー類で表せる"
short_title: "Brown の表現定理"
series: "教材：幾何学を支える定理"
series_order: 10
status: textbook
tags: [教材, ホモトピー論, 表現可能関手, 一般コホモロジー, 分類空間]
abstract: "空間ごとに集合を決めるホモトピー関手が、一点和を直積に移し、重なりで合うものを貼り合わせられるなら、ある空間 $$K$$ への写像のホモトピー類 $$[X,K]$$ で表せる。$$K$$ を胞体で作る証明を、図式を追いながら最後まで書く。一般コホモロジーが $$\\Omega$$ スペクトラムで表せることも導く。問題3問と全問の解答つき。"
pdf: /assets/pdf/brown-representability-v1-ja.pdf
pdf_version: "v1"
---

企画：森　／　執筆：Claude

<div class="remark">
短い冊子です（9ページ）。スペクトル系列2、SW ホモトピー1 で引用だけにしていた定理の証明です。前提は、CW 複体、ホモトピー群、ホモトピー拡張の性質と、<a href="{{ '/2026/12/27/cat-01-universality-limits-adjoints/' | relative_url }}">圏論1</a> の米田の補題です。<strong>証明なしで使うのは、胞体近似定理、Whitehead の定理、CW 近似、ループの空間が CW 複体とホモトピー同値であることです</strong>（例では、ほかにも引用があります）。外部の査読は受けていません。執筆とは別の AI による数学の検査と、表記の点検を行いました。
</div>

<div class="theorem" data-name="Brown">
$$F$$ を、連結で基点をもつ CW 複体に集合を対応させる、ホモトピー不変な反変関手とする。$$F$$ が一点和を直積に移し、貼り合わせの条件（Mayer–Vietoris）をみたすなら、連結な CW 複体 $$K$$ と $$u\in F(K)$$ があって、$$[X,K]\to F(X)$$、$$[f]\mapsto f^*u$$ はどの $$X$$ でも全単射である。
</div>

- §1 定理：貼り合わせ方が1つに決まらないことを、束の絵で見る
- §2 $$F$$ は、ホモトピー群のようにふるまう
- §3 胞体を貼って、球面について普遍な空間を作る：$$H^2$$ から $$\mathbb{CP}^\infty$$ ができる
- §4 球面で普遍なら、どの空間でも普遍
- §5 一般コホモロジーは、$$\Omega$$ スペクトラムで表される
- §6 仮定を落とすと：$$H^n(-;\mathbb Z)\otimes\mathbb Q$$ と $$\mathrm{Hom}(H_2,\mathbb Z)$$ は表せない
- §7 使われる所：Eilenberg–Mac Lane 空間、分類空間
