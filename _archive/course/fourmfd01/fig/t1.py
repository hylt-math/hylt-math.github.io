from linkfig import *
import numpy as np
def trefoil(sg=1,R=1.0,r=.42,n=24,**k):
    T=np.linspace(0,2*np.pi,n+1)[:-1]
    return Curve([((R+r*np.cos(3*t))*np.cos(2*t),(R+r*np.cos(3*t))*np.sin(2*t),-sg*np.sin(3*t)) for t in T],**k)
for s in (1,-1):
    c=trefoil(s);print(s,matrix([c]),alexander(c))
