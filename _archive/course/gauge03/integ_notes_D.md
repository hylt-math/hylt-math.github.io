# 担当 D（§6・solD・back）統合メモ

## 進捗（中断したらここから再開）
- [x] brief・前の巻の番号の確認、設計（下の「設計判断」）
- [x] check_D.py（python3 -I、約 3 秒、ALL OK）
- [x] partD.tex §6.1 シンプレクティック形式と標準 spin^c 構造（D:ss:sympl）
- [x] §6.2 標準接続と Dirac 作用素（D:ss:dirac、D:prop:symdirac）
- [x] §6.3 基本恒等式（D:ss:id、D:lem:symid）
- [x] §6.4 Taubes の定理（D:ss:taubes）
- [x] §6.5 系（D:ss:cor）、SW⇒Gr（D:thm:swgr）
- [x] §6.6 Kähler 曲面の解（D:ss:kahler）
- [x] §6.7 渦の方程式と有効因子（D:ss:vortex）
- [x] §6.8 極小一般型・K3・楕円曲面（D:ss:gentype）
- [x] 要点・つまずき・問題 4 問（★2）
- [x] solD.tex
- [x] back.tex
- [x] ビルド wD/（build_D.sh。front・他担当は空、main_D.tex に \setcounter{section}{5}）：エラー 0・Overfull 0・Underfull 3・多重定義 0・D のラベルの未定義 0。24 頁（§6 本文 17、解答 3、巻末 4）。全頁を画像で確認（図 1 枚を含む）。最後の修正の後は 10 頁だけ見直した

## ラベル一覧
- 固定ラベル（すべて定義済み）：D:sec6、D:prop:symdirac、D:lem:symid、D:thm:taubes、D:cor:symp、D:thm:swgr、D:prop:kahlersol、D:thm:vortex、D:thm:gentype。
- 追加（小節）：D:ss:sympl、D:ss:dirac、D:ss:id、D:ss:taubes、D:ss:cor、D:ss:kahler、D:ss:vortex、D:ss:gentype。
- 追加（主張）：D:lem:compat（両立する J の存在）、D:lem:conjE（𝔰_E の分類、共役、d）、D:rem:symdirac、D:lem:nij（∂̄_B²=F^{0,2}−N(∂_B·)）、D:lem:bw（‖∇_Bα‖²=2‖∂̄_Bα‖²+∫iΛF_B|α|²）、D:cor:est（r>4C_N での評価）、**D:lem:count（既約・非退化な解の符号つき個数＝不変量。ℳ=∅ なら 0）**、D:lem:canon（𝔰_can の解は 1 点、非退化）、D:rem:taubes、D:lem:deg（正則切断をもつ束の次数 ≥0）、**D:cor:kahlerempty（解のない場合。C の Thom 予想用。(c)：K·[ω]<0 ⇒ ℳ(𝔰_can,g,0)=∅）**、D:ex:cp2、D:rem:kw、D:rem:excess、D:cor:diffeo、D:cor:k3、D:thm:en（E(n)\tC）、D:fig:gr。
- 式：D:eq:wedge、cd、pert、tsw、pt、top、absorb、lin、ksw、deg、conf、vortex、kw、excess、ke、klin。
- 問題：pr:D_product（★基本）、pr:D_chamber（★標準）、pr:D_quintic（標準）、pr:D_excess（発展）。

## マクロ（partD.tex 冒頭で \providecommand）
- \Div（\operatorname{Div}）、\Gr（pre と同じ）。\varphi をスピノルに使う（A〜C に合わせた。brief の φ）。スカラー曲率は §6.7 だけ \scal（s を切断に使うため）。\cK^+ は C の §5.4 と同じ意味。

## 確かめた前の巻の番号（ref で本文を確認）
- 指数定理1：命題 3.2(b)、補題 3.7、定義 3.15、命題 3.27(a)〜(d)、定義 3.28、定理 4.3、定理 4.6、例 4.7、式 (15)（曲面の RR、例 4.9 の後）。
- 基礎2：命題 1.7、1.17、系 2.8、定理 3.13、命題 3.19、定理 3.20、命題 5.8、例 5.12、定理 5.15、定義 5.22、定理 6.2、命題 6.4、式 (11)、定理 7.14、系 7.15、命題 7.7、命題 7.16。
- 基礎4：例 3.12、注意 6.3、系 6.4。三種の神器2：系 5.10、例 5.11(3)、注意 6.22（超平面切断の (n−1) 連結性\tC）。ゲージ2：系 7.25。

## 統括の計算の検証（すべて自分で導き直し、check_D.py でも確認）
- D:lem:symid の係数は brief のとおりで正しい。(iii) の符号も正しい。吸収の定数は C_N=2 sup|N|²、条件は r>4C_N。
- brief 6. の c_1(L)·[ω]=−(1/8π)∫(…)ω∧ω は ω∧ω=2dvol なので −(1/4π)∫(…)dvol と書いた（同じ式）。
- **brief の「ℳ(𝔰_E,g,0)≠∅ なら E か K−E は有効因子を含む」は c_1(L)·[ω]≠0 のときだけ正しい**（=0 なら可約解だけ。K3 の Ricci 平坦計量など）。命題では場合を分けた。
- 非退化性：線形化の P=dx+b について ‖P‖²+r‖Re x‖²+(r/2)‖y‖²=2Re∫⟨N(P^{1,0}),y⟩（基本恒等式の 2 次変分）。
- check_D.py [2] は Kodaira–Thurston の左不変な枠（概 Kähler・非 Kähler、N≠0）で D:prop:symdirac と D:lem:nij を一般の関数・接続について確認。

## 設計判断
- D:thm:gentype は brief 7. の「有効因子」を使わず、Taubes の定理の不等式（ω_ε=K+εH、ε→0）と等号条件で証明した。E が (1,1) 類であることだけ D:prop:kahlersol(a) から。捩れも含めて E 自明まで出る。\tC は nef＋豊富＝豊富（Kleiman）と射影性だけ。
- D:lem:deg は因子を使わず、計量の共形変形で iΛF を定数にして証明。
- D:thm:vortex：単射は \tP（最大値原理の代わりに f を掛けて積分）、全射は\tC（注意 D:rem:kw に上下の解の作り方）。因子は (M,s) の同型類の集合 Div^+(E) として定義。位相を含めた同相は\tC。
- D:lem:count と C の注意 C:rem:open・定理 C:thm:inv(a)（正則な組によらない）は重なる。D は依頼どおり独立に証明した。短くするなら「(g,η_r) は C:def:good の意味で正則なので C:thm:inv(a) から」と 1 行にできる。
- D:lem:conjE(b)(c) は A:prop:acx(c) と重なる（A の現在の文にも d(𝔰_E) と共役の式がある）。(a) と捩れを含む (b) の証明は D だけ。短くするなら (c) を A の引用に。
- E(n) の値：符号の規約を除いて (t−t^{-1})^{n−2}。η=0 の解の空間 CP^k と期待次元 0 の食い違いを問 D_excess で説明。

## 他担当の主張の使い方
- 表のラベル：A:prop:acx（各点の公式だけ）、A:prop:conj（J が c と可換、反線形）、A:prop:spinc（c_1 が特性元）、B:thm:local、B:thm:trans、B:prop:reducible、B:prop:orient、B:thm:compact（径数つきも）、B:cor:psc、C:def:sw、C:thm:inv（(b) 符号を除く微分同相不変性、(c) すべての (g,η) で解）、C:thm:props（共役、psc）、C:thm:wall、C:thm:consum、C:ss:preview。
- **表にないラベル（`% REF` つき。現在の B・C のファイルにはある）**：B:def:regular、C:def:good、C:rem:open、C:def:swpm、C:def:chamber、C:ss:chamber。名前が変わったら直す。
- D:cor:symp の後と D:cor:diffeo の後で「§7 で述べる」と書いた：シンプレクティック Thom 予想、同相だが微分同相でない曲面の組。C が扱わないなら文を消す。

## 引用（\tC）と出典
- back.tex の【文献】一覧のとおり。記憶が不確かで\tQ：BHPV（極小一般型曲面の射影性の箇所）、Nicolaescu 第 3 章（E(n)）、KMb 第 I 章。論文の巻・頁は記憶による。

## front への申し送り
- ★問題：D_product（★基本）、D_chamber（★標準）。
- 「証明する範囲」：命題 D:prop:symdirac、基本恒等式、Taubes の定理（存在・一意・非退化・等号）、Kähler 曲面の解（η=0）と空になる条件、渦の方程式の一意性、極小一般型の基本類。引用：SW⇒Gr、Kazdan–Warner の存在、E(n)、psc の連結和、Kleiman。

## 統合で知っておくべきこと
- 現時点の全ファイルを合わせた試しビルド（main.tex）では D 起因のエラー・未定義はなかった。partB.tex が \cT を定義なしに使っている（partC の \providecommand は後に来る）ためエラーが出るので、統合で pre_gauge03.tex に \cT を移す。
- back.tex の `% A〜C:` の印の場所に文献・番号・【文献】を追記する。[ゲージ1]・[基礎1] は D では使っていないので空欄。
