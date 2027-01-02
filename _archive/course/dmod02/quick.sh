#!/bin/bash
cd "$(dirname "$0")"; xelatex -interaction=nonstopmode -output-directory=build -jobname=dmod02 main.tex > build/q.log 2>&1; cp build/dmod02.pdf dmod02.pdf; pdfinfo dmod02.pdf | grep Pages
grep -A6 "^!" build/dmod02.log | head -30; grep "Overfull\|^LaTeX Warning: Ref\|multiply" build/dmod02.log
