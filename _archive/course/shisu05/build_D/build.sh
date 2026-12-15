#!/bin/sh
cd /home/claude/hylt-math.github.io/_archive/course/shisu05/
for i in 1 2 3; do xelatex -interaction=nonstopmode -halt-on-error -output-directory=build_D main_D.tex > build_D/run$i.log 2>&1; done
grep -c '^!' build_D/main_D.log; grep -c 'Overfull' build_D/main_D.log; grep -c 'undefined' build_D/main_D.log
grep -E '^!|Overfull|undefined' build_D/main_D.log | head -30
grep -o 'Output written.*' build_D/main_D.log
