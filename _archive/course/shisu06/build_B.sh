#!/bin/bash
# 指数定理 第6巻 担当 B ビルド：xelatex 2回で build_B/main_B.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build_B

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_B -jobname=main_B main_B.tex > build_B/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build_B/main_B.log; exit 1; }
done
if grep -q "Rerun to get" build_B/main_B.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_B -jobname=main_B main_B.tex > build_B/pass3.log 2>&1; fi
cp build_B/main_B.pdf build_B/B.pdf
LOG=build_B/main_B.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo build_B/main_B.pdf | awk '/^Pages/{print $2}')"
