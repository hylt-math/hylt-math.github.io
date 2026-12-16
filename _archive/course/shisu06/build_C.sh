#!/bin/bash
# 指数定理 第6巻 担当 C ビルド：xelatex 2回で build_C/main_C.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build_C

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_C -jobname=main_C main_C.tex > build_C/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build_C/main_C.log; exit 1; }
done
if grep -q "Rerun to get" build_C/main_C.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_C -jobname=main_C main_C.tex > build_C/pass3.log 2>&1; fi
cp build_C/main_C.pdf build_C/C.pdf
LOG=build_C/main_C.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo build_C/main_C.pdf | awk '/^Pages/{print $2}')"
