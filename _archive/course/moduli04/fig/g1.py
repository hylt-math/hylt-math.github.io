from common4 import *
def conics():
    f=Flat(1.);P=np.array([[-1.25,-.75],[1.45,-.95],[1.05,1.0],[-.75,.85]])
    def ln(a,b): return lambda X,Y:(b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0])
    L=lambda i,j:ln(P[i],P[j])
    Q=[lambda X,Y:L(0,1)(X,Y)*L(2,3)(X,Y),lambda X,Y:L(0,2)(X,Y)*L(1,3)(X,Y),lambda X,Y:L(0,3)(X,Y)*L(1,2)(X,Y)]
    box=(-3.3,3.3,-2.45,2.45);f.raw(r'\begin{scope}\clip[rounded corners=5pt] (-3.3,-2.45) rectangle (3.3,2.45);')
    X=np.array([[1.3,.3],[.2,2.1],[2.2,.1]]) # Q2 = a Q0 + b Q1
    A=np.array([[q(*x) for q in Q] for x in X]);ns=np.linalg.svd(A)[2][-1];a,b=-ns[0]/ns[2],-ns[1]/ns[2]
    th=np.linspace(0,np.pi,19)[1:-1]
    for t in th: 
        F=lambda X,Y:np.cos(t)*Q[0](X,Y)/3+np.sin(t)*Q[1](X,Y)/3
        for c in cont(F,box): f.path(c,'draw=orb!60,line width=.45pt')
    for q in Q:
        for i,j in ((0,1),(2,3),(0,2),(1,3),(0,3),(1,2)): 
            d=P[j]-P[i];f.path([P[i]-4*d,P[i]+4*d],'draw=bad,line width=1pt')
        break
    f.raw(r'\end{scope}\draw[rounded corners=5pt,black!40] (-3.3,-2.45) rectangle (3.3,2.45);')
    for k,p in enumerate(P): f.dot(p,'circle,draw=black,fill=white,line width=.9pt,inner sep=1.7pt')
    # 右：径数の球面
    s=Scene(4.0,4.0,az=25,el=16,scale=1.55);s.surf(sphere(1),(0,np.pi),(0,2*np.pi),'#cfe5dc',amb=.55)
    s.curve(sp(np.full(300,np.pi/2),np.linspace(0,2*np.pi,300),1.004),'draw=quo,line width=1pt')
    t3=(np.arctan2(b,a)%np.pi)
    for k,(t,l) in enumerate(((0,''),(np.pi/2,''),(t3,''))):
        q=sp(np.pi/2,np.array(2*t+.35),1.0);s.dot(q,'circle,fill=bad,inner sep=2pt')
    put(f,s,'consph',6.6,.1)
    kp(f,0,-2.8,r'4 点を通る 2 次曲線（青）と、2 直線（赤）');kp(f,6.6,-2.8,r'径数の球面。赤い 3 点で、2 直線に割れる');f.save('conics')
def jhol():
    f=Flat(1.);n=8;g=np.linspace(-1,1,n+1)
    def quad(F,x0,y0,sc,title,cap):
        for i in range(n):
            for j in range(n):
                e=[]
                for (a,b),(c,d) in zip(((i,j),(i+1,j),(i+1,j+1),(i,j+1)),((i+1,j),(i+1,j+1),(i,j+1),(i,j))):
                    for t in np.linspace(0,1,6)[:-1]: e.append(F(g[a]+(g[c]-g[a])*t+1j*(g[b]+(g[d]-g[b])*t)))
                e=np.array(e);f.raw(r'\filldraw[fill=%s,draw=black!45,line width=.25pt] '%('orb!22' if (i+j)%2 else 'white')+'--'.join('(%.3f,%.3f)'%(x0+sc*z.real,y0+sc*z.imag) for z in e)+'--cycle;')
        i,j=5,5;e=[F(g[a]+1j*g[b]) for a,b in ((i,j),(i+1,j),(i+1,j+1),(i,j+1))]
        f.raw(r'\filldraw[fill=lev!55,draw=lev,line width=.7pt] '+'--'.join('(%.3f,%.3f)'%(x0+sc*z.real,y0+sc*z.imag) for z in e)+'--cycle;')
        kp(f,x0,y0-2.75,cap)
    quad(lambda z:z,-5.4,0,1.45,'',r'正方形の方眼')
    quad(lambda z:(z*.62+.25*z**2+.30*np.exp(.9*z)-.42),0.1,0,1.15,'',r'正則な写像の像：\\小さい正方形は、正方形に写る')
    quad(lambda z:.75*z+.36*np.conj(z)+.16*z**2,5.4,0,1.35,'',r'正則でない写像の像：\\正方形がつぶれる')
    arrow(f,(-3.6,0),(-2.55,0),lab='$u$');f.raw(r'\draw[ar,black!70] (-4.6,1.75) to[bend left=16] (4.4,1.85);\node at (0,2.75){};');f.save('jhol')
def reparam():
    f=Flat(1.);z=np.linspace(0,np.pi,13)[1:-1]
    for k,l in enumerate((1.,.3,.06)):
        s=Scene(3.9,3.9,az=30,el=28,scale=1.6)
        ul=2*np.arctan(l*np.tan(z/2))
        s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.55,lines=(ul,np.linspace(0,2*np.pi,25),.022,'#5b6472'),colf=lambda u,v,X,Y,Z,l=l:np.where((np.tan(np.clip(u,0,3.1415)/2)/l<1)[...,None],rgb('#f3b778'),rgb('#b9cff2')))
        put(f,s,'rep%d'%k,-5.2+5.2*k,0);kp(f,-5.2+5.2*k,-2.15,[r'$z\mapsto z$',r'$z\mapsto 0.3\,z$',r'$z\mapsto 0.06\,z$'][k])
    f.save('reparam')
def ratmap():
    f=Flat(1.)
    F=[lambda z:(z-.5)/(.5*z+1),lambda z:(z-.55*np.exp(-.3j))*(z-.55*np.exp(1.9j))/((z*np.exp(.4j)+2.6)*(.4*z-1j)),lambda z:(z-.5)*(z-.5*np.exp(2.1j))*(z-.5*np.exp(-2.1j))/(1-.35*z**3)]
    for k in range(3): sphase('rat%d'%k,F[k],f,-4.9+4.3*k,0,R=1.7,el=58,az=40);kp(f,-4.9+4.3*k,-2.1,'%d 次'%(k+1))
    n=400;yy,xx=np.mgrid[0:n,0:n];r=np.hypot(xx-n/2+.5,yy-n/2+.5)/(n/2);t=np.arctan2(-(yy-n/2),xx-n/2);im=np.ones((n,n,4));im[...,:3]=cyc(t);im[...,3]=((r<.98)&(r>.6));png(im,'wheel.png');img(f,7.1,.1,'wheel.png',1.5)
    f.raw(r'\node[kp] at (7.1,.1){偏角};\node[right] at (7.82,.1){\small$1$};\node[above] at (7.1,.8){\small$i$};\node[left] at (6.38,.1){\small$-1$};\node[below] at (7.1,-.62){\small$-i$};');f.save('ratmap')
def recipe():
    f=Flat(1.);rng=np.random.default_rng(3);R=.62
    f.raw(r'\draw[rounded corners=8pt,black!45] (-7.3,-1.75) rectangle (-3.5,1.75);\draw[rounded corners=8pt,draw=lev] (-2.1,-1.75) rectangle (2.5,1.75);\draw[rounded corners=8pt,draw=quo,fill=quo!6] (4.0,-1.75) rectangle (8.0,1.75);')
    def rnd():
        a,b,c,d=(rng.normal(size=4)+1j*rng.normal(size=4));return lambda z:(a*z+b*np.conj(z)/(1+abs(z)**2)+c*np.exp(1j*np.angle(z))*np.minimum(abs(z),1/np.maximum(abs(z),1e-9)))/(1+d*np.conj(z)*.6/(1+abs(z)**2))
    for k,(x,y) in enumerate(((-6.45,.82),(-4.95+.6,.82-.0),(-6.45,-.78),(-4.35,-.78))): sphase('rc%d'%k,rnd(),f,x,y,R=R)
    A=[lambda z:(z-.4)/(.6*z+1),lambda z:(z**2-.5)/(z**2*.3+1j)]
    M=[lambda z:z,lambda z:(z+.7)/(1-.7*z),lambda z:2.6j*z]
    for r in range(2):
        for k in range(3): sphase('rd%d%d'%(r,k),lambda z,r=r,k=k:A[r](M[k](z)),f,-1.3+1.5*k,.82-1.6*r,R=R)
        for k in range(2): f.raw(r'\draw[<->,orb,line width=.8pt,>={Stealth[length=1.5mm]}] (%.2f,%.2f)--+(.28,0);'%(-.69+1.5*k,.82-1.6*r))
    s=Scene(3.7,2.9,az=35,el=40,scale=1.25);h=lambda x,y:.28*np.cos(1.6*x)*np.cos(1.3*y)
    s.surf(lambda u,v:(u,v,h(u,v)),(-1.15,1.15),(-1.15,1.15),'#8fcdb6',amb=.5,lines=(np.linspace(-1.15,1.15,8),np.linspace(-1.15,1.15,8),.014,'#2c8064'));
    for p in ((-.45,.35),(.5,-.3)): s.dot((p[0],p[1],h(*p)),'circle,fill=black,inner sep=1.6pt')
    put(f,s,'rcm',6.0,0)
    arrow(f,(-3.4,0),(-2.2,0),'ar,draw=lev,text=lev',r'方程式','above,kp,text=lev');arrow(f,(2.6,0),(3.9,0),'ar,draw=orb',r'対称性','above,kp,text=orb')
    kp(f,-5.4,-2.15,'写像の全体');kp(f,.2,-2.15,r'正則な写像。青い矢印：同じ曲線の、\\径数の付け替え','anchor=north,yshift=7pt');kp(f,6,-2.15,'モジュライ空間');f.save('recipe')
if __name__=='__main__': run(globals())
