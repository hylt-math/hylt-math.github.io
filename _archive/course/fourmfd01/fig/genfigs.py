from linkfig import *
import numpy as np,sys
pi=np.pi
def save(name,s): open(f"{name}.tex","w").write("% genfigs.py が作る\n"+s+"\n")
def lab(x,y,t,o=""): return r"\node[%s] at (%.3f,%.3f) {\small %s};"%(o,x,y,t)
def show(name,cs): print(name,"\n",matrix(cs).tolist())
K="thick";BL="thick,blue!65!black";RD="thick,red!70!black";GR="thick,green!40!black"
def hopf(x,y,r=.62,d=.8,s1=K,s2=K,sg=1):
    a=circle(x,y,r,z=lambda t:sg*np.sin(t),style=s1);b=circle(x+d,y,r,z=lambda t:sg*np.sin(t+pi) ,style=s2)
    return [a,b]
def chain(x,y,n,r=.55,d=.8,st=None):
    """横に並んだ鎖。隣どうしの絡み数 +1（すべて反時計回りの向き）"""
    cs=[]
    for i in range(n):
        # 右どなりとの 2 交点：上で上、下で下
        cs.append(circle(x+i*d,y,r,z=lambda t:(np.sin(t) if np.cos(t)>0 else -np.sin(t)),style=(st[i] if st else K)))
    return cs
def trefoil(x,y,sg=1,R=.75,r=.33,n=24,**k):
    T=np.linspace(0,2*pi,n+1)[:-1]
    return Curve([(x+(R+r*np.cos(3*t))*np.sin(2*t),y+(R+r*np.cos(3*t))*np.cos(2*t),sg*np.sin(3*t)) for t in T],**k)
def torus(x,y,p,q,k=0,m=1,R=.8,r=.33,n=36,st=1.,**kw):
    """トーラス曲線：軸のまわりに p 周、子午線方向に q 周。k/m は位相のずれ"""
    T=np.linspace(0,2*pi,n+1)[:-1]
    f=lambda t:q*t+2*pi*k/m
    return Curve([(x+(R+r*np.cos(f(t)))*np.cos(p*t),y+(R+r*np.cos(f(t)))*np.sin(p*t),-np.sin(f(t))) for t in T],**kw)
# ---- C2 枠の例：三葉結び目と平行なずらし（黒板の枠）
t1=trefoil(0,0,style=K);t2=trefoil(0,0,R=.75,r=.33,style=BL)
def tref_off(x,y,sg,e,R=.95,r=.42,**k):
    c=trefoil(x,y,sg,R,r,n=48);P=c.P[:-1:20];n=len(P)
    d=np.roll(P,-1,0)-np.roll(P,1,0);N=np.c_[-d[:,1],d[:,0]]/np.hypot(d[:,0],d[:,1])[:,None]
    return Curve([(P[i,0]+e*N[i,0],P[i,1]+e*N[i,1],P[i,2]+(0.0 if e==0 else 0)) for i in range(n)],n=8,**k)
a=tref_off(0,0,1,0,style=K);b=tref_off(0,0,1,.13,style=BL)
u=Curve([(3.4,-.9,0),(4.5,-.55,0),(4.55,.45,0),(3.75,.55,.6),(3.35,-.05,0),(3.05,.55,-.6),(2.25,.45,0),(2.3,-.55,0)],style=K) 
u=Curve([(2.4,-.75,0),(3.4,-.2,1),(4.35,.35,0),(4.75,-.2,0),(4.35,-.75,0),(3.4,-.2,-1),(2.4,.35,0),(2.0,-.2,0)],style=K)
def off(c,e,step=12,**k):
    P=c.P[:-1:step];d=np.roll(P,-1,0)-np.roll(P,1,0);N=np.c_[-d[:,1],d[:,0]]/np.hypot(d[:,0],d[:,1])[:,None]
    return Curve([(p[0]+e*m[0],p[1]+e*m[1],p[2]) for p,m in zip(P,N)],n=step,**k)
u2=off(u,.13,style=BL)
show("C_frame 三葉",[a,b]);show("C_frame 8字の円",[u,u2])
save("C_frame",tikz([a,b],gap=.08)+"\n"+tikz([u,u2],gap=.07)+lab(0,-1.75,"$w=3$")+lab(3.4,-1.75,"$w=%d$"%matrix([u])[0,0]))
# ---- C3 基本の例
cs=[circle(0,0,.6,style=K),circle(2.4,0,.6,style=K)]+chain(4.6,0,2,r=.6,d=.75)+[circle(8.0,0,.6,style=K)]
show("C_basic hopf",cs[2:4])
save("C_basic",tikz(cs)+lab(.72,.62,"$1$")+lab(3.2,.62,"$-1$")+lab(4.2,.8,"$0$")+lab(5.8,.8,"$0$")+lab(8.72,.62,"$n$")
 +lab(0,-1.0,r"$\CP^2$")+lab(2.4,-1.0,r"$\bCP$")+lab(4.97,-1.0,r"$S^2\times S^2$")+lab(8.0,-1.0,r"$D(n)$"))
# ---- 点つき円：x 方向の線を何本か通す楕円。前（左右どちらか）で上
def around(x,y,rx,ry,**k):
    """縦長の楕円。横向きの線を囲む。左半分が上、右半分が下"""
    return circle(x,y,rx,z=lambda t:-3*np.cos(t),ry=ry,**k)
def aroundv(x,y,rx,ry,**k):
    """横長の楕円。縦向きの線を囲む。下半分が上、上半分が下"""
    return circle(x,y,rx,z=lambda t:-3*np.sin(t),ry=ry,**k)
dot=lambda x,y: r"\fill (%.3f,%.3f) circle (2pt);"%(x,y)
# C_dot: 語 x y x^-1 の読み取り
U1=around(0,0,.22,.55,style=K);U2=around(2.4,.0,.22,.55,style=K)
k=Curve([(-1,.25,0),(0,.25,0),(1.2,.25,0),(2.4,.1,0),(3.3,-.3,0),(2.9,-.95,0),(1.2,-1.0,0),(.95,-.45,0),(.6,-.2,0),(0,-.2,0),(-.8,-.2,0),(-1.3,-.7,0),(-1.6,-.1,0)],style=BL)
show("C_dot (K の U1,U2 との絡み数)",[k,U1,U2])
save("C_dot",tikz([U1,U2,k])+dot(0,.55)+dot(2.4,.55)+lab(0,.85,"$x$")+lab(2.4,.85,"$y$")+lab(-1.55,.45,"$K$","blue!65!black")
  +r"\draw[thick,blue!65!black,-{Stealth[length=2.2mm]}] (1.15,.25)--(1.3,.25);")
# ---- F° の境界と点つき円（T^2×D^2）
def arch(x0,x1,h,z,m=33):
    c=(x0+x1)/2;r=(x1-x0)/2;T=np.linspace(pi,0,m) 
    return [(c+r*np.cos(t),h*np.sin(t),z*np.sin(t)) for t in T]
def bF(x,y,s=1.,**k):
    A=lambda a,b,h:arch(a,b,h,2.);B=lambda a,b,h:arch(a,b,h,0.)
    p=[(0,-.0,0)]+A(.4,2.8,1.5)+B(1.8,3.4,.75)[::-1]+A(.8,2.4,1.1)[::-1]+B(1.4,3.8,1.15)+[(4.1,0,0),(4.1,-.6,0),(0,-.6,0)]
    return Curve([(x+s*a,y+s*b,c) for a,b,c in p],sharp=True,n=4,**k)
f=bF(0,0,style=K)
Ua=around(.62,.55,.42,.2,style=K)  # A の帯を左で囲む（帯は縦向き）
Ua=aroundv(.72,.62,.42,.17,style=K);Ub=aroundv(3.5,.5,.42,.16,style=K)
show("C_torus",[f,Ua,Ub])
try: print("  T2xD2 の絡み目は Borromean 環か:",manifold([f,Ua,Ub]).is_isometric_to(__import__('snappy').Manifold('L6a4')))
except Exception as e: print("  ?",e)
save("C_torus",tikz([f,Ua,Ub],gap=.08)+dot(.30,.62)+dot(3.92,.5)+lab(4.35,-.35,"$0$"))
# ---- D1 滑り
def eight(x,y,**k):
    return Curve([(x-1.0,y-.55,0),(x,y,1),(x+.95,y+.5,0),(x+1.35,y,0),(x+.95,y-.5,0),(x,y,-1),(x-1.0,y+.55,0),(x-1.4,y,0)],**k)
k2=eight(3.3,0,style=K);e1=circle(.4,0,.75,style=BL,n=20)
k2b=eight(9.6,0,style=K);p=off(k2b,-.15,step=8,style=BL);P=[tuple(q) for q in p.P[:-1:8]]
q0=min(range(len(P)),key=lambda i:P[i][0]);P=P[q0+2:]+P[:q0-1]
if P[0][1]<P[-1][1]: P=P[::-1]
C=[(6.7+.75*np.cos(t),.75*np.sin(t),0) for t in np.linspace(.3,2*pi-.3,13)]
new=Curve(P+[(7.75,-.17,0)]+C[::-1]+[(7.75,.17,0)],style=BL,n=20)
show("D_slide 前",[e1,k2]);show("D_slide 後",[new,k2b])
save("D_slide",tikz([e1,k2],gap=.08)+tikz([new,k2b],gap=.08)+lab(.4,1.0,"$K_1$","blue!65!black")+lab(3.3,.95,"$K_2$")+lab(6.7,1.0,"$K_1^{\mathrm{new}}$","blue!65!black")+lab(9.6,.95,"$K_2$")
  +r"\draw[-{Stealth[length=2.2mm]}] (5.05,0)--(5.6,0);\draw[densely dotted,thick,gray] (1.15,0)--(1.9,0);")
# ---- D2 1-2 消去
ln=lambda y,x0,x1,z=0,**k:Curve([(x0,y,z),((x0+x1)/2,y,z),(x1,y,z)],closed=False,**k)
Us=around(0,0,.25,.7,style=K);Kk=ln(-.3,-1.1,1.1,style=K);J=ln(.25,-1.1,1.1,style=BL)
J2=Curve([(3.3,.25,0),(4.0,.25,0),(4.2,.05,0),(3.9,-.12,0),(3.3,-.12,0)],closed=False,style=BL)
J3=Curve([(5.7,.25,0),(5.0,.25,0),(4.8,.05,0),(5.1,-.12,0),(5.7,-.12,0)],closed=False,style=BL)
save("D_cancel",tikz([Us,Kk,J])+dot(0,.7)+lab(-1.35,-.3,"$K$")+lab(-1.35,.25,"$J$","blue!65!black"))
# ---- D3 0 枠のメリディアンで交差を入れ替える
def pic3(x,z): 
    h=Curve([(x-1.0,0,0),(x,0,0),(x+1.5,0,0)],closed=False,style=K);v=Curve([(x-.35,.9,z),(x-.35,0,z),(x-.35,-.9,z)],closed=False,style=BL)
    m=around(x+.75,0,.17,.42,style=RD);return [h,v,m]
save("D_mu",tikz(pic3(0,3))+tikz(pic3(4.2,-3))+lab(-1.25,0,"$K_1$")+lab(-.35,1.1,"$J$","blue!65!black")+lab(.75,.65,"$0$","red!70!black")+lab(3.85,1.1,"$J$","blue!65!black")+lab(4.95,.65,"$0$","red!70!black")
  +r"\draw[{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (2.0,0)--(2.7,0);")
# ---- D4 ブローダウン
def strands(x,m,tw,w=.45,H=1.1,**k):
    """縦の m 本。tw 回の全ひねり（右手系が正）"""
    out=[]
    for j in range(m):
        ph=2*pi*j/m+.35
        def pt(s): 
            u=np.clip((s+.7)/1.4,0,1);a=ph+2*pi*tw*u
            return (x+w*np.cos(a),H*s,-np.sin(a)*1.0 if tw else 0.)
        out.append(Curve([pt(s) for s in np.linspace(-1,1,41)],closed=False,n=6,**k))
    return out
S=strands(0,3,0,style=K);V=aroundv(0,0,.8,.25,style=RD);T=strands(4,3,-1,style=K)
show("D_blow 全ひねり -1 の絡み（2 本ごと）",T)
save("D_blow",tikz(S+[V],gap=.09)+tikz(T,gap=.09)+lab(1.0,.3,"$+1$","red!70!black")+r"\draw[-{Stealth[length=2.2mm]}] (1.7,0)--(2.4,0);"+lab(4,-1.4,"負の全ひねり")+lab(0,-1.4,"$+1$ の円を通る束"))
# ---- D5 S2xS2 # -CP2
g=[];t="";x=0
def put(cs,labs):
    global t;t+=tikz(cs,gap=.09)+"".join(lab(*l) for l in labs)
r=.42;d=.55
put(chain(0,0,2,r=r,d=d)+[circle(1.7,0,r,style=K)],[(-.05,.62,"$0$"),(.6,.62,"$0$"),(1.7,.62,"$-1$")])
put(chain(3.6,0,3,r=r,d=d),[(3.5,.62,"$-1$"),(4.15,.62,"$-1$"),(4.75,.62,"$0$")])
put([circle(6.4,0,r,style=K)]+chain(7.6,0,2,r=r,d=d),[(6.4,.62,"$-1$"),(7.55,.62,"$0$"),(8.2,.62,"$1$")])
put([circle(9.9,0,r,style=K),circle(11.0,0,r,style=K),circle(12.1,0,r,style=K)],[(9.9,.62,"$-1$"),(11.0,.62,"$-1$"),(12.1,.62,"$1$")])
for a0,n0 in ((2.45,"滑り"),(5.3,"消す"),(8.85,"消す")): t+=r"\draw[-{Stealth[length=2mm]}] (%.2f,0)--(%.2f,0) node[midway,above]{\scriptsize %s};"%(a0,a0+.5,n0)
save("D_seq",t)
# ---- E1 鎖と E8
cs=chain(0,0,4,r=.42,d=.58);show("E_chain",cs)
E8=chain(5.2,0,7,r=.42,d=.62)
hx=5.2+4*.62;z5=lambda t:(np.sin(t) if np.cos(t)>0 else -np.sin(t))
E8.append(circle(hx,-.62,.42,z=lambda t:3*np.cos(t),style=K))
show("E_E8",E8)
save("E_plumb",tikz(cs,gap=.08)+"".join(lab(i*.58+(-.12 if i==0 else (.12 if i==3 else 0)),.65,"$-a_%d$"%(i+1),"scale=.85") for i in range(4))+tikz(E8,gap=.08)+lab(7.06,.7,"どの円も $-2$"))
# ---- E2 slam dunk
save("E_slam",tikz([ln(0,-1,1,style=K),around(0,0,.2,.45,style=RD)])+lab(-1.25,0,"$K_1$")+lab(.95,.25,"$n$")+lab(.35,.55,"$r$","red!70!black")+tikz([ln(0,3.2,5.0,style=K)])+lab(4.3,.35,r"$n-\frac1r$")+r"\draw[-{Stealth[length=2.2mm]}] (1.7,0)--(2.4,0);")
# ---- E3 E8 から三葉結び目へ
t="";c0=circle(0,0,.95,style=K)
ms=[]
for q in (90,210,330):
    a=q*pi/180;cx,cy=.95*np.cos(a),.95*np.sin(a);T=np.linspace(0,2*pi,17)[:-1]
    ms.append(Curve([(cx+.3*np.cos(s),cy+.3*np.sin(s),2*np.sin(s-a)) for s in T],style=K))
A=[c0]+ms;show("E_seq 1",A)
B=[torus(3.9,0,1,-1,k,3,R=.72,r=.33,style=K) for k in range(3)];show("E_seq 2",B)
Cc=[torus(7.5,0,1,-2,k,2,R=.72,r=.33,style=K) for k in range(2)];show("E_seq 3",Cc)
Dd=[torus(10.9,0,2,-3,R=.72,r=.33,style=K)];show("E_seq 4",Dd)
t=tikz(A,gap=.08)+tikz(B,gap=.08)+tikz(Cc,gap=.08)+tikz(Dd,gap=.08)
t+=lab(.45,.3,"$1$")+lab(.45,1.2,"$2$")+lab(-1.25,-.55,"$3$")+lab(1.28,-.55,"$5$")
t+=lab(3.9,-1.4,"$1,\\ 2,\\ 4$")+lab(7.5,-1.4,"$1,\\ 3$")+lab(10.9,-1.4,"$-1$")
for a0 in (1.75,5.4,8.95): t+=r"\draw[-{Stealth[length=2mm]}] (%.2f,0)--(%.2f,0);"%(a0,a0+.5)
save("E_seq",t)
# ---- F2 交差の入れ替え（U の枠 -1）
def twoc(x,sg,**k):
    return [Curve([(x-.35*e,-1.25,0),(x-.35*e,-.6,0),(x,0,sg*e),(x+.35*e,.55,0),(x+.35*e,1,0)],closed=False,n=30,**k) for e in (1,-1)]
L=twoc(0,1,style=K);R=twoc(3.8,-1,style=K);show("F_cross 左",L);show("F_cross 右",R)
save("F_cross",tikz(L)+tikz(R+[aroundv(3.8,-.72,.65,.18,style=RD)],gap=.09)+lab(4.75,-.72,"$-1$","red!70!black")+r"\draw[{Stealth[length=2.2mm]}-{Stealth[length=2.2mm]}] (1.4,0)--(2.2,0);")
# ---- F3 Borromean 環
def rot(P):
    a,b=.55,.62;Rx=np.array([[1,0,0],[0,np.cos(a),-np.sin(a)],[0,np.sin(a),np.cos(a)]]);Rz=np.array([[np.cos(b),0,np.sin(b)],[0,1,0],[-np.sin(b),0,np.cos(b)]])
    return P@Rz.T@Rx.T
T=np.linspace(0,2*pi,25)[:-1];o=0*T
Bo=[Curve(rot(np.c_[X]),style=s_) for X,s_ in ((np.c_[1.3*np.cos(T),.7*np.sin(T),o],K),(np.c_[o,1.3*np.cos(T),.7*np.sin(T)],BL),(np.c_[.7*np.sin(T),o,1.3*np.cos(T)],RD))]
show("F_bor",Bo);import snappy;print("  Borromean:",manifold(Bo).is_isometric_to(snappy.Manifold('L6a4')))
save("F_bor",tikz(Bo,gap=.08)+lab(1.45,.0,"$0$")+lab(-.2,1.45,"$0$","blue!65!black")+lab(.95,-1.25,"$0$","red!70!black"))
# ---- F4 可縮な多様体（点つき円と K は 7 交点の絡み目 L7a5 / L7a6）
Pp=lambda r,k,z:(r*np.cos(pi/3*k+.0),r*np.sin(pi/3*k+.0),z)
def cork(which,x=0,**k):
    if which=='L7a6': I=[(0,1),(2,3),(4,5)];O=[(0,2),(1,5),(3,4)]
    else: I=[(0,3),(1,2),(4,5)];O=[(0,1),(2,4),(3,5)]
    di={};do={}
    for a,b in I: di[a]=b;di[b]=a
    for a,b in O: do[a]=b;do[b]=a
    kk=0;ins=True;pts=[]
    while True:
        nx=di[kk] if ins else do[kk];pts.append(Pp(1.05,kk,1 if kk%2==0 else -1))
        dd=min((kk-nx)%6,(nx-kk)%6)
        if ins: pts.append(Pp({1:.62,2:.4,3:.05}[dd],(kk+nx)/2 if abs(kk-nx)<=3 else (kk+nx)/2+3,0))
        else:
            e=nx if abs(kk-nx)<=3 else (nx+6 if nx<kk else nx-6)
            for f in ((.5,) if dd==1 else (.22,.5,.78)): pts.append(Pp({1:1.45,2:1.75}[dd],kk+(e-kk)*f,.2 if kk<nx else -.2))
        kk=nx;ins=not ins
        if kk==0 and ins: break
    c=Curve(pts,n=14,**k);c.P[:,0]+=x;return c
for w_ in ('L7a5','L7a6'):
    c=cork(w_,style=BL);u_=circle(0,0,1.02,style=K,n=17);print("F_cork",w_,matrix([c,u_]).tolist(),len(crossings([c])))
    M=manifold([c,u_]);print("  体積",M.volume(),"同じ絡み目か",M.is_isometric_to(snappy.Manifold(w_)),"K だけなら自明か",manifold([c]).fundamental_group() if len(crossings([c]))>1 else "交点1以下なので自明")
    Y=M.copy();Y.dehn_fill([(0,1),(0,1)]);print("  境界 H1",Y.homology(),"体積",Y.volume())
    if '--cov' in sys.argv: print("  5〜7 重の被覆の数",[len(Y.covers(d_)) for d_ in (5,6,7)])
c=cork('L7a5',style=BL);u_=circle(0,0,1.02,style=K,n=17)
save("F_cork",tikz([u_,c],gap=.08)+dot(0,1.02)+lab(1.7,.95,"$K,\\ 0$","blue!65!black"))
# ---- G2 E(n) の図：a と b の同心の輪
def fam(m,x=0,labels=True,s=1.):
    cs=[];cx=1.0
    for i in range(m):
        k=i//2;R=1.55-.2*k+0.0
        if i%2==0: # a：左の円。上半分は帯（b より上）、下半分は円板（高さ i）
            cs.append(circle(x-cx,0,R,z=lambda t,i=i:(50. if np.sin(t)>0 else float(i+1)),style=BL,n=20))
        else:
            cs.append(circle(x+cx,0,R,z=lambda t,i=i:(20. if np.sin(t)>0 else float(i+1)),style=RD,n=20))
    return cs
m=6;cs=fam(m)
Da=circle(-2.2,0,.75,z=lambda t:(-100. if np.sin(t)>0 else 100.),ry=.2,style=K);Db=circle(2.2,0,.75,z=lambda t:(-100. if np.sin(t)>0 else 100.),ry=.2,style=K)
M=matrix(cs+[Da,Db]);show("G_grid",cs+[Da,Db])
L0=M[:m,:m].copy();np.fill_diagonal(L0,-1);B=np.zeros((m-2,m))
for j in range(m-2): B[j,j]=-1;B[j,j+2]=1
print("  S_j の形式:",(B@L0@B.T).tolist(), " 点つき円との絡み", (B@M[:m,m:]).tolist())
save("G_grid",tikz(cs+[Da,Db],gap=.055)+dot(-2.95,0)+dot(2.95,0)+lab(-1.9,1.75,"$c_1,c_3,c_5,\\dots$","blue!65!black")+lab(1.9,1.75,"$c_2,c_4,c_6,\\dots$","red!70!black"))
# ---- G4 核 N(n)
tr=trefoil(0,0,1,R=.95,r=.42,style=K);P0=tr.P[np.argmin(tr.P[:,1]+0*tr.P[:,0])]
i0=int(np.argmin(tr.P[:-1,1]));d=tr.P[i0+1,:2]-tr.P[i0-1,:2];d/=np.hypot(*d)
T=np.linspace(0,2*pi,17)[:-1];nn=np.array([-d[1],d[0]])
mu=Curve([tuple(P0[:2]+.10*np.cos(s)*d+.28*np.sin(s)*nn)+(3*np.cos(s),) for s in T],style=RD)
show("G_nuc",[tr,mu]);save("G_nuc",tikz([tr,mu],gap=.08)+lab(1.35,.9,"$0$")+lab(.45,-1.6,"$-n$","red!70!black"))
print("  三葉か:",alexander(tr))
Y=manifold([tr,mu]);Y.dehn_fill([(0,1),(-1,1)]);print("  ∂N(1) H1",Y.homology(),Y.fundamental_group())
