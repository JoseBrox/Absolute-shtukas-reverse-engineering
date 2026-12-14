# exact finite Miller Weil pairing and numerical real-basis test (latter diagnostic initially)
from phase import *
def ffline(P,Q,R):
 if P is None or Q is None:return 1
 x,y=P;u,v=Q;X,Y=R
 if x==u and plus(y,v)==0:return sub(X,x)
 slope=div(plus(sub(prod(3,x,x),prod(2,plus(1,lam),x)),lam),prod(2,y)) if P==Q else div(sub(v,y),sub(u,x))
 Z=add(P,Q);assert Z is not None
 return div(sub(sub(Y,y),mul(slope,sub(X,x))),sub(X,Z[0]))
def ffmill(P,R):
 f=1;Q=P
 for _ in range(3):f=prod(f,f,ffline(Q,Q,R));Q=add(Q,Q)
 assert Q is None;return f
A=dbl(A16);B=dbl(B16)
for xx in range(p0):
 y2=prod(xx,sub(xx,1),sub(xx,lam));yy=next((x for x in range(p0) if sq(x)==y2),None)
 if yy is None:continue
 S=(xx,yy);Sneg=(xx,neg(yy));
 try:
  e=div(prod(ffmill(A,add(B,S)),ffmill(B,Sneg)),prod(ffmill(A,S),ffmill(B,add(A,Sneg))))
 except (AssertionError,TypeError):continue
 if e in logs8:print('finite pairing',e,'exponent',logs8[e],'S',S);break
