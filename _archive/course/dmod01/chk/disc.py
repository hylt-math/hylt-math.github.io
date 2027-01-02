# 円板の上の偏屈層のモデル：データ (E,F,u,v) と、組合せ的な層のモデルの照合
# 層のモデル: S^1 の胞体分割と中心 0 からなる有限半順序集合 P の上の層（面の半順序）で Hom を別に計算する
import numpy as np, itertools, random
from numpy.linalg import matrix_rank as rk
def rank(M): return 0 if 0 in M.shape else int(rk(M,tol=1e-9))
def null(M):
    if M.shape[1]==0: return np.zeros((0,0))
    if M.shape[0]==0: return np.eye(M.shape[1])
    u,s,vt=np.linalg.svd(M); r=int((s>1e-9).sum()); return vt[r:].T
# --- quiver 側 ---
def himo(word):  # 上から下  'efe'
    e=[i for i,c in enumerate(word) if c=='e']; f=[i for i,c in enumerate(word) if c=='f']
    u=np.zeros((len(f),len(e)));v=np.zeros((len(e),len(f)))
    for i in range(len(word)-1):
        if word[i]=='e': u[f.index(i+1),e.index(i)]=1
        else: v[e.index(i+1),f.index(i)]=1
    return u,v
def homQ(A,B):
    (u,v),(U,V)=A,B; e,f=u.shape[1],u.shape[0];E,F=U.shape[1],U.shape[0]
    # a:E->E', b:F->F';  U a = b u, V b = a v ; vec 行優先
    n=E*e+F*f; R=[]
    if F*e: R.append(np.hstack([np.kron(U,np.eye(e)),-np.kron(np.eye(F),u.T)]))
    if E*f: R.append(np.hstack([-np.kron(np.eye(E),v.T),np.kron(V,np.eye(f))]))
    M=np.vstack(R) if R else np.zeros((0,n)); 
    h0=n-rank(M) if n else 0
    return h0
# --- 層の側：可構成複体 K を、有限半順序集合 {0<e_i, v_i} の層の複体で ---
# 円板 = 0 と、扇形 n 枚、半直線 n 本。層: 0 -> 半直線 -> 扇形（開いた星への制限）
N=3
cells=[('0',)]+[('r',i) for i in range(N)]+[('s',i) for i in range(N)]
idx={c:k for k,c in enumerate(cells)}
def leq(a,b):
    if a==b: return True
    if a[0]=='0': return True
    return a[0]=='r' and b[0]=='s' and b[1] in (a[1],(a[1]-1)%N)
chains=[[ (c,) for c in cells]]
chains.append([(a,b) for a in cells for b in cells if a!=b and leq(a,b)])
chains.append([(a,b,c) for a,b in chains[1] for c in cells if b!=c and leq(b,c)])
def sheafcomplex(u,v):
    """K=[calE->calF]（次数 -1,0）。切れ目 S は半直線 r_0。扇形 s_i は r_i と r_{i+1} の間。
    calE: 0 で E, r_0 で E+E (a=上,b=下), ほか E。calF: 0 で F, r_0 で E。"""
    e,f=u.shape[1],u.shape[0];T=np.eye(e)+v@u if f else np.eye(e);I=np.eye(e)
    dE={c:e for c in cells};dE[('r',0)]=2*e
    dF={c:0 for c in cells};dF[('0',)]=f;dF[('r',0)]=e
    def rE(a,b):
        if a==b: return np.eye(dE[a])
        if a[0]=='0': return np.vstack([I,I]) if b==('r',0) else I
        if a==('r',0): return np.hstack([I,0*I]) if b==('s',0) else np.hstack([0*I,I])
        return I
    def rF(a,b):
        if a==b: return np.eye(dF[a])
        if a[0]=='0' and b==('r',0): return v.reshape(e,f)
        return np.zeros((dF[b],dF[a]))
    D={c:np.zeros((dF[c],dE[c])) for c in cells}
    D[('0',)]=u; D[('r',0)]=np.hstack([-I,T])
    for a,b in chains[1]: assert np.allclose(rF(a,b)@D[a],D[b]@rE(a,b)),(a,b)
    return dict(dims={-1:dE,0:dF},res={-1:rE,0:rF},d={-1:D})
def extdims(K,L):
    """Ext^n(K,L) を棒複体（半順序集合の鎖）で計算"""
    degs=[-1,0]
    # C^{p,i,j}: 鎖 x0<=..<=xp について Hom(K^i(x0),L^j(xp)), 全次数 n=p+j-i
    blocks={}
    for p in range(3):
        for i in degs:
            for j in degs:
                n=p+j-i
                for ch in chains[p]:
                    a,b=K['dims'][i][ch[0]],L['dims'][j][ch[-1]]
                    if a*b: blocks.setdefault(n,{})[(p,i,j,ch)]=(b,a)
    off={};tot={}
    for n,B in blocks.items():
        o=0;off[n]={}
        for k,(b,a) in B.items(): off[n][k]=o;o+=a*b
        tot[n]=o
    def dmat(n):
        M=np.zeros((tot.get(n+1,0),tot.get(n,0)))
        if 0 in M.shape: return M
        for (p,i,j,ch),(b,a) in blocks[n].items():
            o=off[n][(p,i,j,ch)]
            def put(key,A,Bm,s): # phi -> s*A phi Bm
                if key in off[n+1]:
                    q=off[n+1][key];M[q:q+A.shape[0]*Bm.shape[1],o:o+a*b]+=s*np.kron(A,Bm.T)
            if p<2:
                for c2 in chains[p+1]:
                    for t in range(p+2):
                        if c2[:t]+c2[t+1:]==ch:
                            s=(-1)**t
                            if t==0: put((p+1,i,j,c2),np.eye(b),K['res'][i](c2[0],c2[1]),s)
                            elif t==p+1: put((p+1,i,j,c2),L['res'][j](c2[-2],c2[-1]),np.eye(a),s)
                            else: put((p+1,i,j,c2),np.eye(b),np.eye(a),s)
            s=(-1)**p
            if j==-1: put((p,i,0,ch),L['d'][-1][ch[-1]],np.eye(a),s)
            if i==0: put((p,-1,j,ch),np.eye(b),K['d'][-1][ch[0]],-s*(-1)**(j-i))
        return M
    out={}
    for n in range(-1,3):
        a,b=dmat(n-1),dmat(n)
        assert 0 in a.shape or 0 in b.shape or np.allclose(b@a,0),n
        out[n]=tot.get(n,0)-rank(a)-rank(b)
    return out
if __name__=='__main__':
    names={'f':'C0','e':'C_D[1]','ef':'j!','fe':'Rj*','fef':'Xi'}
    W=list(names); S={w:sheafcomplex(*himo(w)) for w in W}
    print('Hom(A,B): 図式 / 層'); ok=True
    for a in W:
        row=[]
        for b in W:
            h=homQ(himo(a),himo(b)); x=extdims(S[a],S[b]); ok&=(h==x[0] and x[-1]==0); row.append((h,x[0],x[1],x[2]))
        print(names[a].ljust(7),row)
    for w in ['efe','efef','fefe','fefef']: S[w]=sheafcomplex(*himo(w))
    for a in S:
        for b in S: 
            x=extdims(S[a],S[b]); ok&=(x[0]==homQ(himo(a),himo(b)) and x[-1]==0)
    # ランダムなデータ（T 可逆）
    rng=np.random.default_rng(0)
    for _ in range(12):
        D=[]
        for k in range(2):
            e,f=rng.integers(0,3,2);D.append((rng.integers(-1,2,(f,e)).astype(float),rng.integers(-1,2,(e,f)).astype(float)))
        if any(abs(np.linalg.det(np.eye(u.shape[1])+v@u))<1e-9 for u,v in D): continue
        x=extdims(sheafcomplex(*D[0]),sheafcomplex(*D[1])); ok&=(x[0]==homQ(*D) and x[-1]==0)
    print('全部一致' if ok else '不一致')
    # 茎と余茎
    def stalks(u,v):
        e,f=u.shape[1],u.shape[0]; return (e-rank(u),f-rank(u)),(f-rank(v),e-rank(v))
    for w in ['f','e','ef','fe','fef','efe']: print(w,'茎(-1,0),余茎(0,1)=',stalks(*himo(w)))
