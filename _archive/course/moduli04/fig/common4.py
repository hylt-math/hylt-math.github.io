import numpy as np, sys
from r3d import *
from mesh import *
from matplotlib import colormaps
TW=colormaps['twilight_shifted']
_AN=np.array([[249,244,232],[232,158,82],[70,74,152],[104,182,196],[249,244,232]])/255.
def cyc(t):  # 位相の色の輪：1 クリーム、i 橙、-1 藍、-i 青緑
    u=((np.asarray(t)/(2*np.pi))%1.)*4; return np.stack([np.interp(u,range(5),_AN[:,i]) for i in range(3)],-1)
def png(a,fn): Image.fromarray((np.clip(a,0,1)*255).round().astype('uint8')).save(fn,optimize=True)
def img(f,x,y,fn,w,h=None,extra=''): f.raw(r'\node[inner sep=0] at (%.3f,%.3f){\includegraphics[width=%.3fcm%s]{fig/%s}};'%(x,y,w,',height=%.3fcm'%h if h else '',fn)+extra)
def put(f,s,name,x,y,scale=1.):
    """Scene s を平面の図 f の (x,y) に置く"""
    s.image(name+'.png'); f.raw(r'\begin{scope}[shift={(%.3f,%.3f)}]\node[inner sep=0] at (0,0){\includegraphics[width=%.3fcm]{fig/%s.png}};'%(x,y,s.w,name)+'\n'.join(s.tz)+r'\end{scope}')
def slerp(a,b,n=60):
    a,b=np.array(a,float),np.array(b,float);w=np.arccos(a@b);t=np.linspace(0,1,n)[:,None];return (np.sin((1-t)*w)*a+np.sin(t*w)*b)/np.sin(w)
def run(g):
    for n in sys.argv[1:]: g[n]()
from skimage.measure import find_contours
def cont(F,box,n=500,lev=0.):
    """{F=lev} を箱 (x0,x1,y0,y1) の中で折れ線にする"""
    x0,x1,y0,y1=box;ny=int(n*(y1-y0)/(x1-x0));X,Y=np.meshgrid(np.linspace(x0,x1,n),np.linspace(y0,y1,ny));Z=F(X,Y)
    return [np.stack([x0+c[:,1]*(x1-x0)/(n-1),y0+c[:,0]*(y1-y0)/(ny-1)],-1) for c in find_contours(Z,lev) if len(c)>6]
def stereo(u,v): return np.tan(np.clip(u,1e-6,np.pi-1e-6)/2)*np.exp(1j*v)      # 余緯度 u, 経度 v -> z（北極が 0）
def phasecol(w,shade=True):
    c=cyc(np.angle(w))
    if shade:
        m=np.log2(np.abs(w)+1e-300);k=.80+.20*(m-np.floor(m));c=c*k[...,None]
    return c
def sphase(name,F,f,x,y,R=1.25,az=35,el=22,size=None,lab=(),**k):
    """球面の上の位相の絵。F(z) は有理型関数"""
    sz=size or 2*R+.25;s=Scene(sz,sz,az=az,el=el,scale=R);s.surf(sphere(1),(0,np.pi),(0,2*np.pi),PALE,amb=.62,spec=.10,colf=lambda u,v,X,Y,Z:phasecol(F(stereo(u,v))),**k)
    for a in lab: s.label(*a)
    put(f,s,name,x,y)
def sp(u,v,R=1.): return np.stack(np.broadcast_arrays(R*np.sin(u)*np.cos(v),R*np.sin(u)*np.sin(v),R*np.cos(u)),-1)
HEAT=np.array([[244,241,233],[250,221,160],[240,160,70],[205,80,40],[120,20,45]])/255.
def heat(t): t=np.clip(t,0,1)*4;return np.stack([np.interp(t,range(5),HEAT[:,i]) for i in range(3)],-1)
def arrow(f,a,b,st='ar,black!70',lab='',ls='above,kp'): f.raw(r'\draw[%s] (%.3f,%.3f)--(%.3f,%.3f)'%(st,*a,*b)+(r' node[midway,%s]{%s}'%(ls,lab) if lab else '')+';')
def kp(f,x,y,t,st=''): f.raw(r'\node[kp%s] at (%.3f,%.3f){%s};'%(','+st if st else '',x,y,t))
