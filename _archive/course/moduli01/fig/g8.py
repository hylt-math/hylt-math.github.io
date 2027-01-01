from r3d import *
import poly,sys
from g4 import pl,heli,cir
T=np.linspace(0,2*np.pi,241)
def f1():
    f=Flat();I=[('ellmini',1.9,'§1','解を並べる'),('cone3',1.9,'§2','割る'),('archi',2.3,'§3','モーメント写像'),('cubemini',2.0,'§4','切って割る'),('hypb',1.7,'§5','安定性'),('pent3',2.2,'§6','多角形'),('eh',2.9,'§7','超ケーラー商')]
    pos=[(0,0),(3.9,1.5),(3.9,-1.5),(7.8,0),(11.7,1.5),(11.7,-1.5),(15.0,0)]
    pos=[(0,0),(3.7,1.55),(3.7,-1.55),(7.4,0),(11.1,1.55),(11.1,-1.55),(14.3,0)]
    for (n,w,a,b),(x,y) in zip(I,pos):
        W=2.5 if n!='eh' else 2.7
        f.raw(r'\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=%.2fcm,minimum height=2.45cm] (%s) at (%.2f,%.2f){};\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=%.2fcm,height=1.65cm,keepaspectratio]{fig/%s.png}};\node[kp] at (%.2f,%.2f){\textbf{%s} %s};'%(W,n,x,y,x,y+.25,w,n,x,y-.95,a,b))
    for a,b in (('ellmini','cone3'),('ellmini','archi'),('cone3','cubemini'),('archi','cubemini'),('cubemini','hypb'),('cubemini','pent3'),('hypb','pent3'),('hypb','eh'),('cubemini','eh')):
        st=',densely dashed' if (a,b)==('cubemini','eh') else '';f.raw(r'\draw[ar,black!60%s] (%s)--(%s);'%(st,a,b))
    f.save('roadmap')
    s=Scene(3,3,az=28,el=20,scale=1.6,center=(.5,.5,.5),dpi=300)
    # 立方体のミニ画像
    from g4 import CUBE
    W=poly.cut(CUBE,np.array([1,1,1.]),1.45);c=W.mean(0);n=len(W)
    for k in range(n):
        p,q=W[k],W[(k+1)%n];s.surf(lambda u,v,p=p,q=q:tuple(c[i]+u*((1-v)*(p-c)[i]+v*(q-c)[i]) for i in range(3)),(0,1),(0,1),'#f0b27a',1,amb=.85,spec=0);s.tube(np.linspace(p,q,40),.02,'#c8600a')
    E=[(a,b) for a in np.ndindex(2,2,2) for b in np.ndindex(2,2,2) if sum(abs(np.array(a)-b))==1 and a<b]
    for a,b in E: s.tube(np.linspace(np.array(a,float),np.array(b,float),40),.014,'#777777')
    s.image('cubemini.png')
def f2():
    s=Scene(5.2,5.0,az=-60,el=70,scale=.98);t=np.linspace(0,2*np.pi,900);r=2**-.5
    X=np.stack([r*np.cos(2*t),r*np.sin(2*t),r*np.cos(3*t),r*np.sin(3*t)],-1);P=X[:,:3]/(1-X[:,3:]);s.tube(P,.11,BLUE,closed=True)
    s.save('trefoil')
def f3():
    f=Flat(1.1);b,a=2.4,1.2
    f.raw(r'\fill[quo!12] (0,0)--(2.64,0)--(0,2.64)--cycle;\draw[quol] (0,0)--(2.64,0)--(0,2.64)--cycle;\draw[lev,densely dashed,line width=1pt] (-.3,1.32)--(1.7,1.32) node[right]{$x_2=a$};\node[kp] at (1.2,-.5){$\CP^2$ の三角形};\draw[ar] (3.2,1)--(4.1,1);\begin{scope}[shift={(4.8,0)}]\fill[quo!12] (0,0)--(2.64,0)--(1.32,1.32)--(0,1.32)--cycle;\draw[quol] (0,1.32)--(0,0)--(2.64,0)--(1.32,1.32);\draw[badl,line width=1.4pt] (0,1.32)--(1.32,1.32);\node[below] at (1.3,0){$b$};\node[left] at (0,.66){$a$};\node[right] at (2.05,.8){$a$};\node[above,bad] at (.6,1.32){$b-a$};\node[kp] at (1.3,-.75){台形 $\Delta$};\end{scope}');f.save('trap')
def graph(f,F,a,b,X,Y,st,n=120,y0=0): 
    u=np.linspace(a,b,n);f.path(np.stack([u*X,F(u)*Y+y0],-1),st)
def f4():
    f=Flat();V=lambda c:np.where(c<1,c*c/2,np.where(c<2,c*c/2-1.5*(c-1)**2,(3-c)**2/2));X,Y=2.3,2.6
    f.raw(r'\fill[lev!12] (0,0)--'+'--'.join('(%.3f,%.3f)'%(c*X,V(np.array(c))*Y) for c in np.linspace(0,3,90))+'--cycle;')
    f.raw(r'\draw[ar] (0,0)--(%.2f,0) node[right]{$c$};\draw[ar] (0,0)--(0,2.5) node[above]{$V(c)$};'%(3*X+.4));graph(f,V,0,3,X,Y,'levl,line width=1.3pt')
    for c in (1,2,3): f.raw(r'\draw[black!40,densely dotted] (%.2f,0)--(%.2f,2.1);\node[below] at (%.2f,0){$%d$};'%(c*X,c*X,c*X,c))
    f.raw(r'\node[left] at (0,%.2f){$\frac34$};\draw (-.06,%.2f)--(.06,%.2f);\node[kp] at (%.2f,.35){$\frac{c^2}2$};\node[kp] at (%.2f,.7){$-c^2+3c-\frac32$};\node[kp] at (%.2f,.95){$\frac{(3-c)^2}2$};'%(.75*Y,.75*Y,.75*Y,.72*X,1.5*X,2.62*X));f.save('vcube')
def f5():
    f=Flat();TET=[((-1,0,0),0),((0,-1,0),0),((0,0,-1),0),((1,1,1),1)]
    for i,c in enumerate((.25,.5,.75)):
        s=Scene(4,4,az=36,el=14,scale=2.3,center=(.3,.3,.33));o=(i*4.3,0);W=poly.cut(TET,(0,1,1),c)
        poly.draw(f.tz,s,TET,fill=None,st='black!60',off=o,vst=None);P=[s.proj(w)[0] for w in W];f.raw(r'\fill[lev!45,fill opacity=.75] %s--cycle;\draw[levl] %s--cycle;\node[kp] at (%.2f,-1.5){$c=%g$};'%(pl(P,o),pl(P,o),o[0],c))
    f.save('tetra')
def f6():
    f=Flat(.72);sc=.72
    for i,c in enumerate((-1,1)):
        x=i*7.2;k=2 if c>0 else 0
        P=[(0,0),(4.4,0),(4.4,4.4),(0,4.4)] if k==0 else [(2,0),(4.4,0),(4.4,4.4),(0,4.4),(0,2)]
        f.raw(r'\fill[%s!10] '%('bad' if k==0 else 'quo')+'--'.join('(%.2f,%.2f)'%((x+a)*sc,b*sc) for a,b in P)+'--cycle;')
        for a in range(5):
            for b in range(5):
                if (a+b)%2==0: f.raw(r'\fill[black!65] (%.2f,%.2f) circle(1.3pt);'%((x+a)*sc,b*sc))
        f.raw(r'\draw[quol] (%.2f,0)--(%.2f,0) (%.2f,%.2f)--(%.2f,%.2f);'%((x+k)*sc,(x+4.4)*sc,x*sc,k*sc,x*sc,4.4*sc))
        if k==0: f.raw(r'\draw[ar,orb,line width=1.2pt] (%.2f,0)--+(%.2f,0);\draw[ar,orb,line width=1.2pt] (%.2f,0)--+(0,%.2f);\fill[bad] (%.2f,%.2f) circle(2.6pt);'%(x*sc,2*sc,x*sc,2*sc,(x+1)*sc,sc))
        else: f.raw(r'\draw[badl,line width=1.4pt] (%.2f,0)--(%.2f,%.2f) node[midway,below left]{$E$};\draw[ar,orb,line width=1.2pt] (%.2f,0)--+(%.2f,0);\draw[ar,orb,line width=1.2pt] (%.2f,0)--+(%.2f,%.2f);'%((x+2)*sc,x*sc,2*sc,(x+2)*sc,2*sc,(x+2)*sc,-sc,sc))
        f.raw(r'\node[kp] at (%.2f,-.55){%s};'%((x+2.2)*sc,'$c<0$：$\\C^2/\\{\\pm1\\}$' if k==0 else '$c>0$：$\\cO(-2)$'))
    f.save('m2')
def f7():
    s=Scene(5.4,7.2,az=-62,el=16,scale=1.55,center=(0,0,-.55));h=.95;zz=-2.55
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),h*t),(-1,1),(-np.pi/2,np.pi/2),'#bfe0d4',1,amb=.62,spec=.05,back='#9cc7b8',lines=([],list(np.linspace(-np.pi/2,np.pi/2,13)),.014,'#6fae9b'))
    s.tube([(0,0,h*z) for z in np.linspace(-np.pi/2,np.pi/2,80)],.026,RED,occl=False)
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),0*r+zz),(0,1),(0,2*np.pi),'#f3efe6',1,amb=.9,spec=0);s.curve(cir(1,zz),'black!50',hid=None)
    t=np.linspace(-.86,.86,600);x,y=t*t,t**3;ok=x*x+y*y<1;t,x,y=t[ok],x[ok],y[ok]
    s.curve(np.stack([x,y,h*np.arctan(t)+.0],-1),'draw=orb,line width=1.8pt',hid='opacity=.4',bias=.09);s.curve(np.stack([x,y,0*x+zz+.012],-1),'draw=orb,line width=1.7pt',hid=None)
    s.dot((0,0,zz+.012),'circle,fill=bad,inner sep=1.6pt');s.dot((0,0,0),'circle,fill=white,draw=bad,line width=.9pt,inner sep=1.7pt');s.save('cusp')
def f8():
    f=Flat();f.raw(r'\draw[ar] (-2,0)--(3.2,0) node[right]{$s$};\draw[ar] (0,-.1)--(0,2.5) node[above]{$|gAg^{-1}|^2$};\draw[black!50,densely dashed] (-2,.7)--(3.1,.7) node[right]{$2|a|^2$};');u=np.linspace(-2,.13,80);f.path(np.stack([u,.7+np.exp(4*u*.8)*1.1],-1),'orbl,line width=1.2pt') if False else 0
    u=np.linspace(-1.95,.95,90);F=.7+.45*np.exp(1.45*u);f.path(np.stack([u,F],-1),'orbl,line width=1.3pt');f.raw(r'\node[kp,text=bad] at (-1.6,1.15){底に届かない};');f.save('jordan')
def f9():
    f=Flat();f.raw(r'\fill[quo!14] (0,0)--(2.6,0)--(2.6,2.4)--(0,2.4)--cycle;\fill[lev!16] (0,0)--(0,2.4)--(-2.4,2.4)--cycle;\draw[quol,ar] (0,0)--(1.5,0) node[below]{$w_1=w_2$};\draw[quol,ar] (0,0)--(0,1.5) node[right]{$w_3$};\draw[quol,ar] (0,0)--(-1.5,1.5) node[left]{$w_4$};\draw[bad,densely dashed] (0,1.5)--(0,2.5);\draw[bad,densely dashed] (1.5,0)--(2.7,0) (-1.5,1.5)--(-2.5,2.5);\node[kp] at (1.72,1.7){$\CP^2$ を 1 点で\\ブローアップ};\node[kp] at (-.85,1.95){$\CP^2$};\fill (0,0) circle(1.5pt) node[below left]{$0$};\node[kp,text=bad] at (0,2.75){壁};');f.save('chamber')
def f10():
    f=Flat();A=3.0
    f.raw(r'\fill[quo!10] (0,0)--(3,0)--(0,3)--cycle;')
    # 点 (x1,x2)=(|z1|^2,|z2|^2)/|z|^2。μ=x1+2x2
    for c in (.5,1,1.5):
        P=[(c,0),(0,c/2)] if c<=1 else [(2-c,c-1),(0,c/2)];f.raw(r'\draw[%s,line width=1.2pt] (%.3f,%.3f)--(%.3f,%.3f) node[left]{$c=%g$};'%('lev' if c!=1 else 'bad,densely dashed',*(np.array(P[0])*A),*(np.array(P[1])*A),c))
    for k in (.15,.8,4.):
        s=np.linspace(-4,4,160);a=k*np.exp(2*s);b=np.exp(4*s);n=1+a+b;f.path(np.stack([a/n*A,b/n*A],-1),'orbl,line width=.8pt')
    f.raw(r'\draw[quol] (0,0)--(3,0)--(0,3)--cycle;\fill[bad] (0,0) circle(2pt) (3,0) circle(2pt) (0,3) circle(2pt);\node[below] at (3,0){$[0:1:0]$};\node[below] at (0,0){$[1:0:0]$};\node[above] at (0,3){$[0:0:1]$};');f.save('p2orb')
def f11():
    f=Flat();X,Y=2.0,1.0;V=lambda r:np.where(r>2,(4-r)**2/2,(4-r)**2/2-2*(2-r)**2)
    f.raw(r'\draw[ar] (0,0)--(8.4,0) node[right]{$r_5$};\draw[ar] (0,0)--(0,3.1) node[above]{$V$};\draw[black!40,densely dotted] (4,0)--(4,2.8);');graph(f,V,0,4,X,Y,'levl,line width=1.3pt')
    for c in (1,2,3,4): f.raw(r'\node[below] at (%.2f,0){$%d$};'%(c*X,c))
    f.raw(r'\node[kp] at (2.15,.5){$\CP^2$ を 4 点でブローアップ};\node[kp] at (5.2,.4){$\CP^2$};');f.save('vpent')
def f12():
    # 3 点の三角形と 3 つの球面
    s=Scene(6.4,4.4,az=-80,el=30,scale=1.35);P=np.array([(-1.7,0,-.7),(.1,.2,1.1),(1.8,0,-.75)])
    for a,b,c in ((0,1,'#e3a0ac'),(1,2,'#e3a0ac'),(0,2,'#f0c8a0')):
        A,B=P[a],P[b];m=(A+B)/2;ax=(B-A)/2;l=np.linalg.norm(ax);ax/=l;e=np.cross(ax,[0,1,.1]);e/=np.linalg.norm(e);g=np.cross(ax,e);h=.27
        s.surf(lambda u,v:tuple(m[i]-l*np.cos(u)*ax[i]+h*np.sin(u)*(np.cos(v)*e[i]+np.sin(v)*g[i]) for i in range(3)),(0,np.pi),(0,2*np.pi),c,.8,amb=.7)
    for p,t,d in zip(P,('p_0','p_1','p_2'),((-.35,-.1),(0,.32),(.38,-.1))): q=s.proj(p)[0];s.raw(r'\fill[bad] (%.2f,%.2f) circle(2.5pt);\node[bad] at (%.2f,%.2f){$%s$};'%(*q,q[0]+d[0],q[1]+d[1],t))
    for a,b,t,d in ((0,1,'S_1',(-.5,.3)),(1,2,'S_2',(.5,.3)),(0,2,'S_3',(0,-.6))): q=s.proj((P[a]+P[b])/2)[0];s.raw(r'\node at (%.2f,%.2f){$%s$};'%(q[0]+d[0],q[1]+d[1],t))
    s.save('trisphere')
def f13():
    # 平面の四角形：2 つの三角形の向きの組
    f=Flat()
    for i,(t,E) in enumerate((('$r=(1,1,1,2.5)$：1 本',[(0,1,'上'),(1,2,'下'),(2,3,'上'),(3,0,'下')]),('$r=(1,2,2,2)$：2 本',[(0,1,'上'),(1,0,'下'),(2,3,'上'),(3,2,'下')]))):
        x=i*6.5;P=[(x,1.2),(x+2.2,1.2),(x+2.2,-.6),(x,-.6)]
        for p,l in zip(P,('(+,+)','(-,+)','(-,-)','(+,-)')): f.raw(r'\node[draw=orb,rounded corners=3pt,inner sep=4pt] at (%.2f,%.2f){$%s$};'%(*p,l))
        if i==0:
            for a,b,c in ((0,1,'最大'),(1,2,'最小'),(2,3,'最大'),(3,0,'最小')): p,q=np.array(P[a]),np.array(P[b]);d=(q-p)/np.linalg.norm(q-p);f.raw(r'\draw[levl] (%.2f,%.2f)--(%.2f,%.2f) node[midway,fill=white,inner sep=1pt,kp]{%s};'%(*(p+d*(.62 if d[0] else .33)),*(q-d*(.62 if d[0] else .33)),c))
        else:
            for a,b in ((0,1),(3,2)):
                p,q=P[a],P[b];f.raw(r'\draw[levl] (%.2f,%.2f) to[bend left=28] node[midway,fill=white,inner sep=1pt,kp]{最大} (%.2f,%.2f);\draw[levl] (%.2f,%.2f) to[bend right=28] node[midway,fill=white,inner sep=1pt,kp]{最小} (%.2f,%.2f);'%(p[0]+.5,p[1]+.25,q[0]-.5,q[1]+.25,p[0]+.5,p[1]-.25,q[0]-.5,q[1]-.25))
        f.raw(r'\node[kp] at (%.2f,-1.45){%s};'%(x+1.1,t))
    f.save('signs')
def f14():
    f=Flat()
    L=[('安定',[(-35,1),(60,1),(150,1),(235,1)],'4 点がばらばら'),('半安定',[(90,2),(215,1),(330,1)],'2 点が重なる'),('不安定',[(90,3),(250,1)],'3 点が重なる')]
    for i,(t,P,u) in enumerate(L):
        x=i*4.2;f.raw(r'\shade[ball color=white,opacity=.55] (%.2f,0) circle(1.1);\draw[black!50] (%.2f,0) circle(1.1);\draw[black!30] (%.2f,0) arc(180:360:1.1 and .3);'%(x,x,x-1.1))
        for a,m in P: r=.78;f.raw(r'\fill[%s] (%.2f,%.2f) circle(%.1fpt);'%('orb' if m==1 else 'bad',x+r*np.cos(np.radians(a)),r*np.sin(np.radians(a)),2+1.1*(m-1))+(r'\node[bad,font=\footnotesize] at (%.2f,%.2f){%d 点};'%(x+.5,.86,m) if m>1 else ''))
        f.raw(r'\node[kp] at (%.2f,-1.5){%s：%s};'%(x,t,u))
    f.save('stab4')
def f15():
    # S^2/Z2 の 3 つの商
    f=Flat()
    s=Scene(2.6,3.2,az=20,el=12,scale=1.55,dpi=600)
    # 180 度回転の商：角 pi の 2 点をもつ回転面 r=sinθ/2, dz=sqrt(1-cos^2/4)
    th=np.linspace(0,np.pi,2001);dz=np.sqrt(1-np.cos(th)**2/4);z=np.concatenate([[0],np.cumsum((dz[1:]+dz[:-1])/2*np.diff(th))]);z=(z[-1]/2-z)*.62
    u=np.linspace(0,1,2001);s.surf(lambda a,b:(.62*np.interp(a,u,np.sin(th)/2)*np.cos(b),.62*np.interp(a,u,np.sin(th)/2)*np.sin(b),np.interp(a,u,z)),(0,1),(0,2*np.pi),'#bfe0d4',1,amb=.66);s.image('ball2.png')
    f.raw(r'\draw[line width=1pt,quo,fill=quo!12] (0,0) circle(1.05);\draw[ar,orb] (20:1.05) -- (20:1.45);\draw[ar,orb] (200:1.05)--(200:1.45);\fill[orb] (20:1.05) circle(2pt) (200:1.05) circle(2pt);\node[kp] at (0,-1.9){(a) $\RP^2$：円板の縁の\\対心点を同一視};\node[inner sep=0] at (4.6,0){\includegraphics[width=2.6cm]{fig/ball2.png}};')
    for zz in (z[0],z[-1]): q=s.proj((0,0,zz))[0];f.raw(r'\fill[bad] (%.2f,%.2f) circle(2pt);'%(4.6+q[0],q[1]))
    f.raw(r'\node[kp] at (4.6,-1.9){(b) とがった点が 2 つの球面\\（角は $\pi$ ずつ）};\begin{scope}[shift={(9.2,-.35)}]\fill[quo!18] (-1.1,0) arc(180:0:1.1) arc(0:-180:1.1 and .3)--cycle;\draw[quol] (-1.1,0) arc(180:0:1.1);\draw[badl,line width=1.4pt] (0,0) ellipse(1.1 and .3);\end{scope}\node[kp] at (9.2,-1.9){(c) 半球：赤道が縁になる};');f.save('z2')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,16)]): globals()[n]()
