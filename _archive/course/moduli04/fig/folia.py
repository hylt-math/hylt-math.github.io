# S^2×S^2 の中の箱。両立する J：T^{0,1}=<∂_zb+εf∂_w, ∂_wb+εf∂_z>（対称なので ω は (1,1) 型、|εf|<1 で ω(v,Jv)>0）
# 曲線 ζ->(z,w) が J 正則 <=> z_ζb = εf conj(w_ζ), w_ζb = εf conj(z_ζ)
import numpy as np
L=2.1;N=168;h=2*L/N;g=(np.arange(N)+.5)*h-L;X,Y=np.meshgrid(g,g,indexing='ij');Z=X+1j*Y
k=np.arange(-N,N)*h;KX,KY=np.meshgrid(k,k,indexing='ij');K=KX+1j*KY
with np.errstate(all='ignore'): G=1/(np.pi*K)
G[N,N]=0;GF=np.fft.fft2(np.fft.ifftshift(G))*h*h
def P(f): F=np.zeros((2*N,2*N),complex);F[:N,:N]=f;return np.fft.ifft2(np.fft.fft2(F)*GF)[:N,:N]
def chi(t): t=np.clip(t,0,.999999);return np.exp(1-1/(1-t*t))
def f(z,w): return chi(abs(z)/1.5)*chi(abs(w)/1.5)*(np.cos(2.6*w.real)+.5j*np.sin(2.5*z.imag)-.35*np.sin(3*z.real))/1.5
def D(u):  # (∂_ζ, ∂_ζb) 4 次の差分。端は 0 に近いので巻きつけてよい
    d=lambda a:(8*(np.roll(u,-1,a)-np.roll(u,1,a))-(np.roll(u,-2,a)-np.roll(u,2,a)))/(12*h)
    ux,uy=d(0),d(1);return .5*(ux-1j*uy),.5*(ux+1j*uy)
IN=slice(4,-4)
def solve(w0,eps,fam='A',it=300):
    """fam A: z~ζ, w(∞)=w0。fam B: w~ζ, z(∞)=w0。戻り値は (z,w)"""
    p=np.zeros_like(Z);q=np.zeros_like(Z)   # z=ζ+p, w=w0+q （B は入れ替え）
    for i in range(it):
        pz=D(p)[0];qz=D(q)[0];a,b=Z+p,w0+q;F=eps*(f(a,b) if fam=='A' else f(b,a))
        m=(abs(X)<1.95)&(abs(Y)<1.95);pn=P(np.where(m,F*np.conj(qz),0));qn=P(np.where(m,F*np.conj(1+pz),0));d=max(abs(pn-p).max(),abs(qn-q).max());p,q=pn,qn
        if d<1e-10: break
    a,b=Z+p,w0+q;r=max(abs(D(p)[1]-eps*(f(a,b) if fam=='A' else f(b,a))*np.conj(D(q)[0]))[IN,IN].max(),abs(D(q)[1]-eps*(f(a,b) if fam=='A' else f(b,a))*np.conj(1+D(p)[0]))[IN,IN].max())
    return ((a,b) if fam=='A' else (b,a)),d,r
def real(c): return tuple((u[:,N//2]+u[:,N//2-1]).real/2 for u in c)
if __name__=='__main__':
    for e in (.5,.95):
        m=0
        for fam in 'AB':
            for w0 in np.linspace(-1.5,1.5,7): c,d,r=solve(w0+0j,e,fam);m=max(m,r);im=max(abs((u[:,N//2]+u[:,N//2-1]).imag).max() for u in c);assert im<1e-9 and d<1e-8,(im,d)
        print(e,'残差',m)
