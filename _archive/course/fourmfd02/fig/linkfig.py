"""絡み目の図を 3D 曲線から描き、同じデータで絡み数・ひねり数を計算する（図の点検用）。
曲線は制御点 (x,y,z) を通る滑らかな曲線。z は上下の情報だけに使う。"""
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
class Curve:
    def __init__(s,pts,closed=True,style="",name="",n=60,sharp=False,frame=None):
        P=np.array([(p+(0,))[:3] if len(p)==2 else p for p in map(tuple,pts)],float)
        s.closed=closed;s.style=style;s.name=name;s.frame=frame
        if closed: P=np.vstack([P,P[:1]])
        d=np.r_[0,np.cumsum(np.maximum(np.hypot(*np.diff(P[:,:2],axis=0).T)**.5,1e-6))]
        m=n*(len(P)-1); t=np.linspace(0,d[-1],m+1)
        if sharp:
            xy=np.stack([np.interp(t,d,P[:,k]) for k in range(2)],1)
        else:
            xy=CubicSpline(d,P[:,:2],bc_type='periodic' if closed else 'natural')(t)
        z=PchipInterpolator(d,P[:,2])(t)   # 上下は行き過ぎない補間
        s.P=np.c_[xy,z]; s.L=np.r_[0,np.cumsum(np.hypot(*np.diff(xy,axis=0).T))]
def crossings(cs):
    out=[]
    for i,a in enumerate(cs):
        A=a.P
        for j in range(i,len(cs)):
            B=cs[j].P
            p=A[:-1,:2];r=A[1:,:2]-p;q=B[:-1,:2];u=B[1:,:2]-q
            den=r[:,None,0]*u[None,:,1]-r[:,None,1]*u[None,:,0]
            w=q[None]-p[:,None]
            with np.errstate(all='ignore'):
                s=(w[...,0]*u[None,:,1]-w[...,1]*u[None,:,0])/den
                t=(w[...,0]*r[:,None,1]-w[...,1]*r[:,None,0])/den
            ok=(s>=0)&(s<1)&(t>=0)&(t<1)
            if i==j:
                n=len(p);I,J=np.indices(ok.shape);dd=abs(I-J)
                ok&=(J>I)&(dd>2)
                if a.closed: ok&=(dd<n-2)
            for x,y in zip(*np.nonzero(ok)):
                sx,ty=s[x,y],t[x,y]
                za=A[x,2]+sx*(A[x+1,2]-A[x,2]);zb=B[y,2]+ty*(B[y+1,2]-B[y,2])
                assert abs(za-zb)>1e-3,("高さが同じ",i,j,p[x])
                sg=int(np.sign(r[x,0]*u[y,1]-r[x,1]*u[y,0]))*(1 if za>zb else -1)
                out.append(dict(i=i,j=j,li=a.L[x]+sx*(a.L[x+1]-a.L[x]),lj=cs[j].L[y]+ty*(cs[j].L[y+1]-cs[j].L[y]),
                    over='i' if za>zb else 'j',sign=sg,pos=p[x]+sx*r[x]))
    return out
def matrix(cs):
    n=len(cs);M=np.zeros((n,n))
    for c in crossings(cs):
        if c['i']==c['j']: M[c['i'],c['i']]+=c['sign']
        else: M[c['i'],c['j']]+=c['sign']/2;M[c['j'],c['i']]+=c['sign']/2
    return M   # 対角はひねり数、ほかは絡み数（閉曲線のとき）
def tikz(cs,gap=0.11,step=0.05):
    X=crossings(cs);o=[]
    for i,c in enumerate(cs):
        if c.style is None: continue
        T=c.L[-1];cuts=[]
        for x in X:
            if x['i']==i and x['over']=='j': cuts.append(x['li'])
            if x['j']==i and x['over']=='i': cuts.append(x['lj'])
        cuts=sorted(cuts)
        if not cuts: segs=[(0,T)]
        elif c.closed:
            segs=[(cuts[k]+gap,(cuts[k+1] if k+1<len(cuts) else cuts[0]+T)-gap) for k in range(len(cuts))]
        else:
            e=[-gap]+cuts+[T+gap];segs=[(e[k]+gap,e[k+1]-gap) for k in range(len(e)-1)]
        for a,b in segs:
            if b<=a: continue
            s=np.linspace(a,b,max(2,int((b-a)/step)+1)); 
            if c.closed: s=np.mod(s,T) if (a!=0 or b!=T) else s
            x=np.interp(s,c.L,c.P[:,0]);y=np.interp(s,c.L,c.P[:,1])
            full=(not cuts) and c.closed
            o.append(r"\draw[%s] "%c.style+"--".join("(%.3f,%.3f)"%q for q in zip(x[:-1] if full else x,y))+("--cycle" if full else "")+";")
    return "\n".join(o)
def circle(x,y,r,z=0,ry=None,flip=False,**k):
    """z は数か、角度の関数"""
    ry=ry or r;T=np.linspace(0,2*np.pi,17)[:-1]*(-1 if flip else 1)
    return Curve([(x+r*np.cos(t),y+ry*np.sin(t),z(t) if callable(z) else z) for t in T],**k)
def alexander(c):
    """結び目の Alexander 多項式（±t^k の違いを除く）"""
    import sympy as sp
    X=crossings([c]);n=len(X);t=sp.symbols('t');T=c.L[-1]
    if n<2: return sp.Integer(1)
    und=sorted((x['li'] if x['over']=='j' else x['lj'],k) for k,x in enumerate(X))
    pos=[u for u,_ in und]
    arc=lambda s: sum(1 for u in pos if u<s)%n     # 弧の番号
    M=sp.zeros(n,n)
    for r,(u,k) in enumerate(und):
        x=X[k];ov=x['lj'] if x['over']=='j' else x['li']
        a,b,o=arc(u-1e-9),arc(u+1e-9),arc(ov)
        if x['sign']>0: M[r,o]+=1-t;M[r,a]+=t;M[r,b]+=-1
        else: M[r,o]+=1-t;M[r,b]+=t;M[r,a]+=-1
    d=sp.factor(M[:n-1,:n-1].det());return d
def pd(cs):
    """SnapPy に渡す PD コード"""
    X=crossings(cs);ps=[[] for _ in cs]
    for k,x in enumerate(X):
        ps[x['i']].append((x['li'],k,x['over']=='i'));ps[x['j']].append((x['lj'],k,x['over']=='j'))
    inn={};out={};lab=0
    for p in ps:
        p.sort();n=len(p)
        for m,(l,k,ov) in enumerate(p):
            inn[k,ov]=lab+m;out[k,ov]=lab+(m+1)%n
        lab+=n
    return [(inn[k,False],out[k,True],out[k,False],inn[k,True]) if x['sign']>0 else (inn[k,False],inn[k,True],out[k,False],out[k,True]) for k,x in enumerate(X)]
def manifold(cs):
    import warnings;warnings.filterwarnings("ignore")
    import snappy,spherogram
    return spherogram.Link(pd(cs)).exterior()
