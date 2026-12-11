"""Necessary good-prime constraints on A234 actual character candidates.
Overapproximate frames and Kummer orientations, no assertion of sufficiency.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'CP-A41'))
from local_scalar import *
from small import proj
# Import definitions only (not the large finite verification loops).
# Reproduce A234's reference phase from its exact functions.
from scalar import p as good, i4, r as rg, s as sg, f0,f1,pt
p=good;s2=next(a for a in range(p) if a*a%p==2)
rowroots=[s2*f0(pt(2*j,1))*f1(pt(2*j,1))%p for j in (0,1)]
colroots=[s2*f0(pt(1,2*j))*i4*f1(pt(1,2*(1-j)))%p for j in (0,1)]
vs=[1,1]
if rowroots[0]*rowroots[1]%p!=colroots[0]*colroots[1]%p:colroots[1]=-colroots[1]%p;vs[1]=-1
assert rowroots[0]*rowroots[1]%p==colroots[0]*colroots[1]%p

def chiA(g):return g[2]//2%2
def chiB(g):return g[1]//2%2
def chiS(g):return (g[0]-1)//2%2
def chi2(g):return int(det(g,8) in (3,5))
def chiC(g):return chiA(g)^chiB(g)^chiS(g)
@lru_cache(None)
def rowcol8(g):
 a,b,c,d=g;A=chiA(g);B=chiB(g);q=pt(b+2*B*a,d+2*B*c)
 gu=(-1)**chi2(g)*s2*f0(q)*f1(q)%p
 q0=pt(a+2*A*b,c+2*A*d);q1=pt(a+2*(1-A)*b,c+2*(1-A)*d)
 gv=vs[A]*(-1)**(chi2(g)+chiS(g))*s2*f0(q0)*i4*f1(q1)%p
 rr=gu*pow(rowroots[0],-1,p)%p;ss=gv*pow(colroots[0],-1,p)%p
 assert rr in (1,p-1) and ss in (1,p-1)
 return int(rr==p-1),int(ss==p-1)
def alphabeta(g,X):
 A,B,C=chiA(g),chiB(g),chiC(g);Y,Z=proj(X);R=g[1]//2*pow(g[0],-1,8)%8;S=g[2]//2*pow(g[0],-1,8)%8
 assert (Y-S)%4==0
 K=(Y-S)//4%2;U=K^(S//2%2);V=R//2%2^Z
 RR,SS=rowcol8(tuple(x%8 for x in g));Ud=SS^(A*C);Vd=RR
 return U^Ud,V^Vd
from sympy import primerange,primitive_root

def leg(a,p):return int(pow(a%p,(p-1)//2,p)==p-1)
def trace(p):
 lam=96*pow(215,-1,p)%p
 return -sum((0 if z==0 else 1-2*leg(z,p)) for x in range(p) if True for z in [x*(x-1)*(x-lam)%p])
G=[g for g in product(range(16),repeat=4) if g[0]%2 and g[1]%2==g[2]%2==0 and g[3]%4==1]
params=[Q(2),Q(215,96),Q(119,215),Q(3),Q(5),Q(7)]

def constraints(p0):
 # Full mod-32 lifts of all mod-16 matrices satisfying trace, determinant,
 # and rational 2-torsion derivative. No extra geometric conjugacy assumed.
 t=trace(p0);a,b=leg(1290,p0),leg(25585,p0)
 gs=[g for g in G if det(g,16)==p0%16 and (g[0]+g[3]-t)%16==0 and chiA(g)==a and chiB(g)==b]
 gen=int(primitive_root(p0));logs={pow(gen,i,p0):i for i in range(p0-1)}
 base=np.array([logs[modfrac(x,p0)] for x in params],dtype=np.int64)
 out={2:set(),3:set()}
 for g in gs:
  # Include all possible lift directions needed by x. For actual g mod32,
  # Frobenius trace and determinant equal the computed integer values mod32.
  for v in product((0,16),repeat=4):
   gg=tuple(a+b for a,b in zip(g,v))
   if det(gg,32)!=p0%32 or (gg[0]+gg[3]-t)%32:continue
   e=np.array(eps6(gg));
   for ori in (1,3,5,7):
    # Frob has possible offsets; project k to mod8; actual all included.
    opts=[sorted({int((ori*k+(p0-1)*j)%8) for j in range(8) if (ori*k+(p0-1)*j-ef)%step==0}) for k,ef,step in zip(base,e,STEP)]
    if any(not l for l in opts):continue
    for k in product(*opts):
     for case in (2,3):
      out[case].add(alphabeta(gg,COC[case](gg,np.array(k))))
     if all(len(x)==4 for x in out.values()):return t,out
 return t,out
COC={c:make_coc(c) for c in (2,3)}
candidates={2:{(a*sg,b*sb) for a,b in [(51170,17),(357,42)] for sg,sb in product((-1,1),repeat=2)},3:{(a*sg,b*sb) for a,b in [(51170,42),(357,17)] for sg,sb in product((-1,1),repeat=2)}}
if __name__=='__main__':
 p0=41;t,allowed=constraints(p0);assert t==10
 assert allowed=={2:{(0,0),(1,1)},3:{(0,0),(1,1)}}
 actual={case:{v for v in candidates[case] if tuple(leg(x,p0) for x in v) in allowed[case]} for case in (2,3)}
 assert not actual[2] and actual[3]==candidates[3]
 print('p41 trace',t,'allowed',allowed,'case2 eliminated, case3 survives',sorted(actual[3]))
