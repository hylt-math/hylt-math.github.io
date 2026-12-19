#!/bin/bash
# 三種の神器 第1巻 フルビルド：xelatex 2回で sanshu01.pdfを作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=sanshu01 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/sanshu01.log; exit 1; }
done
if grep -q "Rerun to get" build/sanshu01.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=sanshu01 main.tex > build/pass3.log 2>&1; fi
cp build/sanshu01.pdf sanshu01.pdf
LOG=build/sanshu01.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo sanshu01.pdf | awk '/^Pages/{print $2}')"
