from random import Random
from fractions import Fraction as Q
from math import floor
from sympy import Matrix, eye, ZZ
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from sympy.polys.matrices import DomainMatrix
from sympy import GF
rng=Random(341901)
n=4; E=eye(n); frames=[]
for tries in range(50000):
    B=Matrix(n,n,[rng.choice((-1,0,1)) for _ in range(n*n)])
    if any(abs(B[:j,:j].det())!=1 or abs(B[n-j:,:j].det())!=1 for j in range(1,n+1)):continue
    frames.append(B)
    if len(frames)==52: break
assert len(frames)==52, (len(frames), tries)
A=Q(1); V=Q(1,2)
shapes=([(Q(1,13),Q(1,65)),(Q(2,225),Q(5,227)),(Q(5,72),-Q(1,105)),(Q(4,225),Q(1,204)),(-Q(1,80),-Q(1,93))])
def rank(B):
    if not B: return 0
    return DomainMatrix.from_Matrix(Matrix.hstack(*B)).convert_to(GF(3)).rank()
phases=0; pos=0
for B in frames:
    for (x,y) in shapes:
        # Positive right coordinates may fall on either side of the upper and central marks.
        levels=(A+y,V-x,-V+x,-A-y)
        F=(E,E[:,::-1],B,E)
        for T in (Q(2),Q(23,5),Q(37,3)):
            heights=[T*(s+t) for t in (A,-A,-V,V) for s in levels]
            mesh=sorted({Q(0),Q(1),*((-h)%1 for h in heights)})
            for lo,hi in zip(mesh,mesh[1:]):
                z=(lo+hi)/2
                h=[floor(x+z) for x in heights]
                def H(q):
                    cols=[]
                    for i,(l,r) in enumerate(((1,0),(0,1),(1,1),(1,q))):
                        for j in range(n):
                            c=F[i][:,j]*3**(max(h)-h[i*n+j])
                            cols.append(Matrix.vstack(l*c,r*c))
                    return hermite_normal_form(Matrix.hstack(*cols))
                unit=H(1); paid=H(3); incl=unit.inv()*paid
                assert all(x.q==1 for x in incl)
                D=smith_normal_form(incl,domain=ZZ)
                diagonal=[abs(D[i,i]) for i in range(2*n)]
                assert all(x in (1,3) for x in diagonal),diagonal
                a=z/T; b=(1-z)/T
                C1=[E[:,i] for i,s in enumerate(levels) if s>=-(V-b)]
                R=[B[:,i] for i,s in enumerate(levels) if s>=V-a]
                U=[E[:,i] for i,s in enumerate(levels) if -(A+a)<=s<=-(A-a)]
                deg=sum(s>=-(V-min(a,b)) for s in levels)
                g=rank(R+C1+U)-rank(R+C1)
                assert diagonal.count(3)==deg-g,(x,y,T,z,diagonal,deg,g)
                phases+=1;pos+=g>0
print(f'{phases} phase checks, {pos} positive cross terms; all relative Smith factors precisely 1 or 3 (52 independently generated opposite integral flags)')
