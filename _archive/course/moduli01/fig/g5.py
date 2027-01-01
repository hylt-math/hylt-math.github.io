from r3d import *
import sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
T=np.linspace(0,2*np.pi,241)
def f1():
    f=Flat()
    # 左：重み (1,1)、c>0。右：重み (1,-1)、c=0
    for k in range(12):
        a=np.radians(30*k+15);f.raw(r'\draw[orbl] (%.3f,%.3f)--(%.3f,%.3f);'%(.07*np.cos(a),.07*np.sin(a),1.75*np.cos(a),1.75*np.sin(a)));f.raw(r'\fill[lev] (%.3f,%.3f) circle(2pt);'%(1.1*np.cos(a),1.1*np.sin(a)))
    f.raw(r'\draw[levl,line width=1.4pt] (0,0) circle(1.1);\fill[bad] (0,0) circle(2.2pt);\node[kp] at (0,-2.15){重み $(1,1)$、$c>0$};')
    x0=6.2;M=1.8
    for c in (.12,.45,1.0,1.8):
        t=np.linspace(np.log(c/M),np.log(M),60)
        for sx,sy in ((1,1),(1,-1),(-1,1),(-1,-1)):
            f.path(np.stack([x0+sx*np.exp(t),sy*c*np.exp(-t)],-1),'orbl');f.raw(r'\fill[lev] (%.3f,%.3f) circle(2pt);'%(x0+sx*c**.5,sy*c**.5))
    f.raw(r'\draw[levl,line width=1.4pt] (%.2f,-1.8)--(%.2f,1.8) (%.2f,1.8)--(%.2f,-1.8);'%(x0-1.8,x0+1.8,x0-1.8,x0+1.8))
    f.raw(r'\draw[badl,densely dashed,line width=1.2pt] (%.2f,0)--(%.2f,0) (%.2f,-1.8)--(%.2f,1.8);\fill[black] (%.2f,0) circle(2.2pt);\node[kp] at (%.2f,-2.15){重み $(1,-1)$、$c=0$};'%(x0-1.8,x0+1.8,x0,x0,x0,x0))
    f.raw(r'\node[kp,anchor=west,align=left] at (%.2f,.9){\textcolor{orb}{青}：複素の群の軌道\\\textcolor{lev}{橙}：$\mu=c$\\\textcolor{bad}{赤}：$\mu=c$ に出会わない軌道};'%(x0+2.3))
    f.save('cross')
def f2():
    f=Flat()
    L=[('hypb',lambda s:np.sqrt(.155*(np.exp(2*s)+np.exp(-2*s))),r'$v=(1,1)$：軌道は閉じている','closed'),('horn',lambda s:.95*np.exp(1.25*(s-.9)),r'$v=(1,0)$：$0$ に近づく','open')]
    for i,(nm,rad,t,ty) in enumerate(L):
        s=Scene(3.6,4.4,az=20,el=18,scale=1.75,dpi=420);H=.9 if ty=='closed' else .9
        zs=1.25
        s.surf(lambda u,v:(rad(u)*np.cos(v),rad(u)*np.sin(v),zs*u),(-H,H),(0,2*np.pi),'#a9c3ef',.92,amb=.55,lines=(list(np.linspace(-.75,.75,7)) if ty=='open' else [-.75,-.5,-.25,.25,.5,.75],[k*np.pi/5 for k in range(10)],.012,'#2456b8'),back='#8aa6d8')
        if ty=='closed': s.curve(np.stack([rad(0)*np.cos(T)*1.003,rad(0)*np.sin(T)*1.003,0*T],-1),'levl,line width=1.8pt',hid='opacity=.4')
        s.image(nm+'.png');x=i*6.9
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=3.6cm]{fig/%s.png}};\begin{scope}[shift={(%.2f,0)}]'%(x,nm,x));f.tz+=s.tz
        if ty=='open': q=s.proj((0,0,-zs*H-.15))[0];f.raw(r'\draw[fill=white,draw=bad,line width=.9pt] (%.2f,%.2f) circle(2pt);\node[kp,text=bad,anchor=west] at (%.2f,%.2f){$0$};'%(q[0],q[1],q[0]+.1,q[1]))
        f.raw(r'\end{scope}')
        g=(x+3.55,-1.0);u=np.linspace(-1.15,1.15,80);F=(.33*(np.exp(2*u)+np.exp(-2*u))) if ty=='closed' else .55*np.exp(1.3*u)
        f.raw(r'\draw[ar] (%.2f,%.2f)--(%.2f,%.2f) node[below]{$s$};\draw[ar] (%.2f,%.2f)--+(0,2.5);\node[anchor=south] at (%.2f,%.2f){$F_v$};'%(g[0]-1.25,g[1],g[0]+1.35,g[1],g[0],g[1],g[0],g[1]+2.5))
        ok=F<2.35;f.path(np.stack([g[0]+u[ok],g[1]+F[ok]],-1),'orbl,line width=1.2pt')
        if ty=='closed': f.raw(r'\fill[lev] (%.2f,%.2f) circle(2.4pt);\node[kp,text=lev,anchor=north west] at (%.2f,%.2f){底：$\mu=0$};'%(g[0],g[1]+F[40],g[0]+.05,g[1]+F[40]))
        else: f.raw(r'\node[kp,text=bad,anchor=south] at (%.2f,%.2f){底がない};'%(g[0]-.75,g[1]+.45))
        f.raw(r'\node[kp] at (%.2f,-2.5){%s};'%(x+1.6,t))
    f.save('orbits')
W=np.array([(1,.1),(.55,.9),(-.45,1.)]);A=np.array([1.,.8,1.])
def f3():
    f=Flat();L=[((.42,.95),'内部：底がある','lev'),((1,.1),'端の半直線の上：底に届かない','black'),((.55,-.75),'外：底がない','bad')]
    for i,(c,t,cl) in enumerate(L):
        x=i*5.1;c=np.array(c)
        sc=1.15;lo,hi=W[0],W[2]
        far=lambda v:v/np.linalg.norm(v)*1.95
        f.raw(r'\begin{scope}[shift={(%.2f,0)}]\fill[quo!13] (0,0)--(%.2f,%.2f) arc(%.1f:%.1f:1.95)--cycle;'%(x,*far(lo),np.degrees(np.arctan2(lo[1],lo[0])),np.degrees(np.arctan2(hi[1],hi[0]))))
        for w,n in zip(W,(1,2,3)): f.raw(r'\draw[ar,quo,line width=1.1pt] (0,0)--(%.3f,%.3f) node[%s]{$w_%d$};'%(*(w*sc),{1:'below',2:'right',3:'left'}[n],n))
        f.raw(r'\fill[%s] (%.3f,%.3f) circle(2.6pt) node[%s]{$c$};\fill (0,0) circle(1.4pt) node[below left]{$0$};\node[kp] at (.2,-1.4){%s};'%(cl,*(c*sc*(1.35 if i==1 else 1)),'above right' if i!=1 else 'above',t))
        # F の等高線
        R=1.55;n=300;g=np.linspace(-R,R,n);S1,S2=np.meshgrid(g,g);k=1.25
        F=sum(.25*a*np.exp(2*k*(w[0]*S1+w[1]*S2)) for a,w in zip(A,W))-k*((c*(1.35 if i==1 else 1))[0]*S1+(c*(1.35 if i==1 else 1))[1]*S2)
        F0=F.min();lv=F0+np.array([.02,.1,.25,.5,.9,1.5,2.4,3.8,6,10])
        fig=plt.figure(figsize=(3.1/2.54,3.1/2.54));ax=fig.add_axes([0,0,1,1]);ax.axis('off')
        cs=ax.contour(g,g,F,lv)
        f.raw(r'\begin{scope}[shift={(.2,-3.4)}]\clip (-1.55,-1.55) rectangle (1.55,1.55);\shade[inner color=white,outer color=white] (-1.55,-1.55) rectangle (1.55,1.55);')
        for j,segs in enumerate(cs.allsegs):
            for q in segs:
                if len(q)>4: f.path(q,'draw=orb!%d,line width=%.2fpt'%(100-6*j,.9))
        G=np.gradient(F,g,g)
        for a in np.linspace(-1.2,1.2,5):
            for b in np.linspace(-1.2,1.2,5):
                I,J=np.argmin(abs(g-b)),np.argmin(abs(g-a));d=-np.array([G[1][I,J],G[0][I,J]]);nn=np.linalg.norm(d)
                if nn>.02: d=d/nn*.17;f.raw(r'\draw[smallar,black!55,line width=.5pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*(np.array([a,b])-d),*(np.array([a,b])+d)))
        if i==0: I,J=np.unravel_index(F.argmin(),F.shape);f.raw(r'\fill[lev] (%.3f,%.3f) circle(2.6pt);'%(g[J],g[I]))
        f.raw(r'\end{scope}\draw[black!40] (-1.35,-4.95) rectangle (1.75,-1.85);\end{scope}');plt.close(fig)
    f.raw(r'\node[kp,anchor=east] at (-1.6,.8){重みの\\錐と $c$};\node[kp,anchor=east] at (-1.6,-3.4){$F_v$ の\\等高線};')
    f.save('weights')
def f4():
    s=Scene(5.0,5.0,az=20,el=20,scale=1.95)
    s.surf(sphere(),(0,np.pi),(0,2*np.pi),PALE,1,amb=.82,spec=.03)
    for ph in np.radians(np.arange(-70,120,30)):
        for a,b in ((12,50),(50,84),(168,130),(130,96)):
            al=np.radians(np.linspace(a,b,30));s.curve(np.stack([np.sin(al)*np.cos(ph),np.sin(al)*np.sin(ph),np.cos(al)],-1),'orbl',hid=None,tip='smallar')
    s.curve(np.stack([np.cos(T),np.sin(T),0*T],-1),'levl,line width=1.7pt')
    for z in (1,-1): s.dot((0,0,z),'circle,fill=bad,inner sep=1.9pt')
    s.label((0,0,1),'不安定',pos='above,kp,text=bad',dy=.05);q=s.proj((0,0,-1))[0]
    s.raw(r'\node[kp,text=bad,anchor=north] at (%.2f,%.2f){不安定};\node[kp,text=lev,anchor=west] at (2.0,0){$\mu=0$};'%(q[0],q[1]-.35));s.save('gitsph')
def f5():
    f=Flat()
    u=np.linspace(-1.6,1.6,80)
    f.raw(r'\draw[ar] (-1.9,0)--(2.0,0) node[below]{$t$};');g=lambda u:.35+np.where(u<-.6,(u+.6)**2*1.1,np.where(u>.6,(u-.6)**2*1.1,0))
    f.path(np.stack([u,g(u)],-1),'orbl,line width=1.2pt');f.raw(r'\fill[lev] (-.6,.35) circle(2.3pt) (.6,.35) circle(2.3pt);\node[kp,text=lev] at (0,.75){底が 2 点なら};\node[kp] at (0,-.65){間は平ら：$\xi$ は $v$ を動かさない};')
    f.raw(r'\begin{scope}[shift={(6.2,.35)}]\draw[black!40] (0,0) circle(1.35);')
    for k in range(10): a=36*k+9;f.raw(r'\draw[ar,orb] (0,0)--(%.1f:1.28);'%a)
    f.raw(r'\fill[lev] (0,0) circle(2.3pt);\node[kp] at (0,-1.85){どの向きにも登る（傾き $>0$）};\node[kp,anchor=west,align=left] at (1.6,.3){球面（向きの全体）は\\コンパクトなので、\\一様に登る};\end{scope}');f.save('convex')
if __name__=='__main__':
    for n in (sys.argv[1:] or ['f%d'%i for i in range(1,6)]): globals()[n]()
