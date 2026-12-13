# integ_notes_A.md（担当 A：front.tex、§1〜§2、solA.tex）

## 進み具合
- [1] brief.md・前の巻の番号を確認済み（下の「確認した引用番号」）。証明の設計済み。これから front.tex → partA.tex §1 → §2（小節ごと）→ solA.tex → check_A.py → ビルド。

- [3] front.tex を書いた（表紙・この巻で分かるようになること・前提と読み方・目次・規約表 A:tab:conv）。
- [4] partA.tex §1 を書いた（A:ss:cited・A:ss:map（図 A:fig:map、表 A:tab:axioms）・A:ss:closure・つまずき・問 A_af）。
- [5] partA.tex §2 冒頭と §2.1 本質的ノルム（A:thm:essnorm、A:lem:wavepacket、A:lem:sqrt、(K)）を書いた。
- [6] §2.2 $\cA$（A:def:calA、A:prop:calA (a)〜(e)、A:rem:calAext、A:cor:calAcont）を書いた。引用追加：指数定理3 補題 7.4、補題 7.6；指数定理2 補題 2.23；基礎4 (F3)・定理 5.7・5.8(c)。
- [7] §2.3 斉次な三つ組（A:def:homtriple、A:lem:homclass、A:eq:Theta、A:lem:triplerep (a)(b)(c)）を書いた。命題 6.2 は使わず、$c_V$ のホモトピーを直接書いた。引用追加：指数定理2 命題 2.11、3.3(c)、3.22(c)(d)、定理 3.25(a)。
- [8] §2.4 解析的指数（A:lem:indiso、A:thm:inda (a)〜(d)、A:lem:zeroext、A:def:jstar、A:prop:indabasic (a)〜(d)）を書いた。引用追加：指数定理3 定義 5.10、補題 5.21、定義 5.22；指数定理2 命題 3.3(d)、6.1(a)(b)。
- [9] §2.5 切除（図 A:fig:exc、A:lem:germ、A:lem:homog、A:lem:excrep、A:lem:loc、A:rem:Gloc、A:thm:excision、A:def:indU、A:cor:excision）を書いた。引用追加：指数定理2 補題 2.4、2.6、系 3.27(e)；指数定理3 補題 7.3；基礎1 定理 7.8。
- [10] §2.6 ねじり（A:prop:twist、A:eq:twistclass）、§2 のつまずき、§2 の問題（A_essS1★、A_cont、A_add、A_exc★）を書いた。partA.tex 完成。次は solA.tex → check_A.py。
- [11] solA.tex（5 問の解答）と check_A.py（全項目 OK）を書いた。次はビルドと点検、integ_notes の仕上げ。

## 確認した引用番号（本文テキストで確認）
- 指数定理3：定理4.10（L^2 有界、随伴）、系4.11（H^s 有界）、定理5.24（完全列・Op_D）、定理5.29、定理5.30、命題5.31、定理6.5、定理6.10、命題6.12、補題7.7、系7.8、補題7.10、例7.11。
- 指数定理2：系2.15、命題2.24、命題3.3(c)、定義3.5、定義3.21、命題3.22、定義3.23、補題3.24、定理3.25、系3.26、系3.27、命題6.1、命題6.2(a)。
- 指数定理1：定理7.6、7.9、7.10、§7.2 公理 (A)(B)(C)、§7.3。
- 基礎4：§5.1 (F1)〜(F4)、補題5.2、定理5.7、定理5.8。
- [2] 引き継いで再開（2 人目の担当 A）。証明の設計を確定（下の「設計メモ」）。front.tex → partA.tex §1 → §2（小節ごと）→ solA.tex → check_A.py → ビルドの順。

## 設計メモ（担当 A の判断。統合時の注意）
- **A:lem:excrep を一般化した**：brief の「$a=[\triv N,\triv N,\sigma]$、$L$ の外で $\sigma=1$」は $U$ にコンパクトな成分があると偽（例：$U=X=S^2$ で Dolbeault のシンボル類は零切断への制限が $[\C]-[K^{-1}]\ne0$ なので、両方自明な形に書けない）。そこで「$E\to U$ は滑らかな束、$U\setminus L$ 上の滑らかな自明化 $\tau:E\to\triv N$、$\sigma=\pi^*\tau$（$\pi^{-1}(U\setminus L)$ 上）」の形で表示し、$X$ 側では $\hat E:=E\cup_\tau\triv N$ と貼る。
- 切除の作用素は $P=\hat T+Q$（$\hat T$ は $\tau$ を延ばした束写像、$Q$ は $U$ の中のチャートだけで量子化した 0 階の作用素）。$\mathcal A$ の極限を使わずに済む（シンボルを滑らかにしてから量子化）。
- $\Kc(T^*X)$ の元を「斉次な三つ組」$[E_0,E_1,\sigma]$（$\sigma$ は $T^*X\setminus0$ 上の 0 次斉次な連続可逆切断）で書く記法を A:def:homtriple として導入（$[\pi^*E_0,\pi^*E_1,\min(|\xi|,1)\sigma]$ の略）。計量によらない。
- 零延長は brief どおり $j_*$ と書く（指数定理2 では $j_!$）。開埋め込み $j:U\to X$ には $T^*$ の同相 $j_\natural$ を経由した $j_*$ を定義（A:def:jstar）。
- 本質的ノルムの $\ge$ は波束の補題 A:lem:wavepacket（$\Psi^0_{\mathrm{cl}}$ で証明し、命題 A:prop:calA の後で $\mathcal A$ に延ばす）。

- [12] ビルド完了（build_A/main_A.pdf、30 頁、エラー 0・Overfull 0・未定義参照 0）。図 2 枚を画像で確認。

## 成果物
- front.tex（表紙、この巻で分かるようになること、前提と読み方、最短で読むなら、★一覧、節の地図、目次、規約表 A:tab:conv）
- partA.tex（§1〜§2）、solA.tex（5 問の解答）、check_A.py（検算。全項目 OK）、main_A.tex（単独ビルド用。`TEXINPUTS=.:../shisu03:` で pre_course.tex を拾う）
- ページ数（main_A.pdf の頁）：front 1〜4（4 頁）、§1 5〜8（約 4 頁）、§2 9〜27（約 19 頁）、解答 28〜30（3 頁）。
- 問題：§1 1 問（A_af 基本）、§2 4 問（A_essS1 ★基本、A_cont 基本、A_add 標準、A_exc ★標準）。★2。
- 図：A:fig:map（巻の地図）、A:fig:exc（切除の台）。表：A:tab:conv、A:tab:axioms。

## 主なラベル（他担当が参照するもの）
A:thm:main、A:thm:maincoh、A:thm:essnorm、A:lem:wavepacket、A:def:calA、A:prop:calA、A:cor:calAcont、A:def:homtriple（$[E_0,E_1,\sigma]_{\hom}$）、A:lem:homclass、A:lem:triplerep、A:thm:inda、A:lem:zeroext、A:def:jstar（$j_\natural$、$j_*$）、A:prop:indabasic、A:lem:germ、A:lem:homog、A:lem:excrep、A:lem:loc、A:rem:Gloc（同変版の注意）、A:thm:excision、A:def:indU、A:cor:excision、A:prop:twist、A:eq:twistclass。

## 他担当への参照（REF コメント）
- REF-B：B:lem:prodtype（§1.3）、B:thm:mult・B:thm:twistmult（§1.2、§2.6）、同変な切除（A:rem:Gloc）。
- REF-C：C:thm:Gbott（§1.2）、C:thm:bottn（§2.5 末の注意）。
- REF-D：D:def:indt、D:thm:main、D:thm:coh、D:thm:thomcomp、D:cor:axioms（§1）。
- front.tex の「最短で読むなら」と★一覧の §3〜§6 部分は統合時に \ref を足す（コメントあり）。
- 使った他担当の主張（言葉で）：§3 で $(A\otimes1)\Lambda^{-1}\in\cA(X\times F)$ で主シンボルが $\sigma_1(A)/|(\xi,\eta)|$ であること；§3 の積・ねじれ積の乗法性；§4 の同変 Bott 類の指数 1；§5 の Thom 整合と $\inda=\indt$；§6 のコホモロジー形。いずれも §1 の地図の説明としてだけ使い、§2 の証明には使っていない。

## 引用（【文献】）と使い場所
- (K) コンパクト自己随伴作用素のスペクトル分解（Reed–Simon I 第 VI 章、\tQ）：定理 A:thm:essnorm の「≤」。
- そのほかは前提の巻のみ（基礎1 定理 1.14・2.29・7.8・命題 7.20；基礎4 (F3)・定理 5.7・5.8；指数定理2 補題 2.4・2.6・2.23、命題 2.11・2.24・3.3(c)(d)・3.22(c)(d)・6.1(a)(b)(d)、系 2.15・3.27、定理 3.25；指数定理3 (M1)〜(M7)、定理 2.8・2.9・6.10、系 4.11、定義 4.5・5.10・5.22、補題 5.21・7.3・7.4・7.6・7.7・7.10、系 7.8、例 7.11、命題 7.1）。指数定理2 命題 6.2 は使わず、同じ形のホモトピーを A:lem:triplerep(a) で直接書いた。

## 検算した項目（check_A.py）
Toeplitz 型 $P_{z^a,z^b}$ の指数 $=b-a$（基底の部分置換として正確に数える）、$(1-\Pi_+)e_{\pm1}\Pi_+$ の階数、$\|\Pi_+f\Pi_+\|\to\max|f|$（切断行列）、$(1-\Pi_+)f\Pi_+$ の有限階性、$h\mapsto Qh+hQ$ の単射性、回転ホモトピー $\gamma_t$、問 A_exc の回転数（$F$：1、$G$：$-1$）と $\sigma$ の零点、1 次元の波束の誤差の減少、$H^{-1}$ 評価の定数。

## 自信のない箇所
- Reed–Simon I の章番号（\tQ を付けた）。
- A:prop:indabasic(b)：微分同相で擬微分作用素を運ぶ部分は「定義 5.10 はすべてのチャートについての条件なので運べる」で済ませた。主シンボルの対応も局所シンボルが同じことからとした。
- A:prop:indabasic(c)：連結成分の次元が異なる閉多様体を許す書き方にしている（$\Psi$ の定義が成分ごとなので問題ないはず）。
- §1.3 の例（$\Pi_+\otimes1$、$|D_\theta|\otimes1$ が $\Psi_{\mathrm{cl}}$ に入らない）は説明としてだけ述べ、証明は §3（担当 B）に任せた。
- A:lem:excrep の証明は長い。第 3 段の連続な束の貼り合わせは指数定理2 補題 2.4 を「局所自明化と大域的な自明化を合わせた被覆」に使う形で書いた。
