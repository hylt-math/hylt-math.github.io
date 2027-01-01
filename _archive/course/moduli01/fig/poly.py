import numpy as np, itertools
def verts(H):
    """H: list of (a,b) with a.x<=b"""
    A=np.array([h[0] for h in H],float);b=np.array([h[1] for h in H],float);V=[]
    for c in itertools.combinations(range(len(H)),A.shape[1]):
        M=A[list(c)]
        if abs(np.linalg.det(M))<1e-9: continue
        x=np.linalg.solve(M,b[list(c)])
        if (A@x<=b+1e-9).all() and not any(np.allclose(x,v) for v in V): V.append(x)
    return np.array(V)
def face(V,a,b):
    F=[v for v in V if abs(np.dot(a,v)-b)<1e-7]
    if len(F)<3: return None
    F=np.array(F);c=F.mean(0);n=np.array(a,float)/np.linalg.norm(a);e=F[0]-c;e/=np.linalg.norm(e);g=np.cross(n,e)
    return F[np.argsort([np.arctan2((f-c)@g,(f-c)@e) for f in F])]
def draw(out,s,H,fill='quo!10',st='quol',hid='densely dashed,opacity=.45',off=(0,0),fillop=.6,skip=(),vst='circle,fill=bad,inner sep=1.3pt'):
    """凸多面体を線で描く（s: Scene、投影に使う）。skip: 面を描かない番号"""
    V=verts(H);E={};P=lambda p:s.proj(p)[0]+np.array(off)
    for i,(a,b) in enumerate(H):
        F=face(V,a,b)
        if F is None: continue
        vis=np.dot(a,s.d)>0
        if vis and fill and i not in skip: out.append(r'\fill[%s,fill opacity=%.2f] '%(fill,fillop)+'--'.join('(%.3f,%.3f)'%tuple(P(v)) for v in F)+'--cycle;')
        for k in range(len(F)):
            key=tuple(sorted((tuple(np.round(F[k],6)),tuple(np.round(F[(k+1)%len(F)],6)))))
            E.setdefault(key,[]).append((i,vis))
    for (p,q),l in E.items():
        if any(i in skip for i,_ in l) and len(skip): 
            if all(i in skip for i,_ in l): continue
        v=any(x for _,x in l)
        out.append(r'\draw[%s%s] (%.3f,%.3f)--(%.3f,%.3f);'%(st,'' if v else ','+hid,*P(p),*P(q)))
    if vst:
        for v in V: out.append(r'\node[%s] at (%.3f,%.3f){};'%(vst,*P(v)))
    return V
def cut(H,a,b):
    """多面体と平面 a.x=b の切り口（頂点を順に並べたもの）"""
    V=verts(list(H)+[(a,b)]+[(-np.array(a,float),-b)]) if False else None
    A=[h for h in H];a=np.array(a,float)
    W=[];
    for c in itertools.combinations(range(len(A)),len(a)-1):
        M=np.array([A[i][0] for i in c]+[a],float);r=np.array([A[i][1] for i in c]+[b],float)
        if abs(np.linalg.det(M))<1e-9: continue
        x=np.linalg.solve(M,r)
        if all(np.dot(h[0],x)<=h[1]+1e-9 for h in A) and not any(np.allclose(x,w) for w in W): W.append(x)
    W=np.array(W);c=W.mean(0);n=a/np.linalg.norm(a)
    if len(W)<3: return W
    e=W[0]-c;e/=np.linalg.norm(e);g=np.cross(n,e);return W[np.argsort([np.arctan2((f-c)@g,(f-c)@e) for f in W])]
