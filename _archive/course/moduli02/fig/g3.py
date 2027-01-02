import sys
from mesh import *; from hyp import *; from g1 import g2 as G2, div, Kpt
P_=lambda z,o=0j,R=1.: '--'.join('(%.3f,%.3f)'%(o.real+R*q.real,o.imag+R*q.imag) for q in z)
TINT=['#a8c4ee','#f2b98a','#9fd3bf','#c9b3ea']
def tight():
    f=Flat(1.);S=1.25;L=np.log(2.6)
    # 上半平面の帯 1<=|z|<=e^l
    th=np.linspace(0,np.pi,80);f.raw(r'\fill[black!6] '+P_(S*np.exp(1j*th))+'--'+P_(S*2.6*np.exp(1j*th[::-1]))+'--cycle;')
    for r in (1,2.6): f.raw(r'\draw[black!55] '+P_(S*r*np.exp(1j*th))+';')
    f.raw(r'\draw[line width=.5pt] (-4.1,0)--(4.1,0);\draw[orbl,line width=1.1pt] (0,0)--(0,%.3f);'%(S*3.35))
    s=np.linspace(-1.1,1.18,500)*L*1.0;r=.5*np.sin(2*np.pi*s/L+.5)+.35*np.sin(4*np.pi*s/L)+.2
    t=2*np.arctan(np.exp(r));z=np.exp(s)*np.exp(1j*(np.pi-t));z=np.exp(s)*(-np.tanh(r)+1j/np.cosh(r));f.raw(r'\draw[lev,line width=1pt] '+P_(S*z[::3])+';')
    i=np.abs(s).argmin();j=np.abs(s-L).argmin()
    for k,l in ((i,r'$\tilde p$'),(j,r'$A\tilde p$')): q=S*z[k];f.raw(r'\fill[lev] (%.3f,%.3f) circle (1.6pt) node[left,text=lev]{%s};'%(q.real,q.imag,l))
    f.raw(r'\node[kp,text=orb,right] at (0.05,%.2f){軸};\draw[orbl,<->,>={Stealth[length=1.6mm,width=1.3mm]}] (.25,%.3f)--(.25,%.3f) node[midway,right,text=orb]{$\ell$};'%(S*3.2,S*1.02,S*2.58))
    f.raw(r'\node[kp] at (0,-.45){$A:z\mapsto e^{\ell}z$};')
    # 右：円環の面
    l=L;a=l/2/np.pi;w=1.2;rr=np.linspace(-w,w,400);zz=np.cumsum(np.sqrt(np.maximum(1-(a*np.sinh(rr))**2,0)))*(rr[1]-rr[0]);zz-=zz.mean()
    sc=Scene(4.2,4.6,az=20,el=14,scale=1.75,dpi=420);g=lambda u,v:(a*np.cosh(v)*np.cos(u),a*np.cosh(v)*np.sin(u),np.interp(v,rr,zz))
    sc.surf(g,(0,2*np.pi),(-w,w),SKY,amb=.5,spec=.1);u=np.linspace(0,2*np.pi,300)
    sc.curve(np.stack(g(u,0*u),-1)*1.004,'orbl,line width=1.1pt');v=.5*np.sin(u+.5)+.35*np.sin(2*u)+.2;sc.curve(np.stack(g(u,v),-1)*1.004,'lev,line width=1pt')
    sc.label(tuple(np.array(g(np.radians(110),0.))*1.5),r'$\gamma$','right,text=orb');sc.image('tightb.png')
    f.raw(r'\begin{scope}[shift={(7.9,1.9)}]\node[inner sep=0] at (0,0){\includegraphics[width=4.2cm]{fig/tightb.png}};'+'\n'.join(sc.tz)+r'\end{scope}\draw[ar] (4.4,1.9)--(5.7,1.9) node[midway,above,kp]{$A$ で割る};');f.save('tight')
def collar():
    f=Flat(1.);x=0
    for k,l in enumerate((2.6,1.2,.4)):
        a=l/2/np.pi;w=np.arcsinh(1/np.sinh(l/2));rr=np.linspace(-w,w,600);zz=np.cumsum(np.sqrt(np.maximum(1-(a*np.sinh(rr))**2,0)))*(rr[1]-rr[0]);zz-=zz.mean()
        g=lambda u,v:(a*np.cosh(v)*np.cos(u),a*np.cosh(v)*np.sin(u),np.interp(v,rr,zz));H=zz.max()*2
        s=Scene(3.2,8.2,az=20,el=12,scale=1.5,dpi=380);s.surf(g,(0,2*np.pi),(-w,w),SKY,amb=.5,spec=.1,lines=(np.arange(0,6.28,np.pi/6),[],.012,'#6f8fc4'));u=np.linspace(0,2*np.pi,300)
        s.curve(np.stack(g(u,0*u),-1)*1.004,'badl,line width=1.2pt')
        for e in (-1,1): s.curve(np.stack(g(u,0*u+e*w),-1),'draw=orb,line width=.6pt',bias=.12)
        s.image('col%d.png'%k);x=[0,4.2,8.4][k]
        f.raw(r'\begin{scope}[shift={(%.2f,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.2cm]{fig/col%d.png}};'%(x,k)+'\n'.join(s.tz)+r'\node[kp] at (0,-4.35){$\ell=%.1f$\\$w=%.2f$、縁の長さ $%.2f$};\end{scope}'%(l,w,l*np.cosh(w)))
    f.save('collar')
def hexa(a,b,c):
    """辺の長さ a,b,c（1つおき）の直角六角形。線 1,2,3 は c,a,b の向かい… 返り値は頂点（円板）"""
    # 直線 i の単位法線 n_i、<n_i,n_j>=-cosh d_ij、時間成分が最後
    d12,d13,d23=c,b,a;n1=np.array([1.,0,0])
    n2=np.array([-np.cosh(d12),0,np.sinh(d12)]);# <n2,n2>=cosh²-sinh²=1
    x=-np.cosh(d13);# n3=(x,y,t): <n2,n3>=-cosh d12 x - sinh d12 t=-cosh d23
    t=(np.cosh(d23)-np.cosh(d12)*x)/np.sinh(d12);y=np.sqrt(1-x*x+t*t);n3=np.array([x,y,t]);N=[n1,n2,n3];J=np.diag([1,1,-1.]);ip=lambda u,v:u@J@v
    def foot(i,j): # 線 i の上の、線 j への共通垂線の足
        v=N[j]-ip(N[i],N[j])*N[i];v=v/np.sqrt(-ip(v,v));return v*np.sign(v[2])
    V=[foot(0,1),foot(1,0),foot(1,2),foot(2,1),foot(2,0),foot(0,2)]
    c_=sum(V);c_/=np.sqrt(-ip(c_,c_));z=[complex(v[0],v[1])/(1+v[2]) for v in V];c0=complex(c_[0],c_[1])/(1+c_[2]);z=[act(trans(-c0),q) for q in z];r=z[0]/abs(z[0]);return [q/r for q in z]
def hexes():
    f=Flat(1.);R=2.0
    for k,(a,b,c) in enumerate([(1.5,1.5,1.5),(.5,.5,.5),(2.6,1.2,.35)]):
        z=hexa(a,b,c);o=complex(4.9*k,0);f.raw(r'\draw[black!50] (%.2f,0) circle (%.2f);'%(o.real,R));f.raw(r'\fill[orb!10] '+P_(np.concatenate([geo(z[i],z[(i+1)%6],30)[:-1] for i in range(6)]),o,R)+'--cycle;')
        for i in range(6):
            col='lev' if i%2==0 else 'black!70';f.raw(r'\draw[%s,line width=%spt] '%(col,1.2 if i%2==0 else .7)+P_(geo(z[i],z[(i+1)%6],30),o,R)+';')
            # 直角の印
            p=z[i];M=trans(-p);e1=act(M,z[(i+1)%6]);e2=act(M,z[i-1]);e1/=abs(e1);e2/=abs(e2);h=.045;q=[act(trans(p),u) for u in (h*e1,h*(e1+e2),h*e2)];f.raw(r'\draw[black!60,line width=.35pt] '+P_(q,o,R)+';')
        for i,(l,nm) in enumerate(((c,'c'),(a,'a'),(b,'b'))):
            g=geo(z[2*i],z[2*i+1],3)[1];g=g-.13*g/abs(g);assert abs(dist(z[2*i],z[2*i+1])-l)<1e-9;f.label((o.real+R*g.real,R*g.imag),'$%s$'%nm,'text=lev')
        f.raw(r'\node[kp] at (%.2f,%.2f){$(a,b,c)=(%s,%s,%s)$};'%(o.real,-R-.3,a,b,c))
    f.save('hexes')
def Y(r=(.34,.34,.34),L=(1.35,1.35,1.35),ang=(90,210,330),h=.04,k=10):
    c=[]
    for a,R,l in zip(np.radians(ang),r,L): t=np.linspace(0,l+.5,80);rad_=np.interp(t,[0,.5,l,l+.5],[.3*.5+R*.5,.5*R+.13,R,R]);c.append((np.stack([t*np.cos(a),t*np.sin(a),0*t],-1),rad_))
    V,F=tubes(c,k=k,h=h,pad=.7)
    d=[np.array([np.cos(a),np.sin(a),0]) for a in np.radians(ang)]
    V,F=cut(V,F,lambda p:np.all([p@d[i]<L[i] for i in range(3)],0));return V,F,d
def rim(V,d,l,n=200):
    pass
def pants():
    f=Flat(1.);V,F,d=Y();s=Scene(5.0,4.9,az=-90,el=52,scale=1.42,center=(0,-.02,0),dpi=420)
    col=np.where(V[:,2:3]>0,rgb('#a8c4ee'),rgb('#7fa3dc'));s.mesh(V,F,col,amb=.5)
    Z=sect(V,F,lambda p:p[:,2])
    for p in Z[:3]: s.curve(p,'draw=black!80,line width=.8pt',bias=.08)
    L=1.35
    for i in range(3):
        W,G,_=Y();q=sect(W,G,lambda p:p@d[i]-(L-.05))[0]
        s.curve(q,'levl,line width=1.2pt',bias=.1);s.label(d[i]*(L+.42),r'$\ell_%d$'%(i+1),'text=lev')
    s.image('pants.png');a=1.1;z=hexa(a,a,a);R=1.75
    for m,o in ((1,complex(0,1.35)),(-1,complex(0,-1.35))):
        zz=[(q*np.exp(1j*np.pi/6*0)) for q in z];zz=[q.conjugate() if m<0 else q for q in zz];f.raw(r'\fill[orb!%d] '%(14 if m>0 else 30)+P_(np.concatenate([geo(zz[i],zz[(i+1)%6],30)[:-1] for i in range(6)]),o,R)+'--cycle;')
        for i in range(6): f.raw(r'\draw[%s,line width=%spt] '%(('lev',1.2) if i%2==0 else ('black!80',.8))+P_(geo(zz[i],zz[(i+1)%6],30),o,R)+';')
        for i,n in enumerate((3,1,2)):
            g=geo(zz[2*i],zz[2*i+1],3)[1];g=g*(1+.3/abs(g)/R);f.label((o.real+R*g.real,o.imag+R*g.imag),r'$\frac{\ell_%d}2$'%n,'text=lev,font=\\scriptsize')
    f.raw(r'\draw[<->,ar,black!50] (0,.32)--(0,-.32);\node[kp,right] at (.15,0){黒い辺を貼る};\draw[ar] (2.4,0)--(3.5,0);\begin{scope}[shift={(6.3,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=5cm]{fig/pants.png}};'+'\n'.join(s.tz)+r'\end{scope}');f.save('pants')
def pantsdec():
    f=Flat(1.);V,F=G2(h=.04);x,y=V[:,0],V[:,1]
    def draw(name,V,F,reg,curves,w,h_,sc,el=42):
        C=np.array([rgb(c) for c in TINT])[reg];s=Scene(w,h_,az=-72,el=el,scale=sc,dpi=420);s.mesh(V,F,C,amb=.5,spec=.12)
        for c in curves: s.curve(c,'draw=bad,line width=1.1pt',bias=.06)
        s.image(name+'.png');return r'\node[inner sep=0] at (0,0){\includegraphics[width=%.2fcm]{fig/%s.png}};'%(w,name)+'\n'.join(s.tz)
    Sy=sect(V,F,lambda p:p[:,1]-1e-4)
    t1=draw('pd1',V,F,(y>0).astype(int),Sy,5.,3.1,.95)
    out=[c for c in Sy if abs(c[:,0]).min()>1.3]
    t2=draw('pd2',V,F,(x>0).astype(int),out+[sect(V,F,lambda p:p[:,0]-1e-4)[0]],5.,3.1,.95)
    c=[(circle((a,0,0),.8),.33) for a in (-2.15,0,2.15)];W,G=tubes(c,k=9,h=.045);print('genus',genus(W,G));x,y=W[:,0],W[:,1]
    S=sect(W,G,lambda p:p[:,1]-1e-4);S0=sect(W,G,lambda p:p[:,0]-1e-4)
    t3=draw('pd3',W,G,(y>0).astype(int)+2*(x>0),S+S0,6.0,3.3,.86)
    for t,o,l in ((t1,0,r'種数 $2$：3 本、2 枚'),(t2,5.0,r'別の切り方'),(t3,10.5,r'種数 $3$：6 本、4 枚')): f.raw(r'\begin{scope}[shift={(%.2f,0)}]'%o+t+r'\node[kp] at (0,-1.95){%s};\end{scope}'%l)
    f.save('pantsdec')
def twist():
    l=2.4;a=l/2/np.pi;w=np.arcsinh(1/np.sinh(l/2))*1.0;w=1.25;rr=np.linspace(-w,w,400);zz=np.cumsum(np.sqrt(np.maximum(1-(a*np.sinh(rr))**2,0)))*(rr[1]-rr[0]);zz-=zz.mean();f=Flat(1.)
    chi=lambda v:np.clip((v/.22+1)/2,0,1)**2*(3-2*np.clip((v/.22+1)/2,0,1))
    for k,t in enumerate((0,.25,.5,1.)):
        g=lambda u,v:(a*np.cosh(v)*np.cos(u),a*np.cosh(v)*np.sin(u),np.interp(v,rr,zz));s=Scene(3.1,4.6,az=20,el=15,scale=1.55,dpi=400);s.surf(g,(0,2*np.pi),(-w,w),SKY,amb=.5,spec=.1)
        v=np.linspace(-w,w,300)
        for j in range(6):
            u0=np.radians(20)+j*np.pi/3;u=u0+2*np.pi*t*chi(v);c='lev,line width=1.3pt' if j==0 else 'black!45,line width=.5pt';s.curve(np.stack(g(u,v),-1)*1.006,'draw='+c,hid=('draw='+c+',densely dashed,opacity=.55') if j==0 else None)
        u=np.linspace(0,2*np.pi,300);s.curve(np.stack(g(u,0*u),-1)*1.004,'badl,line width=1pt',hid=None if 0 else 'badl,densely dashed,opacity=.5');s.image('tw%d.png'%k)
        f.raw(r'\begin{scope}[shift={(%.2f,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.1cm]{fig/tw%d.png}};'%(3.7*k,k)+'\n'.join(s.tz)+r'\node[kp] at (0,-2.5){$\tau=%s$};\end{scope}'%['0',r'\ell/4',r'\ell/2',r'\ell'][k])
    f.save('twist')
def ptorus():
    f=Flat(1.);R=2.3;v=[1+0j,H2D(-1+0j),-1+0j,H2D(1+0j)];f.raw(r'\fill[orb!10] '+P_(np.concatenate([geo(v[i],v[(i+1)%4]) for i in range(4)]),0,R)+'--cycle;\\draw[black!55] (0,0) circle (%.2f);'%R)
    A=np.array([[1,1],[1,2.]]);B=np.array([[1,-1],[-1,2.]])
    for M,c,n in ((A,'bad',r'\alpha'),(B,'quo',r'\beta')):
        w=np.linalg.eig(M)[1];fx=[H2D(complex(w[0,i]/w[1,i])) for i in range(2)];g=geo(*fx,n=400);keep=np.array([inside(q,v) for q in g]);f.raw(r'\draw[%s,line width=1.1pt] '%c+P_(g[keep][::4],0,R)+';');q=g[keep][len(g[keep])//4];f.label((R*q.real*1.0+(-.3 if c=='quo' else .3),R*q.imag+.1),'$%s$'%n,'text=%s,fill=white,fill opacity=.8,text opacity=1,inner sep=1pt'%c)
    for (i,j,rv),c in zip(((0,1,0),(2,3,1),(3,0,1),(1,2,0)),('smc','smc','orb','orb')): # 辺の対：(∞,-1)->(1,0)、(∞,1)->(-1,0)
        g=geo(v[i],v[j],81);g=g if not rv else g[::-1];f.raw(r'\draw[%s,line width=1pt] '%c+P_(g,0,R)+';');m=g[40]*R;d=(g[41]-g[40]);d/=abs(d);f.raw(r'\draw[%s,->,>={Stealth[length=2.2mm,width=1.8mm]},line width=1pt] (%.3f,%.3f)--(%.3f,%.3f);'%(c,m.real,m.imag,(m+.13*d).real,(m+.13*d).imag))
    for q in v: f.raw(r'\fill[bad] (%.3f,%.3f) circle (1.7pt);'%(R*q.real,R*q.imag))
    f.raw(r'\node[kp] at (0,-2.75){理想四角形の向かい合う辺を貼る};')
    t=np.linspace(0,3.1,140);ho=np.stack([.95+.2+t,0*t,0*t],-1);V,F=tubes([(circle((0,0,0),.95),.36),(ho,.30*np.exp(-1.0*t)+.012)],k=13,h=.032,pad=.5)
    V,F=cut(V,F,lambda p:p[:,0]<3.3);s=Scene(7.2,3.9,az=-72,el=38,scale=1.33,center=(.85,0,0),dpi=420);s.mesh(V,F,SKY,amb=.5)
    L=[p for p in sect(V,F,lambda p:p[:,1]-1e-4) if p[:,0].max()<0];s.curve(L[0],'badl,line width=1.2pt');s.curve(circle((0,0,.37),.95,N=200),'quol,line width=1.2pt',bias=.1)
    s.label((-1.62,0,0),r'$\alpha$','left,text=bad');s.label((0,-1.33,-.15),r'$\beta$','below=1pt,text=quo');s.label((3.3,0,0),r'尖点（無限に細い）','below=8pt,kp,text=bad',-.3);s.image('ptor.png')
    f.raw(r'\draw[ar] (2.6,0)--(3.5,0);\begin{scope}[shift={(7.3,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=7.2cm]{fig/ptor.png}};'+'\n'.join(s.tz)+r'\end{scope}');f.save('ptorus')
def inside(q,v): # 理想四角形の中
    for i in range(4):
        a,b=v[i],v[(i+1)%4];m=(a+b)/2;c=m/abs(m)**2;r=np.sqrt(abs(c)**2-1)
        if abs(q-c)<r: return False
    return True
def red(x,y,z,it=60):
    X=np.stack([x,y,z],-1).astype(float);par=np.zeros(x.shape,int);e=np.full(x.shape,9.)
    for _ in range(it):
        o=np.argsort(X,-1);inv=(o[...,0]>o[...,1]).astype(int)+(o[...,0]>o[...,2])+(o[...,1]>o[...,2]);X=np.take_along_axis(X,o,-1);par+=inv
        m=X[...,2]>X[...,0]*X[...,1]/2*(1+1e-12)
        if not m.any(): break
        X[m,2]=X[m,0]*X[m,1]-X[m,2];par[m]+=1
    return X,par%2
def marktri():
    n=2400;H=int(n*3**.5/2);X,Y=np.meshgrid((np.arange(n)+.5)/n,1-(np.arange(H)+.5)/H);c=Y;b=X-Y/2;a=1-b-c
    ok=(a>1e-5)&(b>1e-5)&(c>1e-5);aa,bb,cc=[np.where(ok,t,1/3) for t in (a,b,c)];T,par=red(1/np.sqrt(bb*cc),1/np.sqrt(aa*cc),1/np.sqrt(aa*bb))
    img=np.where(par[...,None]==0,rgb('#a9d5c4'),rgb('#dff0ea'));A=np.concatenate([img,ok[...,None].astype(float)],-1);h2=H//2*2;A=A[:h2].reshape(h2//2,2,n//2,2,4).mean((1,3));al=A[...,3:];A[...,:3]=np.where(al>0,A[...,:3],1)
    Image.fromarray((A*255).round().astype('uint8'),'RGBA').save('marktri.png',optimize=True)
    f=Flat(1.);W=7.6;h=W*3**.5/2;f.raw(r'\node[inner sep=0,anchor=south west] at (0,0){\includegraphics[width=%.2fcm,height=%.3fcm]{fig/marktri.png}};\draw[line width=.6pt] (0,0)--(%.2f,0)--(%.3f,%.3f)--cycle;'%(W,h,W,W/2,h))
    P=lambda t:(lambda a,b,c:((b+c/2)*W,c*h))(t[0]/(t[1]*t[2]),t[1]/(t[0]*t[2]),t[2]/(t[0]*t[1]))
    seen={(3,3,3)};fr=[(3,3,3)]
    for d in range(6):
        nf=[]
        for (x,y,z) in fr:
            for t in ((y*z-x,y,z),(x,x*z-y,z),(x,y,x*y-z)):
                if t not in seen and max(t)<4000: seen.add(t);nf.append(t)
        fr=nf
    for t in seen:
        p=P(t);sz=max(.35,1.9-.28*np.log(max(t)/3));f.raw(r'\fill[bad] (%.3f,%.3f) circle (%.2fpt);'%(p[0],p[1],sz))
    for t,pos in (((3,3,3),'above right'),((3,3,6),'above'),((6,3,3),'left'),((3,6,3),'right')): p=P(t);f.raw(r'\node[%s,font=\scriptsize,inner sep=2pt,text=bad] at (%.3f,%.3f){$(%d,%d,%d)$};'%(pos,p[0],p[1],*t))
    r8=8**.5;p=P((r8,r8,4));f.raw(r'\fill[orb] (%.3f,%.3f) circle (1.7pt);'%p)
    f.save('marktri')
def marksurf():
    X=lambda l,t:2*np.cosh(l/2);Yy=lambda l,t:2/np.tanh(l/2)*np.cosh(t/2);Z=lambda l,t:2/np.tanh(l/2)*np.cosh((t+l)/2)
    M=9.;s=Scene(7.4,6.6,az=45,el=24,scale=.55,center=(5.2,5.2,4.8),dpi=420)
    # (x,y) のグラフの 2 枚ではなく、対称な表示：三角形の座標 (a,b,c)
    def g(u,v):  # u,v in triangle coords
        a=u*(1-v);b=u*v;c=1-u;return 1/np.sqrt(b*c),1/np.sqrt(a*c),1/np.sqrt(a*b)
    sm=lambda t:t
    def G(p,q): u=1/(1+np.exp(-p));v=1/(1+np.exp(-q));return g(u,v)
    def col(U,V_,x,y,z):
        T,par=red(x,y,z);return np.where(par[...,None]==0,rgb('#7cc0a8'),rgb('#cfe8dd'))
    s.surf(G,(-3.6,4.6),(-4.4,4.4),GRN,colf=col,mask=lambda u,v,x,y,z:np.maximum(np.maximum(x,y),z)<M,amb=.55,spec=.06,maxn=6500,over=2.6)
    for t in ((3,3,3),(3,3,6),(3,6,3),(6,3,3)): s.dot(t,'circle,fill=bad,inner sep=1.4pt');s.label(t,'$(%d,%d,%d)$'%t,('above right' if t[2]>=3 and t[:2]==(3,3) else 'above')+',font=\\scriptsize,text=bad')
    o=np.array([2.,2,2])
    for i,n in enumerate('xyz'):
        e=np.zeros(3);e[i]=1;q,_=s.proj(np.stack([o,o+e*(M-.6)]));m=q[0]+(.93 if i==2 else .8)*(q[1]-q[0]);s.raw(r'\draw[->,black!60] (%.3f,%.3f)--(%.3f,%.3f) node[%s]{$%s$};'%(*m,*q[1],['below','below','above'][i],n))
    s.save('marksurf')
def farey():
    f=Flat(1.);R=3.6;f.raw(r'\draw[line width=.6pt] (0,0) circle (%.2f);'%R)
    pos=lambda p,q:(H2D(complex(p/q)) if q else 1+0j)*np.exp(1j*np.pi/2)*1
    rt=np.exp(1j*0)
    tri=[];lab={}
    def rec(u,v,mu,mv,mw,d): # 辺 uv の外側。mw は向かい側の数
        w=(u[0]+v[0],u[1]+v[1]);m=3*mu*mv-mw;tri.append((u,v,w,d));lab[w]=(m,d)
        if d<5: rec(u,w,mu,m,mv,d+1);rec(w,v,m,mv,mu,d+1)
    a,b,c=(0,1),(1,0),(1,1)  # 中央の三角形 0,∞,1
    for t in (a,b,c): lab[t]=(1,0)
    tri.append((a,b,c,0));rec((0,1),(1,1),1,1,1,1);rec((1,1),(1,0),1,1,1,1);rec((-1,0),(0,1),1,1,1,1)
    K=lambda w:(-w[0],-w[1]) if w[1]<0 or (w[1]==0 and w[0]<0) else w
    # 中央の三角形が正三角形に見えるように
    z0=[H2D(0j),H2D(1+0j),1+0j];tau=H2D(.5+.75**.5*1j);M=trans(-tau);ro=act(M,1+0j);po=lambda w:act(M,H2D(w[0]/w[1]+0j) if w[1] else 1+0j)/ro*1j
    bc=lambda u,v,w:cen(po(u),po(v),po(w))
    for (u,v,w,d) in tri:
        for s,t in ((u,v),(v,w),(w,u)): f.raw(r'\draw[black!45,line width=%.2fpt] '%max(.2,.55-.07*d)+P_(geo(po(s),po(t),50),0,R)+';')
    def edge(t1,t2,d): f.raw(r'\draw[orb,line width=%.2fpt] '%max(.5,2.0-.32*d)+P_(geo(t1,t2,20),0,R)+';')
    def rc(u,v,c0,d):
        w=(u[0]+v[0],u[1]+v[1]);c1=cen(po(u),po(v),po(w));edge(c0,c1,d)
        if d<5: rc(u,w,c1,d+1);rc(w,v,c1,d+1)
    c0=cen(po(a),po(b),po(c));rc((0,1),(1,1),c0,1);rc((1,1),(1,0),c0,1);rc((-1,0),(0,1),c0,1);f.raw(r'\fill[orb] (%.3f,%.3f) circle (2.4pt);'%(R*c0.real,R*c0.imag))
    for w,(m,d) in lab.items():
        if d>2: continue
        q=po(w);rr=[.70,.83,.905,.945][d];f.raw(r'\node[font=%s,inner sep=.5pt] at (%.3f,%.3f){$%d$};'%(['\\normalsize','\\small','\\scriptsize','\\tiny'][d],R*rr*q.real,R*rr*q.imag,m))
        if d<3: f.raw(r'\node[font=\scriptsize,text=black!55] at (%.3f,%.3f){$%s$};'%(R*1.07*q.real,R*1.07*q.imag,(r'\infty' if K(w)[1]==0 else (r'%d'%K(w)[0] if K(w)[1]==1 else (r'-' if K(w)[0]<0 else '')+r'\frac{%d}{%d}'%(abs(K(w)[0]),K(w)[1])))))
    f.save('farey')
def cen(a,b,c): # 理想三角形の中心
    v=[np.array([q.real,q.imag,1.]) for q in (a,b,c)];ip=lambda u,w:abs(u[0]*w[0]+u[1]*w[1]-u[2]*w[2])
    p=ip(v[1],v[2])*v[0]+ip(v[0],v[2])*v[1]+ip(v[0],v[1])*v[2];n=np.sqrt(p[2]**2-p[0]**2-p[1]**2);return complex(p[0],p[1])/(n+p[2])
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
