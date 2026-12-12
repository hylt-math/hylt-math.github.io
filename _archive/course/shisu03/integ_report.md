# 統合記録（指数定理 第3巻）

## 結果
- `./build.sh`：エラー 0、Overfull 0、未定義参照 0、多重定義 0、Missing character 0、109 頁（Underfull 106 は各担当の単独ビルドから持ち越しの中程度のもの。基準外）。
- `% REF-` コメント：front・partA・partB・partD の 49 か所をすべて解消（残り 0）。
- \ref の前の語（定理・命題・補題・系・定義・例・注意）と \label の環境の一致を全ファイルで機械的に照合：食い違い 0、存在しないラベル 0。
- マクロ（\Os \Opt \cD \Szego）は pre_shisu03.tex に集約済み、各ファイルに \providecommand は残っていない（確認のみ）。

## 直した参照の一覧（行番号は統合後のおよその位置）

### partA.tex
| 行 | 旧 | 新 |
|---|---|---|
| 38 | 核はいつもこの性質をもつ（§3） | （命題 \ref{B:prop:kernel}） |
| 66 | §4 の合成定理 | 定理 \ref{B:thm:comp}（合成） |
| 72 | （§3 の漸近和） | （漸近和。命題 \ref{B:prop:borel}） |
| 72 | パラメトリクスで、§4（R^n 上）と §6（閉多様体上）で構成 | 命題 \ref{B:prop:elliptic-param}（R^n 上）と定理 \ref{D:thm:param}（閉多様体上） |
| 72 | §4 の H^s 有界性 … 別証明を与える（§6） | H^s 有界性（系 \ref{B:cor:Hs}）… （系 \ref{D:cor:reg}） |
| 83 | §3 の言葉では h は 0 階の古典的シンボル | §4 の言葉では …（定義 \ref{B:def:classical}）〔誤記修正：古典的シンボルの定義は §4〕 |
| 87 | σ_0(Π_+) … であることを示す（REF D:ex:toeplitz） | （補題 \ref{D:lem:fmult} の後の \eqref{D:eq:sigmaPi}）〔主張は例 D:ex:toeplitz ではなく補題 D:lem:fmult の直後の式にある〕 |
| 91 | （§4 の交換子の主張）（REF B:thm:comp） | （R^n 上では系 \ref{B:cor:comm}、閉多様体上では定理 \ref{C:thm:symbexact}）〔交換子の主張は B:thm:comp でなく B:cor:comm〕 |
| 92 | コンパクト作用素である（§5） | （定理 \ref{C:thm:bddM}） |
| 105 | （§7 の階数の引き下げ） | （階数の引き下げ。命題 \ref{D:prop:orderred}） |
| 107 | （§5 の完全列） | （主シンボルの完全列。定理 \ref{C:thm:symbexact}） |
| 109 | この巻の結論（§7） | （定理 \ref{D:thm:htpy}、系 \ref{D:cor:indsym}） |
| 154 | （§4 の L^2 有界性の定数、§5 の作用素ノルムの評価） | （定理 \ref{B:thm:L2} の …、命題 \ref{C:prop:normdep} の …） |
| 161 | これが §3 の擬局所性である（REF B:prop:kernel） | これが擬局所性である（命題 \ref{B:prop:kernel}、系 \ref{B:cor:pseudoloc}）〔擬局所性そのものは §4 の系 B:cor:pseudoloc〕 |
| 553 | §4 の H^s 有界性を使う | H^s 有界性を使う（… 系 \ref{B:cor:Hs}(b)） |
| 731 | 示す。（REF C:def:sobM） | 示す（定義 \ref{C:def:sobM}、定理 \ref{C:thm:sobM}(2)） |

### partB.tex（すべて REF-A、1 か所 REF-C）
| 行 | 旧 | 新 |
|---|---|---|
| 21 | §2 の (L1)〜(L6) | §\ref{A:ss:cite} の (L1)〜(L6) |
| 23 | Sch のセミノルム p_N | p_N（定義 \ref{A:def:schwartz}） |
| 57 | （§5 で … コンパクトな台をもつシンボルを使う） | …。定義 \ref{C:def:psidoM}） |
| 248 | （§2 の命題（Sch 上の Fourier 変換）） | （命題 \ref{A:prop:FS}） |
| 248 | §2 の Fourier 乗数 … とくに Op(<ξ>^μ)=Λ^μ | （命題 \ref{A:prop:sobbasic}(e)） を追加 |
| 267 | （§2 の補題（<x> の基本性質）(b)） | （補題 \ref{A:lem:jpint}(b)） |
| 267 | （§2 の命題（Sch 上の Fourier 変換）） | （命題 \ref{A:prop:FS}） |
| 293 | §2 の命題（Sch 上の Fourier 変換）により | 命題 \ref{A:prop:FS} により |
| 301 | §2 の双対で定義した | §2 の双対（定義 \ref{A:def:tempered}）で定義した |
| 304 | §2 の Λ^μ | 命題 \ref{A:prop:sobbasic}(e) の Λ^μ |
| 333 | （§2 の命題（Sch の基本性質）(c)） | （命題 \ref{A:prop:Sbasic}(c)） |
| 395 | （§2 の補題（<x> の基本性質）(b)） | （補題 \ref{A:lem:jpint}(b)） |
| 449 | （§2 の定理（Fourier の反転公式）） | （定理 \ref{A:thm:fourier}） |
| 507 | （§2 の補題（Peetre の不等式）） | （補題 \ref{A:lem:peetre}）〔B の定数 2^{|l|} は A の 2^{|l|/2} より弱い側で整合〕 |
| 708 | （§1 の Leibniz 則の補題と同じ式） | （補題 \ref{A:lem:leibniz} と同じ式） |
| 893 | （§2 の補題（<x> の積分）） | （補題 \ref{A:lem:jpint}(b)） |
| 969 | ‖v‖_t=‖Λ^t v‖（§2 の命題（H^s の基本性質）） | （命題 \ref{A:prop:sobbasic}(b)(e)） |
| 978 | 稠密（§2 の命題（H^s の基本性質）） | （命題 \ref{A:prop:sobbasic}(c)） |
| 979 | （§2 の命題（双対性））（REF A:prop:dualsob） | （命題 \ref{A:prop:sobbasic}(g)）〔使っているのは双線形ペアリングの評価で、それは A:prop:sobbasic(g)。A:prop:dualsob は半双線形の内積〕 |
| 994 | （§2 の命題（Sch の元との積）） | （命題 \ref{A:prop:multsob}(a)） |
| 995 | Sobolev の埋め込み（§2 の定理（Sobolev の埋め込み）） | （定理 \ref{A:thm:sobemb}） |
| 1061 | （Plancherel の定理） | （定理 \ref{A:thm:plancherel}） |
| 1062 | §2 の命題（双対性）と系 B:cor:Hs(a) | 命題 \ref{A:prop:dualsob}(a) と系 \ref{B:cor:Hs}(a) |

### partD.tex
- (M1)〜(M7)：下の「照合」を参照（各項に \ref を付けた）。
- 410 付近（量子化写像 Op_M）：「§5 の完全列の全射性の証明の構成を…」→「これは定理 \ref{C:thm:symbexact}(b) の Op_𝒟 を、局所化のデータを (U_i,κ_i,φ_i,ψ_i) にとって 0 階の場合に書いたものである」（q_i=φ_i(1−χ(2η))p_i、Op_M=Σκ_i^*Op(q_i)κ_{i*}ψ_i は C の q_a(σ)、Op_𝒟 と同じ形であることを確認）。
- 558 付近（補題 D:lem:fmult(c) の証明）：「§5 の定義（多様体上の擬微分作用素）により」→「定義 \ref{C:def:psidoM} により」。「(ii) は §5 の定理（座標変換）により、S^1 を覆う座標近傍の族 1 組について確かめれば十分」→ 理由を partC で実際に証明されている命題 C:prop:structure の後半（逆の主張）に直した（T_h=Σχ_νT_hρ_ν+Σ(1−χ_ν)T_hρ_ν、第 2 の和は (i) で平滑化、第 1 の和の各項を局所量子化＋平滑化と書けば命題 \ref{C:prop:structure} の後半により T_h∈Ψ^μ。他のチャートは補題 \ref{C:lem:chartchange}）。旧文の「定理（座標変換）」（C:thm:coord）だけからは「1 組の被覆で十分」は直接は出ない。

### front.tex
- ★問題一覧：「［§3〜§7 の★問題：統合時に記入］」→ 問 \ref{pr:B_leib}・\ref{pr:B_expo}（§4）、\ref{pr:C_d2}・\ref{pr:C_comm}（§5）、\ref{pr:D_jp}（§6）、\ref{pr:D_toep}（§7）。§3 には★問題はない、と明記（出力：問 1, 2, 8・9, 12・13, 15, 17）。
- 「最短で読むなら」・規約表・7 節の表の \ref（brief のラベル名）はすべて実在し、種類語も一致。

## (M1)〜(M7) と partC の照合
| 項 | 付けた参照 | 判定 |
|---|---|---|
| (M1) | 定義 C:def:psidoM、命題 C:prop:psidoMalg、命題 C:prop:kernelM(a) | 線形性・包含・合成・随伴・微分作用素・Ψ^{-∞}=平滑化・台の交わらない切り落としは partC にある。Ψ_cl^m⊂Ψ_cl^{m+k} は psidoMalg(a) の k 回適用。**直和 A_1⊕A_2∈Ψ^m_cl は partC に明示なし**：命題 C:prop:structure の表示を区分対角に並べて同命題の後半を使う、という 1 文の理由を (M1) に加えた。束写像の掛け算は 0 階の微分作用素として psidoMalg(b)。 |
| (M2) | 定義 C:def:psidoM(ii) とその後の注意 | partC に独立した命題はないが定義から直ちに出る。理由（supp ψ の近傍で 1 の ψ̂ をとり φAψ̂ の局所シンボルを a とすれば R=0）を書き添えた。主張は partC と矛盾しない（R=0 でとれるのでむしろ弱い形）。 |
| (M3) | 命題 C:prop:localop、補題 C:lem:prsymblocal | 旧 REF（C:thm:symbexact、C:thm:coord）より直接の根拠に変更。主シンボルが ψ(x)a_m は C:lem:prsymblocal の g_φσ_m(q) と一致（Jacobi 行列は入らない）。D:lem:quant(a) の証明の修正は不要。κ^*Op(a)κ_*ψ は C の Op_κ(a,ψ) と同じ（記号の対応を書き添えた）。 |
| (M4) | 定義 C:def:prsymb、定理 C:thm:symbexact | 全射・核・積・随伴・微分作用素（(d)）は一致。S^{(m)}(T^*M∖0;Hom(π^*E,π^*F)) と C の S^{(m)}(M;E,F) の同一視を明記。**直和の主シンボルは partC に明示なし**：(M1) の区分対角な表示に C:lem:prsymblocal を使う、と書き添えた。 |
| (M5) | 定義 C:def:sobM とその後の注意、定理 C:thm:sobM(2)〜(6) | 一致（Hilbert 空間であることは定義直後の J による実現から）。 |
| (M6) | 定理 C:thm:bddM(a)(b) | **D は「R∈Ψ^{-∞} はすべての s,t で H^s→H^t コンパクト」、C(b) が述べるのは H^s→H^t 有界と H^s→H^s コンパクト**。D の主張は H^s→H^{t+1} の有界性と定理 C:thm:sobM(4)（Rellich）から出るので、その理由を (M6) に書き添えた（主張は変えていない）。 |
| (M7) | 命題 C:prop:normdep(a)、定理 C:thm:sobM(1) | C(a) は局所化のデータのチャートについての評価。D は任意の座標近傍で述べるので、(U,κ) を含む局所化のデータをとって C(a) を使い、データの取り替えはノルムの同値（C:thm:sobM(1)）で処理する、と書き添えた。k=k(s,m) でよい。 |

- partD が partC で証明されていないことを使っている箇所：上の (M1)・(M4) の直和（定義と C:prop:structure・C:lem:prsymblocal から直ちに出るので理由を補った）と、D:lem:fmult(c) の「座標近傍の族 1 組で十分」（C:prop:structure の後半で根拠づけ直した）。これ以外に (M1)〜(M7) の外の §5 の結果を使っている箇所はない（partD・solD の「§5」を grep で確認）。

## back.tex
- 【文献】一覧に (L7)（微分同相による変数変換、[Fo] 第2章。使い場所：定理 C:thm:coord の証明、補題 C:lem:pullback）を追加。「前の巻の定理」の使い場所に §5（1 の分割）を追加。
- 参考文献：[Fo] に「§5 の (L7)」、[Hö] §18.1 に「座標変換と多様体上の擬微分作用素」、[Ku] 第2章に「Kuranishi の方法による座標変換」、[GS] に「第4章（多様体上の擬微分作用素）」（partC の「方針と出典」に合わせた。いずれも従来どおり \tQ）。
- 記号表に §5 の記号を追加：Φ(x,z)、u_φ・w^φ・ψ_φ、m_φ・H_E・H_F、A^φ_{ψ1,ψ2}、Op_φ(q,g)、𝒟、S^{(m)}(M;E,F)・σ_φ、Op_𝒟(σ)、‖K_R‖_(j)。‖p‖_(k) の行を「‖σ‖_(k)、‖p‖_(k)：斉次な切断の局所 C^k ノルム（§7 では 0 次斉次）、§5・§7」に直した。

## 誤記などの修正（数学の内容は変えていない）
- partA 83 付近：「§3 の言葉では h は 0 階の古典的シンボル」→「§4 の言葉では …（定義 B:def:classical）」（古典的シンボルの定義は §4.3）。
- partC 注意 C:rem:hormander：「Hörmander III 定理 18.1.17\tQ」→「Hörmander III §18.1\tQ」（brief の「定理番号を作らない／章まで」と front の「定理番号は書かず、章までにとどめた」に合わせた）。

## 解決できなかった点・要確認
- 参考文献の章・節番号（Hörmander §18.1/§19.2、Shubin 第I章 §4、Kumano-go 第2章、Grigis–Sjöstrand 第4章、Folland 第2章の非線形変数変換など）は記憶によるもので \tQ のまま。手元の版での確認が必要。
- 照合で補った理由（(M1)(M4) の直和、(M6) のコンパクト性、(M7) の任意チャート、D:lem:fmult(c)）は 1〜2 文の簡潔なもの。partC 側に「直和」を命題として明記する方がよければ、C:prop:psidoMalg・C:thm:symbexact に 1 項ずつ足すのが自然。
- Underfull 106（多くは badness 1000〜5000、10000 は 12 件で長い数式・URL 的な行）。基準外なので触っていない。
