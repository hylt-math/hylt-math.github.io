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
