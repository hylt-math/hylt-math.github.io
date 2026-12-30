#!/bin/bash
# 共通設定 hyoki.tex を各巻に写し、作業用の写し（$W、既定は ~/hyoki_work）でビルドする。
# 使い方（_archive/course で実行）: hyoki/build_all.sh kiso02 kiso03 ...   → PDF は $W/巻/巻.pdf
W=${W:-$HOME/hyoki_work}; mkdir -p $W
for v in "$@"; do cp hyoki/hyoki.tex $v/hyoki.tex
  p=$(ls $v/pre_*.tex | grep -v pre_course); grep -q 'input{hyoki.tex}' $p || printf '%s\n' '% 表記と空きの共通設定（この行は最後に置く）' '\input{hyoki.tex}' >> $p
  mkdir -p $W/$v; rsync -a --exclude build --exclude '*.pdf' --exclude '*.log' --exclude '*.aux' $v/ $W/$v/; done
for v in "$@"; do (cd $W/$v; bash ./build.sh > ../$v.out 2>&1) & done; wait
for v in "$@"; do L=$(ls $W/$v/build/*.log $W/$v/vol01.log 2>/dev/null | grep -v pass | head -1)
  echo "$v  errors $(grep -c '^!' $L)  overfull $(grep -c Overfull $L)  underfull $(grep -c Underfull $L)  undef $(grep -c 'undefined on input' $L)  $(pdfinfo $(ls $W/$v/*.pdf | head -1) | grep Pages)"; grep -A0 'Overfull' $L; done
