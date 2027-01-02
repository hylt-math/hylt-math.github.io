import sys;sys.path.insert(0,'/home/user/w/moduli04/chk')
from cub import *
PT=np.array([[-0.781,1.006],[0.366,0.486],[0.76,-0.78],[0.178,-0.106],[0.962,0.539],[0.718,0.968],[-0.49,0.487],[-0.18,-0.053]])
def data():
    import os,pickle
    fn='/home/user/w/moduli04/fig/cub.pkl'
    if os.path.exists(fn): return pickle.load(open(fn,'rb'))
    a,b,sol=nodal(PT,np.random.default_rng(0),6000);assert len(sol)==12;o=[]
    Fa,Fb=hom(a),hom(b)
    for l,v in sol:
        ga=Fa(v)[1];gb=Fb(v)[1];l=(-np.vdot(gb,ga)/np.vdot(gb,gb));assert abs(l.imag)<1e-8;l=l.real;c=a+l*b;c=c/np.linalg.norm(c);x=(v/v[2])[:2].real
        H=hom(c)(np.array([x[0],x[1],1.],complex))[2].real[:2,:2];o.append((np.arctan2(l,1)%np.pi,c,x,np.linalg.det(H)>0))
    o.sort(key=lambda t:t[0]);pickle.dump((a,b,o),open(fn,'wb'));return a,b,o
if __name__=='__main__':
    a,b,o=data()
    for t in o: print(round(t[0],3),t[2].round(3),'solitary' if t[3] else 'crossing')
    # 9 点目：直線束の関係を使わず、2 曲線の交点を数値で求める
    from scipy.optimize import fsolve
    S=set()
    for t in np.random.default_rng(1).uniform(-4,4,(4000,2)):
        r,i,k,_=fsolve(lambda p:[ev(a,*p),ev(b,*p)],t,full_output=True)
        if k==1 and max(abs(np.array([ev(a,*r),ev(b,*r)])))<1e-11: S.add(tuple((r+0).round(4)))
    print(len(S),sorted(S))
