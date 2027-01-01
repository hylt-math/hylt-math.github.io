# 図の自動生成：二角形の図（1 本の α と、ほどいた β）、次数つきの根、釘とゴムひも
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
def w(n,L): open(os.path.join(D,n+'.tex'),'w').write('\n'.join(L)+'\n')
def meander(name,pts,arcs,bps,tails,fills=(),xs=1.0,lo=None,hi=None,hs=0.62,label=True,tl=0.55,ends=True):
    """pts:[(label,pos,anchor)], arcs:[(a,b,'u'/'d')], bps:[('w'/'z',x,y)], fills:[(a,b,'u'/'d',style)]  tails:(firstdir,lastdir)"""
    P={l:p*xs for l,p,_ in pts};L=[]
    lo=(min(P.values())-0.8) if lo is None else lo;hi=(max(P.values())+0.8) if hi is None else hi
    def H(a,b): return hs*abs(P[a]-P[b])
    def path(a,b,s):
        x0,x1=sorted((P[a],P[b]));r=(x1-x0)/2;h=H(a,b)
        return f"({x0:.3f},0) arc[start angle=180,end angle={'0' if s=='u' else '360'},x radius={r:.3f},y radius={h:.3f}]"
    for a,b,s,st in fills: L.append(f"\\fill[{st}] {path(a,b,s)} -- cycle;")
    L.append(f"\\draw[al] ({lo:.3f},0)--({hi:.3f},0);")
    if label: L.append(f"\\node[labs,alc,anchor=west] at ({hi:.3f},0) {{$\\tilde\\alpha$}};")
    for a,b,s in arcs: L.append(f"\\draw[be] {path(a,b,s)};")
    f,l=pts[0][0],pts[-1][0]
    mx=max([H(a,b) for a,b,s in arcs]+[0.5])
    for pt,dr in zip((f,l),tails):
        if dr is None: continue
        sg=1 if dr=='u' else -1
        L.append(f"\\draw[be] ({P[pt]:.3f},0)--({P[pt]:.3f},{sg*(mx+tl):.3f});")
    if label: L.append(f"\\node[labs,bec,anchor=west] at ({P[l]:.3f},{(1 if tails[1]=='u' else -1)*(mx+tl-0.1):.3f}) {{$\\tilde\\beta$}};")
    for t,x,y in bps:
        L.append(f"\\node[{t}pt] at ({x*xs:.3f},{y:.3f}) {{}};")
    for l_,p,an in pts:
        L.append(f"\\node[gen] at ({P[l_]:.3f},0) {{}};\\node[labs,anchor={an}] at ({P[l_]:.3f},0) {{$"+l_+"$};")
    w(name,L)
# --- 三葉（右手系）：c,b,a（位置 -1,0,1）
T=[('c',-1.5,'north east'),('b',0,'north west'),('a',1.5,'north west')]
TA=[('c','b','d'),('b','a','u')]
meander('tre_plain',T,TA,[],('u','d'),[('b','a','u','nfill'),('c','b','d','nfill')])
meander('tre_w',T,TA,[('w',.75,.4)],('u','d'),[('b','a','u','wfill'),('c','b','d','nfill')])
meander('tre_z',T,TA,[('z',-.75,-.4)],('u','d'),[('b','a','u','nfill'),('c','b','d','zfill')])
meander('tre_wz',T,TA,[('w',.75,.4),('z',-.75,-.4)],('u','d'),[('b','a','u','wfill'),('c','b','d','zfill')])
# 左手系（鏡像）
Tm=[("a'",-1.5,'north east'),("b'",0,'north east'),("c'",1.5,'north west')]
meander('tre_mir',Tm,[("a'","b'",'u'),("b'","c'",'d')],[('w',-.75,.4),('z',.75,-.4)],('d','u'),[("a'","b'",'u','wfill'),("b'","c'",'d','zfill')])
# S^1×S^2
meander('s1s2',[('y',-1.3,'south east'),('x',1.3,'south west')],[('y','x','d')],[],(None,None))
# 8 の字：位置 0,3,2,1,4
F=[('e',0,'north east'),('b',3,'north west'),('d',2,'south west'),('c',1,'north east'),("e'",4,'north west')]
FA=[('e','b','u'),('b','d','d'),('d','c','u'),('c',"e'",'d')]
FB=[('w',1.5,.22),('z',2.5,-.22)]
meander('eight',F,FA,FB,('d','u'),xs=1.35)
meander('eight_eb',F,FA,FB,('d','u'),[('e','b','u','wfill')],xs=0.8,label=False,tl=.3)
# 一つ一つの二角形（8 の字）
for n,(a,b,s,f) in enumerate([('e','b','u','wfill'),('c',"e'",'d','zfill'),('b','d','d','zfill'),('d','c','u','wfill')]):
    pass
# T(2,5)
meander('t25',[('x_4',-3,'north east'),('x_3',-2,'north west'),('x_2',-1,'north east'),('x_1',0,'north west'),('x_0',1,'north west')],
 [('x_4','x_3','d'),('x_3','x_2','u'),('x_2','x_1','d'),('x_1','x_0','u')],[('z',-2.5,-.25),('w',-1.5,.25),('z',-.5,-.25),('w',.5,.25)],('u','d'),
 [('x_4','x_3','d','zfill'),('x_2','x_1','d','zfill'),('x_3','x_2','u','wfill'),('x_1','x_0','u','wfill')],xs=1.25)
# T(3,4)
meander('t34',[('x_4',-3,'north east'),('x_3',-2,'north west'),('x_2',0,'north east'),('x_1',2,'north west'),('x_0',3,'north west')],
 [('x_4','x_3','d'),('x_3','x_2','u'),('x_2','x_1','d'),('x_1','x_0','u')],[('z',-2.5,-.25),('w',-1.4,.4),('w',-.6,.4),('z',.6,-.4),('z',1.4,-.4),('w',2.5,.25)],('u','d'),
 [('x_4','x_3','d','zfill'),('x_2','x_1','d','zfill'),('x_3','x_2','u','wfill'),('x_1','x_0','u','wfill')],xs=1.15)
# 5_2：位置 2,1,0,3,6,5,4
meander('five2',[('y_0',2,'south west'),('y_1',1,'south east'),('y_2',0,'north east'),('y_3',3,'south west'),('y_4',6,'north west'),('y_5',5,'north west'),('y_6',4,'north east')],
 [('y_0','y_1','u'),('y_1','y_2','d'),('y_2','y_3','u'),('y_3','y_4','d'),('y_4','y_5','u'),('y_5','y_6','d')],
 [('w',1.5,.22),('z',.5,-.25),('w',5.5,.25),('z',4.5,-.22)],('d','u'),xs=1.15)
# 基点だけの 5 点の図（S^3、§3 の問題）
meander('five_s3',[('p_0',0,'north east'),('p_1',3,'north west'),('p_2',2,'south west'),('p_3',1,'north east'),('p_4',4,'north west')],
 [('p_0','p_1','u'),('p_1','p_2','d'),('p_2','p_3','u'),('p_3','p_4','d')],[('w',2.5,-.22)],('d','u'),xs=1.3)
# ---- 次数つきの根（上が次数の高い側。葉は上、幹は下）
def root(name,leaves,merges,depth,base=None,dy=0.62,dx=0.9,labels=True):
    """leaves: list of grades; merges: list of grades between consecutive leaves; stem continues down 'depth' steps below the lowest merge"""
    L=[];n=len(leaves);xs=[i*dx for i in range(n)]
    top=max(leaves);Y=lambda g:(g-top)/2*dy
    nodes=[(xs[i],leaves[i]) for i in range(n)];cur=[[xs[i],leaves[i]] for i in range(n)];M=list(merges)
    def down(x,g1,g2):
        g=g1
        while g>g2:
            L.append(f"\\draw ({x:.3f},{Y(g):.3f})--({x:.3f},{Y(g-2):.3f});");g-=2;L.append(f"\\node[gen] at ({x:.3f},{Y(g):.3f}){{}};")
    for x,g in nodes: L.append(f"\\node[gen] at ({x:.3f},{Y(g):.3f}){{}};")
    while M:
        m=max(M);idx=[i for i,v in enumerate(M) if v==m]
        i=idx[0];j=i
        while j+1<len(M) and M[j+1]==m: j+=1
        grp=cur[i:j+2];x=sum(c[0] for c in grp)/len(grp)
        for c in grp:
            down(c[0],c[1],m+2);L.append(f"\\draw ({c[0]:.3f},{Y(m+2):.3f})--({x:.3f},{Y(m):.3f});")
        L.append(f"\\node[gen] at ({x:.3f},{Y(m):.3f}){{}};")
        cur[i:j+2]=[[x,m]];M[i:j+1]=[]
    x,g=cur[0];gl=g-2*depth;down(x,g,gl)
    L.append(f"\\draw[densely dotted,line width=0.8pt] ({x:.3f},{Y(gl)-0.08:.3f})--({x:.3f},{Y(gl)-0.42:.3f});")
    if labels:
        for g in range(int(gl),int(top)+1,2): L.append(f"\\node[labs,whc,anchor=east] at (-0.45,{Y(g):.3f}){{${g}$}};")
    w(name,L)
root('root235',[2],[],3)
root('root237',[0,0],[-2],2)
root('root2311',[2,2],[0],2)
root('root2313',[0,0,0],[-2,-2],2)
# ---- 釘とゴムひも：列ごとに、高さ 1/2 と -1/2 の釘
def pegs(L,c0,c1,h0,h1):
    for k in range(c0,c1+1):
        for h in range(h0,h1+1): L.append(f"\\fill[gray!65] ({k},{h+.5}) circle(0.075);\\draw[line width=0.5pt] ({k},{h+.5}) circle(0.075);")
def board(name,c0,c1,h0,h1,paths,lines,extra=()):
    L=[];L.append(f"\\begin{{scope}}\\clip ({c0-.5},{h0-.15}) rectangle ({c1+.5},{h1+1.15});")
    for k in range(c0,c1+1): L.append(f"\\draw[gray!35,line width=0.3pt] ({k},{h0-.2})--({k},{h1+1.2});")
    L+=paths
    L+=lines;L.append("\\end{scope}")
    pegs(L,c0,c1,h0,h1);L+=extra
    w(name,L)
r=0.13
def zigzag(c0,c1,up=True):
    # 右手系の三葉：(k,1/2) の釘の上を通って右へ回り、真ん中を下り、(k,-1/2) の釘の下を通って次の列へ（上り傾き 1）
    P=[]
    for k in range(c0-1,c1+2):
        P.append((k,k))
    s=[];
    for k in range(c0-1,c1+2):
        m=1 if up else -1
        # enter from lower-left to top peg
        s.append(f"\\draw[khgreen!70!black,line width=1pt,rounded corners=2.2pt] ({k-.5},0) -- ({k-.16},{m*.5*.68+m*.16}) -- ({k-.02},{m*.66}) -- ({k+.13},{m*.5}) -- ({k-.13},{-m*.5}) -- ({k+.02},{-m*.66}) -- ({k+.16},{-m*.5*.68-m*.16}) -- ({k+.5},0);")
    return s
board('peg_rht',0,2,-2,1,zigzag(0,2),[])
# 8 の字：e' → b の二角形（勾玉の形）
def magatama():
    xs=1.35;hs=.62
    def arc(a,b,s):
        x0,x1=a*xs,b*xs;r=abs(x1-x0)/2;h=hs*abs(x1-x0)
        sa,ea=(180,0) if x1>x0 else (0,180)
        if s=='d': sa,ea=(180,360) if x1>x0 else (360,180)
        return f"arc[start angle={sa},end angle={ea},x radius={r:.3f},y radius={h:.3f}]"
    L=[f"\\fill[wfill] ({1*xs:.3f},0) {arc(1,4,'d')} -- ({3*xs:.3f},0) {arc(3,2,'d')} {arc(2,1,'u')} -- cycle;"]
    L+=open(os.path.join(D,'eight.tex')).read().strip().split('\n')
    w('eight_maga',L)
magatama()
def peg8():
    g="khgreen!70!black,line width=1pt"
    P=[]
    for k in range(-1,4): P.append(f"\\draw[{g}] ({k-.5},0)--({k+.5},0);")
    for k in range(0,3):
        # 8 の字：上の釘の左から上を回って右、真ん中で交差して下の釘の左、下を回って右、交差して戻る
        P.append(f"\\draw[{g}] ({k-.14},.5) arc[start angle=180,end angle=0,radius=.14] -- ({k-.14},-.5) arc[start angle=180,end angle=360,radius=.14] -- cycle;")
    board('peg_eight',0,2,-2,1,P,[])
peg8()
