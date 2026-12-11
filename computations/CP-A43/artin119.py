"""Evaluate Delta on the independent strict order-eight 119 factor.
Uses the actual A205 beta reduced to mod8 (projection formula), included
with factor16 in T/128; scalar primitive from 160^2-25585=15.
"""
from artin import *
# At precision128 trow = (e3^t rho-e3^t)/4, requiring true mod512 g.
def tr128(g):
 a=rho(g,512)[3]-np.eye(5,dtype=np.int64)[3];assert np.all(a%4==0);return a//4%128
# Verify the contraction mod8 for each of the 2048 marked mod16 matrices.
# t0=0, 2*t4=4 B, 4*t2=4 A.  These imply c/64 = B cup chi15 + A cup A.
for g in G:
 t=tr128(g)%8
 assert t[0]==0 and 2*t[4]%8==4*chiB(g) and 4*t[2]%8==4*chiA(g)
# 160^2-25585=15: norm sign h, d h=B cup chi15.
assert 160**2-25585==15

def mgen(p,s):
 B0=PLACES[p][1];B=mm(B0,(1,0,0,s),512)
 gs=[mm(mm(inv(B,512),g,512),B,512) for g in ((p,0,0,1),(1,2,0,1))]
 return [tuple((-a if g[3]%4==3 else a)%512 for a in g) for g in gs]
def mpow(g,e):
 if e<0:g=inv(g,512);e=-e
 a=(1,0,0,1)
 while e:
  if e&1:a=mm(a,g,512)
  g=mm(g,g,512);e//=2
 return a

def run119(p):
 Tm=Tame(p);L,v=kodd(Q(119,215),p,PLACES[p][0]);it=v*((p-1)//2)-L
 # beta reduction mod8:
 # m0*k8(-119) + 2 m0*k4(64715) + 2 m4*k4(540) + 4 m2*chi_lambda.
 # scalar root choices for first two m0 terms can be changed independently
 # without changing Artin evaluation, by the explicit contraction test.
 pars=[-119,64715,540,1290];bas=np.array([kodd(Q(a),p,PLACES[p][0]) for a in pars],dtype=np.int64).T
 stats=Counter();detail=[]
 for sw in (1,3):
  gs=mgen(p,sw);D=np.vstack([rho(g,128)-np.eye(5,dtype=np.int64) for g in gs]);chi=np.array([det(g,32) for g in gs]);g=mm(mpow(gs[0],v),mpow(gs[1],it),512);t=tr128(g);assert chiA(g)==0
  # Primitive ambiguity and ignored root offsets (m0 terms; twice m4 offset).
  a,err=solve(D.T,t,128);assert a is not None and np.array_equal(a@D%128,t)
  assert (16*t[0])%128==0 and (64*t[4])%128==0
  for ori in range(1,8,2):
   r,s,*_=Tm.leads(ori);roots=Tm.sqrtbasis(ori,r,s)
   # Fix the actual square-root sign of k4(540) to 6*sqrt15;
   # changing the sqrt15 sign changes h and primitive by the same 64 B(g).
   rt=Tm.sqrt_rat(540,roots);o4=Tm.offset(rt,540,2,ori)
   K=(ori*bas+(chi-1)[:,None]*np.array([0,0,o4,0]))%8
   X=np.array([[16*(a+2*b)%128,0,64*(d%2),0,32*c%128] for a,b,c,d in K],dtype=np.int64)
   vv,err=solve(D,X.ravel(),128);assert vv is not None,(p,sw,ori,err)
   assert np.array_equal(D@vv%128,X.ravel())
   # h(g) is the target-indexed norm-root sign; local sqrt25585=215*s.
   h=Tm.normsign(25585,15,160,1,1,roots,v,it)
   F=64*h # A(g)=0 at rec(mu)
   art=(F-int(t@vv))%128;stats[art]+=1;detail.append((sw,ori,o4,h,int(t@vv%128),art))
 assert (len(detail),set(stats))==(8,{{5:0,7:64,17:64,43:0}[p]})
 print('119 p',p,'cases',len(detail),'Artin',dict(stats),flush=True)
 for t in detail:print(' ',t)
 return set(stats)
if __name__=='__main__':
 sets=[run119(p) for p in (5,7,17,43)];s={sum(t)%128 for t in product(*sets)}
 assert s=={0}
 print('119 possible sums',s,'order-two sums',s&{0,64})
