import sys
from mesh import *; from hyp import *; from g1 import g2 as G2, div, Kpt; from g2 import centers, octR
from g3 import P_
def dehn():
    f=Flat(1.);S=1.15
    for k in range(-3,3):
        a,b=k,k+1;h=3.1;q=[(0,0),(a*h,h),(b*h,h)]
        cl=lambda t:max(-3.6/S,min(3.6/S,t))
        f.raw(r'\fill[%s] (0,0)--(%.3f,%.3f)--(%.3f,%.3f)--cycle;'%('quo!22' if k==0 else ('quo!5' if k%2 else 'quo!10'),a*h*S*.62,h*S,b*h*S*.62,h*S))
        f.raw(r'\draw[quo!60!white] (0,0)--(%.3f,%.3f);'%(a*h*S*.62,h*S))
    f.raw(r'\draw[quo!60!white] (0,0)--(%.3f,%.3f);'%(3*3.1*S*.62,3.1*S))
    f.raw(r'\draw[->] (-7,0)--(7.1,0) node[right]{$\tau$};\draw[->] (0,0)--(0,4.0) node[above]{$\ell$};')
    for l in (1.0,1.9,2.7):
        for k in range(-3,3): f.raw(r'\fill[orb] (%.3f,%.3f) circle (1.5pt);'%((k+.45)*l*S*.62,l*S))
        for k in range(-3,2): f.raw(r'\draw[orbl,smallar,line width=.5pt] (%.3f,%.3f) to[bend left=28] (%.3f,%.3f);'%((k+.45)*l*S*.62+.05,l*S+.05,(k+1.45)*l*S*.62-.05,l*S+.06))
    f.raw(r'\node[kp,fill=white,inner sep=1pt] at (%.3f,%.3f){$0\le\tau<\ell$};'%(.5*3.1*S*.62,3.1*S+.22));f.save('dehn')
def finite():
    T=triangle(8,2,8);n=2400;z=px(n);w,par,cr=tile(z,T);e=dgeo(w,T[1],T[2]);L=lam(z);img=np.ones(z.shape+(3,))*.98;img[cr==0]=rgb('#c3d8f6');img[e/L<.0024]=.62;savedisc(img,z,'fin.png',800)
    f=Flat(1.);R=2.7;f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=5.4cm]{fig/fin.png}};\draw[line width=.5pt] (0,0) circle (2.7);')
    c=np.array(list(centers(T).values()));c=c[np.abs(c)<.985];a=.1+.16j;q=[]
    d=2*dist(0,T[1]);G=[rot(k*np.pi/4)@trans(rad(d)+0j)@rot(-k*np.pi/4) for k in range(8)];S={(0.,0.):np.eye(2,dtype=complex)};fr=[np.eye(2,dtype=complex)]
    for _ in range(3):
        nf=[]
        for M in fr:
            for g in G:
                N=M@g;p=act(N,0j);k=(round(p.real,6),round(p.imag,6))
                if k not in S: S[k]=N;nf.append(N)
        fr=nf
    LL=3.6;r=rad(LL);o=act(trans(a),0j)
    circ=[act(trans(a),r*np.exp(1j*t)) for t in np.linspace(0,2*np.pi,120)];f.raw(r'\filldraw[draw=lev,fill=lev,fill opacity=.05,line width=.9pt] '+P_(circ,0,R)+';');ins=0
    for M in S.values():
        p=act(M,a)
        if abs(p)<.992: i=dist(p,a)<LL;ins+=i;f.raw(r'\fill[%s] (%.3f,%.3f) circle (%spt);'%('bad' if i else 'black!50',R*p.real,R*p.imag,1.5 if i else .8))
    print('in',ins);f.label((R*a.real,R*a.imag),r'$\tilde p$','below right,inner sep=2pt');f.raw(r'\node[text=lev] at (%.2f,%.2f){半径 $L$};'%(R*.33,R*.55));f.save('finite')
def polytile(name,pqr,nside,ang,vdir,lw=.0022,n=2400):
    T=triangle(*pqr);R=np.arccosh(1/(np.tan(np.pi/nside)*np.tan(ang/2)));r=rad(R);z=px(n,r*1.02)
    v=[r*np.exp(1j*(vdir+2*np.pi*k/nside)) for k in range(nside)]
    w,par,cr=tile(z,T);img=np.where(par[...,None]==0,rgb('#a9d5c4'),rgb('#e6f3ee'));ins=np.abs(z)<1
    for i in range(nside):
        a,b=v[i],v[(i+1)%nside];M=trans(-a);e=act(M,b);e/=abs(e);m=act(M,z+0j)*np.conj(e);ins&=m.imag>-1e-9
    print(name,'triangles',4*np.pi*0+((nside-2)*np.pi-nside*ang)/(np.pi*(1-sum(1/p for p in pqr))))
    # 辺が鏡の線か
    g=np.array(geo(v[0],v[1],41));w1,_,_=tile(g,T);print('mirror',max(min(dgeo(q,*T[:2]),dgeo(q,T[0],T[2]),dgeo(q,T[1],T[2])) for q in w1[1:-1]))
    A=np.concatenate([img,ins[...,None].astype(float)],-1).reshape(n//2,2,n//2,2,4).mean((1,3));al=A[...,3:];A[...,:3]=np.where(al>0,A[...,:3]/1,1)
    Image.fromarray((A*255).round().clip(0,255).astype('uint8'),'RGBA').save(name+'t.png',optimize=True)
    return T,v,r
def edges(f,v,R,r,pairs,cols,o=0,lab=None):
    for (i,j),c in zip(pairs,cols):
        for k,rev in ((i,False),(j,True)):
            g=np.array(geo(v[k],v[(k+1)%len(v)],61))/r;g=g[::-1] if rev else g;f.raw(r'\draw[%s,line width=1.3pt] '%c+P_(g,complex(o),R)+';');m=o+g[30]*R;d=g[32]-g[30];d/=abs(d)
            f.raw(r'\draw[%s,->,>={Stealth[length=2mm,width=1.6mm]},line width=1.1pt] (%.3f,%.3f)--(%.3f,%.3f);'%(c,m.real,m.imag,(m+.12*d).real,(m+.12*d).imag))
def bolza():
    f=Flat(1.);T,v,r=polytile('bolza',(8,2,3),8,np.pi/4,np.pi/8);R=2.9
    f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=%.3fcm]{fig/bolzat.png}};'%(2*R*1.02));edges(f,v,R,r,[(i,i+4) for i in range(4)],['bad','orb','lev','pur']);f.save('bolza')
def klein():
    T=triangle(7,2,3);R0=np.arccosh(1/(np.tan(np.pi/14)*np.tan(np.pi/7)));c=np.array(list(centers(T).values()));d=dist(0j,c);s=c[np.abs(d-R0)<1e-4];print(len(s),np.sort(np.degrees(np.angle(s)))[:3])
    f=Flat(1.);T,v,r=polytile('klein',(7,2,3),14,2*np.pi/7,np.angle(s[0]));R=3.1;f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=%.3fcm]{fig/kleint.png}};'%(2*R*1.02))
    a0=np.degrees(np.angle(s[0]))
    pr=[((2*i+1),(2*i+6)%14) for i in range(7)];edges(f,v,R,r,pr,['bad','orb','lev','pur','quo','brown!80!black','black!75'])
    # 頂点の同一視：向き付きの辺 i と j を逆向きに
    p=list(range(14))
    def fd(x):
        while p[x]!=x:x=p[x]
        return x
    for i,j in pr: p[fd(i)]=fd((j+1)%14);p[fd((i+1)%14)]=fd(j)
    cl=[fd(i) for i in range(14)];print('classes',[cl.count(x) for x in set(cl)],'chi',len(set(cl))-7+1)
    f.save('klein')
def tricomp():
    f=Flat(1.);R=5.6
    for k,(p,q,r) in enumerate([(7,2,3),(8,2,3),(5,2,4),(7,3,3)]):
        T=triangle(p,q,r);o=complex([0,3.5,7.0,10.4][k],0);pt=np.concatenate([geo(T[i],T[(i+1)%3],30)[:-1] for i in range(3)]);f.raw(r'\filldraw[quol,fill=quo!12] '+P_(pt,o,R)+'--cycle;')
        w,h=R*abs(T[1]),R*T[2].imag;ps=sorted([p,q,r]);ar=1-1/p-1/q-1/r
        for t,a,(dx,dy) in ((T[0],p,(-.3,0)),(T[1],q,(.3,0)),(T[2],r,(.05,.2))): f.raw(r'\node[font=\scriptsize] at (%.3f,%.3f){$\pi/%d$};'%(o.real+R*t.real+dx,R*t.imag+dy,a))
        from fractions import Fraction as Fr
        A=Fr(1)-Fr(1,p)-Fr(1,q)-Fr(1,r);f.raw(r'\node[kp] at (%.3f,-.65){$(%d,%d,%d)$\\面積 $%s\pi/%s$};'%(o.real+w/2,*ps,'' if A.numerator==1 else A.numerator,A.denominator))
    f.save('tricomp')
def skewer():
    V,F=G2(h=.04,R=.85);s=Scene(8.6,3.6,az=-76,el=30,scale=1.12,dpi=420);s.mesh(V,F,SKY,amb=.5)
    S=[c for c in sect(V,F,lambda p:p[:,1]-1e-4)];xs=[]
    for c in S:
        x=c[:,0][np.abs(c[:,2])<.06];xs+=[c[:,0].min(),c[:,0].max()]
    xs=sorted(xs);print(xs)
    def line(a,b,vis): q,_=s.proj(np.array([[a,0,0],[b,0,0]]));s.raw(r'\draw[bad,line width=1pt%s] (%.3f,%.3f)--(%.3f,%.3f);'%('' if vis else ',densely dashed,opacity=.5',*q[0],*q[1]))
    line(-3.2,xs[0],1);line(xs[0],xs[1],0);line(xs[1],xs[2],1);line(xs[2],xs[3],0);line(xs[3],xs[4],1);line(xs[4],xs[5],0);line(xs[5],3.2,1)
    for x in xs: s.dot((x,0,0),'circle,fill=bad,inner sep=1.4pt')
    q,_=s.proj(np.array([3.2,0,0.]));s.raw(r'\draw[orbl,ar] (%.3f,%.3f) arc (-70:230:.18 and .34) node[below=3pt,pos=0,text=orb,font=\small]{$180^\circ$};'%(q[0]-.25,q[1]-.3));s.image('skew.png')
    f=Flat(1.);f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=8.6cm]{fig/skew.png}};'+'\n'.join(s.tz)+r'\draw[ar] (4.3,0)--(5.1,0);')
    # 枕：y>=0 の半分の断面 … 6点の球
    t=np.linspace(0,1,8)
    def pil(u,v): # 楕円体を 6 点でつまむ
        x=np.cos(u);y=.42*np.sin(u)*np.cos(v);z=.42*np.sin(u)*np.sin(v);return x*1.75,y*1.9,z*.9
    a=Scene(5.0,2.8,az=-76,el=30,scale=1.15,dpi=420);
    def g(u,v):
        # 断面のレンズ形：縁 |v|=0,π が角をもつ
        x=np.linspace(-1,1,2)
        X=u;Y=np.sqrt(np.clip(1-u*u,0,1))*.62*np.cos(v);Z=np.sqrt(np.clip(1-u*u,0,1))*.5*np.sin(v)
        return 1.8*X,Y*1.25,Z
    a.surf(g,(-1,1),(0,2*np.pi),GRN,amb=.5,spec=.12)
    th=np.radians([180,130,65,0,-65,-130]);
    for h in th: p=np.array([1.8*np.cos(h),.62*1.25*np.sin(h),0]);a.dot(p,'circle,fill=bad,inner sep=1.5pt')
    c=np.linspace(0,2*np.pi,200);a.curve(np.stack([1.8*np.cos(c),.775*np.sin(c),0*c],-1),'draw=white,line width=.5pt',bias=.12);a.image('skewb.png')
    f.raw(r'\begin{scope}[shift={(7.9,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=5cm]{fig/skewb.png}};'+'\n'.join(a.tz)+r'\node[kp] at (0,-1.5){球面と、角度 $\pi$ の点 6 個};\end{scope}');f.save('skewer')
def family():
    f=Flat(1.)
    a0=np.radians([90,210,330]);V,F=tubes([(circle((1.0*np.cos(a),1.0*np.sin(a),0),.62),.25) for a in a0]+[(circle((0,0,0),.3),.28)],k=10,h=.04);print('genus',genus(V,F))
    an=np.degrees(np.arctan2(V[:,1],V[:,0]))
    for k in range(4):
        reg=np.floor(((an-30+ (k%3)*120)%360)/120).astype(int);C=np.array([rgb(c) for c in ('#a8c4ee','#f2b98a','#9fd3bf')])[reg] if k<3 else SKY
        s=Scene(2.3,2.1,az=-90,el=55,scale=.56,dpi=420);s.mesh(V,F,C,amb=.5);s.image('fam%d.png'%k)
    f.raw(r'\draw[quol,fill=quo!5] (0,0) circle (1.0);\foreach \a in {90,210,330}\draw[quo!50] (0,0)--(\a:1.0);')
    for k,a in enumerate((90,210,330)):
        b=a+60;p=complex(.6*np.cos(np.radians(b)),.6*np.sin(np.radians(b)));q=complex(2.55*np.cos(np.radians(b)),2.15*np.sin(np.radians(b)));f.raw(r'\draw[black!35] (%.3f,%.3f)--(%.3f,%.3f);\fill[orb] (%.3f,%.3f) circle (1.6pt);\node[inner sep=0] at (%.3f,%.3f){\includegraphics[width=2.3cm]{fig/fam%d.png}};'%(p.real,p.imag,q.real*.62,q.imag*.62,p.real,p.imag,q.real,q.imag,k))
    f.raw(r'\fill[bad] (0,0) circle (1.6pt);\draw[orbl,smallar] (20:1.18) arc (20:100:1.18);\node[kp] at (0,-3.55){$\cT_3$：3 つの点の上に、\\腕の名前（色）の違う同じ曲面};')
    f.raw(r'\draw[ar] (4.0,0)--(5.3,0) node[midway,above,kp]{$\Z/3$ で割る};\begin{scope}[shift={(8.4,0)}]\shade[left color=quo!35,right color=quo!8,draw=quo] (0,1.1)--(-1.1,-.65) arc (180:360:1.1 and .3)--cycle;\fill[bad] (0,1.1) circle (1.6pt);\fill[orb] (.35,-.25) circle (1.6pt);\node[inner sep=0] at (-2.3,1.3){\includegraphics[width=2.3cm]{fig/fam3.png}};\draw[black!35] (-1.2,1.25)--(-.1,1.12);\draw[orbl,smallar] (-2.95,.25) arc (200:340:.68 and .2);\node[inner sep=0] at (2.75,.2){\includegraphics[width=2.3cm]{fig/fam0.png}};\draw[black!35] (1.7,.0)--(.42,-.23);\node[kp] at (0,-3.55){$\cM_3$：頂点の上の曲面だけ、\\$120^\circ$ 回しても重なる};\end{scope}');f.save('family')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
