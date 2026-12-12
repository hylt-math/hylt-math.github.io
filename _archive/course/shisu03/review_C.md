# 査読記録 C（partC.tex §5、solC.tex）

対象：partC.tex 全体（§5.1〜§5.4、つまずき・要点・問題）と solC.tex（4 問の解答）。
ビルド：rvC_build/ で ./build.sh。エラー 0、Overfull 0、未定義参照 0、多重定義 0、110 頁（Underfull 110。統合時 106 から、追加した段落で 4 増。badness 10000 は 12 のまま）。check_C.py は再実行して全項目 OK（検算は変えていない。C_d2 の F''、b_1、b_2 は手でも再計算して一致）。

## 見つけた問題と修正

| 箇所 | 重さ | 内容 | 修正 |
|---|---|---|---|
| 補題 C:lem:offdiag(b) | 誤り | 指数 $M'=\max(M,0)+\lfloor m\rfloor+|\delta|+n+1$ は、$m$ が負で大きいと $M'<M$ となり、$\jp w^M$ の減衰を $|a|^{(m)}_{M'+|\gamma|}$ で抑える主張が偽になる（核の $|w|^{-M}$ 減衰には $\xi$ についての $M$ 回程度の微分が要る）。$M=0$ で使う定理 C:thm:coord 第 3 段でも、負の $M'$ では有界性が出ない。 | $M\ge0$ を整数と明記し、$M':=\max(M,\lfloor m\rfloor+|\delta|+n+1)$ に変更（従来の式が正しい場合はそれ以下なので、下流の評価はそのまま成り立つ）。証明を Leibniz 則・命題 B:prop:kernel(a)（指数 $M'$）・$\jp w^M\le\jp w^{M'}\le c|w|^{M'}$ で書き直した。 |
| 補題 C:lem:localadj | 誤り（軽い） | $g\in\Cinf_c(U)$ は複素数値でもよいが、$((gu)_\varphi,Y)=(u_\varphi,\bar g_\varphi Y)$ なので $q^\sharp$ と $\sigma_m(q^\sharp)$ の $g_\varphi$ は $\overline{g_\varphi}$ であるべき。 | $q^\sharp$、$z$、主シンボルの式を $\bar g_\varphi$ に直し、書き直しの等式を明記。使用箇所（定理 C:thm:symbexact(c)、$g=\chi_a$）は $\chi_a=1$ on $\supp\rho_a$ なので結論は不変。 |
| 補題 C:lem:chartchange の証明 | 軽微 | 補題 C:lem:linsubst に渡す行列が「$\Phi={}^t\kappa'\circ\ell$」だが、$a(X,{}^t\Phi\eta)$ の形なので $\Phi=\kappa'\circ\ell$。 | 修正。 |
| 命題 C:prop:localop (i) の証明 | 軽微 | 「$\psi_1Au=\ldots(g\psi_2u)\ldots$」は左辺が $\psi_1A\psi_2u$。 | 修正。 |
| 補題 C:lem:compsmooth(b) | 不明瞭 | $L$ が $M\times M$ 上で滑らかであることの理由が $\kappa_b$ の台だけで、$L_b$ の $y'$ 台と $x$ 台に触れていない。 | $L_b$ が $x\notin K_q$、$y'\notin\phi_b(\supp\sigma_b)$ で 0 であること、各項がコンパクト集合の外で 0 なので 0 延長が滑らかなことを書き足した。証明の骨組みは正しい。 |
| 定理 C:thm:sobM(6) の全射性 | 欠落 | 「Riesz の表現定理により $0\ne u$ で $(u,v)=0$」の部分が飛躍（値域が閉であることの理由、$(H^s)^*$ の閉部分空間から $H^s$ の元を得る議論がない）。 | $\Theta$ の両側評価、値域の閉性（Cauchy 列）、Riesz 写像 $\mathcal R$ による $Z:=\mathcal R^{-1}(Y)$ の直交補空間の元 $u$ と入れ替えた評価による矛盾、まで完全に書いた。 |

一行ずつ確かめて問題がなかった主な点：補題 C:lem:clpoint・C:lem:homR、C:lem:linsubst（帰納法の条件 $|\beta|\ge|\alpha|$ の保存を含む）、C:lem:regiter（$\varepsilon$ 一様な優収束）、定理 C:thm:coord（第 1 段の Neumann 級数、第 2 段の $S\subset W$ と滑らかさ、第 3 段の指数 $j=2\lceil(|\mu|+k)/2\rceil+k$、第 4 段の Fubini・(L7)・補題 C:lem:regiter の適用、第 6 段の古典性と主シンボル）、例 C:ex:d2 の連鎖律、局所表示と随伴の計算（$(\sigma^*)_\varphi=H_E^{-1}\sigma_\varphi^\dagger H_F$）、補題 C:lem:pullback・C:lem:locnorm・C:lem:smoothbd、定理 C:thm:sobM(1)〜(5)（基礎4 §2.6 式 (7)・定理 2.14 の番号は ref で確認）、定理 C:thm:bddM、命題 C:prop:normdep(a)〜(c)、解答 4 問（C_d2 の $F',F''$ と $b_0,b_1,b_2$、C_lin の Fourier 変換、C_torus の Peetre と Cauchy–Schwarz）。引用（B:thm:amplitude、B:prop:kernel、B:lem:smoothker、B:cor:disjoint、B:cor:Hs、A:prop:fourierseries、A:prop:dualsob、A:prop:sobbasic）は grep で主張を確かめ、範囲内で使われている。

## integ_report の 4 点の補足（すべて完全な証明つき、既存ラベルは不変）

1. 直和で閉じること：命題 C:prop:psidoMalg に (e)（$A_1\oplus A_2\in\Psi^m$、古典的なら古典的）を追加。四つの束を同時に自明化するデータを作り、命題 C:prop:structure の表示を区分対角に並べて同命題の後半を使う。定理 C:thm:symbexact(c) に $\sigma_m(A_1\oplus A_2)=\sigma_m(A_1)\oplus\sigma_m(A_2)$ を追加し、証明（平滑化部分は $\sigma_m=0$、補題 C:lem:prsymblocal、線形性）を付けた。
2. 平滑化作用素の $H^s\to H^t$ コンパクト性：定理 C:thm:bddM(b) の主張を「すべての $s,t$ で $R:H^s\to H^t$ はコンパクト」に強め、$R:H^s\to H^{t+1}$ の有界性・Rellich・延長の一致・基礎4 (F3) で証明。
3. 任意のチャートでのノルム評価 (M7)：命題 C:prop:normdep に (d)（任意のチャート $(U,\varphi,\tau)$、コンパクト $L$、$g$ について $\|\Op_\varphi(q,g)\|_{H^s\to H^{s-m}}\le C|q|^{(m)}_{k(s,m)}$、データの取り替えでも成立）を追加し、補題 C:lem:locnorm(a)(b)・系 B:cor:Hs(a)・稠密性・定理 C:thm:sobM(1) で証明。$(U,\kappa)$ をデータに含める必要はない。
4. 座標近傍 1 組で十分なこと：命題 C:prop:structure の直後に 系 C:cor:onecover（新ラベル）を追加。(a) 覆う有限個のチャートについて (ii) を仮定すれば $\Psi^m$、(b) データ $\cD$ について $\chi_aA\rho_a=\Op_{\varphi_a}(q_a,g_a)+R_a$ と書ければ $\Psi^m$（古典的も）。(b) が D:lem:fmult(c) の使い方そのもの。

## 統括の判断が要る点（担当外を含む）

- 系 C:cor:onecover の追加で §5 の系・定理・補題の通し番号が C:cor:onecover 以降 1 つずつずれる（\ref はすべて自動。ビルドで未定義 0）。
- partD の (M1)・(M4)・(M6)・(M7) と D:lem:fmult(c) の根拠の 1〜2 文は、今回の追加により直接の参照に置き換えられる（partD は触っていない）：
  - (M1) の直和 → 命題 C:prop:psidoMalg(e)。(M4) の直和 → 定理 C:thm:symbexact(c)。
  - (M6) の $H^s\to H^t$ コンパクト性 → 定理 C:thm:bddM(b)（主張に含まれた）。
  - (M7) → 命題 C:prop:normdep(d)（$\kappa^*\Op(a)\kappa_*\psi=\Op_\kappa(a,\psi)$、$L=K$、$g=\psi$）。
  - D:lem:fmult(c) の「1 組で十分」→ 系 C:cor:onecover(b)。
- 補題 C:lem:offdiag(b) の $M'$ の式を変えた（主張の意味は「正しい指数に直した」もの）。この補題を参照しているのは partC の定理 C:thm:coord 第 3 段だけで、そこは「$k''$ は $j,m,n$ だけによる」としか書いていないので影響なし。
- 参考文献の節番号（\tQ）は未確認のまま（統合記録と同じ）。
