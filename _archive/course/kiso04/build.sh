#!/bin/bash
# 基礎 第4巻 フルビルド：xelatex 2回で kiso04.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=kiso04 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/kiso04.log; exit 1; }
done
if grep -q "Rerun to get" build/kiso04.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=kiso04 main.tex > build/pass3.log 2>&1; fi
cp build/kiso04.pdf kiso04.pdf
LOG=build/kiso04.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo kiso04.pdf | awk '/^Pages/{print $2}')"
