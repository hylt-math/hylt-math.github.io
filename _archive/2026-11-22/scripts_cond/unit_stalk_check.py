# v1.4: 定理47 の茎の次元が単元 u によらないことの検算。sigma = u h dz^dw、theta = s dlog h。
# 重みの濾過で切り捨てた複体（grade < K）のコホモロジーを GF(p) で計算する。
import random
P=(1<<61)-1
def mul(a,b,K):
    r={}
    for (i,j),x in a.items():
        for (k,l),y in b.items():
            if wz*(i+k)+ww*(j+l)<K: r[i+k,j+l]=(r.get((i+k,j+l),0)+x*y)%P
    return r
def add(*t):
    r={}
    for c,a in t:
        for m,x in a.items(): r[m]=(r.get(m,0)+c*x)%P
    return {m:x for m,x in r.items() if x}
def dz(a): return {(i-1,j):i*x%P for (i,j),x in a.items() if i}
def dw(a): return {(i,j-1):j*x%P for (i,j),x in a.items() if j}
def rank(rows):
    piv={};r=0
    for v in rows:
        v=dict(v)
        while v:
            m=min(v)
            if m in piv:
                c=v[m]
                for k,x in piv[m].items():
                    y=(v.get(k,0)-c*x)%P
                    if y: v[k]=y
                    else: v.pop(k,None)
            else:
                i=pow(v[m],P-2,P); piv[m]={k:x*i%P for k,x in v.items()}; r+=1; break
    return r
def stalk(h,w,N,s,u,K):
    global wz,ww; wz,ww=w; d=N-wz-ww; B=10**6
    wt=lambda m:wz*m[0]+ww*m[1]
    H=mul(u,h,B); uhz=mul(u,dz(h),B); uhw=mul(u,dw(h),B)
    mon=lambda T:[(i,j) for i in range(T//wz+2) for j in range(T//ww+2) if wz*i+ww*j<T]
    c0=mon(K); c1=[(0,m) for m in mon(K+d+wz)]+[(1,m) for m in mon(K+d+ww)]; c2=mon(K+2*d+wz+ww)
    R0=[]
    for m in c0:
        f={m:1}; p=add((1,mul(H,dw(f),B)),(s,mul(uhw,f,B))); q=add((-1,mul(H,dz(f),B)),(-s,mul(uhz,f,B)))
        R0.append({**{(0,n):x for n,x in p.items() if wt(n)<K+d+wz},**{(1,n):x for n,x in q.items() if wt(n)<K+d+ww}})
    R1=[]
    for t,m in c1:
        f={m:1}
        g=add((1,mul(H,dz(f) if t==0 else dw(f),B)),(-1,mul(dz(H) if t==0 else dw(H),f,B)),(s,mul(uhz if t==0 else uhw,f,B)))
        R1.append({n:x for n,x in g.items() if wt(n)<K+2*d+wz+ww})
    a,b=rank(R0),rank(R1); return (len(c0)-a,len(c1)-a-b,len(c2)-b)
def pred(h,w,N,s,sp,mu):
    from fractions import Fraction as F
    z=1 if s.denominator==1 and s<=0 else 0; c=sum(1 for a in sp if (s+a).denominator==1 and s+a<=1)
    return (z,z+c,mu+c)
if __name__=='__main__':
    from fractions import Fraction as F
    random.seed(4); bad=tot=0
    G=[('A2',{(2,0):1,(0,3):-1},(3,2),6,2),('A3',{(2,0):1,(0,4):-1},(2,1),4,3),('A4',{(2,0):1,(0,5):-1},(5,2),10,4),('D4',{(2,1):1,(1,2):-1},(1,1),3,4),('D5',{(2,1):1,(0,4):-1},(3,2),8,5),('A1',{(1,1):1},(1,1),2,1),('E6',{(3,0):1,(0,4):1},(4,3),12,6)]
    Sp={'A2':['5/6','7/6'],'A3':['3/4','1','5/4'],'A4':['7/10','9/10','11/10','13/10'],'D4':['2/3','1','1','4/3'],'D5':['5/8','7/8','1','9/8','11/8'],'A1':['1'],'E6':['7/12','10/12','11/12','13/12','14/12','17/12']}
    for n,h,w,N,mu in G:
        sp=[F(x) for x in Sp[n]]
        for s in [F(0),F(-1),F(2),F(1,2),F(3,7)]+[1-sp[0],-sp[0],sp[0],2-sp[0]]:
            if s==1: continue
            sm=s.numerator*pow(s.denominator,P-2,P)%P
            K=int(max(0,-s*N))+N+3
            for unit in range(2):
                u={(0,0):1}
                if unit: u.update({m:random.randrange(1,50) for m in [(1,0),(0,1),(1,1),(2,0),(0,2)]})
                r=stalk(h,w,N,sm,u,K); q=pred(h,w,N,s,sp,mu); tot+=1
                if r!=q: bad+=1; print('NG',n,s,unit,r,q)
    print('checked',tot,'mismatch',bad)
