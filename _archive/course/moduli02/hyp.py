# 双曲平面の道具（円板模型の点は複素数、等長変換は SU(1,1) の行列、上半平面との行き来）
import numpy as np
def D2H(w): return 1j*(1+w)/(1-w)
def H2D(z): return (z-1j)/(z+1j)
def act(M,z): return (M[0,0]*z+M[0,1])/(M[1,0]*z+M[1,1])
C_=np.array([[1,-1j],[1,1j]])
def conj(M): # PSL2R -> SU(1,1)
    return C_@M@np.linalg.inv(C_)
def rot(t): return np.array([[np.exp(1j*t/2),0],[0,np.exp(-1j*t/2)]])
def trans(a): # 0 を a に
    return np.array([[1,a],[np.conj(a),1]])/np.sqrt(1-abs(a)**2)
def dist(z,w): return 2*np.arctanh(np.abs((z-w)/(1-np.conj(z)*w)))
def rad(d): return np.tanh(d/2)
def geo(a,b,n=60):
    """a から b への測地線（円板、端は境界でもよい）"""
    a,b=complex(a),complex(b)
    if abs(a)>1-1e-9 and abs(b)>1-1e-9:
        # 境界の2点
        m=(a+b)/2
        if abs(m)<1e-9: return np.linspace(a,b,n)
        c=m/abs(m)**2;r=np.sqrt(abs(c)**2-1);t0,t1=np.angle(a-c),np.angle(b-c);d=(t1-t0+np.pi)%(2*np.pi)-np.pi
        return c+r*np.exp(1j*(t0+d*np.linspace(0,1,n)))
    if abs(a)>1-1e-9: return geo(b,a,n)[::-1]
    M=trans(-a);w=act(M,b);L=2*np.arctanh(min(abs(w),1-1e-12)) if abs(w)<1-1e-9 else 14.
    r=np.tanh(np.linspace(0,L,n)/2) if abs(w)<1-1e-9 else np.r_[np.tanh(np.linspace(0,7,n-1)/2),1.]
    return act(trans(a),r*w/abs(w))
def far(a,b): # a,b を通る測地線の端
    M=trans(-complex(a));w=act(M,complex(b));e=w/abs(w);return act(trans(complex(a)),-e),act(trans(complex(a)),e)
def refl(p,q):
    """p,q を通る測地線での折り返し（円板）"""
    M=trans(-complex(p));w=act(M,complex(q));e=w/abs(w);Mi=trans(complex(p))
    return lambda z: act(Mi,e*e*np.conj(act(M,z)))
def xy(z): z=np.asarray(z);return np.stack([z.real,z.imag],-1)
def triangle(p,q,r):
    """角 π/p,π/q,π/r の三角形。頂点 P=0（角 π/p）、Q（実軸、角 π/q）、R"""
    A,B,C=np.pi/p,np.pi/q,np.pi/r
    c=np.arccosh((np.cos(C)+np.cos(A)*np.cos(B))/(np.sin(A)*np.sin(B)));b=np.arccosh((np.cos(B)+np.cos(A)*np.cos(C))/(np.sin(A)*np.sin(C)))
    return 0j,rad(c)+0j,rad(b)*np.exp(1j*A)
def tile(z,T,it=200):
    """円板の点 z（配列）を、三角形 T=(P,Q,R) に折り返して運ぶ。返り値：運んだ先、反射の回数の偶奇、辺 QR（中心 P の多角形の縁）を越えた回数"""
    P,Q,R=T;S=[(P,Q),(P,R),(Q,R)];op=[R,Q,P];rf=[refl(*s) for s in S]
    def side(s,w):
        M=trans(-complex(s[0]));v=act(M,complex(s[1]));e=v/abs(v);return (act(M,w)*np.conj(e)).imag
    sg=[np.sign(side(s,o)) for s,o in zip(S,op)]
    w=np.array(z,complex);par=np.zeros(w.shape,int);cr=np.zeros(w.shape,int);hist=np.zeros(w.shape,np.int64);ok=np.abs(w)<1
    for _ in range(it):
        ch=False
        for i,(s,g,f) in enumerate(zip(S,sg,rf)):
            m=ok&(side(s,w)*g<-1e-12)
            if m.any(): w[m]=f(w[m]);par[m]^=1;ch=True
            if i==2: cr[m]+=1
        if not ch: break
    return w,par,cr
def dgeo(w,a,b):
    """点 w から測地線 ab までの双曲距離"""
    M=trans(-complex(a));v=act(M,complex(b));e=v/abs(v);u=act(M,w)*np.conj(e);return np.arcsinh(2*np.abs(u.imag)/(1-np.abs(u)**2))
def px(n,R=1.002): 
    X,Y=np.meshgrid(np.linspace(-R,R,n),np.linspace(R,-R,n));return X+1j*Y
def lam(z): return 2/np.maximum(1-np.abs(z)**2,1e-6)   # 長さの倍率
def savedisc(img,z,fn,out=1000):
    from PIL import Image
    a=np.clip((1-np.abs(z))*len(z)/2+.5,0,1);A=np.concatenate([np.clip(img,0,1)*a[...,None],a[...,None]],-1)
    n=len(z)//out;A=A.reshape(out,n,out,n,4).mean((1,3)) if n>1 else A
    al=A[...,3:];A[...,:3]=np.where(al>0,A[...,:3]/np.maximum(al,1e-6),1)
    Image.fromarray((np.clip(A,0,1)*255).round().astype('uint8'),'RGBA').save(fn,optimize=True)
def tilec(z,T,it=200):
    """tile と同じだが、点を含む多角形の中心（P の像）も返す"""
    P,Q,R=T;S=[(P,Q),(P,R),(Q,R)];op=[R,Q,P];A=[];side=[];sg=[]
    for (p,q),o in zip(S,op):
        M=trans(-complex(p));v=act(M,complex(q));e=v/abs(v);A.append(trans(complex(p))@np.diag([e*e,1])@np.conj(M));side.append((M,e));sg.append(np.sign((act(M,complex(o))*np.conj(e)).imag))
    w=np.array(z,complex).ravel();ok=np.abs(w)<.99995;n=len(w);TT=np.zeros((n,2,2),complex);TT[:,0,0]=TT[:,1,1]=1;fl=np.zeros(n,bool)
    act_=np.flatnonzero(ok)
    for _ in range(it):
        ch=np.zeros(len(act_),bool)
        for i in range(3):
            M,e=side[i];W=w[act_];m=(act(M,W)*np.conj(e)).imag*sg[i]<-1e-12
            if m.any():
                j=act_[m];w[j]=act(A[i],np.conj(w[j]));TT[j]=A[i]@np.conj(TT[j]);fl[j]^=True;ch|=m
        act_=act_[ch]
        if len(act_)==0: break
    # 中心 c：T(c or c̄)=P
    a,b,c,d=TT[:,0,0],TT[:,0,1],TT[:,1,0],TT[:,1,1];cen=(d*P-b)/(-c*P+a);cen=np.where(fl,np.conj(cen),cen)
    return w.reshape(z.shape),fl.reshape(z.shape),cen.reshape(z.shape)
def ring(c,tol=.02):
    """中心までの双曲距離の順位"""
    d=2*np.arctanh(np.minimum(np.abs(c),1-1e-9));u=np.round(d/tol).astype(int);k=np.zeros(u.max()+1,int);v=np.unique(u);r=0;last=-9
    for x in v:
        if x-last>2: r+=1
        k[x]=r;last=x
    return k[u]-1
