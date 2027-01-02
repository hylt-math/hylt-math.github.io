# 立体図の描画：曲面を細かい点で描く z バッファ（半透明つき）と、TikZ の線・文字
import numpy as np
from PIL import Image
import re
def rgb(s): 
    s=s.lstrip('#'); return np.array([int(s[i:i+2],16) for i in (0,2,4)])/255.
BLUE='#3d6fd0'; ORA='#e8873a'; GRN='#2f9a78'; GRAY='#a9adb5'; RED='#c8324a'; YEL='#f0c860'; PUR='#8a5cb8'; SKY='#a8c4ee'; PALE='#dfe6f2'
class Scene:
    def __init__(s,wcm,hcm,az=35,el=22,scale=1.,center=(0,0,0),dpi=420,light=(-0.45,0.55,0.75)):
        """wcm,hcm: 図の大きさ(cm)。scale: 1単位が何cmか。az,el: 視点の方位・仰角（度）"""
        s.w,s.h,s.sc,s.c=wcm,hcm,scale,np.array(center,float)
        a,e=np.radians(az),np.radians(el)
        s.d=np.array([np.cos(e)*np.cos(a),np.cos(e)*np.sin(a),np.sin(e)])  # 視点の向き
        s.r=np.array([-np.sin(a),np.cos(a),0.]); s.u=np.cross(s.d,s.r)
        s.ppc=dpi/2.54; s.W,s.H=int(wcm*s.ppc),int(hcm*s.ppc)
        l=light; L=l[0]*s.r+l[1]*s.u+l[2]*s.d; s.L=L/np.linalg.norm(L)
        s.layers=[]; s.tz=[]; s.zb=np.full(s.W*s.H,-np.inf)
    def proj(s,p):
        p=np.asarray(p,float)-s.c
        return np.stack([p@s.r*s.sc,p@s.u*s.sc],-1),p@s.d*s.sc
    def surf(s,f,ur,vr,col,alpha=1.,lines=None,over=1.35,amb=.42,spec=.18,mask=None,colf=None,back=None,occl=True,maxn=3600):
        """f(u,v)->(x,y,z)。lines=(ulist,vlist,width_cm,color)。colf(u,v,x,y,z)->rgb"""
        u=np.linspace(*ur,60);v=np.linspace(*vr,60);U,V=np.meshgrid(u,v,indexing='ij')
        P=np.stack(np.broadcast_arrays(*f(U,V)),-1); q,_=s.proj(P); q=q*s.ppc
        lu=np.nanmax(np.nansum(np.linalg.norm(np.diff(q,axis=0),axis=-1),0)); lv=np.nanmax(np.nansum(np.linalg.norm(np.diff(q,axis=1),axis=-1),1))
        mu=np.nanmax(np.linalg.norm(np.diff(q,axis=0),axis=-1))*59; mv=np.nanmax(np.linalg.norm(np.diff(q,axis=1),axis=-1))*59
        nu=int(min(maxn,max(60,over*mu)));nv=int(min(maxn,max(60,over*mv)))
        L=[]
        chunks=np.array_split(np.arange(nu),max(1,nu*nv//1500000))
        uu=np.linspace(*ur,nu);vv=np.linspace(*vr,nv); du=(ur[1]-ur[0])*1e-4;dv=(vr[1]-vr[0])*1e-4
        pix=[];dep=[];cl=[]
        for ch in chunks:
            U,V=np.meshgrid(uu[ch],vv,indexing='ij')
            P=np.stack(np.broadcast_arrays(*f(U,V)),-1).astype(float)
            Pu=np.stack(np.broadcast_arrays(*f(U+du,V)),-1)-np.stack(np.broadcast_arrays(*f(U-du,V)),-1)
            Pv=np.stack(np.broadcast_arrays(*f(U,V+dv)),-1)-np.stack(np.broadcast_arrays(*f(U,V-dv)),-1)
            n=np.cross(Pu,Pv);nn=np.linalg.norm(n,axis=-1,keepdims=True);nn[nn==0]=1;n=n/nn
            fd=n@s.d; sg=np.where(fd<0,-1.,1.); n=n*sg[...,None]
            base=np.broadcast_to(rgb(col) if isinstance(col,str) else col,P.shape).copy()
            if back is not None: base[fd<0]=rgb(back)
            if colf is not None: base=colf(U,V,P[...,0],P[...,1],P[...,2])
            dif=np.clip(n@s.L,0,1); hv=(s.L+s.d);hv=hv/np.linalg.norm(hv); sp=np.clip(n@hv,0,1)**40
            C=base*(amb+(1-amb)*dif)[...,None]+spec*sp[...,None]
            if lines:
                ul,vl,wd,lc=lines; spd_u=np.linalg.norm(Pu,axis=-1)/(2*du)*s.sc; spd_v=np.linalg.norm(Pv,axis=-1)/(2*dv)*s.sc
                m=np.zeros(U.shape,bool)
                for a in ul: m|=np.abs(U-a)*spd_u<wd/2
                for a in vl: m|=np.abs(V-a)*spd_v<wd/2
                C[m]=rgb(lc)*.9+.1*C[m]
            ok=np.isfinite(P).all(-1)
            if mask is not None: ok&=mask(U,V,P[...,0],P[...,1],P[...,2])
            q,z=s.proj(P); x=((q[...,0]+s.w/2)*s.ppc);y=((s.h/2-q[...,1])*s.ppc); 
            x=np.where(ok,x,-9);y=np.where(ok,y,-9)
            x=x.astype(int);y=y.astype(int)
            ok&=(x>=0)&(x<s.W)&(y>=0)&(y<s.H)
            pix.append((y*s.W+x)[ok]);dep.append(z[ok].astype(np.float32));cl.append(np.clip(C[ok],0,1).astype(np.float32))
        pix=np.concatenate(pix);dep=np.concatenate(dep);cl=np.concatenate(cl)
        o=np.lexsort((-dep,pix));pix,dep,cl=pix[o],dep[o],cl[o]
        if len(pix)==0: return
        new=np.ones(len(pix),bool);same=pix[1:]==pix[:-1]
        new[1:]=~same|((dep[:-1]-dep[1:])>0.045)
        g=np.cumsum(new)-1;ng=g[-1]+1
        cnt=np.bincount(g);C=np.stack([np.bincount(g,cl[:,i]) for i in range(3)],-1)/cnt[:,None]
        first=np.flatnonzero(new);gp=pix[first];gd=dep[first]
        s.layers.append((gp,gd,C,np.full(ng,alpha)))
        if occl: np.maximum.at(s.zb,gp,gd)
    def tube(s,P,r,col,closed=False,alpha=1.,occl=False,nv=None,**k):
        """曲線 P (n,3) の管。r は図の単位"""
        P=np.asarray(P,float);n=len(P); t=np.linspace(0,1,n)
        if closed: P=np.vstack([P[:-1],P[:1]]) if np.allclose(P[0],P[-1]) else np.vstack([P,P[:1]]); t=np.linspace(0,1,len(P))
        T=np.gradient(P,axis=0)
        if closed: T[0]=T[-1]=P[1]-P[-2]
        T/=np.linalg.norm(T,axis=1,keepdims=True)
        N=np.cross(T,s.d+np.array([.013,.017,.011])); N/=np.linalg.norm(N,axis=1,keepdims=True);B=np.cross(T,N)
        def f(u,v):
            p=[np.interp(u,t,P[:,i]) for i in range(3)];nn=[np.interp(u,t,N[:,i]) for i in range(3)];b=[np.interp(u,t,B[:,i]) for i in range(3)]
            return tuple(p[i]+r*(np.cos(v)*nn[i]+np.sin(v)*b[i]) for i in range(3))
        L=np.linalg.norm(np.diff(s.proj(P)[0],axis=0),axis=1).sum()*s.ppc
        kw=dict(amb=.55,spec=.12);kw.update(k)
        # 長い管は点数を長さで決める
        s.surf(f,(0,1),(0,2*np.pi),col,alpha,occl=occl,maxn=int(max(3600,1.6*L)),**kw)
    def ball(s,p,r,col,occl=False,**k):
        s.surf(lambda u,v:(p[0]+r*np.sin(u)*np.cos(v),p[1]+r*np.sin(u)*np.sin(v),p[2]+r*np.cos(u)),(0,np.pi),(0,2*np.pi),col,occl=occl,**k)
    def image(s,fn,down=1):
        gp=np.concatenate([l[0] for l in s.layers]);gd=np.concatenate([l[1] for l in s.layers]);C=np.concatenate([l[2] for l in s.layers]);A=np.concatenate([l[3] for l in s.layers])
        o=np.lexsort((-gd,gp));gp,C,A=gp[o],C[o],A[o]
        st=np.flatnonzero(np.r_[True,gp[1:]!=gp[:-1]]);rk=np.arange(len(gp))-np.repeat(st,np.diff(np.r_[st,len(gp)]))
        img=np.zeros((s.W*s.H,3));T=np.ones(s.W*s.H)
        for k in range(rk.max()+1):
            m=rk==k;p=gp[m];img[p]+=(T[p]*A[m])[:,None]*C[m];T[p]*=1-A[m]
        al=1-T; cc=np.where(al[:,None]>0,img/np.maximum(al,1e-9)[:,None],1)
        out=np.concatenate([cc,al[:,None]],-1).reshape(s.H,s.W,4)
        im=Image.fromarray((np.clip(out,0,1)*255).round().astype('uint8'),'RGBA')
        # 縁をなめらかに（premultiplied で半分に縮めて戻さない）
        a=np.asarray(im).astype(float);a[...,:3]*=a[...,3:]/255
        w,h=s.W//2*2,s.H//2*2;a=a[:h,:w].reshape(h//2,2,w//2,2,4).mean((1,3))
        al=a[...,3:];a[...,:3]=np.where(al>0,a[...,:3]*255/np.maximum(al,1e-6),255)
        Image.fromarray(np.clip(a,0,255).round().astype('uint8'),'RGBA').save(fn,optimize=True)
    def vis(s,P,bias=.05):
        q,z=s.proj(P);x=((q[:,0]+s.w/2)*s.ppc).astype(int);y=((s.h/2-q[:,1])*s.ppc).astype(int)
        ok=(x>=0)&(x<s.W)&(y>=0)&(y<s.H);r=np.ones(len(P),bool)
        r[ok]=z[ok]>=s.zb[(y*s.W+x)[ok]]-bias;return r
    def curve(s,P,st='',hid='densely dashed,opacity=.45',bias=.05,tip=''):
        """見える所は実線、隠れる所は hid の線（hid=None なら描かない）"""
        P=np.asarray(P,float);q,_=s.proj(P);v=s.vis(P,bias)
        # 1〜2点だけの切り替わりをならす
        for k in (1,2):
            for i in range(k,len(v)-k):
                if v[i-k]==v[i+k]!=v[i]: v[i]=v[i-k]
        i=0
        while i<len(P)-1:
            j=i
            while j<len(P)-1 and v[j+1]==v[i]: j+=1
            e=min(j+1,len(P)-1); last=(e==len(P)-1)
            if v[i]: s.path(q[i:e+1],st+((','+tip) if (tip and last) else ''))
            elif hid is not None: s.path(q[i:e+1],st+','+hid+((','+tip) if (tip and last) else ''))
            i=max(e,i+1) if e>j else e
            if last: break
    def path(s,q,st=''):
        q=np.asarray(q);keep=[0]
        for i in range(1,len(q)):
            if np.linalg.norm(q[i]-q[keep[-1]])>0.035 or i==len(q)-1: keep.append(i)
        q=q[keep]
        s.tz.append(r'\draw[%s] '%st.strip(',')+'--'.join('(%.3f,%.3f)'%tuple(a) for a in q)+';')
    def label(s,p,txt,pos='',dx=0,dy=0,st=''):
        q,_=s.proj(np.asarray(p,float)); s.tz.append(r'\node[%s%s] at (%.3f,%.3f) {%s};'%(pos,(','+st) if st else '',q[0]+dx,q[1]+dy,txt))
    def dot(s,p,st='circle,fill=black,inner sep=1.3pt'):
        q,_=s.proj(np.asarray(p,float)); s.tz.append(r'\node[%s] at (%.3f,%.3f){};'%(st,q[0],q[1]))
    def raw(s,t): s.tz.append(t)
    def save(s,name,pre=()):
        s.image(name+'.png')
        open(name+'.tex','w').write('\\node[inner sep=0pt] at (0,0){\\includegraphics[width=%.3fcm]{fig/%s.png}};\n'%(s.w,name)+'\n'.join(list(pre)+s.tz)+'\n')
class Flat:
    """平面の図（TikZ だけ）"""
    def __init__(s,sc=1.): s.sc=sc;s.tz=[]
    def path(s,q,st='',cyc=False,eps=.02):
        q=np.asarray(q,float)*s.sc;keep=[0]
        for i in range(1,len(q)):
            if np.linalg.norm(q[i]-q[keep[-1]])>eps or i==len(q)-1: keep.append(i)
        s.tz.append(r'\draw[%s] '%st+'--'.join('(%.3f,%.3f)'%tuple(a) for a in q[keep])+('--cycle' if cyc else '')+';')
    def label(s,p,txt,st=''): s.tz.append(r'\node[%s] at (%.3f,%.3f) {%s};'%(st,p[0]*s.sc,p[1]*s.sc,txt))
    def dot(s,p,st='circle,fill=black,inner sep=1.2pt'): s.tz.append(r'\node[%s] at (%.3f,%.3f){};'%(st,p[0]*s.sc,p[1]*s.sc))
    def raw(s,t): s.tz.append(t)
    def save(s,name): open(name+'.tex','w').write('\n'.join(s.tz)+'\n')
def sphere(R=1.,c=(0,0,0)): return lambda u,v:(c[0]+R*np.sin(u)*np.cos(v),c[1]+R*np.sin(u)*np.sin(v),c[2]+R*np.cos(u))
