#!/bin/bash
# 指数定理 第6巻 担当 A ビルド：xelatex 2回で build_A/main_A.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build_A

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_A -jobname=main_A main_A.tex > build_A/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build_A/main_A.log; exit 1; }
done
if grep -q "Rerun to get" build_A/main_A.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_A -jobname=main_A main_A.tex > build_A/pass3.log 2>&1; fi
cp build_A/main_A.pdf build_A/A.pdf
LOG=build_A/main_A.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo build_A/main_A.pdf | awk '/^Pages/{print $2}')"
