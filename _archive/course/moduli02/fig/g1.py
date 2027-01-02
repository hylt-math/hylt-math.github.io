import sys
from mesh import *; from hyp import *
def div(k,c=1.):
    t=np.clip(k/c,-1,1)[:,None];W=np.array([.97,.97,.97]);return np.where(t>0,W+t*(rgb('#e2a93a')-W),W-t*(rgb('#7457c4')-W))
def g2(R=.85,r=.36,d=1.15,k=9,h=.045,rr=None,mod=None):
    c=[(circle((-d,0,0),R),r if rr is None else rr[0]),(circle((d,0,0),R),r if rr is None else rr[1])]
    return tubes(c,k=k,h=h,extra=mod)
def Kpt(V,F):
    L,A=cotan(V,F);K=gaussK(V,F)/A;D=sp.diags(1/A)
    for _ in range(12): # ならす
        E=(L!=0).astype(float);K=(E@(K*A))/(E@A)
    return K
def metrics3():
    # 同じ曲面の3つの計量（埋め込みから決まるもの）。曲率で色分け
    def bump(G,f):
        q=np.array([[-2.0,.15,.3],[1.3,-.9,.25],[1.9,.55,.2],[-.9,.85,.2]]);e=0
        for c in q: e=e+.2*np.exp(-((G-c)**2).sum(1)/.07)
        return f-e
    a=g2(h=.04);b=g2(h=.04,mod=bump)
    th=np.linspace(0,2*np.pi,240);ra=.3+.13*np.cos(th);rb=.27-.1*np.cos(th)
    c=tubes([(circle((-1.35,0,0),.8),ra),(circle((1.35,0,0),.8),rb),(np.stack([np.linspace(-.6,.6,60),0*np.linspace(0,1,60),0*np.linspace(0,1,60)],-1),.17)],k=11,h=.04)
    for i,(V,F) in enumerate([a,b,c]):
        K=Kpt(V,F);print(genus(V,F),K.min(),K.max());s=Scene(5.0,3.1,az=-72,el=42,scale=.95,dpi=420);s.mesh(V,F,div(K,3.2),amb=.5,spec=.1);s.image('met%d.png'%i)
    open('metrics3.tex','w').write('\n'.join(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=5cm]{fig/met%d.png}};'%(5.1*i,i) for i in range(3))+r'''
\node[kp] at (0,-1.75){$g_1$};\node[kp] at (5.1,-1.75){$g_2$（でこぼこにした）};\node[kp] at (10.2,-1.75){$g_3$（細い首をつけた）};
\begin{scope}[shift={(2.2,-2.45)}]\foreach \i in {0,...,40}{\pgfmathsetmacro\t{2.5*abs(\i-20)}\ifnum\i<20\fill[cneg!\t!white] (\i*.09,0) rectangle +(.095,.2);\else\fill[cpos!\t!white] (\i*.09,0) rectangle +(.095,.2);\fi}\draw[gray] (0,0) rectangle (3.7,.2);\node[left] at (0,.1){$K<0$};\node[right] at (3.7,.1){$K>0$};\end{scope}
''')
def latt():
    # 格子の2つの基底
    f=Flat(.62);t=.35+1.05j
    for k,(m,n,p,q) in enumerate([(1,0,0,1),(1,1,1,2)]):
        o=k*10.2
        e1=m+n*t;e2=p+q*t
        P=[0,e1,e1+e2,e2];f.raw(r'\fill[quo!18] '+'--'.join('(%.3f,%.3f)'%((o+z.real)*.62,z.imag*.62) for z in P)+'--cycle;')
        for a in range(-7,8):
            for b in range(-1,5):
                z=a+b*t
                if -2.3<z.real<3.9 and -1.2<z.imag<4.4: f.dot((o+z.real,z.imag),'circle,fill=black!60,inner sep=.9pt')
        for z,l,pos in ((e1,r'$%s$'%('1' if k==0 else "a\\tau+b"[0:0]+r'1+\tau'),'below right'),(e2,r'$%s$'%(r'\tau' if k==0 else r'1+2\tau'),'above left')):
            f.raw(r'\draw[orbl,ar] (%.3f,0)--(%.3f,%.3f) node[%s,inner sep=1pt]{%s};'%(o*.62,(o+z.real)*.62,z.imag*.62,pos,l))
    f.raw(r'\draw[<->,ar,gray] (2.85,.95)--(3.95,.95) node[midway,above,kp]{同じ格子};')
    f.save('latt')
def torusmap():
    sc=7.;y0=.0;f=Flat(1.)
    Y=lambda y:5.2*np.log(y/.8)  # 縦は対数目盛（曲線も同じ目盛で描く）
    X=lambda x:sc*x
    top=3.4;th=np.linspace(np.pi/3,2*np.pi/3,80)
    arc=np.stack([X(np.cos(th)),Y(np.sin(th))],-1)
    pth='--'.join('(%.3f,%.3f)'%tuple(p) for p in arc)
    f.raw(r'\fill[quo!8] (%.3f,%.3f)--%s--(%.3f,%.3f)--cycle;'%(X(.5),Y(top),pth,X(-.5),Y(top)))
    f.raw(r'\draw[quol] %s;\draw[quol,densely dashed] (%.3f,%.3f)--(%.3f,%.3f);\draw[quol,densely dashed] (%.3f,%.3f)--(%.3f,%.3f);'%(pth,X(.5),Y(3**.5/2),X(.5),Y(top),X(-.5),Y(3**.5/2),X(-.5),Y(top)))
    a=.62
    pts=[1j,.5+.75**.5*1j,-.5+.75**.5*1j,1.32j,1.8j,2.6j]+[x+y*1j for x,y in [(.25,1.1),(-.25,1.1),(.25,1.5),(-.25,1.5),(.5,1.2),(-.5,1.2),(.5,1.7),(-.5,1.7),(.25,2.15),(-.25,2.15),(.5,2.6),(-.5,2.6)]]
    for t in pts:
        m=a/np.sqrt(t.imag);e1=m;e2=m*t;c=complex(X(t.real),Y(t.imag));sym=abs(t-1j)<1e-6 or abs(abs(t)-1)<1e-6
        P=[c-(e1+e2)/2,c+(e1-e2)/2,c+(e1+e2)/2,c+(e2-e1)/2]
        f.raw(r'\filldraw[fill=white,draw=%s,line width=.7pt] '%('bad' if sym else 'black!70')+'--'.join('(%.3f,%.3f)'%(z.real,z.imag) for z in P)+'--cycle;')
        f.raw(r'\draw[orb,line width=1pt] (%.3f,%.3f)--(%.3f,%.3f);'%(P[0].real,P[0].imag,P[1].real,P[1].imag))
    f.raw(r'\node[kp,text=bad,below] at (0,%.3f){正方形 $\tau=i$};\node[kp,text=bad,below right] at (%.3f,%.3f){正三角形 2 枚 $\tau=e^{\pi i/3}$};'%(Y(1)-.42,X(.5)-.5,Y(3**.5/2)-.35))
    f.raw(r'\draw[ar,gray] (0,%.3f)--+(0,.8) node[above,kp]{上へ行くほど細長い};'%(Y(top)-.35))
    f.raw(r'\node[kp,anchor=west] at (%.3f,%.3f){左右の縁は、\\同じトーラス};'%(X(.5)+.75,Y(2.1)))
    f.save('torusmap')
def modular():
    # SL2(Z) による上半平面のタイル。画素ごとに基本領域へ運ぶ
    W,H=2400,900;x0,x1=-1.6,1.6;yt=1.2
    X,Y=np.meshgrid(np.linspace(x0,x1,W),np.linspace(yt,1e-4,H));z=X+1j*Y;n=np.zeros(z.shape,int);word=np.zeros(z.shape,int)
    w=z.copy()
    for _ in range(60):
        k=np.round(w.real);w=w-k;word+=k.astype(int)
        m=np.abs(w)<1-1e-12;w[m]=-1/w[m];n[m]+=1
        if not m.any(): break
    right=(w.real>0)
    base=np.where(right[...,None],rgb('#dff0ea'),rgb('#a9d5c4'))
    # ふちの線
    img=base
    im=Image.fromarray((img*255).astype('uint8')).resize((1200,450),Image.LANCZOS);im.save('modular.png',optimize=True)
    f=Flat(1.);S=12/3.2
    f.raw(r'\node[inner sep=0,anchor=south west] at (0,0){\includegraphics[width=12cm]{fig/modular.png}};')
    PX=lambda x:(x-x0)*S;PY=lambda y:y*S
    th=np.linspace(np.pi/3,2*np.pi/3,60);f.raw(r'\draw[quol] (%.3f,%.3f)--'%(PX(.5),PY(yt))+'--'.join('(%.3f,%.3f)'%(PX(np.cos(t)),PY(np.sin(t))) for t in th)+'--(%.3f,%.3f);'%(PX(-.5),PY(yt)))
    f.raw(r'\draw[line width=.6pt] (0,0)--(12,0);')
    t=.22+1.07j;orb=set()
    for a in range(-9,10):
        for b in range(-9,10):
            for c in range(-9,10):
                for d in range(-9,10):
                    if a*d-b*c==1:
                        v=(a*t+b)/(c*t+d)
                        if x0<v.real<x1 and .07<v.imag<yt: orb.add((round(v.real,5),round(v.imag,5)))
    for v in orb: f.dot((PX(v[0]),PY(v[1])),'circle,fill=orb,inner sep=%.2fpt'%(.5+1.1*min(1,v[1]+.2)))
    for k in (-1,0,1): f.raw(r'\node[below] at (%.3f,0){$%d$};'%(PX(k),k))
    f.raw(r'\node[font=\small,fill=white,inner sep=1.5pt,rounded corners] at (%.3f,%.3f){基本領域};'%(PX(-.17),PY(1.13)))
    f.save('modular');print(len(orb))
def pouch():
    # (2,3,∞) の三角形 2 枚を縁で貼った袋
    Yc=lambda y:1.9*np.log(y)
    n=500;v=np.linspace(0,1,n);
    def pt(u,s):  # u:0..1 で x=0→1/2 、s: 高さ
        x=.5*u;yb=np.sqrt(1-x*x);return x,yb
    sm=2.5;sg=[]
    U=np.linspace(0,1,160);S=np.linspace(0,sm,420);uu,ss=np.meshgrid(U,S,indexing='ij')
    yb=np.sqrt(1-(uu/2)**2);y=np.exp(np.log(yb)*(1-ss/sm)+np.log(9.)*ss/sm);wd=1/y  # 双曲的な幅 1/(2y)
    px=(uu-.5)*wd*1.75*.5*2;pz=1.25*np.log(y)
    # 厚み：縁で 0
    th=.95*wd*np.sqrt(np.clip(uu*(1-uu),0,1))*np.sqrt(np.clip(np.minimum(1,(pz-1.25*np.log(yb))/.5),0,1)*(2-np.clip(np.minimum(1,(pz-1.25*np.log(yb))/.5),0,1)))
    Vs=[];Fs=[];o=0;N,M=uu.shape;idx=np.arange(N*M).reshape(N,M)
    q=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4);T=np.vstack([q[:,[0,1,2]],q[:,[0,2,3]]])
    s=Scene(3.6,5.0,az=-68,el=12,scale=1.5,center=(0,0,1.25),dpi=420)
    for sg in (1,-1):
        V=np.stack([px,sg*th,pz],-1).reshape(-1,3);s.mesh(V,T,GRN if sg<0 else '#57b596',amb=.5)
    def ed(u,a=0,b=None):
        i=0 if u==0 else N-1;P=np.stack([px[i],0*px[i],pz[i]],-1);return P
    s.curve(ed(0),'quol',bias=.3);s.curve(ed(1),'quol',bias=.3);P=np.stack([px[:,0],0*px[:,0],pz[:,0]],-1);s.curve(P,'quol',bias=.3)
    for i,l,pos,dx in ((0,r'正方形\\(角度 $\pi$)','below left',-.02),(N-1,r'正三角形 2 枚\\(角度 $2\pi/3$)','below right',.02)):
        s.dot((px[i,0],0,pz[i,0]),'circle,fill=bad,inner sep=1.3pt');s.label((px[i,0],0,pz[i,0]),l.replace('(','（').replace(')','）'),pos,dx,0,'kp,text=bad')
    q,_=s.proj(np.array([0,0,pz.max()]));s.raw(r'\draw[ar,gray] (%.3f,%.3f)--+(0,.7) node[above,kp]{無限に続く};'%(q[0],q[1]+.05))
    s.save('pouch')
def recipe():
    th=np.linspace(0,2*np.pi,240)
    a=g2(h=.05);c=tubes([(circle((-1.35,0,0),.8),.3+.13*np.cos(th)),(circle((1.35,0,0),.8),.27-.1*np.cos(th)),(np.stack([np.linspace(-.6,.6,60),0*th[:60],0*th[:60]],-1),.17)],k=11,h=.05)
    b=tubes([(circle((-1.1,0,0),.95),.3),(circle((1.2,0,0),.7),.42)],k=9,h=.05)
    for i,(V,F) in enumerate([a,b,c]):
        s=Scene(2.5,1.6,az=-72,el=42,scale=.47,dpi=420);s.mesh(V,F,'#9a84d8',amb=.5,spec=.1);s.image('un%d.png'%i)
        s=Scene(2.5,1.6,az=-72,el=42,scale=.47,dpi=420);s.mesh(V,F,div(Kpt(V,F),3.2),amb=.5,spec=.1);s.image('mm%d.png'%i)
    im=lambda n,x,y,w=1.9:r'\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=%.2fcm]{fig/%s.png}};'%(x,y,w,n)
    t=[r'\draw[rounded corners=8pt,black!45] (-2.1,-1.6) rectangle (2.1,1.6);\draw[rounded corners=8pt,draw=lev] (3.5,-1.6) rectangle (7.7,1.6);\draw[rounded corners=8pt,draw=quo,fill=quo!6] (9.3,-1.6) rectangle (13.3,1.6);']
    for n,x,y in (('mm0',-1.05,.85),('mm1',1.05,.75),('mm2',-1.0,-.1),('mm1',-.9,-1.0),('mm0',1.05,-.15),('mm2',1.0,-1.0)): t.append(im(n,x,y))
    for n,x,y in (('un0',4.55,.95),('un0',6.0,.45),('un2',5.0,-.15),('un2',6.55,-.6),('un1',4.6,-1.0)): t.append(im(n,x,y))
    for n,x,y in (('un0',10.3,.75),('un2',12.2,.15),('un1',10.6,-.8)): t.append(im(n,x,y)+r'\fill[quo] (%.2f,%.2f) circle(1.6pt);'%(x,y-.5))
    t.append(r'''\draw[levl,ar] (2.25,0)--(3.35,0) node[midway,above,kp,text=lev]{方程式} node[midway,below,kp,text=lev]{$K=-1$};
\draw[orbl,ar] (7.85,0)--(9.15,0) node[midway,above,kp,text=orb]{対称性} node[midway,below,kp,text=orb]{$\Diff$};
\draw[orbl,smallar] (5.05,1.1) to[bend left=25] (5.75,.85);\draw[orbl,smallar] (5.6,-.0) to[bend left=25] (6.4,-.25);
\node[kp] at (0,-1.95){計量の全体};\node[kp] at (5.6,-1.95){曲率が $-1$ の計量};\node[kp] at (11.3,-1.95){モジュライ空間 $\cM_g$};''')
    open('recipe.tex','w').write('\n'.join(t))
if __name__=="__main__":
    for a in sys.argv[1:]: globals()[a]()
