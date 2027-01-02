#!/bin/bash
# D 加群と偏屈層 第2巻 フルビルド：xelatex 2回で dmod02.pdfを作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=dmod02 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/dmod02.log; exit 1; }
done
if grep -q "Rerun to get" build/dmod02.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=dmod02 main.tex > build/pass3.log 2>&1; fi
cp build/dmod02.pdf dmod02.pdf
LOG=build/dmod02.log
echo "errors:     $(grep -c '^! [A-Z]' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo dmod02.pdf | awk '/^Pages/{print $2}')"
