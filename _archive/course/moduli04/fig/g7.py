from common4 import *
from cubdat import data,PT,ev
def inter(a,b,c,d):
    A=np.array([b-a,c-d]).T;t=np.linalg.solve(A,c-a);return a+t[0]*(b-a)
def recur():
    f=Flat(1.);P={3:np.array([-.95,.75]),4:np.array([1.05,.85]),5:np.array([-.75,-.6]),6:np.array([.95,-.75])}
    ap=np.array([.1,1.2]);l1=(ap,np.array([-1.35,-.45]));l2=(ap,np.array([1.4,-.55]))
    def base(x):
        f.raw(r'\draw[rounded corners=5pt,black!40,fill=white] (%.2f,-1.6) rectangle (%.2f,1.6);\begin{scope}\clip[rounded corners=5pt] (%.2f,-1.6) rectangle (%.2f,1.6);'%(x-1.75,x+1.75,x-1.75,x+1.75))
        for l in (l1,l2): f.path([np.array([x,0])+l[0]-.6*(l[1]-l[0]),np.array([x,0])+l[1]+.6*(l[1]-l[0])],'draw=black!45,densely dashed,line width=.7pt')
        f.raw(r'\node[font=\scriptsize,text=black!60] at (%.2f,1.42){$\ell_2$};\node[font=\scriptsize,text=black!60] at (%.2f,1.42){$\ell_1$};'%(x-.35,x+.58))
    def fin(x,cap):
        f.raw(r'\end{scope}')
        for k,p in P.items(): f.dot((x+p[0],p[1]),'circle,draw=black,fill=white,line width=.8pt,inner sep=1.4pt');f.raw(r'\node[font=\scriptsize,fill=white,inner sep=.5pt,%s=3pt] at (%.2f,%.2f){$%d$};'%('left' if p[0]<0 else 'right',x+p[0]-(.02 if p[0]<0 else -.02),p[1],k))
        kp(f,x,-2.05,cap)
    def pair(x,A,B,cap):
        base(x)
        for (i,j),c in ((A,'lev'),(B,'orb')): a,b=P[i],P[j];f.path([np.array([x,0])+a-3*(b-a),np.array([x,0])+b+3*(b-a)],'draw=%s,line width=1.2pt'%c)
        m=inter(P[A[0]],P[A[1]],P[B[0]],P[B[1]]);f.dot((x+m[0],m[1]),'circle,fill=bad,inner sep=1.6pt')
        q1=inter(*[P[i] for i in A],*l1);q2=inter(*[P[i] for i in (A if cap.startswith('$1,2') else B)],*l2)
        for q,t in ((q1,'1'),(q2,'2')): f.dot((x+q[0],q[1]),'circle,fill=black,inner sep=1.4pt');f.raw(r'\node[font=\scriptsize,fill=white,inner sep=.6pt] at (%.2f,%.2f){$%s$};'%(x+min(q[0]+(.2 if t=='2' else -.2),1.5),q[1]+(.12 if q[0]<1.3 else .24),t))
        fin(x,cap)
    # 1) ℓ1∩ℓ2 と 4 点を通る 2 次曲線
    x=-6.45;o=inter(*l1,*l2);pts=[o]+list(P.values());M=np.array([[a*a,a*b,b*b,a,b,1] for a,b in pts]);c=np.linalg.svd(M)[2][-1];base(x)
    for q in cont(lambda X,Y:c[0]*X*X+c[1]*X*Y+c[2]*Y*Y+c[3]*X+c[4]*Y+c[5],(-1.9,1.9,-1.7,1.7),500): f.path(q+np.array([x,0]),'draw=orb,line width=1.2pt')
    f.dot((x+o[0],o[1]),'circle,fill=bad,inner sep=1.6pt');f.raw(r'\node[font=\scriptsize,fill=white,inner sep=.6pt] at (%.2f,%.2f){$1,2$};'%(x+o[0],o[1]-.27));fin(x,r'$\ell_1\cap\ell_2$ も通る\\2 次曲線：$N_2$ 本')
    pair(-2.3,(5,6),(3,4),'$1,2$ が同じ直線の上：\\\\$1$ 通り');pair(2.3,(3,5),(4,6),'$1,3$ が同じ直線の上');pair(6.45,(3,6),(4,5),'$1,3$ が同じ直線の上')
    f.raw(r'\node at (-4.37,0){$+$};\node at (0,0){\Large$=$};\node at (4.37,0){$+$};\node[kp,text=quo] at (-4.37,2.0){$12\,|\,34$ の側};\node[kp,text=quo] at (4.37,2.0){$13\,|\,24$ の側};');f.save('recur')
def twelve():
    f=Flat(1.);_,_,o=data();W,H=3.9,3.55;sc=1.02;cx,cy=.1,-.1
    for k,(t,c,x,sol) in enumerate(o):
        X=-5.95+3.97*(k%4);Y=-3.65*(k//4);f.raw(r'\draw[rounded corners=4pt,%s] (%.2f,%.2f) rectangle (%.2f,%.2f);\begin{scope}\clip[rounded corners=4pt] (%.2f,%.2f) rectangle (%.2f,%.2f);'%(('bad,line width=.9pt' if sol else 'black!40'),X-W/2,Y-H/2,X+W/2,Y+H/2,X-W/2,Y-H/2,X+W/2,Y+H/2))
        for q in cont(lambda A,B:ev(c,A,B),(cx-1.95,cx+1.95,cy-1.8,cy+1.8),900): f.path(np.array([X,Y])+sc*(q-np.array([cx,cy])),'draw=orb,line width=1.1pt')
        f.raw(r'\end{scope}')
        for p in PT: f.dot(np.array([X,Y])+sc*(p-np.array([cx,cy])),'circle,draw=black,fill=white,line width=.7pt,inner sep=1.15pt')
        f.dot(np.array([X,Y])+sc*(x-np.array([cx,cy])),'circle,fill=bad,inner sep=%s'%('2pt' if sol else '1.5pt'))
        f.raw(r'\node[font=\scriptsize,anchor=north west] at (%.2f,%.2f){%d%s};'%(X-W/2+.02,Y+H/2-.02,k+1,'：孤立点' if sol else ''))
    f.save('twelve')
def ring():
    f=Flat(1.);_,_,o=data();R=1.55;f.raw(r'\draw[quol] (-5.6,0) circle(%.2f);'%R)
    # 角度を均等に近づけて読めるようにする（順番だけが意味をもつ）
    for k,(t,c,x,sol) in enumerate(o):
        a=np.pi/2-2*np.pi*k/12;p=np.array([-5.6+R*np.cos(a),R*np.sin(a)]);f.dot(p,'circle,draw=bad,fill=%s,line width=1pt,inner sep=2pt'%('white' if sol else 'bad'));f.raw(r'\node[font=\scriptsize] at (%.2f,%.2f){%d};'%(-5.6+(R+.32)*np.cos(a),(R+.32)*np.sin(a),k+1))
    kp(f,-5.6,0,r'径数の円\\$\mathbb{RP}^1$');kp(f,-5.6,-2.45,r'●：交わる結節点\\○：孤立した結節点')
    def cub(x,F,box,cap,chi,pt=None,st='bad'):
        for q in cont(F,box,500): f.path(np.array([x,.1])+.95*q,'draw=orb,line width=1.2pt')
        if pt is not None: f.dot((x+.95*pt[0],.1+.95*pt[1]),'circle,fill=bad,inner sep=1.9pt')
        kp(f,x,-2.05,cap);f.raw(r'\node at (%.2f,-2.6){\small$\chi=%s$};'%(x,chi))
    b=(-1.4,1.6,-1.6,1.6)
    cub(-1.6,lambda X,Y:Y*Y-(X+1)*(X-.1)*(X-.7),b,r'なめらか：円周','0');cub(2.2,lambda X,Y:Y*Y-(X+1)*(X-.25)**2,b,r'交わる：8 の字','-1',(.25,0));cub(6.0,lambda X,Y:Y*Y-(X+.75)**2*(X-.25),(-1.4,1.6,-1.6,1.6),r'孤立点：円周と 1 点','+1',(-.75,0));f.save('ring')
def cover():
    f=Flat(1.)
    _,_,o=data();c=o[8]
    import g4
    for k,e in enumerate((.5,.1,.02,.0001)):
        s,r,H,q=g4.rev(e);al=g4.CT(r,s,initial=0);g=np.linspace(0,al[-1],900);R,Z,ss=np.interp(g,al,r),np.interp(g,al,H),np.interp(g,al,s);t=np.linspace(0,1,900);S=Scene(2.9,4.6,az=20,el=12,scale=2.05)
        S.surf(lambda u,v:(np.interp(u,t,R)*np.cos(v),np.interp(u,t,R)*np.sin(v),np.interp(u,t,Z)),(1e-4,1-1e-4),(0,2*np.pi),'#b9cff2',amb=.5,colf=lambda u,v,X,Y,ZZ:np.where((np.interp(u,t,ss)>.5*np.log(e))[...,None],rgb('#9dbcf0'),rgb('#f2b373')),lines=(np.linspace(0,1,15)[1:-1],np.linspace(0,2*np.pi,17),.013,'#4a5262'));put(f,S,'cvn%d'%k,-5.0+2.5*k,0,.8)
    f.raw(r'\begin{scope}[shift={(6.0,.1)}]\clip (-2.4,-2.2) rectangle (2.4,2.2);')
    for t in o:
        if t is c or t[3]: continue
        for q in cont(lambda X,Y:ev(t[1],X,Y),(-1.9,1.9,-1.8,1.8),500): f.path(1.25*q,'draw=quo!28,line width=.5pt')
    for q in cont(lambda X,Y:ev(c[1],X,Y),(-1.9,1.9,-1.8,1.8),700): f.path(1.25*q,'draw=orb,line width=1.5pt')
    f.raw(r'\end{scope}')
    for p in PT: f.dot((6.0+1.25*p[0],.1+1.25*p[1]),'circle,draw=black,fill=white,line width=.9pt,inner sep=1.7pt')
    f.dot((6.0+1.25*c[2][0],.1+1.25*c[2][1]),'circle,fill=bad,inner sep=1.9pt');f.save('cover4')
def roadmap():
    f=Flat(1.);f.raw(r'\pgfsetxvec{\pgfpoint{.9cm}{0cm}}')
    N=[('rat1.png','§1','写像を集める',0,0,1.5),('ball1.png','§2','面積',3.9,0,1.7),('defz.png','§3','動かす・次元',7.8,1.55,1.5),('neck3.png','§4','泡',7.8,-1.55,1.1),('sq2.png','§5','数える',11.7,0,1.9),('m4s.png','§6','積にする',15.4,1.55,1.7),('cubmini.png','§7','漸化式',15.4,-1.55,1.7)]
    _,_,o=data();S=Scene(3.2,3.2,az=0,el=90,scale=1.);im=np.ones((500,500,3));g=np.linspace(-1.5,1.5,500);X,Y=np.meshgrid(g,-g)
    c=o[5];Z=ev(c[1],X+.1,Y);gy,gx=np.gradient(Z);im=np.where((abs(Z)<5.5*np.hypot(gx,gy))[...,None],rgb('#2456b8'),1.);im[(X+.1-c[2][0])**2+(Y-c[2][1])**2<.08**2]=rgb('#a01c34')
    for p in PT: d=np.hypot(X+.1-p[0],Y-p[1]);im[d<.085]=0;im[d<.055]=1
    png(im,'cubmini.png')
    for i,(p,a,b,x,y,w) in enumerate(N): f.raw(r'\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=2.62cm,minimum height=2.45cm] (n%d) at (%.2f,%.2f){};\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=%.2fcm,height=1.65cm,keepaspectratio]{fig/%s}};\node[kp] at (%.2f,%.2f){\textbf{%s} %s};'%(i,x,y,x,y+.25,w,p,x,y-.95,a,b))
    for a,b in ((0,1),(1,2),(1,3),(2,4),(3,4),(4,5),(4,6),(5,6)): f.raw(r'\draw[ar,black!60] (n%d)--(n%d);'%(a,b))
    f.save('roadmap')
def series():
    f=Flat(1.)
    for k,(p,w,a,b,c) in enumerate((('se1.png',1.9,'第1巻','モーメント写像',r'$\mu=0$'),('se2.png',2.0,'第2巻','双曲計量',r'$K=-1$'),('se3.png',2.1,'第3巻','平坦接続',r'$F_A=0$'),('neck2.png',1.3,'第4巻','正則曲線',r'$\dbar_Ju=0$'))):
        x=-6+4*k;f.raw(r'\draw[rounded corners=6pt,black!40] (%.2f,-1.95) rectangle (%.2f,1.95);\node[inner sep=0] at (%.2f,.55){\includegraphics[width=%.2fcm,height=2.1cm,keepaspectratio]{fig/%s}};\node[kp] at (%.2f,-.9){\textbf{%s} %s};\node at (%.2f,-1.45){\small %s};'%(x-1.75,x+1.75,x,w,p,x,a,b,x,c))
    f.save('series')
if __name__=='__main__': run(globals())
