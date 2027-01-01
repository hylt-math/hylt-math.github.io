# このリポジトリについて（Claude 向けの説明）

数学研究の結果を公開する Jekyll サイト（GitHub Pages で公開）です。
研究結果を公開するときは、以下の手順で記事を追加してください。

## 記事の追加

`_posts/YYYY-MM-DD-英数字のスラッグ.md` を新規作成する（例: `_posts/2026-12-01-collatz-bound.md`）。
ファイル名の日付が公開日になる。スラッグは英小文字・数字・ハイフンのみ。

```markdown
---
layout: post
title: "記事のタイトル"
status: conjecture        # wip / conjecture / proved / partial / open / textbook / retracted
tags: [整数論, 数値実験]
abstract: "1〜3文の概要。数式は $$x^2$$ のように書ける。"
# updated: 2026-12-10     # 内容を改訂したときに追加
---

本文（Markdown）
```

## PDF を公開する場合

1. PDF を `assets/pdf/` に置く。ファイル名は英小文字・数字・ハイフン（例: `assets/pdf/generalized-geometry-v1.pdf`）。
2. 同じ内容を紹介する記事を `_posts/` に作り、front matter に次を加える。

```yaml
pdf: /assets/pdf/generalized-geometry-v1.pdf
pdf_version: "v1"   # 省略可
```

本文には主結果の要約（定理の主張など）を数式つきで数段落書く。記事ページには PDF を開くボタンと埋め込み表示が自動で付く。
3. PDF を改訂したら、新しいファイル名（`-v2.pdf` など）で追加し、記事の `pdf:` を差し替えて `updated:` と改訂履歴を書く。古い PDF は消さずに残す。

## 数式（kramdown + MathJax）

- 文中の数式も **`$$...$$`** で書く（単独の `$` は数式にならない）。
- 独立行の数式は `$$...$$` を **前後に空行** を入れて書く。
- `\label{...}` / `\eqref{...}` で式番号の参照が可能。
- 定義済みマクロ: `\N \Z \Q \R \C`。
- 表のセル内で `|` を使う場合は `\vert` や `\mid` を使う。

## 定理環境

```html
<div class="theorem" data-name="任意の名前">
内容（Markdown と数式がそのまま使える）
</div>
```

使えるクラス: `theorem` `lemma` `proposition` `corollary` `conjecture` `definition` `example`（通し番号つき）、`remark` `proof`（番号なし、proof には ∎ が付く）。
`data-name` は省略可。

## シリーズ記事・一覧表示用の追加フィールド（任意）

```yaml
short_title: "Part II：トーリック多様体・Euler 標数"   # 一覧と目次に出す短いタイトル（本来のタイトルは title）
series: "シリーズ名"        # 同じ文字列の記事が一覧で1つにまとまり、記事ページに目次が出る
series_order: 2            # シリーズ内の並び順（総合版は 0）
series_label: "Part II"    # 一覧のバッジ
```

- 新しいシリーズ記事には `short_title` を付けること。

## ページの役割（増えても散らからないための決まり）

- **ホーム（`index.html`）**：「研究」「教材」「新しい記事3件」だけ。教材は1シリーズ1行で、押すと巻の一覧が開く。巻が増えても行は増えない。記事を1件ずつ並べたり、絞り込みの部品を置いたりしない。
- **教材（`course.html`、`/course/`）**：読む順番、前提関係の図、巻ごとの前提、執筆中・予定の巻、旧版。
- **記事を探す（`search.html`、`/search/`）**：全記事の一覧、検索、並べ替え、状態、タグ（「タグで絞り込む」でたたんである。常には表示しない）。`/search/?tag=タグ名` で絞り込んだ状態で開き、記事ページの下のタグはここへつながる。1行の表示は `_includes/post-row.html`。
- 教材のシリーズの1行は `_includes/series-row.html`（ホームと教材ページで共通）。

## 教材の巻・シリーズを足す手順

教材は `status: textbook`、`series: "教材：シリーズ名"`、`series_order` に巻番号、`series_label` に「基礎 1」など。

- **巻を公開する**：`_posts/` に記事を足し、`_data/course.yml` のその巻の行を `status: published` にして `url:`（記事の URL、前後の `/` まで正確に）を書く。ホーム・教材・記事を探すの3ページに自動で出る。PDF のボタンは、`url:` が一致した記事の `pdf:` から付く。着手したら `status: writing`。
- **シリーズを足す**：`_data/course.yml` に1件足す（`key` `series` `name` `short` `summary` `prereq` `volumes`）。`short` はホームに出る短い説明（30字くらいまで）。`_config.yml` には書かない。ホームには、1巻目が公開されると出る。並び順は `course.yml` の順。前提関係の図（`_archive/course/deps.dot` → `assets/img/course-deps.png`）も直す。
- **番号を付けないシリーズ**（「幾何学を支える定理」、1つの定理につき1冊）：`course.yml` のシリーズに `unit: "冊"` を書き、`volumes` の行に `vol` を書かない。一覧には「○冊」と出る。記事の題と `short_title` は定理の名前にし、`series_label` は書かない。`series_order` は並び順のためだけに書く（表示されない）。
- **研究のシリーズを足す**：`_config.yml` の `series_info` に書く（`name` `summary` `rest_label`）。`series_order: 0` の記事がホームの大きい枠に出て、ほかはたたまれる。
- どのシリーズにも入らない記事は、ホームの「研究」の下の「そのほかの研究ノート」にたたんで出る（タグ「お知らせ」の記事は出ない）。
- 最初の計画で作った巻は `series: "教材（旧版）"`（消さずに残す）。原稿・計画は `_archive/course/`（PLAN_v3.md）。

## 方針

- 誤りが見つかった記事は削除せず、`status: retracted` にして冒頭に理由と日付を書く。
- 改訂したら `updated:` を追加し、本文末に「改訂履歴」を残す。
- 画像は `assets/img/` に置き、`![説明]({{ '/assets/img/ファイル名.png' | relative_url }})` で参照する。
