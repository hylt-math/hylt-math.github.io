import sys
from mesh import *; from hyp import *; from g3 import P_; from g2 import octR
def decagon():
    f=Flat(1.);R=2.3;r=octR(2*np.pi/5,10);v=[r*np.exp(1j*(np.pi/10+k*np.pi/5)) for k in range(10)];f.raw(r'\draw[black!40] (0,0) circle (2.3);\fill[quo!10] '+P_(np.concatenate([geo(v[i],v[(i+1)%10],24)[:-1] for i in range(10)]),0,R)+'--cycle;')
    for i in range(10): f.raw(r'\draw[%s,line width=1pt] '%['orb','lev','quo','pur','black!75'][i%5]+P_(geo(v[i],v[(i+1)%10],24),0,R)+';')
    for i,p in enumerate(v): f.raw(r'\fill[%s] (%.3f,%.3f) circle (1.9pt);'%('bad' if i%2 else 'black',R*p.real,R*p.imag))
    f.raw(r'\draw[ar,orb] (-20:.5) arc (-20:200:.5);\fill (0,0) circle (1.4pt);');f.save('decagon')
def graph5():
    f=Flat(1.);d=lambda x,y:r'\fill (%.2f,%.2f) circle (1.8pt);'%(x,y);l=lambda a,b,o='':r'\draw (%.2f,%.2f) to%s (%.2f,%.2f);'%(*a,('[%s]'%o if o else ''),*b);c=lambda x,y:r'\draw (%.2f,%.2f) circle (.22);'%(x,y)
    def G(x,s,n): f.raw(r'\begin{scope}[shift={(%.2f,0)},line width=.7pt]%s\node[kp] at (0,-1.1){%s};\end{scope}'%(x,s,n))
    G(0,l((-.5,0),(.5,0))+l((-.5,0),(.5,0),'bend left=60')+l((-.5,0),(.5,0),'bend right=60')+d(-.5,0)+d(.5,0),'');G(1.9,l((-.35,0),(.35,0))+c(-.57,0)+c(.57,0)+d(-.35,0)+d(.35,0),'');f.raw(r'\node[kp] at (.95,-1.1){種数 $2$};\draw[black!30] (3.05,-.8)--(3.05,.8);')
    t=[(0,.62),(-.55,-.35),(.55,-.35),(0,0)];G(4.2,''.join(l(t[i],t[j]) for i in range(4) for j in range(i))+''.join(d(*p) for p in t),'輪 $0$')
    q=[(-.45,.4),(.45,.4),(.45,-.4),(-.45,-.4)];G(6.1,l(q[0],q[1],'bend left=28')+l(q[0],q[1],'bend right=28')+l(q[2],q[3],'bend left=28')+l(q[2],q[3],'bend right=28')+l(q[1],q[2])+l(q[3],q[0])+''.join(d(*p) for p in q),'輪 $0$')
    G(8.2,c(-.82,0)+l((-.6,0),(-.1,0))+l((-.1,0),(.5,.45))+l((-.1,0),(.5,-.45))+l((.5,.45),(.5,-.45),'bend left=28')+l((.5,.45),(.5,-.45),'bend right=28')+d(-.6,0)+d(-.1,0)+d(.5,.45)+d(.5,-.45),'輪 $1$')
    G(10.5,c(-1.02,0)+c(1.02,0)+l((-.8,0),(-.3,0))+l((.3,0),(.8,0))+l((-.3,0),(.3,0),'bend left=45')+l((-.3,0),(.3,0),'bend right=45')+d(-.8,0)+d(-.3,0)+d(.3,0)+d(.8,0),'輪 $2$')
    a=[(.5*np.cos(np.radians(u)),.5*np.sin(np.radians(u))) for u in (90,210,330)];G(12.9,''.join(l((0,0),p)+d(*p)+c(p[0]*1.44,p[1]*1.44) for p in a)+d(0,0),'輪 $3$');f.save('graph5')
def Lcyl():
    f=Flat(1.);S=1.35;f.raw(r'\filldraw[fill=orb!16,draw=black!70] (0,0) rectangle (2.7,1.35);\filldraw[fill=lev!18,draw=black!70] (0,1.35) rectangle (1.35,2.7);')
    for y in (.35,.68,1.0): f.raw(r'\draw[orb] (0,%.2f)--(2.7,%.2f);'%(y,y))
    for y in (1.7,2.03,2.35): f.raw(r'\draw[lev] (0,%.2f)--(1.35,%.2f);'%(y,y))
    for x,y in [(0,0),(1,0),(2,0),(2,1),(1,1),(0,1),(0,2),(1,2)]: f.raw(r'\fill[bad] (%.2f,%.2f) circle (1.7pt);'%(S*x,S*y))
    for x,y,n in ((-.2,.67,3),(2.9,.67,3),(-.2,2.02,4),(1.55,2.02,4)): f.raw(r'\node[font=\scriptsize] at (%.2f,%.2f){$%d$};'%(x,y,n))
    f.save('Lcyl')
def medial():
    f=Flat(1.);W=4.0;h=W*3**.5/2;m=[(W/2,0),(W/4,h/2),(3*W/4,h/2)];f.raw(r'\draw (0,0)--(%.3f,0)--(%.3f,%.3f)--cycle;\filldraw[draw=quo,fill=quo!20,line width=.9pt] (%.3f,%.3f)--(%.3f,%.3f)--(%.3f,%.3f)--cycle;'%(W,W/2,h,*m[0],*m[1],*m[2]))
    for a,b in (((0,0),m[2]),((W,0),m[1]),((W/2,h),m[0])):
        g=(W/2,h/3);f.raw(r'\draw[quo] (%.3f,%.3f)--(%.3f,%.3f);'%(*[(p+q)/2 for p,q in zip(m[0] if b==m[2] else (m[2] if b==m[0] else m[2]),m[1] if b!=m[1] else m[0])],*b) if 0 else '')
    c=(W/2,h/3)
    for i in range(3):
        p=m[i];q=((m[(i+1)%3][0]+m[(i+2)%3][0])/2,(m[(i+1)%3][1]+m[(i+2)%3][1])/2);f.raw(r'\draw[quo,line width=.5pt] (%.3f,%.3f)--(%.3f,%.3f);'%(*p,*q))
    f.raw(r'\node[left] at (0,0){$a=1$};\node[right] at (%.2f,0){$b=1$};\node[above] at (%.2f,%.2f){$c=1$};\node[kp] at (%.2f,-.35){$c=0$};'%(W,W/2,h,W/2));f.save('medial')
def rtri():
    f=Flat(1.);R=2.5;d=1.5;t=1.3
    a=rad(d/2)*1j;f.raw(r'\draw[black!40] (0,0) circle (2.5);')
    for s in (1,-1):
        M=trans(s*a);e=act(M,1+0j),act(M,-1+0j);f.raw(r'\draw[bad,line width=.9pt] '+P_(geo(*e),0,R)+';');p=act(M,s*rad(t/2)+0j);f.raw(r'\fill (%.3f,%.3f) circle (1.5pt);'%(R*p.real,R*p.imag))
        f.raw(r'\draw[lev,line width=1.4pt] '+P_(geo(s*a,p),0,R)+';')
    p=act(trans(a),rad(t/2)+0j);u=p/abs(p);f.raw(r'\draw[orb,line width=.9pt] (%.3f,%.3f)--(%.3f,%.3f);\draw[densely dashed] (0,%.3f)--(0,%.3f);'%(R*u.real,R*u.imag,-R*u.real,-R*u.imag,R*a.imag,-R*a.imag))
    f.raw(r'\node[text=lev,font=\scriptsize] at (%.3f,%.3f){$\frac\tau2$};\node[font=\scriptsize,left] at (0,%.3f){$\frac d2$};\node[text=orb,font=\scriptsize] at (%.3f,%.3f){$\frac{\ell_\beta}2$};\node[font=\scriptsize] at (%.3f,%.3f){$\theta$};\node[text=bad] at (-1.75,1.2){$\tilde\alpha$};\fill (0,0) circle (1.2pt);'%(R*p.real/2,R*a.imag+.28,R*a.imag/2,R*p.real/2+.28,R*p.imag/2-.12,R*p.real-.38,R*p.imag-.17));print('cos',np.tanh(t/2)/np.tanh(dist(0,p)));f.save('rtri')
def roadmap():
    its=[('un0','§1 計量の全体',0,0,1.9),('liou1','§2 方程式を解く',3.9,0,2.2),('pants','§3 切って測る',7.8,1.55,1.5),('bolzat','§4 対称性',11.7,1.55,1.5),('st_ell','§5 線形化',7.8,-1.55,1.9),('st_tree','§6 体積',11.7,-1.55,1.6),('pin03','§7 端を足す',15.4,0,2.3)]
    f=Flat(1.);f.raw(r'\pgfsetxvec{\pgfpoint{.9cm}{0cm}}')
    for n,l,x,y,w in its:
        f.raw(r'\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=2.62cm,minimum height=2.45cm] (%s) at (%.2f,%.2f){};'%(n.replace('_',''),x,y))
        if n=='st_ell':
            f.raw(r'\begin{scope}[shift={(%.2f,%.2f)},x=1cm,y=1cm]'%(x,y+.3)+''.join(r'\draw[lev,fill=lev!12,rotate around={%d:(%.2f,%.2f)}] (%.2f,%.2f) ellipse (.17 and %.2f);'%(20*i-15*j,.45*i,.42*j,.45*i,.42*j,.09+.03*abs(i+j)) for i in (-2,-1,0,1,2) for j in (-1,0,1))+r'\end{scope}')
        elif n=='st_tree':
            f.raw(r'\begin{scope}[shift={(%.2f,%.2f)},x=1cm,y=1cm,orb]'%(x,y+.25)+''.join(r'\draw[line width=%.1fpt] (0,0)--(%d:.42);\draw[line width=1.3pt] (%d:.42)--(%d:.72);\draw[line width=.9pt] (%d:.42)--(%d:.72);\draw[line width=.5pt] (%d:.72)--(%d:.95);\draw[line width=.5pt] (%d:.72)--(%d:.95);'%(2.6,a,a,a+22,a,a-22,a+22,a+32,a-22,a-32) for a in (90,210,330))+r'\end{scope}')
        else: f.raw(r'\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=%.2fcm,height=1.65cm,keepaspectratio]{fig/%s.png}};'%(x,y+.25,w,n))
        a,b=l.split(' ');f.raw(r'\node[kp] at (%.2f,%.2f){\textbf{%s} %s};'%(x,y-.95,a,b))
    for a,b,s in (('un0','liou1',''),('liou1','pants',''),('liou1','stell',''),('pants','bolzat',''),('pants','sttree',''),('stell','sttree',''),('bolzat','pin03',''),('sttree','pin03','')): f.raw(r'\draw[ar,black!60%s] (%s)--(%s);'%(s,a,b))
    f.save('roadmap')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()[a]()
