# 担当 C 統合メモ（ゲージ理論 第2巻 §5 向きづけ・§6 Taubes の構成と端、solC）

## 進捗（途中で止まったらここから再開）
- [x] brief・見本（../gauge01 の partC/solC/integ_notes_C/check_C）・ref テキストの確認
- [x] 構成の設計（下の「設計判断」）
- [x] check_C.py 初版（行列式直線の規約と安定化の整合、直和の符号、複素の向き、su(3) の分解、特異ゲージ、誤差積分、Weitzenböck の点検、縮小写像）
- [ ] §5 本文（5.1〜5.5、要点・つまずき・問題 3 問）
- [ ] §6 本文（6.1〜6.5、要点・つまずき・問題 2 問）
- [ ] solC（5 問）
- [ ] ビルド（wC/、エラー 0・Overfull 0・自分のラベルの未定義・多重定義 0）
- [ ] 見直し

## ビルドの方法
wC/ に pre_course.tex・pre_gauge02.tex・main_C.tex・build_C.sh をコピーし、partC.tex・solC.tex をコピー、
front.tex と他担当の part・sol・back は空ファイル（並行執筆中のため）。`bash wC/build_C.sh`。
