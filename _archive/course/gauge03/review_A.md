# 査読 R-A（front.tex・partA.tex・solA.tex）

## 進捗
- [x] §1、§2、解答 5 問を一行ずつ導き直し、[x] 前の巻の番号照合、[x] front・§1 と B〜D の最終稿の照合、[x] ビルド（rvA/、105 頁、エラー 0・Overfull 0・未定義 0・多重定義 0）
- 検算：rv_A.py（check_A.py とは独立。9 項目 OK）、check_A.py 46 項目 OK

## 見つけた問題と直した内容
誤り（数学）：0 件。係数・符号（A:eq:q、comega、sigmacoord、4⟨ζ,σ⟩、½F_A、√2、2、½\barαβ、J の符号、N、d）はすべて brief の規約と一致。

欠落（3）
1. front「証明する範囲」と §1.2：Thom 予想を「完全に証明」としていたが、d=3 は Kervaire–Milnor の引用。表・本文に明記。
2. front「最短で読むなら」：対角化は「すぐに定理 C:thm:diag」とあったが、証明は h の定義と C:lem:redreg・C:lem:cone を使う。Thom は C:thm:adj でなく C:lem:neck と C:cor:other を使う。シンプレクティックは D:prop:symdirac が抜けていた。経路を実際の依存に直した。
3. A:prop:spinc(d)：位数 2 の元がなければ捩れも含めて c_1(𝔰)=c にとれること（brief の固定ラベル表の主張）が抜けていた。主張と証明を追加。

不明瞭（4）：§1 の主定理の一覧
4. (III) s>0 の主張に η の条件がなかった → η=0・小さい η、b_+≥1 で解なし、に。問 A_dims(c) がこれを使う。
5. (IV) 不変量にホモロジーの向き、壁越えに d(𝔰)≥0 を追加。
6. (VI) 随伴不等式に仮定（b_+≥2、SW≠0、Σ²≥0、g≥1）を追加。
7. §1 つまずき「d(𝔰) は多くの 𝔰 で負」は CP² などで正しくない → b_->0 なら無限個で負、に直し、有限性の根拠（B:prop:finite）を引いた。

軽微（4）
8. A:rem:acx：「c=c_1(TX,J) となる J」に「捩れを除いて」。
9. 図 A:fig:map の説明：§6→§7 の矢印に K3 の不変量（C:cor:exotic）も追加。
10. front の表：エキゾチックな組は連結和の消滅と blow-up 公式（引用）も使うと明記。
11. (II) に「空のこともある」。

## 照合して問題がなかったもの
★8 問の一覧（A_dims, A_hopf, B_lin, B_l2, C_dim, D_product, D_chamber, E_lattice）と全 21 問。規約表。前の巻の番号（指数定理1、ゲージ1・2、基礎2・4、三種の神器2 系 5.10）。

## 統括の判断が要る点
- partE.tex の C:thm:km の出典は「Rokhlin の定理（指数定理1 定理 4.14【文献】）」のまま。この巻の A:cor:rokhlin で証明ずみなので、参照をそちらに替えられる（担当外なので未修正）。
- front の最短経路が C:lem:redreg・C:lem:cone・C:lem:neck・C:cor:other・C:ss:h を引く。R-C がラベルを消したら合わせること。
- 他書の規約・教科書の範囲・Gompf–Stipsicz の【要確認】は、手元で確かめられないので残した。
