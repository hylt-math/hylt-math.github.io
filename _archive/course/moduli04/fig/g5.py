from common4 import *
def unique():
    from cubdat import data,PT,ev
    f=Flat(1.)
    def panel(x,k,cap): f.raw(r'\draw[rounded corners=5pt,black!40] (%.2f,-2) rectangle (%.2f,2);'%(x-2.2,x+2.2));kp(f,x,-2.4 if k<2 else -2.68,cap)
    panel(-5.4,0,r'$d=1$：2 点を通る直線は 1 本');a,b=np.array([-6.5,-.75]),np.array([-4.5,.6]);f.raw(r'\begin{scope}\clip[rounded corners=5pt] (-7.6,-2) rectangle (-3.2,2);');f.path([a-3*(b-a),a+3*(b-a)],'draw=orb,line width=1.2pt');f.raw(r'\end{scope}')
    for p in (a,b): f.dot(p,'circle,draw=black,fill=white,line width=.9pt,inner sep=1.7pt')
    panel(0,1,r'$d=2$：5 点を通る 2 次曲線は 1 本');t=np.linspace(0,2*np.pi,200);R=np.array([[np.cos(.5),-np.sin(.5)],[np.sin(.5),np.cos(.5)]]);C=lambda t:R@np.array([1.75*np.cos(t),.95*np.sin(t)])
    f.path(np.array([C(a) for a in t]),'draw=orb,line width=1.2pt')
    for a in (.2,1.3,2.5,3.9,5.2): f.dot(C(a),'circle,draw=black,fill=white,line width=.9pt,inner sep=1.7pt')
    panel(5.4,2,r'$d=3$：8 点を通る、結節点つきの\\3 次曲線は 12 本（そのうちの 1 本）');_,_,o=data();c=[t for t in o if not t[3]][6]
    f.raw(r'\begin{scope}[shift={(5.25,-.1)}]\clip (-2.0,-1.85) rectangle (2.3,2.05);')
    for q in cont(lambda X,Y:ev(c[1],X,Y),(-1.7,1.9,-1.55,1.7),700): f.path(1.25*q,'draw=orb,line width=1.2pt')
    f.raw(r'\end{scope}')
    for p in PT: f.dot((5.25+1.25*p[0],-.1+1.25*p[1]),'circle,draw=black,fill=white,line width=.9pt,inner sep=1.5pt')
    f.dot((5.25+1.25*c[2][0],-.1+1.25*c[2][1]),'circle,fill=bad,inner sep=1.7pt');f.save('unique')
def squeeze():
    f=Flat(1.)
    cyl=lambda R:(lambda u,v:(R*np.cos(v),R*np.sin(v),u))
    def sc(k,x,draw,cap):
        s=Scene(4.9,4.4,az=28,el=14,scale=1.35);draw(s);put(f,s,'sq%d'%k,x,0);kp(f,x,-2.45,cap,'anchor=north,yshift=7pt')
    def a(s):
        s.ball((0,0,0),1.0,'#f0a860',amb=.5);s.surf(cyl(.55),(-1.5,1.5),(0,2*np.pi),'#8fb2ea',alpha=.38,occl=False,lines=([-1.49,1.49],[],.02,'#2456b8'))
    def b(s):
        s.surf(lambda u,v:(.5*np.sin(u)*np.cos(v),.5*np.sin(u)*np.sin(v),1.42*np.cos(u)),(0,np.pi),(0,2*np.pi),'#f0a860',amb=.5);s.surf(cyl(.62),(-1.5,1.5),(0,2*np.pi),'#8fb2ea',alpha=.33,occl=False,lines=([-1.49,1.49],[],.02,'#2456b8'))
    def c(s):
        s.surf(sphere(1.25),(0,np.pi),(0,2*np.pi),'#f5cf9f',alpha=.28,occl=False)
        G=lambda u,v:(u*np.cos(v),u*np.sin(v),.38*u*u*np.cos(2*v)-.1*u*np.cos(v));s.surf(G,(1e-3,1.3),(0,2*np.pi),'#8fb2ea',amb=.5,mask=lambda u,v,X,Y,Z:X*X+Y*Y+Z*Z<1.25**2,lines=(np.linspace(0,1.25,8)[1:],np.linspace(0,2*np.pi,19),.013,'#3d5f9e'));s.dot((0,0,0));s.label((0,0,0),'$0$','below right=0pt')
    sc(0,-5.4,a,r'太い球は、細い筒に入らない');sc(1,0,b,r'体積を保つだけなら、\\細長くして入れられる');sc(2,5.4,c,r'球の中に引き戻した正則曲線。\\中心を通るので、面積は $\pi r^2$ 以上');f.save('squeeze')
def foliation():
    from folia import solve,real
    f=Flat(1.)
    for k,e in enumerate((0.,.5,.95)):
        x=-5.3+5.3*k;sc=1.35;f.raw(r'\begin{scope}[shift={(%.2f,0)}]\clip (-2.2,-2.2) rectangle (2.2,2.2);'%x)
        for fam,st in (('B','draw=lev,line width=.7pt'),('A','draw=orb,line width=.8pt')):
            for w0 in np.linspace(-1.5,1.5,13): z,w=real(solve(w0+0j,e,fam)[0]);f.path(np.stack([sc*z,sc*w],-1),st,eps=.03)
        f.raw(r'\end{scope}\draw[black!50] (%.2f,-2.2) rectangle (%.2f,2.2);'%(x-2.2,x+2.2));kp(f,x,-2.6,[r'$\epsilon=0$：直積の $J$',r'$\epsilon=0.5$',r'$\epsilon=0.95$'][k])
    f.save('foliation')
if __name__=='__main__': run(globals())
