from common3 import *
from g3 import pil,tet,box,checker,levmesh,K,PI
def band():
    f=Flat(1.)
    f.raw(r'\fill[orb!10] (-2.6,-.3) rectangle (2.6,.3);\draw[orb!50] (-2.6,-.3)--(2.6,-.3) (-2.6,.3)--(2.6,.3);\draw[orbl,ar,line width=1.2pt] (-2.6,0)--(2.75,0) node[right]{$\gamma$};')
    for x in np.arange(-2.3,2.5,.46): f.raw(r'\draw[draw=orb,line width=.8pt,-{Stealth[length=1.5mm,width=1.2mm]}] (%.2f,.27)--(%.2f,-.27);'%(x,x))
    f.raw(r'\draw[levl,ar,line width=1.2pt] (.9,-1.35) .. controls (.8,-.6) and (1.05,.5) .. (.95,1.35) node[above]{$\beta$};')
    f.raw(r'\node[kp] at (-1.6,.85){$\gamma$ の帯の中だけで、\\接続に $-\frac t2N\psi\,\dd n$ を足す};\node[kp] at (0,-1.75){横切る道の行列に、$e^{tN/2}$ が掛かる};')
    f.raw(r'\begin{scope}[shift={(6.3,0)}]\fill[orb!10] (-2.1,-.9) rectangle (2.1,-.3);\fill[orb!10] (-2.1,.3) rectangle (2.1,.9);\draw[orbl] (-2.1,-.3)--(2.1,-.3) (-2.1,.3)--(2.1,.3);\draw[levl,line width=1.2pt] (0,-1.2)--(0,-.3);\draw[levl,ar,line width=1.2pt] (0,.3)--(0,1.3) node[above]{$\beta$};')
    for x in np.arange(-1.8,1.9,.45): f.raw(r'\draw[draw=quo,line width=.9pt,-{Stealth[length=1.5mm,width=1.2mm]}] (%.2f,-.26) .. controls (%.2f,0) .. (%.2f,.26);'%(x,x+.02,x))
    f.raw(r'\node[kp] at (0,-1.75){同じことを、切って貼り直すとみる。\\貼り合わせに $e^{tN/2}$ を挟む};\node[text=quo,font=\small] at (2.55,0){$e^{tN/2}$};\end{scope}');f.save('band')
def twist():
    f=Flat(1.);k=.4;V,F=levmesh(k,n=110);V,F=cut(V,F,lambda V:(np.abs(V)<1.999).all(1)&((V**2).sum(1)<8.5))
    for i in range(3):
        s=Scene(4.5,4.2,az=28,el=20,scale=1.05);s.mesh(V,F,PALE if 0 else '#bfe0d2',amb=.55)
        for c in np.arange(-1.25,1.3,.25):
            for q in sect(V,F,lambda P,i=i,c=c:P[:,i]-c-1e-4)[:1]: s.curve(q,'draw=%s,line width=.8pt'%['orb','lev','pur'][i],bias=.06,hid=None)
        q=sect(V,F,lambda P,i=i:P[:,i]-.25*0-1e-4)[0];v=s.vis(q,.06);put(f,s,'tw%d'%i,4.75*i,0)
        f.raw(r'\node[kp] at (%.2f,-2.2){%s};'%(4.75*i,[r'$a$ に沿うねじり（$x$ が一定）',r'$b$ に沿うねじり（$y$ が一定）',r'$ab$ に沿うねじり（$z$ が一定）'][i]))
    f.save('twist')
def resolve():
    f=Flat(1.)
    f.raw(r'\draw[orbl,ar,line width=1.2pt] (-1.1,0)--(1.15,0) node[right]{$\alpha$};\draw[levl,ar,line width=1.2pt] (0,-1.1)--(0,1.15) node[above]{$\beta$};\fill (0,0) circle(1.6pt) node[below right]{$p$};\node at (2.35,0){$\longrightarrow$};')
    f.raw(r'\begin{scope}[shift={(4.3,0)}]\draw[orbl,line width=1.2pt] (-1.1,0)--(-.35,0) ..controls (-.1,0) and (0,.1).. (0,.35);\draw[levl,ar,line width=1.2pt] (0,.3)--(0,1.15);\draw[levl,line width=1.2pt] (0,-1.1)--(0,-.35) ..controls (0,-.1) and (.1,0).. (.35,0);\draw[orbl,ar,line width=1.2pt] (.3,0)--(1.15,0);\node[kp] at (0,-1.5){$\alpha_p\beta$};\end{scope}\node at (6.25,0){$-$};')
    f.raw(r'\begin{scope}[shift={(8.2,0)}]\draw[orbl,line width=1.2pt] (-1.1,0)--(-.35,0) ..controls (-.1,0) and (0,-.1).. (0,-.35);\draw[levl,ar,line width=1.2pt] (0,-.3)--(0,-1.15);\draw[levl,line width=1.2pt] (0,1.1)--(0,.35) ..controls (0,.1) and (.1,0).. (.35,0);\draw[orbl,ar,line width=1.2pt] (.3,0)--(1.15,0);\node[kp] at (0,-1.5){$\alpha_p\beta^{-1}$};\end{scope}');f.save('resolve')
def thetasurf(h=.035):
    t=np.linspace(0,2*np.pi,300);c=[(np.stack([1.75*np.cos(t),1.0*np.sin(t),0*t],-1),.36+0*t)];y=np.linspace(-1,1,140);c.append((np.stack([0*y,y,0*y],-1),.36+0*y));return tubes(c,k=12,h=h)
def genus2tet():
    f=Flat(1.);V,F=thetasurf();s=Scene(5.6,3.9,az=-90,el=50,scale=1.1);
    col=np.where((V[:,1]>0)[:,None],rgb('#a8c4ee'),rgb('#cfdcf4'));s.mesh(V,F,col,amb=.5)
    for x,l in ((-1.75,1),(0,2),(1.75,3)):
        W,G=V,F;c=sect(V,F,lambda P:P[:,1]-1e-4)
        q=min(c,key=lambda q:abs(q[:,0].mean()-x));s.curve(q,'draw=bad,line width=1.2pt',bias=.1)
        s.label((x,-.02,.0),r'$\gamma_%d$'%l,['left=12pt','right=11pt','right=12pt'][l-1],st='text=bad')
    s.label((0,1.5,0),'$P$','above=3pt');s.label((0,-1.45,0),"$P'$",'below=2pt')
    put(f,s,'g2t',0,0);f.raw(r'\draw[ar,black!60] (3.0,0)--(4.0,0) node[midway,above,kp]{角度};')
    s=Scene(4.4,4.2,az=24,el=17,scale=.82,center=(PI/2,PI/2,PI/2));box(s,0,PI);tet(s);P=(1.9,1.5,1.6);s.dot(P,'circle,fill=bad,inner sep=1.6pt');s.label(P,r'$(\theta_1,\theta_2,\theta_3)$','right=1pt',st='fill=white,fill opacity=.8,text opacity=1,inner sep=1pt');put(f,s,'g2u',6.2,0)
    s=Scene(3.2,2.6,az=-70,el=38,scale=.8);R=(1.15,.45);s.surf(lambda u,v:((R[0]+R[1]*np.cos(v))*np.cos(u),(R[0]+R[1]*np.cos(v))*np.sin(u),R[1]*np.sin(v)),(0,2*PI),(0,2*PI),'#9db9ea',lines=(np.arange(0,2*PI,PI/6),np.arange(0,2*PI,PI/3),.012,'#2456B8'));put(f,s,'g2v',10.4,.2)
    f.raw(r'\draw[smallar,black!60] (8.95,.25)--(8.3,.15);\node[kp] at (10.4,-1.45){中の点の上に\\3 次元トーラス（ねじり方）};');f.save('genus2tet')
def dotsbox(s,pts,rad,col='#15795F'):
    for p in pts: s.ball(p,rad,col,amb=.5)
adm=lambda a,b,c,k:(a+b+c)%2==0 and abs(a-b)<=c<=a+b and a+b+c<=2*k
def lattice():
    f=Flat(1.)
    for i,k in enumerate((1,2,3,5)):
        s=Scene(3.9,3.7,az=24,el=17,scale=.78,center=(PI/2,PI/2,PI/2));tet(s,alpha=.28);P=[np.array((a,b,c))*PI/k for a in range(k+1) for b in range(k+1) for c in range(k+1) if adm(a,b,c,k)]
        dotsbox(s,P,.1 if k<5 else .085);put(f,s,'lat%d'%k,3.75*i,0);f.raw(r'\node[kp] at (%.2f,-2.0){$k=%d$：%d 個};'%(3.75*i,k,len(P)))
    f.save('lattice')
def dumb():
    f=Flat(1.);f.raw(r'\begin{scope}[shift={(-.3,0)},line width=1pt]\draw (0,1.15) circle(.0);\draw[orb] (-1.1,0) to[out=80,in=100] (1.1,0) (-1.1,0)--(1.1,0) (-1.1,0) to[out=-80,in=-100] (1.1,0);\fill (-1.1,0) circle(2pt) (1.1,0) circle(2pt);\node[above,font=\small] at (0,.6){$\theta_1$};\node[above,font=\small] at (0,-.02){$\theta_2$};\node[below,font=\small] at (0,-.62){$\theta_3$};\end{scope}')
    s=Scene(3.9,3.6,az=24,el=17,scale=.76,center=(PI/2,PI/2,PI/2));box(s,0,PI);tet(s);put(f,s,'du0',3.1,0)
    f.raw(r'\begin{scope}[shift={(7.3,0)},line width=1pt]\draw[orb] (-.55,0)--(.55,0) (-1.05,0) circle(.5) (1.05,0) circle(.5);\fill (-.55,0) circle(2pt) (.55,0) circle(2pt);\node[left,font=\small] at (-1.55,0){$\theta_1$};\node[right,font=\small] at (1.55,0){$\theta_2$};\node[above,font=\small] at (0,0){$\theta_3$};\end{scope}')
    s=Scene(3.9,3.6,az=24,el=17,scale=.76,center=(PI/2,PI/2,PI/2));box(s,0,PI);B=[(0,0,0),(PI,0,0),(PI,PI,0),(0,PI,0)];A=(PI/2,PI/2,PI)
    for i in range(4):
        a,b,c=[np.array(q,float) for q in(A,B[i],B[(i+1)%4])];s.surf(lambda u,v,a=a,b=b,c=c:tuple(a[k]*(1-u)+u*((1-v)*b[k]+v*c[k]) for k in range(3)),(0,1),(0,1),'#8fd0b8',alpha=.5,amb=.7,spec=.05)
    s.surf(lambda u,v:(u,v,0*u),(0,PI),(0,PI),'#8fd0b8',alpha=.5,amb=.7)
    for i in range(4): s.curve(np.linspace(B[i],B[(i+1)%4],30),'draw=quo,line width=1pt',hid='densely dashed,opacity=.6');s.curve(np.linspace(B[i],A,30),'draw=quo,line width=1pt',hid='densely dashed,opacity=.6')
    put(f,s,'du1',11.2,0);f.save('dumb')
def strings():
    f=Flat(1.);k=6;n=k+2
    f.raw(r'\node[kp,right] at (-.3,1.45){$k=6$。番号 $0,1,\dots,6$ の点を 1 列に並べた弦の振動};')
    for j in range(1,5):
        y=0;x0=(j-1)*3.7;t=np.linspace(0,n,120)
        f.raw(r'\draw[black!30] (%.2f,0)--(%.2f,0);'%(x0,x0+3.2));f.path(np.stack([x0+t*3.2/n,.85*np.sin(np.pi*j*t/n)],-1),'orb!55,line width=.7pt')
        for a in range(k+1): h=.85*np.sin(np.pi*j*(a+1)/n);f.raw(r'\draw[orb] (%.3f,0)--(%.3f,%.3f);\fill[orb] (%.3f,%.3f) circle(1.7pt);'%(x0+(a+1)*3.2/n,x0+(a+1)*3.2/n,h,x0+(a+1)*3.2/n,h))
        f.raw(r'\fill (%.2f,0) circle(1.2pt) (%.2f,0) circle(1.2pt);\node[kp] at (%.2f,-1.3){$j=%d$};'%(x0,x0+3.2,x0+1.6,j))
    for a in range(k+1): f.raw(r'\node[font=\scriptsize,text=black!60] at (%.3f,%.2f){$%d$};'%((a+1)*3.2/n,-.22,a))
    f.save('strings')
if __name__=='__main__': run(globals())
