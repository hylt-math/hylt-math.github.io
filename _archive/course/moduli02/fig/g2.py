import sys
from mesh import *; from hyp import *; from g1 import g2 as G2, div, Kpt
hexc=lambda *a:[rgb(c) for c in a]
def centers(T,n=7,depth=5):
    """多角形の中心（P の軌道）を列挙"""
    P,Q,R=T;S=[refl(P,Q),refl(P,R),refl(Q,R)];seen={};fr=[0j]
    seen[(0,0)]=0j
    for _ in range(depth*6):
        nf=[]
        for c in fr:
            for s in S:
                w=complex(s(np.array(c)));k=(round(w.real,6),round(w.imag,6))
                if k not in seen and abs(w)<.9995: seen[k]=w;nf.append(w)
        fr=nf
        if not fr or len(seen)>60000: break
    return seen
def hypdisc():
    T=triangle(7,2,3)   # P: 七角形の中心、Q: 辺の中点、R: 頂点
    pal=hexc('#cfe0f5','#f6dcc2','#cfe8dd','#e6dcf3','#f5efc4')
    def paint(z,wd):
        w,par,cen=tilec(z,T);e=dgeo(w,T[1],T[2]);cr=ring(cen)*3
        # 色：越えた回数と、中心の位置から
        img=np.ones(z.shape+(3,));v=(cr*2)%5
        for i,p in enumerate(pal): img[v==i]=p
        L=lam(z);m=e/L<wd;img[m]=.25
        return img
    n=2000;z=px(n);img=paint(z,.0026);savedisc(img,z,'hyp7d.png')
    # 上半平面
    W,H=2400,1260;X,Y=np.meshgrid(np.linspace(-2.1,2.1,W),np.linspace(2.205,0.0006,H));h=X+1j*Y;z=H2D(h)
    w,par,cen=tilec(z,T);cr=ring(cen)*3;e=dgeo(w,T[1],T[2]);img=np.ones(z.shape+(3,));v=(cr*2)%5
    for i,p in enumerate(pal): img[v==i]=p
    img[e*Y<.0042]=.25
    Image.fromarray((img*255).astype('uint8')).resize((1200,630),Image.LANCZOS).save('hyp7h.png',optimize=True)
    f=Flat(1.);f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=5.6cm]{fig/hyp7d.png}};\draw[line width=.6pt] (0,0) circle (2.8);')
    a,b=.25+.45j,-.55-.3j;g=geo(*far(a,b));f.raw(r'\draw[orbl,line width=1.2pt] '+'--'.join('(%.3f,%.3f)'%(2.8*q.real,2.8*q.imag) for q in g[::1])+';')
    s=8./4.2;o=(7.9,-2.1);f.raw(r'\node[inner sep=0,anchor=south] at (%.2f,%.2f){\includegraphics[width=8cm]{fig/hyp7h.png}};\draw[line width=.6pt] (%.2f,%.2f)--+(8,0);'%(o[0],o[1],o[0]-4,o[1]))
    G=D2H(np.array(geo(*far(a,b),n=400)[1:-1]));G=G[(G.imag>0)&(np.abs(G.real)<2.1)&(G.imag<2.2)];f.raw(r'\draw[orbl,line width=1.2pt] '+'--'.join('(%.3f,%.3f)'%(o[0]+s*q.real,o[1]+s*q.imag) for q in G[::4])+';')
    f.raw(r'\node[kp] at (0,-3.2){円板模型 $\dfrac{4\,|\dd z|^2}{(1-|z|^2)^2}$};\node[kp] at (7.9,-3.2){上半平面 $\dfrac{\dd x^2+\dd y^2}{y^2}$};')
    f.save('hypdisc')
def triarea():
    f=Flat(1.);R=2.1
    def P(z,o): return '--'.join('(%.3f,%.3f)'%(o+R*q.real,R*q.imag) for q in z)
    o=0;f.raw(r'\draw (%.2f,0) circle (%.2f);'%(o,R));v=[np.exp(1j*t) for t in (np.pi/2,np.pi*7/6,-np.pi/6)]
    f.raw(r'\filldraw[orbl,fill=orb!10] '+P(np.concatenate([geo(v[i],v[(i+1)%3]) for i in range(3)]),o)+'--cycle;');f.raw(r'\node[kp] at (%.2f,0){面積 $\pi$};\node[kp] at (%.2f,%.2f){理想三角形};'%(o,o,-R-.35))
    o=5.1;f.raw(r'\draw (%.2f,0) circle (%.2f);'%(o,R));al=1.25;a,b=1+0j,np.exp(1j*al)
    f.raw(r'\filldraw[orbl,fill=orb!10] (%.2f,0)--%s--cycle;'%(o,P(geo(a,b),o)));c=b.conjugate()*0-1
    f.raw(r'\filldraw[draw=orb,densely dashed,fill=lev!10] (%.2f,0)--%s--cycle;'%(o,P(geo(b,-1+0j),o)))
    f.raw(r'\draw (%.3f,0) arc (0:%.1f:.5) node[midway,right=1pt]{$\alpha$};\node[kp,text=orb] at (%.2f,%.2f){青：面積 $\pi-\alpha$};\node[kp,text=lev] at (%.2f,%.2f){橙：面積 $\alpha$};\node[kp] at (%.2f,%.2f){頂点が 2 つ無限遠};'%(o+.5,np.degrees(al),o+.1,-.55,o+.1,-1.05,o,-R-.35))
    o=10.2;f.raw(r'\draw (%.2f,0) circle (%.2f);'%(o,R));t=[.5*np.exp(1j*.35),.62*np.exp(1j*2.45),.6*np.exp(1j*4.5)]
    e=[far(t[i],t[(i+1)%3])[1] for i in range(3)]
    for i in range(3):
        q=np.concatenate([geo(t[i],e[i]),geo(e[i],e[i-1]),geo(e[i-1],t[i])]);
    # 外側の3つ：頂点 t[i+1]、無限遠 e[i], e[i+1]
    for i in range(3):
        j=(i+1)%3;q=np.concatenate([geo(t[j],e[i]),geo(e[i],e[j]),geo(e[j],t[j])]);f.raw(r'\filldraw[draw=orb,fill=lev!12,line width=.5pt] '+P(q,o)+'--cycle;')
    f.raw(r'\filldraw[orbl,fill=orb!14] '+P(np.concatenate([geo(t[i],t[(i+1)%3]) for i in range(3)]),o)+'--cycle;')
    for i,l in enumerate((r'\alpha',r'\beta',r'\gamma')):
        c=sum(t)/3;p=t[i]+.2*(c-t[i])/abs(c-t[i]);f.label((o+R*p.real,R*p.imag),'$%s$'%l,'font=\\scriptsize')
    for i,l in enumerate((r'\alpha',r'\beta',r'\gamma')):
        p=(t[i]*.35+e[i-1]*.33+e[i]*.32)*1.02;f.label((o+R*p.real,R*p.imag),'$%s$'%l,'text=lev')
    f.raw(r'\node[kp] at (%.2f,%.2f){理想三角形から 3 つを引く};'%(o,-R-.35))
    f.save('triarea')
def octR(ang,n=8): # 内角 ang の正 n 角形の、頂点までの半径（円板）
    return rad(np.arccosh(1/(np.tan(np.pi/n)*np.tan(ang/2))))
def octs():
    f=Flat(1.);R=2.1
    for k,(a,l) in enumerate([(2.2,None),(np.pi/2,None),(np.pi/4,None)]):
        o=5.0*k;r=octR(a);v=[r*np.exp(1j*(np.pi/8+i*np.pi/4)) for i in range(8)]
        f.raw(r'\draw (%.2f,0) circle (%.2f);'%(o,R));f.raw(r'\filldraw[orbl,fill=orb!10] '+'--'.join('(%.3f,%.3f)'%(o+R*q.real,R*q.imag) for i in range(8) for q in geo(v[i],v[(i+1)%8],30)[:-1])+'--cycle;')
        f.raw(r'\node[kp] at (%.2f,-2.6){内角 $%s$、面積 $%s$};'%(o,[r'126^\circ',r'90^\circ',r'45^\circ'][k],['%.2f'%(6*np.pi-8*a),r'2\pi',r'4\pi'][k]))
    f.save('octs')
def octvert():
    # 頂点のまわりに 8 枚。頂点を中心に描く
    T=triangle(8,2,8);r=abs(T[2]);M=trans(-T[2]);n=3000;z=px(n);w0=act(np.linalg.inv(M),z)
    w,par,cr=tile(w0,T);e=dgeo(w,T[1],T[2])
    # どの八角形か：頂点まわりの角で 8 枚を塗る
    c=[act(M,r*0+act(rot(0),0))]
    img=np.ones(z.shape+(3,))*.965;L=lam(z)
    # 頂点 0 を含む八角形＝中心が頂点から距離 R の 8 枚
    Rr=2*np.arctanh(r);c0=act(M,0j);cs=[c0*np.exp(1j*k*np.pi/4) for k in range(8)]
    allc=[act(M,q) for q in centers(T).values()];allc=np.array(allc);allc=allc[np.abs(allc)<.995]
    dz=np.full(z.shape,99.);ok=np.abs(z)<.97
    zz=z[ok];D=np.full(zz.shape,1e9);I=np.zeros(zz.shape,int)
    for i,q in enumerate(allc):
        d=np.abs((zz-q)/(1-np.conj(q)*zz));m=d<D;D[m]=d[m];I[m]=i
    pal=hexc('#cfe0f5','#f6dcc2','#cfe8dd','#e6dcf3','#f5efc4','#f3d4d9','#d5ecf2','#e4e9cf')
    tmp=np.ones((len(zz),3))*.965
    for k,q in enumerate(cs):
        i=np.abs(allc-q).argmin();tmp[I==i]=pal[k]
    img[ok]=tmp;img[(e/L<.0026)]=.3;savedisc(img,z,'octvert.png')
def octglue():
    octvert()
    th=np.linspace(0,2*np.pi,240)
    f=Flat(1.);R=2.35;r=octR(np.pi/4);v=[r*np.exp(1j*(np.pi/8+i*np.pi/4)) for i in range(8)]
    f.raw(r'\draw[black!40] (0,0) circle (%.2f);'%R);f.raw(r'\fill[orb!8] '+'--'.join('(%.3f,%.3f)'%(R*q.real,R*q.imag) for i in range(8) for q in geo(v[i],v[(i+1)%8],30)[:-1])+'--cycle;')
    nm=['a_1','b_1','a_1','b_1','a_2','b_2','a_2','b_2'];iv=[0,0,1,1]*2;cl=['bad','orb']*2+['lev','quo']*2
    for i in range(8):
        g=geo(v[i],v[(i+1)%8],41)*R;g=g[::-1] if iv[i] else g
        f.raw(r'\draw[%s,line width=1pt] '%cl[i]+'--'.join('(%.3f,%.3f)'%(q.real,q.imag) for q in g)+';');m=g[20];d=(g[24]-g[20]);d/=abs(d)
        f.raw(r'\draw[%s,line width=1pt,->,>={Stealth[length=2.2mm,width=1.8mm]}] (%.3f,%.3f)--(%.3f,%.3f);'%(cl[i],m.real,m.imag,(m+.12*d).real,(m+.12*d).imag));p=m*.78;f.label((p.real,p.imag),'$%s$'%nm[i],'text=%s'%cl[i])
    g=geo(v[0],v[4],30)*R;f.raw(r'\draw[densely dashed,black!60] '+'--'.join('(%.3f,%.3f)'%(q.real,q.imag) for q in g)+';')
    V,F=G2(h=.045)
    def curves(s,sgx,c1,c2,off=0):
        # 子午線と経線
        x=sgx*1.15+off
        P=[p for p in sect(V,F,lambda p:p[:,1]) if (p[:,0]*sgx).min()>.9][0] if 0 else None
        L=[p for p in sect(V,F,lambda p:p[:,1]+.0) ]
        outer=[p for p in L if np.sign(p[:,0].mean())==sgx and abs(p[:,0]).min()>1.3]
        for p in outer[:1]: s.curve(p+np.array([off,0,0]),'draw=%s,line width=1pt'%c1)
        q=circle((sgx*1.15,0,.345),.85,N=200);q=q[np.abs(q[:,0])>-1];s.curve(q+np.array([off,0,0]),'draw=%s,line width=1pt'%c2,bias=.09)
    V1,F1=cut(V,F,lambda p:p[:,0]<-.0);V2,F2=cut(V,F,lambda p:p[:,0]>.0)
    s=Scene(5.2,3.3,az=-72,el=40,scale=.86,dpi=420)
    s.mesh(V1+[-.35,0,0],F1,SKY,amb=.5);s.mesh(V2+[.35,0,0],F2,SKY,amb=.5)
    b=sect(V,F,lambda p:p[:,0]+1e-3)[0]
    curves(s,-1,'bad','orb',-.35);curves(s,1,'lev','quo',.35)
    for o in (-.35,.35): s.curve(b+[o,0,0],'draw=black!60,densely dashed',hid='draw=black!60,densely dashed,opacity=.4')
    s.image('octg2.png');t2=s.tz
    s=Scene(5.0,3.3,az=-72,el=40,scale=.86,dpi=420);s.mesh(V,F,SKY,amb=.5);curves(s,-1,'bad','orb');curves(s,1,'lev','quo');s.curve(b,'draw=black!60,densely dashed',hid='draw=black!60,densely dashed,opacity=.4');s.image('octg3.png')
    f.raw(r'\begin{scope}[shift={(5.6,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=5.2cm]{fig/octg2.png}};'+'\n'.join(t2)+r'\end{scope}\begin{scope}[shift={(11.1,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=5cm]{fig/octg3.png}};'+'\n'.join(s.tz)+r'\end{scope}')
    f.raw(r'\draw[ar] (2.5,0)--(3.0,0);\draw[ar] (8.25,0)--(8.75,0);\node[kp] at (0,-2.7){点線で切り、辺を貼る};\node[kp] at (5.6,-2.7){穴の 1 つあるトーラスが 2 つ};\node[kp] at (11.1,-2.7){種数 2 の曲面};')
    f.save('octglue')
    open('octv.tex','w').write(r'\node[inner sep=0] at (0,0){\includegraphics[width=5.2cm]{fig/octvert.png}};\draw[line width=.5pt] (0,0) circle (2.6);\fill[bad] (0,0) circle (2pt);')
def iterate():
    # Δu+K0+e^{2u}=0 の単調な反復（円周の上の 1 変数の例）
    n=256;x=np.arange(n)/n*2*np.pi;K=-1.6-1.15*np.cos(x)-.25*np.cos(2*x+.6);h=x[1]
    L=(2*np.eye(n)-np.roll(np.eye(n),1,0)-np.roll(np.eye(n),-1,0))/h**2
    lo=.5*np.log((-K).min());hi=.5*np.log((-K).max());lam_=2*np.exp(2*hi);M=np.linalg.inv(L+lam_*np.eye(n));u=np.full(n,hi);us=[u]
    for i in range(400): u=M@(lam_*u-K-np.exp(2*u));us.append(u)
    print('res',abs(L@u+K+np.exp(2*u)).max(),lo,hi,[float((us[i]-us[i+1]).min()) for i in (0,1,5)])
    f=Flat(1.);sx=8.4/(2*np.pi);sy=3.0;X=np.r_[x,2*np.pi]*sx;Y=lambda u:(np.r_[u,u[0]])*sy
    b0=lo*sy-.3;f.raw(r'\draw[->] (0,%.3f)--(8.8,%.3f) node[right]{$x$};\draw[->] (0,%.3f)--(0,%.3f) node[above]{$u$};'%(b0,b0,b0,hi*sy+.5))
    for c,l in ((lo,r'$u_-$'),(hi,r'$u_+=u_0$')): f.raw(r'\draw[orb,densely dashed,line width=.8pt] (0,%.3f)--(8.4,%.3f) node[right,text=orb]{%s};'%(c*sy,c*sy,l))
    for i,k in enumerate([1,2,4,8,16]): f.path(np.stack([X,Y(us[k])],-1),'draw=lev!%d!white,line width=.6pt'%(35+10*i))
    f.path(np.stack([X,Y(us[-1])],-1),'draw=lev,line width=1.4pt');f.raw(r'\node[text=lev,fill=white,inner sep=1pt] at (%.3f,%.3f){解 $u$};'%(X[150],us[-1][150]*sy+.02))
    f.raw(r'\draw[ar,black!60] (2.2,%.3f)--(2.2,%.3f);'%(hi*sy-.1,us[-1][67]*sy+.1));f.save('iterate')
def liouv():
    V,F=G2(h=.035);u=uniformize(V,F);L,A=cotan(V,F);print('area/pi',(A*np.exp(2*u)).sum()/np.pi,np.exp(u.min()),np.exp(u.max()))
    w=np.exp(u);import matplotlib;cm=matplotlib.colormaps['YlGnBu'];t=(w-w.min())/(w.max()-w.min());col=cm(.08+.8*t)[:,:3]
    K=Kpt(V,F);f=Flat(1.)
    for i,c in enumerate([div(K,3.2),col]):
        s=Scene(6.2,3.8,az=-72,el=42,scale=1.18,dpi=420);s.mesh(V,F,c,amb=.55,spec=.08)
        if i==1:
            # 等高線
            pass
        s.image('liou%d.png'%i)
    f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=6.2cm]{fig/liou0.png}};\node[inner sep=0] at (7.6,0){\includegraphics[width=6.2cm]{fig/liou1.png}};\draw[ar] (3.3,0)--(4.4,0) node[midway,above,kp]{$e^{2u}$ 倍};')
    f.raw(r'\node[kp] at (0,-2.1){もとの計量 $g_0$。色は曲率 $K_0$};\node[kp] at (7.6,-2.1){$K=-1$ の計量 $e^{2u}g_0$。色は倍率 $e^{u}$};')
    for k in range(30): 
        c=cm(.08+.8*k/29)[:3];f.raw(r'\definecolor{lc}{rgb}{%.3f,%.3f,%.3f}\fill[lc] (%.3f,-2.75) rectangle +(.11,.2);'%(*c,6.0+k*.1067))
    f.raw(r'\node[left,font=\scriptsize] at (6.0,-2.65){%.1f};\node[right,font=\scriptsize] at (9.2,-2.65){%.1f};'%(w.min(),w.max()));f.save('liouv')
def univ():
    T=triangle(8,2,8);n=3000;z=px(n);w,par,cr=tile(z,T);e=dgeo(w,T[1],T[2]);L=lam(z);img=np.ones(z.shape+(3,))*.975;r=np.abs(w)
    img[cr==0]=rgb('#d6e4f8');img[cr==1]=rgb('#eef3fb');img[e/L<.0024]=.45;savedisc(img,z,'univ.png')
    f=Flat(1.);R=2.8;f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=5.6cm]{fig/univ.png}};\draw[line width=.5pt] (0,0) circle (2.8);')
    # 右の辺の隣の八角形へ移す平行移動（向かい合う辺を貼る場合）
    d=2*dist(0,T[1]);pts=[]
    a=complex(-.12,.2);Mx=trans(rad(d)+0j);b=act(Mx,a);g=geo(a,b);f.raw(r'\draw[orbl,ar,line width=1.1pt] '+'--'.join('(%.3f,%.3f)'%(R*q.real,R*q.imag) for q in g)+';')
    M2=rot(3*np.pi/4)@trans(rad(d)+0j)@rot(-3*np.pi/4)
    o=[a]+[act(rot(k*np.pi/4)@trans(rad(d)+0j)@rot(-k*np.pi/4),a) for k in range(8)]
    for q in o: f.dot((R*q.real,R*q.imag),'circle,fill=bad,inner sep=1.2pt')
    f.label((R*a.real-.05,R*a.imag),r'$\tilde p$','left,inner sep=3pt');f.label((R*b.real,R*b.imag),r'$A\tilde p$','above left,inner sep=3pt')
    V,F=G2(h=.045);s=Scene(5.0,3.2,az=-72,el=40,scale=.95,dpi=420);s.mesh(V,F,SKY,amb=.5)
    q=circle((1.15,0,.35),.85,N=200);s.curve(q,'orbl,line width=1.1pt',bias=.09);s.dot((1.15-.6,-.6,.355),'circle,fill=bad,inner sep=1.3pt');s.label((1.15-.6,-.6,.355),'$p$','below left');s.image('univs.png')
    f.raw(r'\begin{scope}[shift={(7.3,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=5cm]{fig/univs.png}};'+'\n'.join(s.tz)+r'\end{scope}\draw[ar] (3.1,0)--(4.5,0) node[midway,above,kp]{$\Gamma$ で割る};\node[kp] at (0,-3.15){$\HH$};\node[kp] at (7.3,-3.15){$X=\HH/\Gamma$};');f.save('univ')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
