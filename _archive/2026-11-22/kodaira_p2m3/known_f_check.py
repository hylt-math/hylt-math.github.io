"""m=3 で拡張があると分かっている F に、multistart.py と同じ計算を、Fermat 型と同じ初期値で使う（2026-12-30）。
conictan = 円錐曲線とその接線 y^2 z - 2 x z^2、3conc = 1 点で交わる 3 直線 xy(x+y)。どちらも教材「非可換幾何 第4巻」命題 7.4 で拡張がある。
usage: known_f_check.py name start [start ...]   （start = 0..4。1 本 2〜6 分）"""
import sys,time,numpy as np
from pkcore import Setup
from lm import solve
FS={'conictan':{(0,2,1):1,(1,0,2):-2},'3conc':{(2,1,0):1,(1,2,0):1}}
name=sys.argv[1]; S=Setup(3,FS[name]); j0=np.linalg.norm(S.resid(S.B0)[:,S.keep])
print("F=",name,"m= 3 nunk",S.nunk,"|J0|=%.4f"%j0,flush=True)
for s in map(int,sys.argv[2:]):
    rng=np.random.default_rng(100+s); sc=10**rng.uniform(-1.5,1.7); e0=rng.normal(size=S.nunk)*sc
    t=time.time(); e,nr=solve(S,e0,iters=80,verbose=False,tol=1e-12)
    print(f"start {s} scale {sc:.2f}: final |r|={nr:.6e} |r|/|J0|={nr/j0:.4f} |e|={np.linalg.norm(e):.3f} ({time.time()-t:.0f}s)",flush=True)
