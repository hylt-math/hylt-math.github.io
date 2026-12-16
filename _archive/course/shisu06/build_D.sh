#!/bin/bash
# 指数定理 第6巻 担当 D ビルド：xelatex 2回で build_D/main_D.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build_D

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_D -jobname=main_D main_D.tex > build_D/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build_D/main_D.log; exit 1; }
done
if grep -q "Rerun to get" build_D/main_D.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_D -jobname=main_D main_D.tex > build_D/pass3.log 2>&1; fi
cp build_D/main_D.pdf build_D/D.pdf
LOG=build_D/main_D.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo build_D/main_D.pdf | awk '/^Pages/{print $2}')"
