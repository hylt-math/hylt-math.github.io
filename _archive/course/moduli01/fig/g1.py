from r3d import *
import sys
w3=np.exp(2j*np.pi/3)
# ---- 1 ばねの運動（同じエネルギー）
def osc(al,ph,n=160,t0=0):
    u=np.cos(al/2)*np.exp(1j*ph/2);v=np.sin(al/2)*np.exp(-1j*ph/2);t=np.linspace(0,2*np.pi,n)+t0
    return u*np.exp(1j*t)+np.conj(v)*np.exp(-1j*t)
def c2(z): return np.stack([z.real,z.imag],-1)
def icon(F,c,al,ph,r,st='orbl',flat=True,tipst=''):
    z=osc(al,ph)*r+complex(*c); q=c2(z)
    F.append(r'\draw[%s] '%st+'--'.join('(%.3f,%.3f)'%tuple(a) for a in q[::4])+('--cycle;' if abs(al-np.pi/2)>1e-6 else ';'))
    if abs(al-np.pi/2)>.02:
        # 向きの矢印（曲率の小さい所に置く）
        for k0 in ([20] if r<.4 else [20,100]):
            k=k0;a,b=q[k-6],q[k+5];F.append(r'\draw[%s,smallar] (%.3f,%.3f)--(%.3f,%.3f);'%(st,*a,*b))
def f1():
    f=Flat();L=[(0,'円（左回り）'),(.3,'楕円'),(.5,'線分'),(.7,'楕円（右回り）'),(1,'円（右回り）')]
    for i,(a,t) in enumerate(L):
        x=i*3.0
        f.raw(r'\fill[black] (%.2f,0) circle(1.3pt);'%x)
        icon(f.tz,(x,0),a*np.pi,.9,.95)
        p=c2(osc(a*np.pi,.9,t0=.0)*.95)[9]; f.raw(r'\draw[black!55,decorate,decoration={zigzag,segment length=2.2pt,amplitude=1.3pt}] (%.3f,0)--(%.3f,%.3f);'%(x,x+p[0],p[1])); f.raw(r'\fill[lev] (%.3f,%.3f) circle(2pt);'%(x+p[0],p[1]))
        f.label((x,-1.5),t,'kp')
    f.save('osc')
def f2():
    s=Scene(8.4,8.0,az=20,el=24,scale=3.1)
    s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.8,spec=.03)
    th=np.linspace(0,2*np.pi,241)
    s.curve(np.stack([np.cos(th),np.sin(th),0*th],-1),'levl')
    s.curve([(0,0,0.999*(1+k*.01)) for k in range(30)],'black!60')
    for lat in (90,45,0,-38):
        n={90:1,45:6,0:10,-38:6}[lat]
        for k in range(n):
            ph=np.radians(20)+2*np.pi*k/n; al=np.radians(90-lat)
            p=np.array([np.sin(al)*np.cos(ph),np.sin(al)*np.sin(ph),np.cos(al)])
            if p@s.d<.28: continue
            q,_=s.proj(p); icon(s.tz,q,al,ph,.43,'draw=orb,line width=.7pt')
    s.label((0,0,1.28),'左回りの円',pos='above,kp')
    q,_=s.proj((0,-1,0)); s.raw(r'\node[kp,anchor=east,text=lev] at (%.2f,%.2f){赤道：線分};'%(q[0]-.25,q[1]))
    s.raw(r'\node[kp] at (0,-3.55){下の極：右回りの円};')
    s.save('ellsph')
def tri(al,ph):
    b=np.cos(al/2);c=np.sin(al/2)*np.exp(-1j*ph)   # b conj(c) の偏角が ph
    return np.array([b*w3**j+c*w3**(-j) for j in range(3)])
def triicon(F,c,z,r,st='draw=orb,line width=.7pt,fill=orb!14',mk=True,rot=0):
    q=c2(z*np.exp(1j*rot)*r+complex(*c))
    F.append(r'\draw[%s,line join=round] '%st+'--'.join('(%.3f,%.3f)'%tuple(a) for a in q)+'--cycle;')
    if mk:
        for a,m in zip(q,('circle,fill=black,inner sep=1.05pt','circle,draw=black,fill=white,line width=.5pt,inner sep=1.05pt','rectangle,fill=lev,inner sep=1.35pt')): F.append(r'\node[%s] at (%.3f,%.3f){};'%(m,*a))
def f3():
    s=Scene(8.6,8.2,az=20,el=26,scale=3.2)
    s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.8,spec=.03)
    th=np.linspace(0,2*np.pi,241)
    s.curve(np.stack([np.cos(th),np.sin(th),0*th],-1),'levl')
    # 2頂点が一致する点
    for (j,k) in ((0,1),(1,2),(2,0)):
        for ph in np.linspace(0,2*np.pi,3601):
            z=tri(np.pi/2,ph)
            if abs(z[j]-z[k])<2e-3: 
                p=np.array([np.cos(ph),np.sin(ph),0]); 
                m=np.linspace(-np.pi/2,np.pi/2,80)
                s.curve(np.stack([np.cos(m)*p[0],np.cos(m)*p[1],np.sin(m)],-1),'black!45,line width=.5pt',hid=None)
                print(j,k,np.degrees(ph)); break
    for lat in (90,48,0,-35):
        n={90:1,48:9,0:12,-35:9}[lat]
        for k in range(n):
            ph=np.radians(20)*0+2*np.pi*k/n; al=np.radians(90-lat)
            p=np.array([np.sin(al)*np.cos(ph),np.sin(al)*np.sin(ph),np.cos(al)])
            if p@s.d<.3: continue
            q,_=s.proj(p); z=tri(al,ph); triicon(s.tz,q,z,.36)
    s.label((0,0,1.0),'正三角形',pos='above,kp',dy=.42)
    q,_=s.proj((0,-1,0)); s.raw(r'\node[kp,anchor=east,text=lev] at (%.2f,%.2f){赤道：\\一直線};'%(q[0]-.3,q[1]))
    s.raw(r'\node[kp] at (0,-3.75){下の極：裏返しの正三角形};')
    s.save('trisph')
def f4():
    # 名前のない三角形：角 (60度 x 90度) の領域。等積方位図法。x = 2 sin(al/2)
    f=Flat(4.6)
    # 2頂点一致 ph=ph0, 隣は中点 ph0+60
    ph0=None
    for ph in np.linspace(0,2*np.pi,7201):
        z=tri(np.pi/2,ph)
        if abs(z[1]-z[2])<1e-3: ph0=ph;break
    R=2*np.sin(np.pi/4)
    def P(al,d): r=2*np.sin(al/2);return np.array([r*np.cos(d),r*np.sin(d)])   # d=ph-ph0 in [0,pi/3]
    arc=[P(np.pi/2,d) for d in np.linspace(0,np.pi/3,60)]
    f.raw(r'\fill[quo!9] (0,0)--'+'--'.join('(%.3f,%.3f)'%tuple(a*4.6) for a in arc)+'--cycle;')
    f.path([P(np.pi/2*t,0) for t in np.linspace(0,1,30)],'quol');f.path([P(np.pi/2*t,np.pi/3) for t in np.linspace(0,1,30)],'quol,densely dashed');f.path(arc,'levl,line width=1.2pt')
    pts=[]
    for i,al in enumerate(np.radians([0,20,38,56,73,90])):
        n=[1,2,3,4,5,6][i]
        for d in np.linspace(0,np.pi/3,n) if n>1 else [0]:
            z=tri(al,ph0+d); q=P(al,d)*4.6
            # 最長辺を下に
            L=[abs(z[(k+1)%3]-z[k]) for k in range(3)];k=int(np.argmax(np.round(L,6)));e=z[(k+1)%3]-z[k];rot=-np.angle(e)
            z2=z*np.exp(1j*rot); 
            if z2.imag.mean()<z2[k].imag-1e-9: z2=-z2
            if z2[(k+2)%3].real>(z2[k].real+z2[(k+1)%3].real)/2+1e-9: z2=-np.conj(z2)
            z2=z2-1j*(z2.imag.max()+z2.imag.min())/2-(z2.real.max()+z2.real.min())/2
            pq=c2(z2*.33+complex(*q)); 
            f.raw(r'\draw[draw=orb,line width=.7pt,fill=white,line join=round] '+'--'.join('(%.3f,%.3f)'%tuple(a) for a in pq)+'--cycle;')
            for a in pq: f.raw(r'\fill[black] (%.3f,%.3f) circle(.9pt);'%tuple(a))
    f.raw(r'\node[kp,anchor=east] at (-.5,0){正三角形\\（対称性 6 個）};')
    f.raw(r'\node[kp,anchor=north] at (3.2,-.42){二等辺三角形（とがった形）　対称性 2 個};')
    a=P(np.pi/2*.5,np.pi/3)*4.6; f.raw(r'\node[kp,anchor=south,rotate=60] at (%.2f,%.2f){二等辺三角形（平たい形）};'%(a[0]-.42,a[1]+.25))
    a=P(np.pi/2,np.pi/6)*4.6; f.raw(r'\node[kp,anchor=west,text=lev] at (%.2f,%.2f){一直線につぶれた\\三角形};'%(a[0]+.45,a[1]))
    f.raw(r'\node[kp,anchor=west] at (6.95,-.1){2 頂点が一致};')
    f.save('trireg')
    return ph0
def f5():
    # 3 段の手順
    rng=np.random.default_rng(5);f=Flat()
    def grid(x0,eq):
        k=0
        for i in range(3):
            for j in range(3):
                c=(x0+(j-1)*1.18,(1-i)*1.12); al=[.1,.38,.5,.62,.9,.25,.75,.5,.3][k]*np.pi;ph=[.3,1.2,2.6,.9,2,5,4,5.3,3.1][k]; r=.44 if eq else [.2,.5,.33,.45,.27,.52,.38,.3,.48][k]
                icon(f.tz,c,al,ph,r,'draw=orb,line width=.65pt'); p=c2(osc(al,ph,t0=rng.uniform(0,6.28))*r+complex(*c))[0]; f.raw(r'\fill[lev] (%.3f,%.3f) circle(1.3pt);'%tuple(p)); k+=1
    for x0,t,b in ((0,'ばねの運動の全体','4 次元'),(5.6,'エネルギーが $E$ の運動','3 次元（$S^3$）'),(11.2,'時間のずれを無視','2 次元（$S^2$）')):
        f.raw(r'\draw[black!35,rounded corners=3pt] (%.2f,-1.85) rectangle (%.2f,1.8);'%(x0-1.95,x0+1.95)); f.raw(r'\node[kp,anchor=south] at (%.2f,1.85){%s};\node[kp,anchor=north] at (%.2f,-1.9){%s};'%(x0,t,x0,b))
    grid(0,False);grid(5.6,True)
    f.raw(r'\node[inner sep=0] at (11.2,0){\includegraphics[width=3.3cm]{fig/ellmini.png}};')
    s=Scene(3.3,3.3,az=20,el=24,scale=1.55,dpi=600);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.8,spec=.03);s.image('ellmini.png')
    for lat,n in ((90,1),(42,5),(0,8),(-40,5)):
        for k in range(n):
            ph=np.radians(20)+2*np.pi*k/n; al=np.radians(90-lat);p=np.array([np.sin(al)*np.cos(ph),np.sin(al)*np.sin(ph),np.cos(al)])
            if p@s.d<.28: continue
            q,_=s.proj(p); icon(f.tz,q+np.array([11.2,0]),al,ph,.25,'draw=orb,line width=.6pt')
    f.raw(r'\draw[ar,levl] (2.1,0)--(3.5,0) node[midway,above,kp,text=lev]{方程式} node[midway,below]{$H=E$};')
    f.raw(r'\draw[ar,orbl] (7.7,0)--(9.1,0) node[midway,above,kp,text=orb]{対称性で} node[midway,below,kp,text=orb]{割る};')
    f.save('recipe')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f1','f2','f3','f4','f5']): print(n,globals()[n]())
