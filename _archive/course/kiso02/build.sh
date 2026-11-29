#!/bin/bash
# 基礎 第2巻 フルビルド：xelatex 2回で kiso02.pdf を作る
set -e
cd "$(dirname "$0")"
mkdir -p build
cp pre_course.tex pre_kiso02.tex build/ 2>/dev/null || true
for i in 1 2; do
  xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=kiso02 main.tex > build/pass$i.log 2>&1 || { echo "xelatex pass $i failed"; tail -40 build/kiso02.log; exit 1; }
done
if grep -q "Rerun to get" build/kiso02.log; then xelatex -interaction=nonstopmode -halt-on-error -output-directory=build -jobname=kiso02 main.tex > build/pass3.log 2>&1; fi
cp build/kiso02.pdf kiso02.pdf
LOG=build/kiso02.log
echo "errors:     $(grep -c '^!' $LOG || true)"
echo "overfull:   $(grep -c 'Overfull' $LOG || true)"
echo "underfull:  $(grep -c 'Underfull' $LOG || true)"
echo "undef refs: $(grep -c 'Reference.*undefined\|Citation.*undefined' $LOG || true)"
echo "multiply:   $(grep -c 'multiply defined' $LOG || true)"
echo "rerun:      $(grep -c 'Rerun to get' $LOG || true)"
echo "pages:      $(pdfinfo kiso02.pdf | awk '/^Pages/{print $2}')"
