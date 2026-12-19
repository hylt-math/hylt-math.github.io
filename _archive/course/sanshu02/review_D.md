# R-D 査読記録（partD.tex・solD.tex・back.tex、§7）

## 進捗
- [x] review_brief.md・brief.md・integ_notes_A/C/D を読んだ
- [x] partD.tex 全体（§7.1〜§7.8、要点・つまずき・問題）を一行ずつ検査
- [x] solD.tex 全 5 問
- [x] back.tex
- [x] 統合論文の引用（sec02.tex・sec09.tex、/tmp/ron/ron_cond.aux で番号確認）：定理 78・命題 79・定理 88・予想 91・注意 1・観察 7、表の文言、命題 79 の文言、予想 91 の文言、すべて原文どおり
- [x] 前提の巻の番号（D の分）を ref テキスト・sanshu01.aux で確認：すべて実在し内容も一致
- [x] 前提の巻の番号一覧に A〜C の分を合併（rv_D.py で全ファイルから抽出 → ref で存在確認、三種の神器1 は sanshu01.aux で確認。すべて実在）
- [x] 文献一覧・【文献】一覧に A〜C の分を合併
- [x] rv_D.py の検算（`python3 rv_D.py --check` で 16 項目 ALL OK。check_D.py も 40/40）
- [x] ビルド rvD/（main.tex 全体）：エラー 0・Overfull 0・未定義参照 0・多重定義 0、102 頁（Underfull 18、元の 19 から 1 減）

## 見つけた問題

誤り（数学の結論が違う）は見つからなかった。§7 の主張・証明は、爆発の構成（Hausdorff・コンパクト・座標によらないこと）、K の公式、O(E)|_E、Hartogs による切断の対応、正の計量の構成（C_0・C_1 が点によらないこと、2 点版で重みの台が重なる場合）、分離の論法（H^1 の消える層、K_{\tilde X} の (n-1)E の処理、C:cor:kodaira の仮定）、埋め込みの 4 段、Hodge 多様体、トーラスの Riemann 条件（両方向、Appell--Humbert 不使用、テータ束との一致）まで、一行ずつ確かめて正しい。符号・係数（c_1=(i/2π)F、(i/2)ΣH dz∧dz̄ = −Im H、半指標・保型因子のコサイクル、計量の不変性、Θ^0 の係数）は rv_D.py で検算。

1. [不明瞭・軽微] partD.tex 命題 D:prop:blowup(a) の証明：f_i/f_j を「u_i/u_j = z_i/z_j = ℓ_i/ℓ_j」と書いていたが、z_i/z_j は E∩W_i∩W_j で意味をもたない。→ W_i の座標で u^{(j)}_j = u^{(i)}_i u^{(i)}_j から f_i/f_j = 1/u^{(i)}_j = ℓ_i/ℓ_j と計算する形に直した（結論は不変）。
2. [不明瞭] partD.tex つまずき 1：「O(−E) だけでは E の外で正にならない（問 D_notpos）」は問 D_notpos では示されていない（問は π^*M と O(E) が正でないことだけ）。→「補題 D:lem:hx の O(−E) の計量は E の近くでしか正でなく、境目で負になりうるので、離れたところの正値性は π^*L^m が受け持つ」と、本文で示したことだけを言う形に直した。
3. [軽微] partD.tex 注意 D:rem:curveembed と問 D_curve の「曲線では正 ⟺ 次数正（§C:sec6）% REF」を、C に実在する系 C:cor:curvepos（主張が一致することを確認）への \ref に替えた。
4. [欠落→合併] back.tex：前提の巻の番号一覧が D の分だけだった。→ A〜C・解答の分を合わせた一覧に書き直した（基礎1〜4・三種の神器1・指数定理1。式番号・§ も含む）。指数定理1 は「前提ではなく対比のためだけ」と明記し、書名を他の巻の back と同じ形にした。
5. [欠落→合併] back.tex：A〜C が引いた文献（Humphreys、Barth–Hulek–Peters–Van de Ven、Hartshorne、Milnor、Andreotti–Frankel、Thurston）を参考文献に、A〜C の【文献】（Weyl の完全可約性、Hopf 曲面・Iwasawa 多様体、Kodaira–Thurston、Riemann の双線形関係・分極 Hodge 構造、b_1 偶数、K3、T CP^n の曲率・Demailly–Skoda、Serre の消滅、超平面定理のホモトピー版、CP^3 の曲面の Euler 数）を一覧に足した。統合論文の項に §1（A:ss:paper）での §2.1 の引用を足した。統合用の % コメントは消した。

## 確認したこと（問題なし）
- 統合論文：§9.1 の表の 3 列・定理 78・命題 79 の文言・予想 91 の文言・注意 1 の (4) の文言、番号（aux：thm:Kod=78、prop:one=79、thm:PKtoric=88、conj:PK=91、obs:casimir=7、§2.1 の注意は 1）。
- 前提の巻（D の分）：基礎1 定理 4.14・系 5.6・定理 5.16・定理 7.19・§8.4 末、基礎2 の 27 項目（命題 5.21 の j_1=1、j_τ=e^{−πiτ−2πiz}、例 6.8 の計量 e^{−2πy²/v}、定義 6.9 の π^*ω_FS の注意、例 7.3 後の段落の予告を含む）、基礎3 定理 4.1・5.1・6.2・系 6.5・命題 6.16、基礎4 系 6.8、三種の神器1 系 5.12・5.13・定義 5.22・7.1・定理 7.3・注意 7.5・問 21（aux）、指数定理1 §2・§3.6・§3.8（命題 3.27 の D=√2(∂̄+∂̄^*)）・§4.4・定理 4.8。
- 他担当ラベルの使い方：C:cor:kodaira（C はコンパクト・L 正だけを仮定、D の書き写しと一致）、B:thm:lef11（コンパクト連結 Kähler、c_C∈H^{1,1}）、B:thm:hodgedec と B:def:Hpq（[ω]∈H^{1,1} は定義から）、B:lem:ddbar(a)(iv)、C:cor:curvepos。C の例 C:ex:index(4) の Bl_xCP^2 の e²=−1 は D:ex:selfint と一致。
- 問題 5 問の主張と解答（D_riemann(c) は n=2,3 の乱数 τ で E の行列を数値確認、D_curve の次数計算、D_notpos の積分、D_blp2、D_veronese）。★2 問（D_veronese・D_riemann）は本文だけで解ける。

## 統括の判断が要る点
- 系 D:cor:hodge の第 2 段（計量の取り替え）は C の命題 C:prop:kahlerclass・B の補題 B:lem:ddbar(b) と同じ議論の 3 度目の書き下し。正しいので残したが、参照に置き換えて短くできる。
- back.tex の参考文献・【文献】は A〜C の本文の \tC の出典をそのまま集めた。章番号はすべて \tQ のまま（記憶による）。
- 次の巻への橋渡し表の三種の神器3 の列（χ(O) の爆発不変性、χ(L_H)²=det E）は予定で、第3巻の構成で扱うかの確認が要る（integ_notes_D の指摘どおり）。
- 前提の巻の番号一覧は rv_D.py（`python3 rv_D.py` で全ファイルから抽出）による。A〜C の査読で番号が直されたら、もう一度 `python3 rv_D.py` を走らせて back.tex と照合してほしい。
