# CP^1 の上の 5 つ（図9）と問22 のコホモロジー、ほかの表の照合
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
import numpy as np, disc
from disc import himo, rank
N=3
cells=[('0',),('inf',)]+[('r',i) for i in range(N)]+[('s',i) for i in range(N)]
def leq(a,b):
    if a==b: return True
    if a[0] in('0','inf'): return b[0] in 'rs'
    return a[0]=='r' and b[0]=='s' and b[1] in (a[1],(a[1]-1)%N)
def coh(u0,v0,ui,vi):
    """ 0 のデータ (u0,v0)、無限遠のデータ (ui,vi)：切れ目 r_0 は 0 から無限遠まで。無限遠では上下の岸が入れかわる """
    e=u0.shape[1];I=np.eye(e);f0=u0.shape[0];fi=ui.shape[0]
    T=I+v0@u0; Ti=I+vi@ui; assert np.allclose(T@Ti,I)
    dE={c:e for c in cells};dE[('r',0)]=2*e
    dF={c:0 for c in cells};dF[('0',)]=f0;dF[('inf',)]=fi;dF[('r',0)]=e
    def rE(a,b):
        if a[0] in('0','inf'): return np.vstack([I,I]) if b==('r',0) else I
        if a==('r',0): return np.hstack([I,0*I]) if b==('s',0) else np.hstack([0*I,I])
        return I
    # r_0 の上の F=E は (a,b)->Tb-a。無限遠からは (b,a)->Ti a-b = -Ti(Tb-a) なので同一視に -T を掛ける
    def rF(a,b):
        if b==('r',0): return v0 if a[0]=='0' else -T@vi
        return np.zeros((0,dF[a]))
    D={c:np.zeros((dF[c],dE[c])) for c in cells};D[('0',)]=u0;D[('inf',)]=ui;D[('r',0)]=np.hstack([-I,T])
    ch=[[(c,) for c in cells],[(a,b) for a in cells for b in cells if a!=b and leq(a,b)]]
    ch.append([(a,b,c) for a,b in ch[1] for c in cells if b!=c and leq(b,c)])
    dims=[dE,dF];res=[rE,rF]
    off={};tot={}
    for p in range(3):
        for j in (0,1):
            for c in ch[p]:
                n=p+j;off[(p,j,c)]=tot.get(n,0);tot[n]=tot.get(n,0)+dims[j][c[-1]]
    def d(n):
        M=np.zeros((tot.get(n+1,0),tot.get(n,0)))
        for p in range(3):
            j=n-p
            if j not in(0,1):continue
            for c in ch[p]:
                m=dims[j][c[-1]];o=off[(p,j,c)]
                if not m: continue
                if j==0 and dF[c[-1]]:
                    q=off[(p,1,c)];M[q:q+dF[c[-1]],o:o+m]+=(-1)**p*D[c[-1]]
                if p<2:
                    for c2 in ch[p+1]:
                        for t in range(p+2):
                            if c2[:t]+c2[t+1:]==c and dims[j][c2[-1]]:
                                A=res[j](c2[-2],c2[-1]) if t==p+1 else np.eye(m)
                                q=off[(p+1,j,c2)];M[q:q+A.shape[0],o:o+m]+=(-1)**t*A
        return M
    for a,b in ch[1]:
        if dF[b]: assert np.allclose(rF(a,b)@D[a],D[b]@rE(a,b)),(a,b)
    out=[]
    for n in range(0,4):
        b=d(n);a=d(n-1) if n else np.zeros((tot[0],0))
        if n and a.size and b.size: assert np.allclose(b@a,0)
        out.append(tot.get(n,0)-rank(a)-rank(b))
    return out # 次数 -1,0,1,2
z=lambda a,b:np.zeros((a,b))
print('CP1 の 5 つ (H^-1,H^0,H^1):')
exp={'f':[0,1,0],'e':[1,0,1],'ef':[0,0,1],'fe':[1,0,0],'fef':[0,0,0]}
for w in exp:
    u,v=himo(w);e=u.shape[1];r=coh(u,v,z(0,e),z(e,0));print(w,r);assert r[:3]==exp[w] and r[3]==0
o=np.ones((1,1));n=0*o
r=coh(o,n,n,o);print('問22(c)',r);assert r==[0,0,0,0]
lam=2.5;r=coh((lam-1)*o,o,(1/lam-1)*o,o);print('問22(b) λ≠1',r);assert r==[0,0,0,0]
r=coh(o,n,o,n);print('両方 j_!:',r,'= H_c(C^*)[1] = (0,1,1)');assert r==[0,1,1,0]
# z^m, m=3
can=np.array([[-1,1,0],[0,-1,1]]);var=np.array([[1,0],[0,1],[-1,-1]]);T=np.array([[0,1,0],[0,0,1],[1,0,0]])
assert (var@can==T-np.eye(3)).all();print('T on phi: eig',np.round(np.linalg.eigvals(np.eye(2)+can@var),3))
# カスプ: x^2 と y^3 の消滅輪体のテンソル積（Thom-Sebastiani）で固有値を別計算
import cmath;ev=[-1*cmath.exp(2j*cmath.pi*k/3) for k in(1,2)];z6=cmath.exp(1j*cmath.pi/3)
print('cusp eig',np.round(ev,3),'期待',np.round([z6.conjugate(),z6],3))
# 問13: H^1(CP1,j_*L) = r(m-2)-sum dim Ker(T_i-1) を群コホモロジーの放物部分で照合
rng=np.random.default_rng(1)
for m,r in [(3,2),(4,2),(4,3),(5,2)]:
    Ts=[]
    for i in range(m-1):
        A=rng.normal(size=(r,r));J=np.eye(r);J[0,1]=1 if i%2 else 0
        if not i%2: J[0,0]=rng.normal()+3
        Ts.append(A@J@np.linalg.inv(A))
    P=np.eye(r)
    for t in Ts:P=P@t
    Ts.append(np.linalg.inv(P))
    I=np.eye(r)
    # 1-cocycle c: 自由群 m-1 生成元、c(g_i)∈Im(T_i-1)、c(g1..gm)=0
    # 変数 c_i=(T_i-1)x_i : x in C^{rm}; 条件 sum T1..T_{i-1}(T_i-1)x_i=0
    row=[];P=I.copy()
    for t in Ts: row.append(P@(t-I));P=P@t
    R=np.hstack(row);B=np.zeros((r*m,r*m))
    for i,t in enumerate(Ts):B[r*i:r*i+r,r*i:r*i+r]=t-I
    # dim Z = dim{x}/ker(B) 
    dimZ=(r*m-rank(R))-(r*m-rank(B)); dimB=rank(np.vstack([t-I for t in Ts]))
    f=r*(m-2)-sum(r-rank(t-I) for t in Ts); print('m,r',m,r,'H1 parabolic',dimZ-dimB,'公式',f);assert dimZ-dimB==f
print('OK')
