# Verify the two rational character corrections and remaining Artin words.
from locallead3 import Tame,F,vp
S=(2,3,5,7,17,43,0)
def hil(a,b,p):
 if not p:return int(a<0 and b<0)
 v,u=vp(a,p);w,t=vp(b,p)
 if p==2:
  x=u.numerator*pow(u.denominator,-1,8)%8;y=t.numerator*pow(t.denominator,-1,8)%8
  return ((x-1)*(y-1)//4+v*(y*y-1)//8+w*(x*x-1)//8)%2
 x=u.numerator*pow(u.denominator,-1,p)%p;y=t.numerator*pow(t.denominator,-1,p)%p
 return (v*w*((p-1)//2)+w*int(pow(x,(p-1)//2,p)==p-1)+v*int(pow(y,(p-1)//2,p)==p-1))%2
for label,A,C,expected in [(7,43,1,[1,0,0,0,0,1,0]),(15,7,2,[1,0,1,1,0,0,0])]:
 ans=[(hil(A,2,p)^hil(C,F(96,215),p)) if p in (5,17) else hil(A,-1,p) for p in S]
 assert ans==expected;print('label',label,'A,C',A,C,'bits',ans)
for p in (5,7,17,43):
 t=Tame(p);v,l=t.rational(F(119,215));l=int(l//(p+1));print('Artin word',p,int(v),int(v)*(p-1)//2-l)
