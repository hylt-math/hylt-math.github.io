import numpy as np
P=32003
def rank(M):
    M=np.array(M,dtype=np.int64)%P
    if M.size==0: return 0
    r=0; R,C=M.shape
    for c in range(C):
        if r==R: break
        nz=np.nonzero(M[r:,c])[0]
        if len(nz)==0: continue
        k=r+nz[0]
        if k!=r: M[[r,k]]=M[[k,r]]
        M[r]=M[r]*pow(int(M[r,c]),P-2,P)%P
        o=np.nonzero(M[:,c])[0]; o=o[o>r]
        if len(o): M[o]=(M[o]-np.outer(M[o,c],M[r]))%P
        r+=1
    return r
