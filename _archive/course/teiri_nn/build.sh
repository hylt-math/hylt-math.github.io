#!/bin/bash
# 幾何学を支える定理：Newlander--Nirenberg フルビルド：xelatex 2回で teiri-nn.pdfを作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=teiri-nn main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/teiri-nn.log; exit 1; }
done
if grep -q "Rerun to get" build/teiri-nn.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=teiri-nn main.tex > build/pass3.log 2>&1; fi
cp build/teiri-nn.pdf teiri-nn.pdf
LOG=build/teiri-nn.log
echo "errors:     $(grep -c '^! [A-Z]' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo teiri-nn.pdf | awk '/^Pages/{print $2}')"
