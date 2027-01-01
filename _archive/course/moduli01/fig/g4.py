from r3d import *
import poly,sys
T=np.linspace(0,2*np.pi,241)
def cir(r,z=0,c=(0,0)): return np.stack([c[0]+r*np.cos(T),c[1]+r*np.sin(T),0*T+z],-1)
pl=lambda P,o=(0,0):'--'.join('(%.3f,%.3f)'%(a[0]+o[0],a[1]+o[1]) for a in P)
HC=[np.linspace(0,1,7)]
def col(ph): 
    import colorsys; return np.array(colorsys.hls_to_rgb((ph/(2*np.pi))%1,.48,.55))
def f1():
    # Hopf ファイバー：S^3 の軌道を立体射影。底の点の緯度 3 つ
    s=Scene(7.4,6.2,az=25,el=40,scale=1.38,center=(0,0,0),dpi=380)
    b=Scene(3.0,3.0,az=25,el=28,scale=1.3,dpi=600);b.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.82,spec=.03)
    t=np.linspace(0,2*np.pi,500)
    for al,n in ((np.radians(38),9),(np.radians(90),9)):
        for k in range(n):
            ph=2*np.pi*k/n
            if al<1.5 and False: continue
            u=np.cos(al/2)*np.exp(1j*t);v=np.sin(al/2)*np.exp(1j*(t-ph))   # u conj v の偏角 ph
            X=np.stack([u.real,u.imag,v.real,v.imag],-1); P=X[:,:3]/(1-X[:,3:])
            s.tube(P,.05 if al<1.5 else .03,col(ph)*(1.12 if al<1.5 else .8),closed=True)
            p=(np.sin(al)*np.cos(ph),np.sin(al)*np.sin(ph),np.cos(al))
            b.ball(tuple(np.array(p)*1.0),.075,col(ph)*(1.12 if al<1.5 else .8),occl=True)
    s.image('hopf.png');b.image('hopfb.png')
    f=Flat();f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=7.4cm]{fig/hopf.png}};\node[inner sep=0] at (7.6,0){\includegraphics[width=3cm]{fig/hopfb.png}};\draw[ar] (3.9,0)--(5.8,0) node[midway,above,kp]{1 本の円周} node[midway,below,kp]{$\mapsto$ 1 点};\node[kp] at (0,-3.3){$\mu^{-1}(c)=S^3$};\node[kp] at (7.6,-1.75){商 $S^2$};')
    f.save('hopf')
def f2():
    # 四分平面・八分空間を切る
    f=Flat()
    f.raw(r'\fill[quo!10] (0,0)--(2.6,0)--(2.6,2.6)--(0,2.6)--cycle;\draw[ar] (0,0)--(2.9,0) node[below]{$\frac12|z_1|^2$};\draw[ar] (0,0)--(0,2.9) node[left]{$\frac12|z_2|^2$};\draw[levl,line width=1.5pt] (2,0)--(0,2);\fill[bad] (2,0) circle(2pt) (0,2) circle(2pt);\node[lev,anchor=west] at (1.15,1.15){$\mu=c$};\node[below] at (2,0){$c$};')
    f.raw(r'\node[kp] at (1.3,-1.75){$\C^2\sq_{\!c}\,S^1=\CP^1$};')
    s=Scene(5,5,az=32,el=24,scale=1.15,center=(0,0,0));o=(7.6,.3)
    for a,l,p in (((2.9,0,0),r'$\frac12|z_1|^2$','below'),((0,2.9,0),r'$\frac12|z_2|^2$','right'),((0,0,2.7),r'$\frac12|z_3|^2$','above')):
        q=s.proj(a)[0];f.raw(r'\draw[ar] (%.2f,%.2f)--(%.3f,%.3f) node[%s]{%s};'%(*o,q[0]+o[0],q[1]+o[1],p,l))
    P=[s.proj(v)[0] for v in ((2,0,0),(0,2,0),(0,0,2))]
    f.raw(r'\fill[lev!22,fill opacity=.85] %s--cycle;\draw[levl,line width=1.3pt] %s--cycle;'%(pl(P,o),pl(P,o)))
    for p in P: f.raw(r'\fill[bad] (%.3f,%.3f) circle(2pt);'%(p[0]+o[0],p[1]+o[1]))
    f.raw(r'\node[kp] at (%.2f,-1.75){$\C^3\sq_{\!c}\,S^1=\CP^2$};'%o[0]);f.save('slices')
CUBE=[((1,0,0),1),((0,1,0),1),((0,0,1),1),((-1,0,0),0),((0,-1,0),0),((0,0,-1),0)]
def f3():
    # 立方体を対角線に垂直な平面で切るコマ送り
    f=Flat();a3=np.array([1,1,1.]);e1=np.array([1,-1,0])/2**.5;e2=np.array([-1,-1,2])/6**.5
    L=[(.6,r'$\CP^2$'),(1,'壁'),(1.45,r'$\CP^2$ を 3 点でブローアップ'),(2,'壁'),(2.4,r'$\CP^2$')]
    for i,(c,t) in enumerate(L):
        s=Scene(3,3,az=28,el=20,scale=1.28,center=(.5,.5,.5));o=(i*3.15,0)
        W=poly.cut(CUBE,a3,c)
        poly.draw(f.tz,s,CUBE,fill=None,st='black!55',off=o,vst=None)
        f.raw(r'\fill[lev!45,fill opacity=.75] %s--cycle;\draw[levl] %s--cycle;'%(pl([s.proj(w)[0] for w in W],o),pl([s.proj(w)[0] for w in W],o)))
        for e in ((0,1,1),(1,0,1),(1,1,0)):
            a,b=s.proj(np.ones(3))[0],s.proj(np.array(e,float))[0];f.raw(r'\draw[black!75,line width=.7pt] (%.3f,%.3f)--(%.3f,%.3f);'%(a[0]+o[0],a[1],b[0]+o[0],b[1]))
        Q=[(1.28*(w@e1),1.28*(w@e2)) for w in W];g=(i*3.15,-2.45)
        # 辺の色：もとの辺（座標=0 の面）と切り口の辺（座標=1 の面）
        f.raw(r'\fill[quo!12] %s--cycle;'%pl(Q,g))
        for k in range(len(W)):
            p,q=W[k],W[(k+1)%len(W)];one=any(abs(p[j]-1)<1e-7 and abs(q[j]-1)<1e-7 for j in range(3))
            f.raw(r'\draw[%s,line width=1.3pt] (%.3f,%.3f)--(%.3f,%.3f);'%('bad' if one else 'quo',Q[k][0]+g[0],Q[k][1]+g[1],Q[(k+1)%len(W)][0]+g[0],Q[(k+1)%len(W)][1]+g[1]))
        if t=='壁':
            for q in Q: f.raw(r'\fill[black] (%.3f,%.3f) circle(2pt);'%(q[0]+g[0],q[1]+g[1]))
        f.raw(r'\node[kp] at (%.2f,1.5){$c=%g$};\node[kp] at (%.2f,-3.75){%s};'%(o[0],c,o[0],t))
        if i<4: f.raw(r'\draw[smallar,black!60] (%.2f,-2.45)--(%.2f,-2.45);'%(o[0]+1.35,o[0]+1.75))
    f.save('cube')
def f4():
    # 球面の面積：もとの 3 本と例外の 3 本（c の区分的 1 次関数）
    f=Flat();X=3.2;Y=1.9
    f.raw(r'\draw[ar] (0,0)--(%.2f,0) node[right]{$c$};\draw[ar] (0,0)--(0,%.2f) node[above,kp]{面積$/2\pi$};'%(3*X+.4,Y+.5))
    for c in (1,2,3): f.raw(r'\draw[black!40,densely dotted] (%.2f,0)--(%.2f,%.2f);\node[below] at (%.2f,0){$%d$};'%(c*X,c*X,Y+.2,c*X,c))
    f.raw(r'\node[left] at (0,%.2f){$1$};\draw (-.05,%.2f)--(.05,%.2f);'%(Y,Y,Y))
    f.raw(r'\draw[quol,line width=1.4pt] (0,0)--(%.2f,%.2f)--(%.2f,0);\draw[badl,line width=1.4pt,densely dashed] (%.2f,0)--(%.2f,%.2f)--(%.2f,0);'%(X,Y,2*X,X,2*X,Y,3*X))
    f.raw(r'\node[kp,text=quo,anchor=south east] at (%.2f,%.2f){緑の辺（直線）};\node[kp,text=bad,anchor=south west] at (%.2f,%.2f){赤の辺（例外曲線）};'%(X*.66,Y*.74,2*X+.33*X,Y*.74))
    f.raw(r'\node[kp] at (%.2f,-.75){三角形};\node[kp] at (%.2f,-.75){六角形};\node[kp] at (%.2f,-.75){三角形};'%(.5*X,1.5*X,2.5*X));f.save('dh')
def heli(s,c='#bfe0d4',R=1,h=1.0,al=1):
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),h*(t-np.pi/2)),(-R,R),(0,np.pi),c,al,amb=.62,spec=.05,back='#9cc7b8',lines=([],list(np.linspace(0,np.pi,13)),.014,'#6fae9b'))
def f5():
    # 実のブローアップ：らせん階段。下は平面
    s=Scene(5.4,7.2,az=-62,el=16,scale=1.55,center=(0,0,-.55));h=.95
    heli(s,h=h)
    s.tube([(0,0,h*z) for z in np.linspace(-np.pi/2,np.pi/2,80)],.032,RED,occl=False)
    zz=-2.55
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),0*r+zz),(0,1),(0,2*np.pi),'#f3efe6',1,amb=.9,spec=0)
    for t in np.linspace(0,np.pi,13)[:-1]: s.curve([(r*np.cos(t),r*np.sin(t),zz+.01) for r in np.linspace(-1,1,30)],'black!35,line width=.5pt',hid=None)
    s.curve(cir(1,zz),'black!50',hid=None)
    for t,c in ((np.pi*.25,'orb'),(np.pi*.75,'lev')):
        st='draw=%s,line width=1.4pt%s'%(c,'' if c=='orb' else ',densely dashed');r=np.linspace(-1,1,60)
        s.curve(np.stack([r*np.cos(t),r*np.sin(t),0*r+h*(t-np.pi/2)+.012],-1),st,hid='opacity=.35');s.curve(np.stack([r*np.cos(t),r*np.sin(t),0*r+zz+.012],-1),st,hid=None)
    s.dot((0,0,zz+.012),'circle,fill=bad,inner sep=1.8pt')
    a=s.proj((0,0,-1.72))[0];b=s.proj((0,0,zz+.25))[0];s.raw(r'\draw[ar] (%.2f,%.2f)--(%.2f,%.2f);'%(a[0]+1.9,a[1]+.1,b[0]+1.9,b[1]-.1))
    a=s.proj((0,0,h*np.pi/2))[0];s.raw(r'\node[kp,text=bad,anchor=south] at (%.2f,%.2f){例外曲線 $E$（真ん中の軸）};'%(a[0],a[1]+.05))
    s.save('blow')
    # 結節点のある 3 次曲線 y^2=x^2(x+1) の持ち上げ
    s=Scene(5.4,7.2,az=-62,el=16,scale=1.55,center=(0,0,-.55));heli(s,h=h)
    s.tube([(0,0,h*z) for z in np.linspace(-np.pi/2,np.pi/2,80)],.026,RED,occl=False)
    s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),0*r+zz),(0,1),(0,2*np.pi),'#f3efe6',1,amb=.9,spec=0);s.curve(cir(1,zz),'black!50',hid=None)
    m=np.linspace(-1.55,1.55,900);x=m*m-1;y=m*x;k=.78;x,y=x*k,y*k;ok=x*x+y*y<1
    th=np.arctan2(m,1.0);th=np.where(th<0,th+np.pi,th)   # 傾き m の直線の角度 0..pi
    seg=np.split(np.arange(len(m)),[np.argmax(m>=0)])
    for g in seg:
        g=g[ok[g]];s.curve(np.stack([x[g],y[g],h*(th[g]-np.pi/2)+.02],-1),'draw=orb,line width=1.7pt',hid='opacity=.35',bias=.07)
    g=np.flatnonzero(ok);s.curve(np.stack([x[g],y[g],0*x[g]+zz+.012],-1),'draw=orb,line width=1.7pt',hid=None)
    s.dot((0,0,zz+.012),'circle,fill=bad,inner sep=1.8pt')
    for mm in (1,-1): t=np.arctan(mm)%np.pi; s.dot((0,0,h*(t-np.pi/2)),'circle,fill=white,draw=bad,line width=.9pt,inner sep=1.7pt')
    a=s.proj((0,0,-1.72))[0];b=s.proj((0,0,zz+.25))[0];s.raw(r'\draw[ar] (%.2f,%.2f)--(%.2f,%.2f);'%(a[0]+1.9,a[1]+.1,b[0]+1.9,b[1]-.1))
    a=s.proj((0,0,h*np.pi/2))[0];s.raw(r'\node[kp,text=orb,anchor=south] at (%.2f,%.2f){2 つの枝が別の高さを通る};'%(a[0],a[1]+.05))
    s.save('blownode')
def f6():
    # x1^2+x2^2-y^2=2c：二葉→錐→一葉
    f=Flat()
    for i,(c,t,u) in enumerate(((-.3,r'$c<0$','平面'),(0,r'$c=0$','頂点のとがった平面'),(.3,r'$c>0$','平面を 1 点でブローアップ'))):
        s=Scene(4.2,4.4,az=25,el=17,scale=1.25,dpi=420);H=1.35
        if c<0:
            for sg,cl in ((1,'#f3c493'),(-1,'#f8e0c6')): s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),sg*np.sqrt(r*r-2*c)),(0,np.sqrt(H*H+2*c)),(0,2*np.pi),cl,1,amb=.6,lines=([.4,.8],[k*np.pi/4 for k in range(8)],.012,'#c8600a'))
        elif c==0:
            for sg,cl in ((1,'#f3c493'),(-1,'#f8e0c6')): s.surf(lambda r,t:(r*np.cos(t),r*np.sin(t),sg*r),(0.001,H),(0,2*np.pi),cl,1,amb=.6,lines=([.5,1.],[k*np.pi/4 for k in range(8)],.012,'#c8600a'))
        else:
            s.surf(lambda z,t:(np.sqrt(z*z+2*c)*np.cos(t),np.sqrt(z*z+2*c)*np.sin(t),z),(-1.1,1.1),(0,2*np.pi),'#f3c493',1,amb=.6,lines=([-.7,.7],[k*np.pi/4 for k in range(8)],.012,'#c8600a'))
            s.curve(cir(np.sqrt(2*c)*1.003,0),'badl,line width=1.5pt',hid='opacity=.35')
        s.image('quad%d.png'%i);x=i*4.9
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=4.2cm]{fig/quad%d.png}};\begin{scope}[shift={(%.2f,0)}]'%(x,i,x));f.tz+=s.tz
        if c<=0: q=s.proj((0,0,0))[0];f.raw(r'\fill[bad] (%.2f,%.2f) circle(1.6pt);'%tuple(q)) if c==0 else None
        f.raw(r'\end{scope}\node at (%.2f,2.25){%s};\node[kp] at (%.2f,-2.3){$\pm1$ で割ると：%s};'%(x,t,x,u))
        if i<2: f.raw(r'\draw[ar,black!60] (%.2f,0)--(%.2f,0);'%(x+2.15,x+2.75))
    f.save('quad')
def f7():
    # (1,1,-1) の多角形：角が切れる
    f=Flat()
    for i,(c,t) in enumerate(((-.5,r'$c<0$：$\C^2$'),(0,r'$c=0$'),(.9,r'$c>0$：$\C^2$ を 1 点でブローアップ'))):
        x=i*4.9;B=2.5;f.raw(r'\begin{scope}[shift={(%.2f,0)}]'%x)
        P=[(0,0),(B,0),(B,B),(0,B)] if c<=0 else [(c,0),(B,0),(B,B),(0,B),(0,c)]
        f.raw(r'\fill[quo!12] %s--cycle;'%pl(P));
        f.raw(r'\draw[quol] (%.2f,0)--(%.2f,0) (0,%.2f)--(0,%.2f);'%(max(c,0),B,max(c,0),B))
        for k in range(-3,4):
            d=.45*k
        if c<0: f.raw(r'\draw[lev,densely dashed] (%.2f,%.2f)--(%.2f,%.2f);\node[lev,font=\scriptsize,anchor=north east] at (-.2,-.45){$a_1+a_2=c$};\fill[bad] (0,0) circle(2pt);'%(.25,c-.25,c-.25,.25))
        if c==0: f.raw(r'\draw[lev,densely dashed] (-.55,.55)--(.55,-.55);\fill[black] (0,0) circle(2.4pt);')
        if c>0: f.raw(r'\draw[badl,line width=1.6pt] (%.2f,0)--(0,%.2f);\fill[bad] (%.2f,0) circle(2pt) (0,%.2f) circle(2pt);\node[bad,anchor=east] at (.25,.28){$E$};'%(c,c,c,c))
        f.raw(r'\node[below] at (%.2f,0){$a_1$};\node[left] at (0,%.2f){$a_2$};\node[kp] at (1.2,-1.15){%s};\end{scope}'%(B-.2,B-.2,t))
        if i<2: f.raw(r'\draw[ar,black!60] (%.2f,1.2)--(%.2f,1.2);'%(x+2.9,x+3.7))
    f.save('corner')
def f8():
    # 重み (1,1,-1,-1)：a1+a2-b1-b2=c。座標 (a1,a2,b1)、b2=a1+a2-b1-c>=0
    f=Flat()
    for i,(c,t) in enumerate(((-.8,r'$c<0$'),(0,r'$c=0$：壁'),(.8,r'$c>0$'))):
        S=2.0
        # x=a1,y=a2,z=b1 を見やすい座標へ：(a1-a2, b1-b2, a1+a2+b1+b2)
        H=[((-1,0,0),0),((0,-1,0),0),((0,0,-1),0),((-1,-1,1),-c)]
        M=np.array([[1,-1,0],[1,1,-2],[2,2,0]],float)   # u=a1-a2, v=b2-b1=a1+a2-2b1-c, w=2(a1+a2)-c
        sh=np.array([0,-c,-c]);Mi=np.linalg.inv(M)
        H2=[(np.array(a)@Mi,b+np.array(a)@Mi@sh) for a,b in H]+[((0,0,1),3.2)]
        s=Scene(4,4,az=-52,el=20,scale=.62,center=(0,0,1.6));o=(i*4.9,0)
        V=poly.draw(f.tz,s,H2,off=o,skip=(4,),vst=None)
        for v in V:
            if v[2]<3.1: q=s.proj(v)[0];f.raw(r'\fill[%s] (%.3f,%.3f) circle(2pt);'%('black' if c==0 else 'bad',q[0]+o[0],q[1]))
        W=[v for v in V if v[2]<3.1]
        if len(W)==2:
            p,q=s.proj(W[0])[0],s.proj(W[1])[0];f.raw(r'\draw[badl,line width=2pt] (%.3f,%.3f)--(%.3f,%.3f);'%(p[0]+o[0],p[1],q[0]+o[0],q[1]))
        f.raw(r'\node[kp] at (%.2f,-1.75){%s};'%(o[0],t))
        if i<2: f.raw(r'\draw[ar,black!60] (%.2f,0)--(%.2f,0);'%(o[0]+2.15,o[0]+2.75))
    f.save('flop')
def f9():
    # 球を取り除いて境界を Hopf でつぶす：断面の模式図 + 多角形
    f=Flat()
    f.raw(r'\shade[inner color=white,outer color=quo!22] (0,0) circle(1.6);\draw[quol] (0,0) circle(1.6);\fill[bad] (0,0) circle(2pt);\node[kp] at (0,-2){1 点と、それを通る直線};')
    for k in range(8): f.raw(r'\draw[orb,line width=.6pt] (0,0)--(%d:1.6);'%(k*45+10))
    f.raw(r'\fill[bad] (0,0) circle(2pt);\draw[ar] (1.85,0)--(2.75,0);\begin{scope}[shift={(4.6,0)}]\shade[inner color=quo!5,outer color=quo!22,even odd rule] (0,0) circle(1.6) (0,0) circle(.62);\draw[quol] (0,0) circle(1.6);\draw[badl,densely dashed] (0,0) circle(.62);')
    for k in range(8): f.raw(r'\draw[orb,line width=.6pt] (%d:.62)--(%d:1.6);'%(k*45+10,k*45+10))
    f.raw(r'\node[kp] at (0,-2){球を抜く（境界 $S^3$）};\end{scope}\draw[ar] (6.4,0)--(8.0,0) node[midway,above,kp]{境界だけ}node[midway,below,kp]{$S^1$ で割る};')
    f.raw(r'\begin{scope}[shift={(9.8,0)}]\shade[inner color=quo!5,outer color=quo!22] (0,0) circle(1.6);\draw[quol] (0,0) circle(1.6);')
    s=Scene(1.3,1.3,az=20,el=18,scale=.52,dpi=700);s.surf(sphere(),(0,np.pi),(0,2*np.pi),'#e3a0ac',1,amb=.7);s.image('esph.png')
    for k in range(8): f.raw(r'\draw[orb,line width=.6pt] (%d:.5)--(%d:1.6);'%(k*45+10,k*45+10))
    f.raw(r'\node[inner sep=0] at (0,0){\includegraphics[width=1.3cm]{fig/esph.png}};\node[bad] at (0,0){$E$};\node[kp] at (0,-2){境界が $S^2=\CP^1$ になる};\end{scope}');f.save('cutball')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,10)]): globals()[n]()
