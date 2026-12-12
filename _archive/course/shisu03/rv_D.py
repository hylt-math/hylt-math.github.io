# 査読 D の検算（numpy のみ）：P_{f,g} の切り捨て行列で Ker P^* と指数を確かめる
import numpy as np
N=60; ks=np.arange(-N,N+1); idx={k:i for i,k in enumerate(ks)}
def mult(coeffs):  # 掛け算作用素 (係数 dict: 周波数 -> 値)
    M=np.zeros((len(ks),len(ks)),complex)
    for k in ks:
        for d,c in coeffs.items():
            if k+d in idx: M[idx[k+d],idx[k]]+=c
    return M
Pp=np.diag((ks>=0).astype(float)); Pm=np.eye(len(ks))-Pp
f={1:1,0:-0.5}; g={0:2,1:0.5,-1:0.5}
P=Pp@mult(f)@Pp+Pm@mult(g)@Pm
w=np.array([2.0**(-k) if k>=0 else 0 for k in ks])
r=np.linalg.norm(P.conj().T@w)/np.linalg.norm(w); assert r<1e-12, r
# P は（端を除き）単射：最小特異値が 0 から離れている（内部の部分行列）
inner=[idx[k] for k in range(-N+2,N-1)]
s=np.linalg.svd(P[:,inner],compute_uv=False); assert s.min()>0.4, s.min()
# P^* の核は 1 次元（端の影響を除いた内部で）：特異値が小さいのは 1 個
s2=np.linalg.svd(P.conj().T[:,inner],compute_uv=False)
assert (s2<1e-8).sum()==1, (s2<1e-8).sum()
print("OK D_toep(b): Ker P^*=C w, Ker P=0, ind=-1")
# 例 D:ex:toeplitz 第1段：単項式の指数 b-a（有限切り捨てで核・像の補空間を数える）
for a in range(-3,4):
    for b in range(-3,4):
        ker=sum(1 for k in range(0,-a))+sum(1 for k in range(-b,0))
        img=set([k+a for k in range(0,200) if k+a>=0]+[k+b for k in range(-200,0) if k+b<=-1])
        cok=sum(1 for j in range(-50,50) if j not in img)
        assert ker-cok==b-a
print("OK 単項式 ind P_{z^a,z^b}=b-a")
