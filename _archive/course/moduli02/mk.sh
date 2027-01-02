#!/bin/bash
# bash mk.sh g1 name ... : 図を並列に作り、組んで ft/all.png に並べる
cd /home/user/w/moduli02/fig; export PYTHONPATH=/home/user/w/moduli02; export OMP_NUM_THREADS=1
g=$1; shift; printf '%s\n' "$@" | xargs -P4 -I{} python3 $g.py {} 2>&1 | grep -v "^$" | tail -25
cd ..; bash figtest.sh "$@"
