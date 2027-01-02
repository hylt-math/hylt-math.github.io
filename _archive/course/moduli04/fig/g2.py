from common4 import *
def angle():
    f=Flat(1.)
    s=Scene(5.4,5.0,az=32,el=20,scale=2.1)
    def cf(u,v,X,Y,Z):
        t=np.cos(u)[...,None];return np.where(t>0,1-(1-rgb('#e0862c'))*t,1+(1-rgb('#6a53b8'))*t)
    s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.6,colf=cf)
    for c in (np.pi/3,np.pi/2,2*np.pi/3): s.curve(sp(np.full(200,c),np.linspace(0,2*np.pi,200),1.004),'draw=black!55,line width=.5pt')
    s.dot((0,0,1.0),'circle,fill=black,inner sep=1.6pt');s.dot((0,0,-1.0),'circle,draw=black,fill=white,inner sep=1.4pt')
    w=sp(.95,np.array(.9),1.0);s.dot(w,'circle,fill=black,inner sep=1.6pt');s.label(w,'$w$','right=1pt');s.label((0,0,1),'$Jv$','above=2pt');s.label((0,0,-1),'$-Jv$','below=3pt')
    s.curve(sp(np.linspace(0,.95,40),np.full(40,.9),1.006),'draw=black,line width=.8pt');s.label(sp(.48,np.array(.9),1.0),r'$\theta$','right=0pt')
    put(f,s,'angle',-4.2,0)
    # 右：比のグラフと 3 つの平行四辺形
    f.raw(r'\begin{scope}[shift={(1.6,-1.55)}]\draw[->,black!70] (-.1,0)--(4.9,0) node[right]{$\theta$};\draw[->,black!70] (0,-1.55)--(0,1.9);')
    t=np.linspace(0,np.pi,80);f.path(np.stack([t*4.5/np.pi,1.5*np.cos(t)+.0],-1),'draw=lev,line width=1.1pt')
    f.raw(r'\draw[black!40,dashed] (0,1.5)--(4.6,1.5) (0,-1.5)--(4.6,-1.5);\node[left] at (0,1.5){\small$1$};\node[left] at (0,0){\small$0$};\node[left] at (0,-1.5){\small$-1$};\node[below] at (2.25,0){\small$\frac\pi2$};\node[below] at (4.5,0){\small$\pi$};\fill (0,1.5) circle(1.7pt);\node[kp,anchor=west] at (.25,1.95){複素直線。ここだけ等号};\node[kp,anchor=west,text=lev] at (2.0,.95){$\omega(v,w)/$面積$\;=\cos\theta$};\end{scope}')
    f.raw(r'\node at (0,-3.2){};');f.save('angle')
def ball():
    f=Flat(1.)
    # 複素曲線の、球の中の面積（(x, Re y, Im y) への影を描き、面積は C^2 の中で計算）
    k=0
    for (F,t,cap,mx) in ((lambda z:(z,0*z),0,r'$y=0$',1.),(lambda z:(z,z**2),0,r'$y=x^2$',1.),(lambda z:(z**2,z**3),0,r'$y^2=x^3$',1.)):
        s=Scene(3.9,3.7,az=28,el=20,scale=1.55)
        def Fm(u,v,F=F):
            z=u*np.exp(1j*v);a,b=F(z);r=np.sqrt(abs(a)**2+abs(b)**2);return a.real,a.imag,(b.real if k else 0*b.real)+0*u
        def ok(u,v,X,Y,Z,F=F): z=u*np.exp(1j*v);a,b=F(z);return abs(a)**2+abs(b)**2<1
        s.surf(sphere(1),(0,np.pi),(0,2*np.pi),'#cfd9ea',alpha=.20,occl=False,spec=.25)
        s.surf(Fm,(1e-3,1.05),(0,2*np.pi),'#f0a860',amb=.5,mask=ok,lines=(np.linspace(0,1,8)[1:],np.linspace(0,2*np.pi,19),.014,'#a45a14'),back='#7fa3dc')
        s.dot((0,0,0),'circle,fill=black,inner sep=1.3pt');put(f,s,'ball%d'%k,-6.2+3.75*k,0);kp(f,-6.2+3.75*k,-2.1,cap);k+=1
    # 面積の比
    f.raw(r'\begin{scope}[shift={(4.6,-1.5)}]\draw[->,black!70] (0,0)--(3.5,0) node[below]{$r$};\draw[->,black!70] (0,0)--(0,3.35);\foreach \y/\l in {1/1,2/2,3/3}{\draw[black!25] (0,\y)--(3.2,\y);\node[left] at (0,\y){\small$\l$};}\node[below] at (3.1,0){\small$1$};')
    r=np.linspace(0.02,1,60)
    # a/(πr²)：(z,z²)：|z|²+|z|^4=r² → 面積 π(t+2t²)、t=|z|²。 (z²,z³)：t²+t³=r² → π(2t²+3t³)
    t=(-1+np.sqrt(1+4*r*r))/2;A1=(t+2*t*t)/r**2
    from scipy.optimize import brentq
    T=np.array([brentq(lambda t:t*t+t**3-x*x,0,1) for x in r]);A2=(2*T**2+3*T**3)/r**2
    f.path(np.stack([3.1*r,1+0*r],-1),'draw=orb,line width=1.1pt');f.path(np.stack([3.1*r,A1],-1),'draw=lev,line width=1.1pt');f.path(np.stack([3.1*r,A2],-1),'draw=quo,line width=1.1pt')
    f.raw(r'\node[right,text=orb] at (1.9,.76){\small$y=0$};\node[right,text=lev] at (1.6,1.66){\small$y=x^2$};\node[right,text=quo] at (1.5,2.52){\small$y^2=x^3$};\end{scope}');kp(f,6.3,-2.3,r'面積 $\div\ \pi r^2$');f.save('ball')
def iso():
    f=Flat(1.)
    # 左：輪切りの円。中：円錐でふさぐ。右：微分不等式
    s=Scene(5.2,4.4,az=30,el=24,scale=1.75)
    s.surf(sphere(1.1),(0,np.pi),(0,2*np.pi),'#cfd9ea',alpha=.17,occl=False,spec=.2)
    G=lambda u,v:(u*np.cos(v),u*np.sin(v),.55*u*u*np.cos(2*v)+.08*u*np.cos(3*v))
    nr=lambda u,v:np.sqrt(sum(a*a for a in G(u,v)))
    s.surf(G,(1e-3,1.2),(0,2*np.pi),'#f0a860',amb=.5,mask=lambda u,v,X,Y,Z:X*X+Y*Y+Z*Z<.74**2,back='#7fa3dc')
    s.surf(G,(1e-3,1.2),(0,2*np.pi),'#f6d9b8',amb=.6,mask=lambda u,v,X,Y,Z:(X*X+Y*Y+Z*Z>=.74**2)&(X*X+Y*Y+Z*Z<1.1**2),back='#c5d3ec')
    from scipy.optimize import brentq
    V=np.linspace(0,2*np.pi,200);U=np.array([brentq(lambda u:nr(u,v)-.74,0,1.2) for v in V]);s.curve(np.stack(G(U,V),-1)*1.01,'draw=bad,line width=1.2pt')
    s.dot((0,0,0),'circle,fill=black,inner sep=1.3pt');s.label((0,0,0),'$p$','below right=0pt');put(f,s,'iso0',-5.4,.1);kp(f,-5.4,-2.35,r'半径 $t$ の球の中の面積 $a(t)$、\\縁（赤）の長さ $\ell(t)$')
    s=Scene(4.6,4.4,az=30,el=24,scale=1.75);C=np.stack(G(U,V),-1);p0=C[30]
    s.surf(lambda a,v:tuple(p0[i]+a*(np.interp(v,V,C[:,i])-p0[i]) for i in range(3)),(0,1),(0,2*np.pi),'#a9cfe0',amb=.55,lines=([],np.linspace(0,2*np.pi,40),.012,'#54808f'))
    s.curve(C*1.01,'draw=bad,line width=1.2pt');s.dot(p0,'circle,fill=black,inner sep=1.5pt');put(f,s,'iso1',0,.1);kp(f,0,-2.35,r'縁の 1 点と結んで、錐でふさぐ。\\錐の面積 $\le C\,\ell(t)^2$')
    f.raw(r'\begin{scope}[shift={(3.9,-1.35)}]\draw[->,black!70] (0,0)--(3.9,0) node[below]{$t$};\draw[->,black!70] (0,0)--(0,3.1) node[left]{};')
    t=np.linspace(0,1,50);f.path(np.stack([3.5*t,1.1*t*t],-1),'draw=black!60,dashed,line width=.9pt');f.path(np.stack([3.5*t,1.25*t*t+1.4*t**3],-1),'draw=lev,line width=1.2pt')
    f.raw(r'\node[text=lev,left] at (2.95,2.1){$a(t)$};\node[text=black!70,right] at (2.2,.12){\small$t^2/4C$};\end{scope}');kp(f,5.8,-2.35,r'$a\le C\ell^2\le C(a\kern.04em{}^{\prime})^2$ なので、\\面積は $t^2$ の速さで増える');f.save('iso')
def posit():
    f=Flat(1.);n=420;L=1.6;g=np.linspace(-L,L,n);X,Y=np.meshgrid(g,g);z=X+1j*Y
    def pan(k,F,x,zs,cap):
        png(phasecol(F(z))[::-1],'pos%d.png'%k);img(f,x,0,'pos%d.png'%k,3.2)
        f.raw(r'\draw[black!50] (%.2f,-1.6) rectangle (%.2f,1.6);'%(x-1.6,x+1.6))
        for (a,b,sg) in zs: f.raw(r'\node[circle,draw=%s,line width=1pt,inner sep=3pt] at (%.3f,%.3f){};\node[%s] at (%.3f,%.3f){\small$%s1$};'%('black' if sg>0 else 'bad',x+a,b,'text=black' if sg>0 else 'text=bad',x+a,b+.36,'+' if sg>0 else '-'))
        kp(f,x,-2.15,cap)
    pan(0,lambda z:z**2,-5.9,[],r'$x^2$：接している')
    pan(1,lambda z:z**2-.45,-2.0,[(.67,0,1),(-.67,0,1)],r'$x^2-\varepsilon$：2 点で交わる')
    pan(2,lambda z:z**2+.45,1.9,[(0,.67,1),(0,-.67,1)],r'$x^2+\varepsilon$：やはり 2 点')
    H=lambda z:z*z.real*1.0-.0+ (0.55*z.real**2-.55) if False else (z.real**2-.5+1j*z.imag)
    pan(3,H,5.8,[(.707,0,1),(-.707,0,-1)],r'正則でない関数：打ち消し合う');f.save('posit')
if __name__=='__main__': run(globals())
