#!/bin/bash
# 圏論 第1巻 フルビルド：xelatex 2回で cat01.pdfを作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=cat01 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/cat01.log; exit 1; }
done
if grep -q "Rerun to get" build/cat01.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=cat01 main.tex > build/pass3.log 2>&1; fi
cp build/cat01.pdf cat01.pdf
LOG=build/cat01.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo cat01.pdf | awk '/^Pages/{print $2}')"
