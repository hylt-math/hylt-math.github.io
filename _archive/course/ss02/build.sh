#!/bin/bash
# スペクトル系列 第2巻 フルビルド：xelatex 2回で ss02.pdfを作る
set -e
cd "$(dirname "$0")"
mkdir -p build

for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=ss02 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/ss02.log; exit 1; }
done
if grep -q "Rerun to get" build/ss02.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=ss02 main.tex > build/pass3.log 2>&1; fi
cp build/ss02.pdf ss02.pdf
LOG=build/ss02.log
echo "errors:     $(grep -c '^! [A-Z]' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo ss02.pdf | awk '/^Pages/{print $2}')"
