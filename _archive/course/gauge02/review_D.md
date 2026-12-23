# 査読 R-D（partD.tex・solD.tex・back.tex、§7）記録

## 進捗
- [x] brief.md・review_brief.md・integ_notes_B/C/D を読んだ
- [x] partD §7.1〜§7.2（格子の補題、E8、境界の符号数）
- [x] §7.3 (M0)〜(M6) と A・B・C の定理の照合、補題 D:lem:top
- [x] §7.4 対角化定理の証明、系、注意
- [x] §7.5 μ 写像（作用の向き、普遍束の局所自明性、正規化）
- [x] §7.6 多項式不変量、D:lem:conf・D:lem:periodvar・D:prop:pathred
- [x] §7.7〜§7.9（消滅・非消滅、K3#CP̄² と 3CP²#20CP̄²、その後、第3巻への予告）
- [x] 要点・つまずき・問題 5 問と solD の全解答
- [x] back.tex（書誌、前提の巻の番号一覧を本文全体の grep と照合）
- [x] check_D.py（ALL OK）と独立検算 rv_D.py（ALL OK）
- [x] ビルド（rvD/、main.tex 全体）：エラー 0・Overfull 0・未定義参照 0・多重定義 0、113 頁

## 照合の結果（§7.3 の使う形と他担当の主張）
- (M0)：A:thm:slice(c)（Hausdorff）。π が開写像であることは D の中で証明している。一致。
- (M1)：B:thm:generic(a)（一般の計量で既約な ASD 接続はすべて正則、ℳ*_k は次元 d(k)）＋B:thm:index、d(1)=5（b_1=b_+=0）。部分多様体であること・位相が部分空間の位相であることは A:thm:kuranishi（H²=0 で ψ の零点集合）と ℳ_k の定義から出る。一致。
- (M2)：B:prop:reducible(c)(d)（b_1=0、b_+=0 で {e:e²=−k}/±）。一致。
- (M3)：B:thm:cone（仮定 H²_A=0）＋B:prop:redreg（\tC、b_1=b_+=0 の一般の計量で可約点も H²=0）。B:thm:cone の主張は D の書いた形（同相 Φ、原点の外で ℳ*_1 の開集合への微分同相、基本近傍系）をそのまま含む。一致。
- (M4)：B:prop:strata(b)(c)、ゲージ1 定義 7.20・定理 7.21(a)。一致。
- (M5)：C:thm:collar(b) の (T1)(T2) と文言まで一致（C は「任意の計量」で述べており D の「一般の計量」を含む）。
- (M6)：C:thm:orient（単連結で det D→ℬ*_l 自明、ℳ*_k の正則な部分は向きづけ可能）。一般の計量では ℳ*_1 全体が正則なので一致。
- A:thm:donaldson の主張（単連結、負定値 ⇒ −I_n）と D:thm:diag の主張は一致。A は「張り合わせの一様評価など一部の細部は引用」と書いており、D の証明が (M3) の B:prop:redreg（\tC）、(M5) の (T2)（\tC）、注意 D:rem:smoothg（\tC）に依ることと整合する。

## 見つけた問題と直した内容
1. 【軽微】命題 D:prop:pathred の主張は「有限個の滑らかな対称 2 テンソル場」だが、証明の第 3 段は「C^r の対称 2 テンソル場で近似」としていた。→「滑らかな対称 2 テンソル場で C^0 ノルムについて近似」に直した（積分が ġ について C^0 連続なので滑らかなもので近似できる）。主張の意味は不変。
2. 【欠落】back.tex「前提の巻」の一覧に、本文で引いているのに載っていない番号があった。→ 指数定理1 の「§2.4 の式 (8)」「§3.7」（partB）、基礎1 の「命題 10.12」（partB）を追記した。逆に、一覧にあって本文にない番号はなかった（ゲージ1・指数定理1・基礎1・基礎4・基礎2・3 をすべて grep で照合）。
- 上の 2 点以外に、数学の誤り・飛躍は見つからなかった。とくに確かめたこと：
  - 格子の補題（Cauchy–Schwarz の厳密性、m=n での基底の構成）、E8 の模型（ノルム 1 の元がない、根 240）。
  - 命題 D:prop:bordsig：det(I+B) の 2 次の項 −½tr(B∧B)（rv_D.py [5]）、TW|_∂W の二つの接続の差が完全形式、Stokes。
  - 対角化定理の第 1〜6 段：C の閉性（λ=0 の場合のエネルギー測度の矛盾）、N_i の取り直し、境界の三分類（閉包 Ū_i⊂Φ_i(B̄/U(1)) を使う箇所）、点列コンパクト性と Urysohn によるコンパクト性、n=|Σε_i|≤m。
  - 補題 D:lem:top(c) はゲージ1 定義 7.20 の後の特徴づけ (ii) を K=X で使う（ref で確認）。
  - μ：右作用 (A,p)·u=(u·A,Ψ_u^{-1}p) の結合則（Ψ_{uv}=Ψ_uΨ_v、ゲージ1 定義 2.4・補題 2.5(b)）、−¼p_1(ad P)=c_2、ν と枠つき接続の束の同一視（ゲージ1 命題 2.9(c)）。
  - 補題 D:lem:conf：⟨⋆̇κ,η⟩=−2|κ|²|η|² を Hodge 星の直接計算と数値微分で独立に確認（rv_D.py [1]、hat の符号の規約によらない）。補題 D:lem:periodvar の符号（−½）も手計算で確認。
  - 命題 D:prop:pathred の次元 1+N−b_+≤N−1 ⟺ b_+≥2、等次元 Sard（基礎1 定理 A.5）の使い方。
  - d(k)=8k−3(1+b_+) が偶 ⟺ b_+ 奇、d_X(k_1+k_2)=d_1+d_2+3、d/2=4k−3χ(𝒪)、K3#CP̄² と 3CP²#20CP̄² の階数 23・σ=−17・奇、因子の b_+=1,2。
  - 第3巻への予告：SW の期待次元 ¼(c_1(L)²−(2χ+3σ)) は指数定理1 の SW の予告（ref 5771 行付近）と一致。|φ|²≤max(0,−s)、b_+≥2 で壁が余次元 b_+。
  - 解答 5 問：すべて完全で正しい（D_lattice(d) の n(n−1) は rv_D.py [2] で n≤5 を全数確認、D_sig(b) の向きは置換の偶奇を確認）。
- 書誌（back.tex）：DK（Oxford Math. Monographs 1990）、FU（MSRI Publ. 1、1984／1991）、Lawson（CBMS 58、1985）、Friedman–Morgan（Ergebnisse 3. Folge 27、1994）、Morgan（Math. Notes 44、1996）、Gompf–Stipsicz（GSM 20、1999）、Serre（GTM 7）、Milnor–Husemoller（Ergebnisse 73）、Gilbarg–Trudinger（Grundlehren 224）、Lang（GTM 191）、McDuff–Salamon（Colloq. Publ. 52、2004）、GHL、Wehrheim、AHS（PRSL A 362, 425–461）、Taubes 1982（JDG 17, 139–170）、Freedman（JDG 17, 357–453）、Donaldson 1983（JDG 18, 279–315）・1986（JDG 24, 275–341）・1987（JDG 26, 397–428 と 141–168）・1990（Topology 29, 257–315）、Gompf 1983（JDG 18, 317–328）、Taubes 1987（JDG 25, 363–430）、KM 1995（JDG 41, 573–734）、Witten 1994（MRL 1, 769–796）、Furuta 2001（MRL 8, 279–291）、Aronszajn 1957、Thom 1954、Smale 1965、Bourguignon–Lawson 1981：私の知る範囲で誤りは見つからなかった。不確かなもの（Do2、Go、Ta2、DK・FU の章番号）にはすでに \tQ が付いている。

## 統括の判断が要る点（担当外を含む）
- 注意 D:rem:bc（定理 B・C、11/8 予想、10/8 定理）は A の注意 A:rem:meaning(3) と内容が重なる。短くするなら D 側を「§A:sec1 を参照」に縮められる。
- 命題 D:prop:pathred の変分の計算（補題 D:lem:conf・D:lem:periodvar）は B §4（b_+≥1 で可約接続を避ける議論、B:lem:period・B:prop:avoid）と内容が近い。重複を整理するかは統合の判断（現状でも矛盾はない）。
- 定理 D:thm:diag は \tP だが、(M3) の H²_A=0（B:prop:redreg \tC）、(M5) の (T1)(T2)（C:thm:collar(b) \tC）、滑らかな計量でとれること（D:rem:smoothg \tC）に依る。front の「この巻で証明する範囲」の表がこの依存を正しく書いているか、R-A の点検と合わせて確認してほしい。
- マクロ（\Sym、\Gr、\tors、\cC、\bbP、\IM、\CPb）は partD 冒頭の \providecommand のまま。pre_gauge02.tex に集めるかは統合の判断。

## 検算
- `python3 -I check_D.py`：ALL OK。
- `python3 -I rv_D.py`（この査読で追加）：ALL OK（補題 D:lem:conf の独立な数値確認、−I_n の e²=−2 の組の数、det の 2 次の項、連結和の次元、向きの置換）。
