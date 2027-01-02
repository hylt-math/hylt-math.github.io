from common4 import *
def triple():
    f=Flat(1.)
    def disc(s,c,a,b,col): 
        c,a,b=map(np.array,(c,a,b));s.surf(lambda u,v:tuple(c[i]+u*(np.cos(v)*a[i]+np.sin(v)*b[i]) for i in range(3)),(0,1),(0,2*np.pi),col,alpha=.62,amb=.65,occl=False,spec=.05)
    s=Scene(5.6,4.4,az=33,el=22,scale=1.45)
    disc(s,(0,0,0),(1.2,0,0),(0,1.2,0),'#f0a860');disc(s,(0,0,0),(1.1,0,0),(0,0,1.1),'#8fb2ea');disc(s,(0,0,0),(0,1.1,0),(0,0,1.1),'#8fcdb6')
    s.dot((0,0,0),'circle,fill=bad,inner sep=2.2pt');put(f,s,'tri0',-4.6,0);kp(f,-4.6,-2.5,r'ふつうの積：3 つが 1 点で出会う所')
    s=Scene(8.2,4.4,az=33,el=22,scale=1.25);s.ball((0,0,0),.95,'#cfd6e4',amb=.5)
    def unit(v): v=np.array(v,float);return v/np.linalg.norm(v)
    for v,col in (((.55,-1,.35),'#f0a860'),((.25,1,.5),'#8fb2ea'),((1,.25,-.75),'#8fcdb6')):
        n=unit(v);t=unit(np.cross(n,(0,0,1))+.3*n);a=unit(np.cross(n,(.2,.1,1)));b=unit(.75*n+.66*np.cross(n,a));p=.95*n;disc(s,p+.25*n,.72*a,.72*b,col);s.dot(p,'circle,fill=bad,inner sep=2.2pt')
    put(f,s,'tri1',3.6,0);kp(f,3.6,-2.5,r'量子補正：正則な球面が 3 つをつなぐ');f.save('triple')
def wheel():
    f=Flat(1.)
    for k,(n,x) in enumerate(((1,-5.4),(2,-.4),(3,5.2))):
        R=[.95,1.15,1.35][k];a=[np.pi/2-2*np.pi*i/(n+1) for i in range(n+1)];lab=['$1$','$H$','$H^2$','$H^3$']
        for i in range(n+1): f.raw(r'\node[circle,draw=quo,fill=quo!10,line width=.9pt,minimum size=8.5mm,inner sep=0pt] (w%d%d) at (%.3f,%.3f){\small %s};'%(k,i,x+R*np.cos(a[i]),R*np.sin(a[i]),lab[i]))
        for i in range(n+1):
            last=i==n;f.raw(r'\draw[-{Stealth[length=2mm]},%s,line width=1pt] (w%d%d) to[bend left=%d]%s (w%d%d);'%('bad' if last else 'orb',k,i,42 if n==1 else 18,(r' node[midway,%s,font=\small,text=bad]{$\times q$}'%('left' if n>1 else 'left')) if last else (r' node[midway,%s,font=\small,text=orb]{$*H$}'%('right' if i==0 else ('below' if n==2 or i==1 and False else ('right' if i==1 else 'left')))),k,(i+1)%(n+1)))
        kp(f,x,-2.15,r'$\CP^%d$'%n)
    f.save('wheel')
def m04():
    f=Flat(1.)
    s=Scene(4.0,4.0,az=25,el=18,scale=1.5);s.surf(sphere(1),(0,np.pi),(0,2*np.pi),'#a9d8c8',amb=.5)
    Q=[(0,0,1),sp(1.25,np.array(1.35),1.),sp(1.85,np.array(-.55),1.)]
    for q in Q: s.dot(q,'circle,fill=bad,inner sep=2.3pt')
    g=sp(1.75,np.array(.95),1.);s.dot(g,'circle,fill=black,inner sep=1.7pt');put(f,s,'m4s',0,0)
    COL=[('1','bad'),('2','lev'),('3','orb'),('4','quo')]
    def pair(k,x,y,L,cap):
        s=Scene(3.3,1.9,az=-90,el=8,scale=.75);s.ball((-.85,0,0),.85,'#c9d6f0',amb=.55);s.ball((.85,0,0),.85,'#c9d6f0',amb=.55)
        put(f,s,'m4p%d'%k,x,y);r=.75
        for (a,b),l in zip(((-1.25,.35),(-1.2,-.38),(1.25,.35),(1.2,-.38)),L): f.raw(r'\fill (%.2f,%.2f) circle(1.6pt);\node[font=\small] at (%.2f,%.2f){$%s$};'%(x+r*a,y+r*b,x+r*a+(.17 if a<0 else -.17)*1.3,y+r*b,l))
        f.raw(r'\fill[bad] (%.2f,%.2f) circle(1.9pt);'%(x,y));kp(f,x,y-1.0,cap)
    pair(0,-5.0,1.4,'1423',r'$\lambda=0$：$14\,|\,23$');pair(1,5.0,1.4,'1324'.replace('1324','2413'),r'$\lambda=1$：$24\,|\,13$');pair(2,-5.0,-1.5,'3412',r'$\lambda=\infty$：$34\,|\,12$')
    s=Scene(1.9,1.9,az=-90,el=8,scale=.8);s.ball((0,0,0),.95,'#c9d6f0',amb=.55);put(f,s,'m4g',5.0,-1.45)
    for (a,b),l in zip(((-.3,.35),(.3,.38),(-.35,-.3),(.28,-.35)),'1234'): f.raw(r'\fill (%.2f,%.2f) circle(1.6pt);\node[font=\small] at (%.2f,%.2f){$%s$};'%(5+a,-1.45+b,5+a+.18,-1.45+b,l))
    kp(f,5.0,-2.5,r'ふつうの $\lambda$')
    pr=lambda q:tuple(s0.proj(np.array(q,float))[0]);s0=Scene(4.0,4.0,az=25,el=18,scale=1.5)
    for q,(x,y) in zip(Q,((-3.35,1.4),(3.35,1.4),(-3.35,-1.5))): a=pr(q);f.raw(r'\draw[black!55,smallar] (%.2f,%.2f)--(%.2f,%.2f);'%(x,y,a[0]+(.12 if x>0 else -.12),a[1]+.05))
    a=pr(g);f.raw(r'\draw[black!55,smallar] (4.0,-1.35)--(%.2f,%.2f);'%(a[0]+.1,a[1]-.05));kp(f,0,-2.15,r'複比 $\lambda$ の球面 $\bM_{0,4}$');f.save('m04')
def assoc():
    f=Flat(1.)
    def tr(x,L,cap):
        for c,ll,sg in ((x-1.0,L[:2],-1),(x+1.0,L[2:],1)):
            f.raw(r'\shade[ball color=orb!35] (%.2f,0) circle(.62);'%c)
            for y,l in zip((.75,-.75),ll): f.raw(r'\draw[line width=.9pt] (%.2f,%.2f)--(%.2f,%.2f) node[%s]{$%s$};\fill (%.2f,%.2f) circle(1.5pt);'%(c+sg*.5,y*.5,c+sg*1.15,y*1.15,'left' if sg<0 else 'right',l,c+sg*.5,y*.5))
        f.raw(r'\draw[bad,line width=1.1pt] (%.2f,0)--(%.2f,0) node[midway,above,font=\scriptsize,text=bad]{$e_i\ \ e^i$};'%(x-.38,x+.38));kp(f,x,-1.5,cap)
    tr(-4.9,['a','b','c','d'],r'$((a*b)*c,\;d)$');tr(4.9,['b','c','a','d'],r'$((b*c)*a,\;d)$')
    f.raw(r'\shade[ball color=quo!35] (0,0) circle(.85);');
    for (x,y),l,p in (((-.6,.6),'a','left'),((-.6,-.6),'b','left'),((.6,.6),'c','right'),((.6,-.6),'d','right')): f.raw(r'\draw[line width=.9pt] (%.2f,%.2f)--(%.2f,%.2f) node[%s]{$%s$};\fill (%.2f,%.2f) circle(1.5pt);'%(.75*x,.75*y,1.75*x,1.75*y,p,l,.75*x,.75*y))
    kp(f,0,-1.5,r'4 点の複比 $\lambda$ を止めて数える');f.raw(r'\draw[ar,draw=quo] (-1.35,0)--(-2.15,0) node[midway,above,kp,text=quo]{$\lambda\to\infty$};\draw[ar,draw=quo] (1.35,0)--(2.15,0) node[midway,above,kp,text=quo]{$\lambda\to0$};');f.save('assoc')
def disks():
    f=Flat(1.)
    V=np.array([[0,0],[3.6,0],[0,3.6]])*.95;c=V.mean(0)
    f.raw(r'\begin{scope}[shift={(-7.0,-1.6)}]\filldraw[fill=quo!7,draw=black!70,line width=.9pt] (%.2f,%.2f)--(%.2f,%.2f)--(%.2f,%.2f)--cycle;'%tuple(V.ravel()))
    for (a,b),l,p in (((0,1),r'$x_2$','right'),((0,2),r'$x_1$','above'),((1,2),r'$\frac q{x_1x_2}$','below right=-2pt')): m=(V[a]+V[b])/2;f.raw(r'\draw[lev,line width=1.8pt] (%.2f,%.2f)--(%.2f,%.2f) node[midway,%s,font=\small,text=lev]{%s};\fill[lev] (%.2f,%.2f) circle(1.6pt);'%(*c,*m,p,l,*m))
    f.raw(r'\fill (%.2f,%.2f) circle(2.2pt);\end{scope}'%tuple(c));kp(f,-5.3,-2.35,r'$\CP^2$：真ん中の点の上のトーラスに、\\円板が 3 枚張れる','anchor=north,yshift=7pt')
    s=Scene(4.0,4.0,az=30,el=16,scale=1.5)
    s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.5,colf=lambda u,v,X,Y,Z:np.where((Z>0)[...,None],rgb('#f0b070'),rgb('#9dbcf0')))
    s.curve(sp(np.full(200,np.pi/2),np.linspace(0,2*np.pi,200),1.005),'draw=black,line width=1.3pt');s.label((0,0,1),'$x$','above=1pt,text=lev');s.label((0,0,-1),r'$\frac qx$','below=0pt,text=orb');put(f,s,'disk1',0,.1);kp(f,0,-2.35,r'$\CP^1$：赤道に、円板が 2 枚張れる')
    n=420;L=1.5;g=np.linspace(-L,L,n);X,Y=np.meshgrid(g,g);z=X+1j*Y;png(phasecol(z**3-1)[::-1],'disk2.png');img(f,5.3,.1,'disk2.png',3.4);f.raw(r'\draw[black!50] (3.6,-1.6) rectangle (7.0,1.8);')
    for k in range(3): w=np.exp(2j*np.pi*k/3)*1.7/1.5;f.raw(r'\node[circle,draw=black,line width=1pt,inner sep=3pt] at (%.3f,%.3f){};'%(5.3+w.real,.1+w.imag))
    kp(f,5.3,-2.35,r'$x^3-q$ の零点 3 個が、\\$H*$ の固有値（$q=1$）','anchor=north,yshift=7pt');f.save('disks')
def genus():
    f=Flat(1.);t=np.linspace(0,2*np.pi,400)
    c=lambda x:np.stack([x+.95*np.cos(t),.72*np.sin(t),0*t],-1)
    V,F=tubes([(c(-1.25),.36),(c(1.25),.36)],h=.035,k=12)
    s=Scene(7.6,3.8,az=-72,el=50,scale=1.28);s.mesh(V,F,'#b9cff2')
    from mesh import sect
    for x in (-.0,): 
        for q in sect(V,F,lambda P:P[:,0]-x): s.curve(q*1.0,'draw=bad,line width=1pt')
    for x0 in (-1.25,1.25):
        W,G=cut(V,F,lambda P:P[:,1]>0) ;
        for q in sect(W,G,lambda P,x0=x0:P[:,0]-x0): s.curve(q,'draw=bad,line width=1pt')
    put(f,s,'genus',-3.9,0);kp(f,-3.9,-2.2,r'種数 $2$ の曲面を、赤い円で切る')
    f.raw(r'\begin{scope}[shift={(3.9,.35)}]\node[draw=orb,fill=orb!8,rounded corners=3pt,inner sep=4pt] (e) at (0,0){$\mathcal E=\sum_i e_i*e^i$};\node[kp] at (0,-.62){取っ手 1 つで、$\mathcal E$ を 1 回掛ける};\node at (0,-1.6){$\inn{a_1,\dots,a_m}_g=\displaystyle\int_M a_1*\cdots*a_m*\mathcal E^{\,g}$};\end{scope}');f.save('genus')
if __name__=='__main__': run(globals())
