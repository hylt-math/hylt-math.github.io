# 曲線のまわりの管として曲面を作り（marching cubes）、三角形を z バッファで描く
import numpy as np, numba as nb
from skimage.measure import marching_cubes
from scipy.spatial import cKDTree
import scipy.sparse as sp, scipy.sparse.linalg as spl
from r3d import *
def tubes(curves,k=14.,h=.03,pad=.55,bounds=None,extra=None):
    """curves=[(P(n,3), r(n))]。距離のなめらかな最小値で管をつなぐ。返り値 V,F,N"""
    P=np.vstack([c[0] for c in curves]); 
    lo=P.min(0)-pad;hi=P.max(0)+pad
    if bounds: lo,hi=map(np.array,bounds)
    ax=[np.arange(lo[i],hi[i]+h,h) for i in range(3)]
    G=np.stack(np.meshgrid(*ax,indexing='ij'),-1);sh=G.shape[:3];G=G.reshape(-1,3)
    S=np.zeros(len(G))
    for p,r in curves:
        r=np.broadcast_to(r,(len(p),)); t=cKDTree(p)
        d,i=t.query(G,k=3); v=(d-r[i]).min(1); S+=np.exp(-k*np.clip(v,-3,3))
    f=-np.log(S)/k
    if extra is not None: f=extra(G,f)
    f=f.reshape(sh)
    V,F,N,_=marching_cubes(f,0.,spacing=(h,h,h)); V=V+lo
    F=F[:,::-1]
    return clean(V,F)
def clean(V,F,it=6):
    # 小さい成分を落とし、ならす
    n=len(V);E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]);A=sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)).tocsr();A=((A+A.T)>0).astype(float)
    nc,lab=sp.csgraph.connected_components(A);
    if nc>1:
        cnt=np.bincount(lab);keep=(cnt>.05*cnt.max())[lab];idx=-np.ones(n,int);idx[keep]=np.arange(keep.sum());V=V[keep];F=idx[F];F=F[(F>=0).all(1)];A=A[keep][:,keep]
    D=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    for _ in range(it): V=V+.5*(D@V-V);V=V-.52*(D@V-V)
    return V,F
def normals(V,F):
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]];n=np.cross(b-a,c-a);N=np.zeros_like(V)
    for i in range(3): np.add.at(N,F[:,i],n)
    N/=np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-15)
    return N
def genus(V,F): return 1-(len(V)-3*len(F)//2+len(F))//2
@nb.njit(cache=True)
def _rast(q,z,N,C,F,W,H,maxl,sc):
    zb=np.full((maxl,H*W),-1e18);nr=np.zeros((maxl,H*W,3),np.float32);cr=np.zeros((maxl,H*W,3),np.float32)
    for t in range(len(F)):
        a,b,c=F[t];x0,y0=q[a];x1,y1=q[b];x2,y2=q[c];D=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if D==0: continue
        for y in range(max(0,int(np.floor(min(y0,y1,y2)))),min(H-1,int(np.ceil(max(y0,y1,y2))))+1):
            for x in range(max(0,int(np.floor(min(x0,x1,x2)))),min(W-1,int(np.ceil(max(x0,x1,x2))))+1):
                px=x+.5;py=y+.5
                w1=((px-x0)*(y2-y0)-(x2-x0)*(py-y0))/D;w2=((x1-x0)*(py-y0)-(px-x0)*(y1-y0))/D;w0=1-w1-w2
                if w0<-1e-9 or w1<-1e-9 or w2<-1e-9: continue
                zz=w0*z[a]+w1*z[b]+w2*z[c];k=y*W+x
                for l in range(maxl):
                    if zz>zb[l,k]+1e-7:
                        for m in range(maxl-1,l,-1):
                            zb[m,k]=zb[m-1,k];nr[m,k]=nr[m-1,k];cr[m,k]=cr[m-1,k]
                        zb[l,k]=zz
                        for j in range(3): nr[l,k,j]=w0*N[a,j]+w1*N[b,j]+w2*N[c,j];cr[l,k,j]=w0*C[a,j]+w1*C[b,j]+w2*C[c,j]
                        break
                    if abs(zz-zb[l,k])<=1e-7: break
    return zb,nr,cr
def mesh(s,V,F,col=SKY,alpha=1.,amb=.42,spec=.2,occl=True,layers=None,colf=None):
    """col: 色名 または 頂点ごとの色 (n,3)。colf(P)->rgb は画素ごと"""
    N=normals(V,F);q,z=s.proj(V);px=np.stack([(q[:,0]+s.w/2)*s.ppc,(s.h/2-q[:,1])*s.ppc],-1)
    C=np.broadcast_to(rgb(col),V.shape).copy() if isinstance(col,str) else np.asarray(col,float)
    if layers is None: layers=1 if alpha==1 else 4
    CC=V if colf is not None else C
    zb,nr,cr=_rast(px,z,N,CC.astype(float),F.astype(np.int64),s.W,s.H,layers,1.)
    for l in range(layers):
        ok=np.flatnonzero(zb[l]>-1e17)
        if len(ok)==0: continue
        n=nr[l,ok].astype(float);n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-9);fd=n@s.d;n=n*np.where(fd<0,-1.,1.)[:,None]
        base=cr[l,ok].astype(float)
        if colf is not None: base=colf(base)
        hv=s.L+s.d;hv/=np.linalg.norm(hv);sh=amb+(1-amb)*np.clip(n@s.L,0,1);K=np.clip(base*sh[:,None]+spec*(np.clip(n@hv,0,1)**40)[:,None],0,1)
        s.layers.append((ok,zb[l,ok],K,np.full(len(ok),alpha)))
        if occl and l==0: s.zb=np.maximum(s.zb,zb[l])
Scene.mesh=mesh
def cut(V,F,keep):
    """頂点の条件 keep で三角形を残す"""
    k=keep(V);F=F[k[F].all(1)];u=np.unique(F);m=-np.ones(len(V),int);m[u]=np.arange(len(u));return V[u],m[F]
def circle(c,R,n=(0,0,1),N=240,a0=0,a1=2*np.pi):
    n=np.array(n,float);n/=np.linalg.norm(n);a=np.array([1.,0,0]) if abs(n[0])<.9 else np.array([0,1.,0]);u=np.cross(n,a);u/=np.linalg.norm(u);v=np.cross(n,u);t=np.linspace(a0,a1,N);return np.array(c)+R*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v)
def sect(V,F,f,loop=True):
    """曲面と {f=0} の切り口。曲線の list を返す"""
    val=f(V);val=np.where(val==0,1e-12,val);s=val>0;seg=[]
    key={};pts=[]
    def pt(a,b):
        k=(min(a,b),max(a,b))
        if k not in key: t=val[a]/(val[a]-val[b]);key[k]=len(pts);pts.append(V[a]+t*(V[b]-V[a]))
        return key[k]
    for t in np.flatnonzero((s[F].sum(1)%3)!=0):
        f_=F[t];e=[]
        for i in range(3):
            a,b=f_[i],f_[(i+1)%3]
            if s[a]!=s[b]: e.append(pt(a,b))
        seg.append(e)
    adj={}
    for a,b in seg: adj.setdefault(a,[]).append(b);adj.setdefault(b,[]).append(a)
    out=[];seen=set()
    st=[v for v in adj if len(adj[v])==1]+list(adj)
    for v in st:
        if v in seen: continue
        c=[v];seen.add(v)
        while True:
            nx=[w for w in adj[c[-1]] if w not in seen]
            if not nx: break
            c.append(nx[0]);seen.add(nx[0])
        if len(c)>2 and c[0] in adj[c[-1]]: c.append(c[0])
        P=np.array([pts[i] for i in c])
        if len(P)>12:# ならす
            cl=c[0]==c[-1]
            for _ in range(8):
                Q=P.copy();Q[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:]
                if cl: Q[0]=Q[-1]=.25*P[-2]+.5*P[0]+.25*P[1]
                P=Q
        out.append(P)
    return sorted(out,key=len,reverse=True)
def cotan(V,F):
    n=len(V);I=[];J=[];W=[];A=np.zeros(n)
    for i in range(3):
        a,b,c=F[:,i],F[:,(i+1)%3],F[:,(i+2)%3];u=V[b]-V[a];v=V[c]-V[a];cr=np.linalg.norm(np.cross(u,v),axis=1);ct=(u*v).sum(1)/np.maximum(cr,1e-14)
        I+=[b,c,b,c];J+=[c,b,b,c];W+=[-ct/2,-ct/2,ct/2,ct/2];np.add.at(A,a,cr/6)
    return sp.coo_matrix((np.concatenate(W),(np.concatenate(I),np.concatenate(J))),(n,n)).tocsr(),A
def gaussK(V,F):
    ang=np.zeros(len(V))
    for i in range(3):
        a,b,c=F[:,i],F[:,(i+1)%3],F[:,(i+2)%3];u=V[b]-V[a];v=V[c]-V[a];np.add.at(ang,a,np.arctan2(np.linalg.norm(np.cross(u,v),axis=1),(u*v).sum(1)))
    return 2*np.pi-ang   # 角度の不足（K dA の積分）
def uniformize(V,F,it=60):
    """Δu + K0 + e^{2u}=0 を有限要素で解く（K=-1）。返り値 u"""
    L,A=cotan(V,F);KA=gaussK(V,F);u=np.zeros(len(V))+.5*np.log(-KA.sum()/A.sum())
    for i in range(it):
        r=L@u+KA+A*np.exp(2*u);H=L+sp.diags(2*A*np.exp(2*u));d=spl.spsolve(H.tocsc(),-r);st=min(1,1.5/np.abs(d).max());u+=st*d
        if np.abs(d).max()<1e-9: break
    return u
