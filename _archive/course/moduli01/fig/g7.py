from r3d import *
import sys
T=np.linspace(0,2*np.pi,241)
def circ(s,c,r,n,col=BLUE,w=.022):
    n=np.array(n,float)/np.linalg.norm(n);e=np.cross(n,[.31,.52,.79]);e/=np.linalg.norm(e);g=np.cross(n,e);P=np.array(c)+r*(np.outer(np.cos(T),e)+np.outer(np.sin(T),g));s.tube(P,w,col,closed=True);return P
def f1():
    # H -> R^3：各点の上に円周（大きさ sqrt(2|x|)）、原点の上だけ 1 点
    s=Scene(7.2,6.2,az=28,el=18,scale=1.0,dpi=420)
    s.surf(sphere(1.0),(0,np.pi),(0,2*np.pi),'#cfe8df',.45,amb=.85,spec=.02,occl=False);s.surf(sphere(2.2),(0,np.pi),(0,2*np.pi),'#cfe8df',.22,amb=.9,spec=.02,occl=False)
    rng=np.random.default_rng(3)
    for R,n in ((1.0,8),(2.2,15)):
        for k in range(n):
            z=1-2*(k+.5)/n;ph=2.39996*k+.4;p=R*np.array([np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z])
            back=p@s.d<-.2; circ(s,p,.17*np.sqrt(R),s.d+np.array([.5,-.6,.9])*.5,SKY if back else BLUE,.028)
    s.ball((0,0,0),.085,RED);o=s.proj((0,0,0))[0]
    s.raw(r'\node[bad,kp,anchor=west] at (.12,.02){$0$ の上：1 点};')
    s.raw(r'\node[kp,text=orb,anchor=west] at (2.35,1.35){ほかの点の上：円周};\node[kp,text=quo,anchor=west] at (2.35,-1.35){球面 $|x|=\rho$ の上：$S^3$};');s.save('hopf3')
def f2():
    # Eguchi–Hanson：線分の上の円周が球面を作る
    s=Scene(8.6,4.6,az=-70,el=16,scale=1.3,dpi=420);L=1.5
    prof=lambda x:.62*np.sqrt(np.clip(1-(x/L)**2,0,None))
    s.surf(lambda u,v:(-L*np.cos(u),.62*np.sin(u)*np.cos(v),.62*np.sin(u)*np.sin(v)),(0,np.pi),(0,2*np.pi),'#e3a0ac',.55,amb=.7)
    for x in np.linspace(-1.2,1.2,7): circ(s,(x,0,0),prof(x),(1,0,0),BLUE,.02)
    for p in ((-2.4,0,.9),(-2.6,0,-.9),(2.5,0,.95),(2.4,0,-.9),(0,0,1.35),(.3,0,-1.3)): circ(s,p,.27,s.d+np.array([.5,-.3,.8]),BLUE,.022);q=s.proj(p)[0];s.dot(p,'circle,fill=quo,inner sep=1pt')
    a,b=s.proj((-L,0,0))[0],s.proj((L,0,0))[0];s.raw(r'\draw[quol,line width=1.3pt] (%.2f,%.2f)--(%.2f,%.2f);'%(*a,*b))
    for p,t in ((a,'$0$'),(b,'$c$')): s.raw(r'\fill[bad] (%.2f,%.2f) circle(2.6pt);\node[bad] at (%.2f,%.2f){%s};'%(*p,p[0]+(-.3 if p[0]<0 else .3),p[1]-.05,t))
    s.raw(r'\node[kp,text=bad] at (0,-1.0){\contour{white}{}};' if False else '');s.save('eh')
def f3():
    f=Flat()
    L=[('q0','錐 $x^2+y^2=z^2$'),('q1','頂点を円周に取り替える（解消）'),('q2','$x^2+y^2=z^2+\\varepsilon$（変形）')]
    for i,(nm,t) in enumerate(L):
        s=Scene(4.0,4.2,az=25,el=17,scale=1.25,dpi=420)
        ln=([-.8,-.4,.4,.8],[k*np.pi/5 for k in range(10)],.012,'#4f8f7c')
        if i==0: s.surf(lambda z,t:(z*np.cos(t),z*np.sin(t),z),(-1.2,1.2),(0,2*np.pi),'#bfe0d4',1,amb=.6,lines=ln)
        elif i==1:
            r=.34;s.surf(lambda z,t:((abs(z)+r*np.exp(-abs(z)*6)*1)*np.cos(t),(abs(z)+r*np.exp(-abs(z)*6))*np.sin(t),z),(-1.2,1.2),(0,2*np.pi),'#bfe0d4',1,amb=.6,lines=ln)
            s.curve(np.stack([r*np.cos(T)*1.01,r*np.sin(T)*1.01,0*T],-1),'badl,line width=1.7pt',hid='opacity=.35')
        else:
            e=.14;s.surf(lambda z,t:(np.sqrt(z*z+e)*np.cos(t),np.sqrt(z*z+e)*np.sin(t),z),(-1.2,1.2),(0,2*np.pi),'#bfe0d4',1,amb=.6,lines=ln);s.curve(np.stack([e**.5*np.cos(T)*1.01,e**.5*np.sin(T)*1.01,0*T],-1),'levl,densely dashed,line width=1.7pt',hid='opacity=.35')
        s.image(nm+'.png');x=i*4.9;f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=4cm]{fig/%s.png}};\begin{scope}[shift={(%.2f,0)}]'%(x,nm,x));f.tz+=s.tz
        if i==0: f.raw(r'\fill[bad] (0,0) circle(2pt);')
        f.raw(r'\node[kp] at (0,-2.25){%s};\end{scope}'%t)
    f.raw(r'\draw[ar,black!60] (2.75,0)--(2.1,0);\draw[ar,black!60] (7.0,0)--(7.6,0);' if False else r'');f.save('resdef')
def f4():
    # 4 点と 3 つの球面 A3
    s=Scene(9.6,3.8,az=-72,el=18,scale=1.2,dpi=420,center=(0,0,0));P=np.array([(-3.0,0,-.35),(-1.0,.3,.45),(1.05,-.2,-.25),(3.0,.2,.4)])
    for k in range(3):
        a,b=P[k],P[k+1];m=(a+b)/2;ax=(b-a)/2;l=np.linalg.norm(ax);ax/=l;e=np.cross(ax,[0,0,1]);e/=np.linalg.norm(e);g=np.cross(ax,e);h=.5
        s.surf(lambda u,v:tuple(m[i]-l*np.cos(u)*ax[i]+h*np.sin(u)*(np.cos(v)*e[i]+np.sin(v)*g[i]) for i in range(3)),(0,np.pi),(0,2*np.pi),('#e3a0ac','#f0c8a0','#e3a0ac')[k],.7,amb=.7)
        for t in (-.6,0,.6): circ(s,m+ax*l*t,h*np.sqrt(1-t*t),ax,BLUE,.018)
        q=s.proj(m)[0];s.raw(r'\node[fill=white,fill opacity=.75,text opacity=1,inner sep=1pt,text=bad] at (%.2f,%.2f){$S_%d$};'%(q[0]+.28,q[1],k+1))
    for k,p in enumerate(P): q=s.proj(p)[0];s.raw(r'\fill[bad] (%.2f,%.2f) circle(2.6pt);\node[bad] at (%.2f,%.2f){$p_%d$};'%(*q,q[0]+(-.35 if k==0 else .35 if k==3 else 0),q[1]+(0 if k in(0,3) else .36 if k==1 else -.42),k))
    s.raw(r'\begin{scope}[shift={(6.6,0)}]\draw[line width=1pt] (0,0)--(2.4,0);\foreach \x in {0,1.2,2.4}{\draw[fill=white,line width=1pt] (\x,0) circle(4pt) node[above=4pt]{$-2$};}\node[kp] at (1.2,-.6){$A_3$ の図};\end{scope}')
    s.save('chain')
def f5():
    # 壁の余次元：直線の中の点、空間の中の点
    s=Scene(3.6,3.4,az=30,el=20,scale=1.25);s.surf(sphere(1.1),(0,np.pi),(0,2*np.pi),'#cfe8df',.3,amb=.9,spec=0,occl=False);s.image('r3ball.png')
    f=Flat();f.raw(r'\draw[line width=1pt,quo] (-2.2,0)--(2.2,0);\fill[bad] (0,0) circle(3pt) node[below=3pt,kp,text=bad]{壁};\draw[orbl,ar] (-1.7,.35)--(1.7,.35) node[midway,above,kp,text=orb]{必ず壁を通る};\node[kp] at (0,-1.5){Kähler 商：$c\in\R$};')
    f.raw(r'\begin{scope}[shift={(7,0)}]\node[inner sep=0] at (0,0){\includegraphics[width=3.6cm]{fig/r3ball.png}};\fill[bad] (0,0) circle(3pt) node[below=3pt,kp,text=bad]{壁};')
    P=np.stack([1.1*np.cos(T[:121]),0.5*np.sin(T[:121])*0+.2*np.sin(T[:121]),1.1*np.sin(T[:121])*.75],-1);q=s.proj(P)[0][::-1];f.path(q,'orbl,ar,line width=1.2pt');f.raw(r'\node[kp,text=orb] at (0,1.55){よけて通れる};\node[kp] at (0,-1.75){超ケーラー商：$c\in\R^3$};\end{scope}');f.save('codim')
def f6():
    # 複素構造の球面
    s=Scene(4.6,4.6,az=25,el=18,scale=1.7);s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.84,spec=.03);s.curve(np.stack([np.cos(T),np.sin(T),0*T],-1),'black!50,line width=.6pt')
    for z,t,p in ((1,r'$I$：$S$ は複素曲線','above'),(-1,r'$-I$：逆向きの複素曲線','below')): q=s.proj((0,0,z))[0];s.raw(r'\fill[bad] (%.2f,%.2f) circle(2.4pt);\node[kp,%s,text=bad] at (%.2f,%.2f){%s};'%(*q,p,0,q[1]*(1.13),t))
    for v,t in (((np.cos(np.radians(-10)),np.sin(np.radians(-10)),0),'$J$'),((np.cos(np.radians(80)),np.sin(np.radians(80)),0),'$K$')): q=s.proj(v)[0];s.raw(r'\fill (%.2f,%.2f) circle(1.8pt) node[below right]{%s};'%(*q,t))
    s.raw(r'\node[kp,anchor=west] at (2.0,-.2){ほかの複素構造では、\\$S$ は複素曲線でない};');s.save('twistor')
def f7():
    # instanton のエネルギー密度：λ を変える。錐 C^2/±1 の上の点
    f=Flat()
    for i,l in enumerate((.35,.6,1.0)):
        s=Scene(3.9,3.2,az=30,el=24,scale=.95,center=(0,0,.55),dpi=420);k=.045;h=lambda r:k*48*l**4/(l*l+r*r)**4*.5
        cap=lambda r:1.75*(h(r)/h(0))*(.35/l)**.9
        s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),cap(r)),(0.001,1.7),(0,2*np.pi),'#f3c493',1,amb=.55,lines=([.2,.4,.6,.9,1.2,1.5],[j*np.pi/6 for j in range(12)],.01,'#c8600a'));s.image('inst%d.png'%i)
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=3.9cm]{fig/inst%d.png}};'%(i*4.1,i))
    f.raw(r'\draw[ar] (-1,-1.75)--(9.2,-1.75) node[midway,below,kp]{錐の頂点からの距離 $\lambda$（instanton の幅）が大きくなる};');f.save('inst')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,8)]): globals()[n]()
