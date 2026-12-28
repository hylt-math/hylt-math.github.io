from linkfig import *
import numpy as np
pi=np.pi
def save(name,s): open(f"{name}.tex","w").write("% genfigs.py が作る\n"+s+"\n")
def lab(x,y,t,o=""): return r"\node[%s] at (%.3f,%.3f) {\small %s};"%(o,x,y,t)
def show(name,cs): print(name,matrix(cs).tolist())
K="very thick";BL="very thick,blue!65!black";RD="very thick,red!70!black"
# ---- Whitehead 曲線：円環の中を往復し、右側で留め金をかける。sg=+1/-1 で留め金の 2 交差、flip で 1 つ入れ替え
def wh(cx,cy,flip=False,ro=1.62,ri=1.18,z0=0.0,sg=1,**k):
    # 上のフック（U 字、下端 y=-h）と下のフック（逆 U 字、上端 y=+h）が右側 x~1.4 でかみ合う
    h=.30;a,b,c,d=1.12,1.52,1.32,1.74      # 上のフックの脚 a,b　下のフックの脚 c,d
    pts=[]
    # 上のフック外側の脚 b から上へ、外側の円弧を反時計回りに、下の外側の脚 d へ
    pts+= [(b,.62,0)]
    for t in np.linspace(35,325,15):
        r=ro if 60<t<300 else (ro+.02 if t<180 else ro+.1); pts.append((r*np.cos(np.radians(t)),r*np.sin(np.radians(t)),0))
    pts+= [(d,-.55,0),(d,-.05,0),((c+d)/2,h,0),(c,0.05,0),(c,-.45,0)]   # 下のフック
    for t in np.linspace(325,35,13): pts.append((ri*np.cos(np.radians(t)),ri*np.sin(np.radians(t)),0))
    pts+= [(a,.35,0),(a,-.05,0),((a+b)/2,-h,0),(b,-.05,0),(b,.3,0)]
    C=Curve([(cx+x,cy+y,z) for x,y,z in pts],**k)
    return C
def lift(C,ups):
    """自己交差を弧長の順に見て、ups[k]=True なら先に通るほうを上に"""
    C.P[:,2]=np.linspace(0,.5,len(C.P))
    X=sorted(crossings([C]),key=lambda x:min(x['li'],x['lj']))
    z=np.zeros(len(C.P));T=C.L[-1]
    for x,u in zip(X,ups):
        l1,l2=sorted([x['li'],x['lj']])
        for l,s in ((l1,1 if u else -1),(l2,-1 if u else 1)):
            d=np.abs((C.L-l+T/2)%T-T/2);z+=s*np.exp(-(d/.12)**2)
    C.P[:,2]=z;return X
def meridian(cx,cy,x,r1,r2,**k):
    """円環の左側を囲む輪（横長）。下半分が上"""
    return circle(cx+x,cy,(r2-r1)/2,z=lambda t:-3*np.sin(t),ry=.24,**k)
def solidtorus(cx,cy,ro=2.0,ri=.78):
    return r"\fill[gray!14,even odd rule] (%.2f,%.2f) circle (%.2f) (%.2f,%.2f) circle (%.2f);\draw[gray] (%.2f,%.2f) circle (%.2f) (%.2f,%.2f) circle (%.2f);"%(cx,cy,ro,cx,cy,ri,cx,cy,ro,cx,cy,ri)

def pair(cx,ups):
    w=wh(cx,0,style=BL);lift(w,ups);m=meridian(cx,0,-1.4,-.85,.85,style=K);return w,m
def check(name,cs):
    show(name,cs)
    M=manifold(cs);print("   体積 %.6f"%M.volume(),M.identify()[:2])
w,m=pair(0,[True,False]);check("D_wh 左（Whitehead 絡み目）",[w,m])
w2,m2=pair(6.4,[True,True]);show("D_wh 右",[w2,m2])
G=manifold([w2,m2]).fundamental_group();print("   右の補空間の基本群（自由群 F_2 のはず）",G)
save("D_wh",solidtorus(0,0)+tikz([w,m],gap=.09)+solidtorus(6.4,0)+tikz([w2,m2],gap=.09)
 +lab(-2.55,.35,"$K$")+lab(0,1.95,r"$\mathrm{Wh}$","blue!65!black,above")+lab(3.85,.35,"$K$")
 +r"\draw[densely dashed,red!70!black,thick] (1.33,-.30) circle (.17) (7.73,-.30) circle (.17);\draw[-{Stealth[length=2.2mm]}] (2.35,0)--(3.35,0);")
# ---- 入れ子
w,_=pair(0,[True,False]);w.style="line width=7.5pt,blue!30"
t=tikz([w],gap=.2);w.style="blue!65!black";t+=tikz([w],gap=.2)
save("D_nest",solidtorus(0,0)+t+lab(2.05,1.35,"$U_1$","gray!60!black")+lab(0,.1,"$U_2$","blue!65!black")+r"\draw[blue!65!black,-{Stealth[length=2mm]}] (-.2,-.1)--(-.78,-.72);")
# ---- 指の移動の動画
def two(x,d,lo,hi):
    a=circle(x-d/2,0,.62,style=RD,z=0.);b=circle(x+d/2,0,.62,style=K,z=lambda t:(lo if np.sin(t)<0 else hi) if abs(np.sin(t))>1e-9 else 0.)
    return [a,b]
F=[two(0,1.55,-1,-1),two(3.4,.85,-1,-1),two(6.7,.85,1,-1),two(10.0,.85,-1,-1),two(13.4,1.55,-1,-1)]
s=""
for k,f in enumerate(F):
    show("B_movie %d"%(k+1),f);s+=tikz(f,gap=.1)
for k,x in enumerate([0,3.4,6.7,10.0,13.4]): s+=lab(x,-1.15,["離れている","重なる","Hopf 絡み目","重なる","離れている"][k])
for x0,x1 in ((1.6,2.2),(4.75,5.35),(8.05,8.65),(11.25,11.85)): s+=r"\draw[-{Stealth[length=2.2mm]}] (%.2f,0)--(%.2f,0);"%(x0,x1)
s+=lab(5.05,.85,"2 重点")+lab(8.35,.85,"2 重点")+lab(-.95,.95,"$S'$ の $P$ の側","red!70!black")+lab(.9,.95,"$Q$")
save("B_movie",s)
# ---- 存在：+1 の自明な結び目と三葉結び目
def trefoil(x,y,sg=1,R=.75,r=.33,n=24,**k):
    T=np.linspace(0,2*pi,n+1)[:-1]
    return Curve([(x+(R+r*np.cos(3*t))*np.sin(2*t),y+(R+r*np.cos(3*t))*np.cos(2*t),sg*np.sin(3*t)) for t in T],**k)
t1=trefoil(3.2,0,style=K);show("F_exist 三葉（ひねり数 3＝右手系）",[t1])
save("F_exist",tikz([circle(0,0,.8,style=K),t1],gap=.1)+lab(.95,.75,"$+1$")+lab(4.4,.85,"$+1$")+lab(0,-1.55,r"$\CP^2$")+lab(3.2,-1.55,r"$\mathop{*}\CP^2$"))
