# Legendre の族の周期と Picard-Fuchs 方程式、z=0 の指数とモノドロミー
import mpmath as mp
I=lambda l: mp.quad(lambda t: 1/mp.sqrt(t*(1-t)*(1-l*t)),[0,0.5,1])
for l in [0.3,0.2+0.1j]:
    v=l*(1-l)*mp.diff(I,l,2)+(1-2*l)*mp.diff(I,l,1)-I(l)/4; print(abs(v)<1e-8, mp.nstr(I(l)/(mp.pi*mp.hyp2f1(.5,.5,1,l)),8))
