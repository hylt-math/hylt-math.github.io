import sys; sys.path.insert(0,'.')
import numpy as np, math, itertools, sympy as sp
from hyp import *
ok=lambda n,c:print(('OK ' if c else 'NG '),n)
def surface(p,q2,q3,N,pairs,Rtype):
    # triangle (p at center, 2, 3) : polygon N sides; find orientation where polygon edge lies on mirrors
    T=triangle(p,2,3); P,Q,R=map(complex,T)
    cen=act(trans(0),0); 
    # barycenter-ish interior point
    c0=(P+Q+R)/3
    rf=[refl(P,Q),refl(P,R),refl(Q,R)]
    # polygon vertices: regular N-gon with given angle
    al,ang=Rtype; rv=rad(math.acosh(1/math.tan(math.pi/N)/math.tan(al/2))); V=[rv*np.exp(1j*(ang+2*np.pi*k/N)) for k in range(N)]
    mid=[act(trans(0),0)]*N
    S=[refl(V[i],V[(i+1)%N]) for i in range(N)]
    th=[ang+2*np.pi*(k+.5)/N for k in range(N)]
    def outside(i,z):
        M=trans(-V[i]);w=act(M,V[(i+1)%N]);e=w/abs(w);o=act(M,0);return (act(M,z)*np.conj(e)).imag*(o*np.conj(e)).imag<-1e-12
    pr={}
    for i,j in pairs: pr[i]=j;pr[j]=i
    def reduce(z):
        for _ in range(20):
            for i in range(N):
                if outside(i,z):
                    w=S[i](z); w=np.exp(2j*th[i])*np.conj(w); w=w*np.exp(1j*(th[pr[i]]-th[i])); z=w;break
            else: return z
        raise Exception
    # BFS in the plane with words: represent tile by transformation (conj flag,matrix) ; simpler: store the three vertices & center
    start=(c0,P,Q,R); tiles=[start];idx={};key=lambda z:(round(z.real,5),round(z.imag,5))
    def find(z):
        for d in itertools.product((0,1e-5,-1e-5),repeat=2):
            k=key(z+d[0]+1j*d[1])
            if k in idx:return idx[k]
        return None
    idx[key(c0)]=0;adj=[];k=0
    def move(t,z2,reflf):
        # apply reflection, then reduce center keeping track of all
        pts=[complex(reflf(z)) for z in t]
        for _ in range(20):
            for i in range(N):
                if outside(i,pts[0]):
                    pts=[np.exp(1j*(th[pr[i]]-th[i]))*np.exp(2j*th[i])*np.conj(S[i](z)) for z in pts];break
            else: break
        return tuple(pts)
    while k<len(tiles):
        t=tiles[k];row=[]
        for a,b in((1,2),(1,3),(2,3)):
            n=move(t,None,refl(t[a],t[b])); f=find(n[0])
            if f is None: f=len(tiles);idx[key(n[0])]=f;tiles.append(n)
            row.append(f)
        adj.append(row);k+=1
        if k>2000: raise Exception
    n=len(tiles)
    assert all(adj[adj[i][s]][s]==i for i in range(n) for s in range(3))
    # parity
    par=[None]*n;par[0]=0;st=[0]
    while st:
        i=st.pop()
        for j in adj[i]:
            if par[j] is None: par[j]=1-par[i];st.append(j)
            assert par[j]!=par[i]
    cnt=[0,0]
    for k in range(n):
        m=[None]*n;m[0]=k;st=[0];good=True
        while st and good:
            i=st.pop()
            for s in range(3):
                j,w=adj[i][s],adj[m[i]][s]
                if m[j] is None:m[j]=w;st.append(j)
                elif m[j]!=w: good=False;break
        if good: cnt[par[k]]+=1
    # Euler number
    def orb(a,b):
        seen=set();c=0
        for i in range(n):
            if i in seen: continue
            c+=1;st=[i]
            while st:
                u=st.pop()
                if u in seen: continue
                seen.add(u);st+=[adj[u][a],adj[u][b]]
        return c
    chi=orb(0,1)+orb(0,2)+orb(1,2)-3*n//2+n
    return n,cnt,chi
print('   Bolza',surface(8,2,3,8,[(i,i+4) for i in range(4)],(np.pi/4,np.pi/8)))
import re
src=open('fig/g4.py').read(); print(re.search(r"def klein\(\):.*?f\.save",src,re.S).group(0)[:900])
# klein angle from src
T=triangle(7,2,3)
for al in(2*np.pi/7,):
    for ang in (np.pi/7,):
        try: print('   Klein ang',ang,surface(7,2,3,14,[(2*i+1,(2*i+6)%14) for i in range(7)],(al,ang)))
        except Exception as e: print('   fail',ang,type(e))
# Bolza systole
r=math.acosh(1+math.sqrt(2)); G=[rot(a)@trans(rad(2*r))@rot(-a) for a in np.arange(8)*np.pi/4]
best=9;cur=[np.eye(2)]
L=set();allw=[np.eye(2,dtype=complex)];seen={(0,0)}
for d in range(4):
    nw=[]
    for M in (cur if d else allw):
        for g in G:
            X=M@g;k=tuple(np.round([X[0,0].real,X[0,0].imag,X[0,1].real,X[0,1].imag],4)+0.);k2=tuple(-np.array(k)+0.)
            if k in seen or k2 in seen: continue
            seen.add(k);nw.append(X);t=abs(np.trace(X).real)
            if t>2+1e-6: L.add(round(2*math.acosh(t/2),5))
    cur=nw
print('   Bolza 長さ',sorted(L)[:4],2*math.acosh(1+math.sqrt(2)))
