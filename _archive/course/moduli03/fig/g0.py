from common3 import *
def cover():
    f=Flat(1.);img(f,-3.3,0,'pillow.png',6.0);img(f,3.2,0,'lat5.png',5.6)
    t=open('lat5.tx').read() if 0 else ''
    f.save('cover')
def roadmap():
    f=Flat(1.);f.raw(r'\pgfsetxvec{\pgfpoint{.9cm}{0cm}}')
    N=[('cv0',0,0,1.5,'§1','接続の全体'),('lv0',3.9,0,2.2,'§2','曲率で切る'),('pillow',7.8,1.55,1.75,'§3','行列の組'),('lat3',11.7,1.55,1.7,'§4','ねじりと体積'),('nssph',7.8,-1.55,1.5,'§5','正則束'),('spectral',11.7,-1.55,1.95,'§6','Higgs 束'),('rst',15.4,0,1.9,'§7','Poisson 曲面')]
    for n,x,y,w,a,t in N:
        f.raw(r'\node[draw=black!35,rounded corners=4pt,fill=white,minimum width=2.62cm,minimum height=2.45cm] (%s) at (%.2f,%.2f){};\node[inner sep=0] at (%.2f,%.2f){\includegraphics[width=%.2fcm,height=1.65cm,keepaspectratio]{fig/%s.png}};\node[kp] at (%.2f,%.2f){\textbf{%s} %s};'%(n,x,y,x,y+.25,w,n,x,y-.95,a,t))
    for a,b in (('cv0','lv0'),('lv0','pillow'),('lv0','nssph'),('pillow','lat3'),('nssph','spectral'),('pillow','nssph'),('lat3','rst'),('spectral','rst')): f.raw(r'\draw[%s,black!60] (%s)--(%s);'%('<->' if (a,b)==('pillow','nssph') else 'ar',a,b))
    f.save('roadmap')
if __name__=='__main__': run(globals())
