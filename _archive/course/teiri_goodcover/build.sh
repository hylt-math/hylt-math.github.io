#!/bin/bash
# 幾何学を支える定理：フルビルド（xelatex 2回）
set -e
cd "$(dirname "$0")"
N=teiri-goodcover
mkdir -p build
for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=$N main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; grep -A8 '^!' build/$N.log | head -40; exit 1; }
done
if grep -q "Rerun to get" build/$N.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=$N main.tex > build/pass3.log 2>&1; fi
cp build/$N.pdf $N.pdf
LOG=build/$N.log
echo "errors $(grep -c '^! [A-Z]' $LOG || true)  overfull $(grep -c 'Overfull' $LOG || true)  undef $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)  multiply $(grep -c 'multiply defined' $LOG || true)  missing-char $(grep -c 'Missing character' $LOG || true)  pages $(pdfinfo $N.pdf | awk '/^Pages/{print $2}')"
