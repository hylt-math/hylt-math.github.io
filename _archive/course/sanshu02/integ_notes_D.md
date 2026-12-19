# 三種の神器2 担当 D の統合メモ（§7 partD.tex、solD.tex、back.tex）

## 進捗
- [x] partD.tex §7.1 線形系 / §7.2 爆発 / §7.3 爆発の性質（前任）
- [x] §7.4 爆発の上の正の計量（D:lem:theta、D:lem:hx、D:lem:pos、D:rem:radius）
- [x] §7.5 埋め込み定理（D:thm:embed、D:rem:curveembed、D:rem:jets）
- [x] §7.6 Hodge 多様体と曲線（D:def:hodge、D:cor:hodge、D:rem:hodgecurve）
- [x] §7.7 トーラス（D:thm:abelian、D:ex:ellcurve、D:rem:generic）
- [x] §7.8 統合論文への橋渡し（D:ss:bridge、約 1 頁）
- [x] 要点・つまずき（6 項）・問題 5 問（★2：D_veronese★基本、D_riemann★標準；D_blp2、D_curve、D_notpos）
- [x] solD.tex（5 問、途中式つき）
- [x] back.tex（参考文献、統合論文、前提の巻の番号（D の分）、【文献】一覧（D の分）、次の巻への橋渡しの表）
- [x] check_D.py（40 項目すべて True）
- [x] ビルド（wD/）：エラー 0、Overfull 0、D の未定義 0、多重定義 0（29 頁：front 5 頁、§7 約 20 頁、解答と巻末約 4 頁）。
  partA〜C は他担当が書きかけでビルドが落ちるため、wD では partA〜C・solA〜C を空ファイルにしてビルドした（/tmp/bD.sh と同じ手順）。

## ラベル一覧
D:sec7 D:eq:c1 D:eq:weight D:ss:linsys D:def:phi D:lem:crit D:ex:veronese D:rem:curve D:ss:blowup D:fig:blowup D:def:blowup D:lem:blowupmfd D:ex:blp2 D:ss:blowupprop D:prop:blowup D:ex:selfint D:eq:restr D:eq:restrsurj D:ss:pos D:eq:psi D:lem:theta D:eq:ce D:eq:thetax D:eq:hx D:lem:hx D:lem:pos D:rem:radius D:ss:embed D:eq:kod D:thm:embed D:rem:curveembed D:rem:jets D:ss:hodge D:def:hodge D:cor:hodge D:rem:hodgecurve D:ss:tori D:thm:abelian D:eq:semichar D:ex:ellcurve D:rem:generic D:ss:bridge
問題：pr:D_veronese pr:D_blp2 pr:D_riemann pr:D_curve pr:D_notpos
固定ラベル表との対応：D:def:blowup、D:prop:blowup、D:lem:pos（M と k を一般化：π^*(L^m⊗M)⊗O(−kE)、1≤k≤K、2 点版も）、D:thm:embed、D:cor:hodge（(a) 有理類 ⇒ 射影的、(b) 逆と同値、(c) 曲線）、D:thm:abelian。

## 確かめた前の巻の番号（ref テキスト・sanshu01.aux で確認）
- 基礎1：定理 4.14（Cartan）、系 5.6（Poincaré の補題）、定理 5.16、定理 7.19、§8.4 の終わり（可縮な底の束は自明。§7.7 にも言及あり、証明は §8.4 の終わり）。
- 基礎2：命題 1.13、2.3、系 2.5、系 2.12、例 3.5・3.6、定理 3.13、例 5.6、命題 5.8、§5.6 式 (9)・命題 5.21、定理 5.18、定義 5.22、例 6.1、式 (11)(12)、命題 6.5、例 6.6、例 6.8、定義 6.9（と π^*ω_FS=(i/2π)∂∂̄log|z|^2 の注意）、定義 6.12、系 6.15、定義 7.1、§7 の例 7.3 の後の段落（トーラスの予告）。
- 基礎3：定理 4.1、定理 5.1、定理 6.2、系 6.5、命題 6.16。基礎4：系 6.8。
- 三種の神器1：系 5.12、系 5.13、定義 5.22、定義 7.1、定理 7.3、注意 7.5、問 21（aux で確認）。
- 指数定理1（back の表のみ）：§2、§3.6、§3.8、§4.4、定理 4.8。
- 統合論文（/tmp で ron_cond.tex をコンパイルして aux で確認）：§2.1 注意 1（\tK）、§9.1 定理 78、§9.2 命題 79、§9.4 定理 88・予想 91（\tK）。

## 他担当の主張の使い方
- C:cor:kodaira：「Y コンパクト Kähler、F 正 ⇒ H^q(Y,K_Y⊗F)=0（q>0）」を爆発 \tilde X に使う（F 正なら Y は自動的に Kähler、と本文で一言）。
- B:thm:lef11：「c∈H^2(X,Z) の像が H^{1,1} に入れば c=c_1(L)」。B:thm:hodgedec：[ω] が H^{1,1} に入ることの言葉として。
- B:lem:ddbar：「コンパクト Kähler で d 閉な (p,q) 形式が d 完全なら ∂∂̄γ」（C の書き写しと同じ形）。
- 表にないもの：曲線で「正 ⟺ 次数正」（C の §6 の系 C:cor:curvepos）を注意 D:rem:curveembed と問 D_curve で文章で引用（% REF コメント付き）。

## 設計判断
- m の一様性：有限個の座標から半径 1 の球を平行移動で切り出す「標準座標」と、固定した切り落とし関数 ρ の重み ψ_x を使い、負の曲率を C_1 ω_0（点によらない）で抑える。2 点が近いときも重みの台の重なりを許して曲率の和で処理（D:rem:radius）。
- O(E_x) の計量は |s_{E_x}|^2 := ψ_x∘π で直接定義（凸結合を使わない）。E の近くで pr_2^*（標準計量）になることを示す（D:lem:hx）。
- D:cor:hodge の計量の取り替え（∂∂̄ 補題）は C の命題 C:prop:kahlerclass と同じ議論だが、表にないので自前で 3 行で証明した。統合で参照に置き換えてもよい。
- D:thm:abelian (i)⇒(ii)：平行移動の平均で定数係数の c_1 にし、C^n 上のユニタリ枠と接続形式 θ_0=−πi ω̄(z,·) から g_λ=c_λ e^{−πiω̄(λ,z)} を出し、コサイクル条件の対称性で ω̄(Λ,Λ)⊂Z（交換子のホロノミーの議論）。(ii)⇒(i) は半指標つき保型因子 j_λ=α(λ)exp(πH(z,λ)+π/2 H(λ,λ))。n=1 で基礎2 命題 5.21 のテータ束と一致することも確認（問 D_riemann(a)）。
- 前任の \dd\dbar（d∂̄ と表示される）を \partial\dbar に統一。D:eq:c1 を gathered で 2 行にして Overfull を解消。前の巻の番号一覧から使っていない 基礎1 定理 5.5・基礎2 例 7.5 を外し、使った番号を足した。

## 自信のない箇所
- 参考文献の章・節番号（すべて \tQ）。Birkenhake–Lange の章（注意 D:rem:generic）。
- back の橋渡し表の三種の神器3 の列は予定（「χ(O) が爆発で不変」「χ(L_H)^2=det E」は第3巻で扱えるかを第3巻の構成で確認のこと）。
- check_D.py の C_0 は数値の見積もり（具体的な ρ で n=2）。証明はコンパクト性だけによる。
- 前の巻の番号一覧（back）は D の分だけ。A〜C の分は統合で合わせる（% コメントあり）。
