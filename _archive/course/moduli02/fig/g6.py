import sys
from mesh import *; from hyp import *; from g3 import P_,red,cen
def twtens():
    f=Flat(1.);W=6.2;H=3.0
    f.raw(r'\fill[black!4] (0,0) rectangle (6.2,3);\fill[lev!16] (0,1.2) rectangle (6.2,1.8);\draw (0,0)--(6.2,0);\draw (0,3)--(6.2,3);\draw[black!45,densely dashed] (0,0)--(0,3);\draw[black!45,densely dashed] (6.2,0)--(6.2,3);')
    f.raw(r'\draw[bad,line width=1.1pt] (0,1.5)--(6.2,1.5) node[right,text=bad]{$\gamma$};')
    chi=lambda v:np.clip((v-1.2)/.6,0,1)**2*(3-2*np.clip((v-1.2)/.6,0,1));y=np.linspace(0,3,60)
    for x in np.arange(.5,5.5,.75): f.raw(r'\draw[lev,line width=.7pt] '+P_(x+.62*chi(y)+1j*y)+';');f.raw(r'\draw[black!25,line width=.4pt] (%.2f,0)--(%.2f,3);'%(x,x))
    for yy in (1.95,2.4,2.8): 
        for x in np.arange(.5,5,1.5): f.raw(r'\draw[lev,smallar] (%.2f,%.2f)--+(.62,0);'%(x,yy))
    f.raw(r'\node[left] at (0,0){$v=0$};\node[left] at (0,3){$v=\pi$};\node[left,text=bad] at (0,1.5){$v=\frac\pi2$};\node[kp] at (3.1,-.35){$u\sim u+\ell$};')
    f.raw(r'\begin{scope}[shift={(8.4,0)}]\draw[->] (0,0)--(0,3.3) node[above]{$v$};\draw[->] (0,0)--(2.0,0) node[right]{$\chi$};\draw[lev,line width=1pt] '+P_(1.3*chi(y)+1j*y)+r';\draw[densely dotted] (1.3,3)--(1.3,0) node[below]{$1$};\node[kp] at (1.1,-.95){ずらす量 $Y=\chi(v)\,\pa_u$};\end{scope}');f.save('twtens')
def cosine():
    f=Flat(1.);R=2.2;th=np.radians(58)
    for k in range(2):
        o=complex(5.6*k,0);f.raw(r'\draw[black!50] (%.2f,0) circle (%.2f);'%(o.real,R));t=.42 if k else 0
        if k: f.raw(r'\draw[bad,line width=1.1pt] '+P_(np.array([-1+0j,1+0j]),o,R)+';')
        else: f.raw(r'\draw[bad,line width=1.1pt] (%.2f,0)--(%.2f,0);'%(o.real-R,o.real+R))
        e=np.exp(1j*th)
        if k==0:
            f.raw(r'\draw[orb,line width=1pt,->,>={Stealth[length=2.2mm,width=1.8mm]}] '+P_([-e,e*.97],o,R)+';');f.raw(r'\draw (%.3f,0) arc (0:58:.55) node[midway,right=1pt]{$\theta$};'%(o.real+.55));f.raw(r'\fill (%.3f,0) circle (1.6pt) node[below right]{$p$};\node[text=orb] at (%.3f,%.3f){$\beta$};\node[text=bad] at (%.3f,.28){$\alpha$};'%(o.real,o.real+R*.62*np.cos(th)-.25,R*.7*np.sin(th),o.real-1.55))
        else:
            s=rad(2*np.arctanh(t));M=trans(t+0j);q=act(M,e);f.raw(r'\draw[orb,line width=1pt] '+P_([-e,0],o,R)+';');g=geo(t+0j,q);f.raw(r'\draw[orb,line width=1pt] '+P_(g,o,R)+';');f.raw(r'\draw[lev,line width=1.4pt] '+P_([0,t],o,R)+';')
            f.raw(r'\draw[quo,line width=1.1pt,densely dashed] '+P_(geo(-e,q),o,R)+';');f.raw(r'\node[text=lev] at (%.3f,-.25){$\tau$};\node[text=quo,left] at (%.3f,.95){新しい $\beta$};'%(o.real+R*t/2,o.real+.18))
            f.raw(r'\fill (%.3f,0) circle (1.4pt);\fill (%.3f,0) circle (1.4pt);'%(o.real,o.real+R*t))
    f.raw(r'\draw[ar] (2.4,0)--(3.2,0);\node[kp] at (0,-2.55){$\tau=0$};\node[kp] at (5.6,-2.55){$\alpha$ の上側を右へ $\tau$ ずらす};')
    # 右：T_{1,1} の長さのグラフ
    o=9.2;f.raw(r'\begin{scope}[shift={(%.2f,-1.9)}]\draw[->] (0,0)--(4.6,0) node[right]{$\tau$};\draw[->] (2.2,0)--(2.2,4.0) node[above]{$\ell_\beta$};'%o)
    for l,c in ((.7,'orb'),(1.5,'quo'),(3.,'lev')):
        t=np.linspace(-7,7,80);b=2*np.arccosh(1/np.tanh(l/2)*np.cosh(t/2));m=b*.42<3.9;f.raw(r'\draw[%s,line width=1pt] '%c+P_((2.2+t[m]*.29)+1j*b[m]*.42)+r' node[right,inner sep=1pt,font=\scriptsize,text=%s]{$\ell_\alpha=%.1f$};'%(c,l))
    f.raw(r'\end{scope}');f.save('cosine')
def flow():
    f=Flat(1.);R=3.9
    pos=lambda w:H2D(w[0]/w[1]+0j) if w[1] else 1+0j
    tau=H2D(.5+.75**.5*1j);M=trans(-tau);ro=act(M,1+0j);po=lambda w:act(M,pos(w))/ro*1j
    a,b,c=(0,1),(1,0),(1,1);f.raw(r'\draw[black!35,line width=.5pt] (0,0) circle (%.2f);'%R);lab={a:(3,0),b:(3,0),c:(3,0)};U=15.
    def edge(t1,t2,w): 
        if w>.0015: f.raw(r'\draw[orb!75,line width=%.2fpt,line cap=round] '%max(.12,U*w)+P_(geo(t1,t2,16),0,R)+';')
    tot=[];lev_={}
    def rc(u,v,mu,mv,mw,c0,d):
        w=(u[0]+v[0],u[1]+v[1]);fl=mw/(mu*mv);m=mu*mv-mw;lab[w]=(m,d);c1=cen(po(u),po(v),po(w));edge(c0,c1,fl);lev_.setdefault(d,[]).append(fl)
        if d==1: q=(c0+c1)/2;f.raw(r'\node[font=\scriptsize,fill=white,inner sep=1pt] at (%.3f,%.3f){$\frac13$};'%(R*q.real,R*q.imag))
        if d<8: rc(u,w,mu,m,mv,c1,d+1);rc(w,v,m,mv,mu,c1,d+1)
    rc((0,1),(1,1),3,3,3,0j,1);rc((1,1),(1,0),3,3,3,0j,1);rc((-1,0),(0,1),3,3,3,0j,1);print({k:round(sum(v),12) for k,v in lev_.items()})
    h=lambda x:.5*(1-np.sqrt(1-4/x/x));s=0
    for w,(m,d) in sorted(lab.items(),key=lambda t:t[1][0]):
        s+=h(m)
        if d>2: continue
        q=po(w);f.raw(r'\node[font=%s,align=center] at (%.3f,%.3f){$%d$};'%(['\\small','\\small','\\scriptsize'][d],R*[.72,.84,.915][d]*q.real,R*[.72,.84,.915][d]*q.imag,m))
        f.raw(r'\node[font=\scriptsize,text=orb] at (%.3f,%.3f){$%.3f$};'%(R*1.1*q.real,R*1.06*q.imag,2*h(m)))
    print('sum h',s);f.raw(r'\fill[orb] (0,0) circle (4pt);');f.save('flow')
def unfold():
    Lm=6.4;Tm=3.3;W,H=2400,1600;Tt,LL=np.meshgrid(np.linspace(-.9,8.1,W),np.linspace(5.6,.02,H))
    def xyz(l,t): return 2*np.cosh(l/2),2/np.tanh(l/2)*np.cosh(t/2),2/np.tanh(l/2)*np.cosh((t-l)/2)
    x,y,z=xyz(LL,Tt);T,par=red(x,y,z,90);img=np.where(par[...,None]==0,rgb('#a9d5c4'),rgb('#dff0ea'));ins=(Tt>=0)&(Tt<LL);img=np.where(ins[...,None],img,1-.35*(1-img))
    first=ins&(x<=y)&(x<=z);img=np.where((first)[...,None],np.where(par[...,None]==0,rgb('#f2b98a'),rgb('#fae1cb')),img)
    Image.fromarray((img*255).round().astype('uint8')).resize((1200,800),Image.LANCZOS).save('unfold.png',optimize=True)
    f=Flat(1.);S=9./9.0;f.raw(r'\node[inner sep=0,anchor=south west] at (-.9,0){\includegraphics[width=9cm,height=5.58cm]{fig/unfold.png}};\draw[->] (-1,0)--(8.5,0) node[right]{$\tau$};\draw[->] (0,0)--(0,6.0) node[above]{$\ell$};\draw[bad,line width=1pt] (0,0)--(5.58,5.58) node[above,text=bad]{$\tau=\ell$};\draw[bad,line width=1pt] (0,0)--(0,5.58);')
    f.raw(r'\node[font=\small,fill=white,inner sep=1.5pt,rounded corners] at (1.15,-.35){橙：$\alpha$ が最短};');f.save('unfold')
def wpend():
    f=Flat(1.)
    for k in range(2):
        o=5.6*k;s=Scene(4.4,4.6,az=25,el=14,scale=1.45,center=(0,0,0),dpi=420)
        if k==0:
            r=np.linspace(0,2.9,300);a=np.exp(-r)*1.0;zz=np.cumsum(np.sqrt(np.clip(1-a*a,0,1)))*(r[1]-r[0]);g=lambda u,v:(np.exp(-v)*np.cos(u),np.exp(-v)*np.sin(u),np.interp(v,r,zz)-1.35);rg=(0,2.9)
        else:
            r=np.linspace(0,1.65,300);a=.15*r**3;zz=np.cumsum(np.sqrt(np.clip(1-(.45*r*r)**2,0,1)))*(r[1]-r[0]);top=zz[-1];g=lambda u,v:(.15*v**3*np.cos(u),.15*v**3*np.sin(u),.75-np.interp(v,r,zz));rg=(0,1.65)
        s.surf(g,(0,2*np.pi),rg,GRN,amb=.5,spec=.12,lines=([],np.arange(.3,2.9,.3),.012,'#ffffff'));s.image('wpe%d.png'%k)
        f.raw(r'\node[inner sep=0] at (%.2f,0){\includegraphics[width=4.4cm]{fig/wpe%d.png}};'%(o,k))
        if k==0: f.raw(r'\draw[ar,bad] (0,1.95)--(0,2.6) node[right,kp,text=bad]{限りなく遠い};')
        else: f.raw(r'\fill[bad] (5.6,1.05) circle (1.8pt) node[right=3pt,kp,text=bad]{$\ell=0$ まで、有限の距離};')
        f.raw(r'\node[kp] at (%.2f,-2.65){%s};'%(o,['双曲面の尖点：半径 $e^{-r}$','Weil--Petersson 計量の端：半径 $\\sim r^3$'][k]))
    f.save('wpend')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
