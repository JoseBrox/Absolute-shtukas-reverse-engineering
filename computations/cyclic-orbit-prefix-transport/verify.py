"""Exact cyclic incidence and section checks. Python 3 + SymPy.
The typed replay fixes integer counts generated from one finite tolerance;
the proof works for any of the actual admissible AP24c tolerances large
enough to reserve the chosen slots. No scalar sign grid for S1,S2,S3.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import ceil, comb
from sympy import ZZ, Matrix, diag
from sympy.matrices.normalforms import smith_normal_form

B={'1+':(1,2,0),'1-':(1,0,0),'2+':(1,1,1),'2-':(0,1,0),'3+':(1,0,3),'3-':(0,0,1)}
q=dict(zip(B,(2,7,7,2,2,7)))
def sm(A):
    S=smith_normal_form(A,domain=ZZ)
    return tuple(abs(S[i,i]) for i in range(min(A.shape)) if S[i,i]!=0)
ra=list(zip(B,map(Fraction,('2/3','1/3','3/4','1/4','5/6','1/6'))))
la=list(zip(range(1,5),map(Fraction,('5/6','1/6','1/3','2/3'))))
rho={(r,i):a*b/6 for (r,a),(i,b) in product(ra,la)}
assert sum(rho.values())==1 and min(rho.values())>0
R=[('1+','2+','3+'),('1-','2+','3+'),('1-','2-','3+'),('1-','2-','3-')]
Et=((1,)*4+(2,14),(1,)*4+(21,42),(1,)*4+(6,42),(1,)*4+(7,14))
Right=((1,)*6,(1,1,1,1,3,3),(1,1,1,1,3,3),(1,)*6)
wR=tuple(map(Fraction,('2/3','1/12','1/12','1/6')))
wL=tuple(map(Fraction,('2/3','1/6','1/6')))
C=(lambda qs:((1,0),(0,1),(1,1),(1,qs)))
ten=lambda x,y:tuple(a*b for a in x for b in y)
prime={2:Fraction(0),3:Fraction(0),7:Fraction(0)}
for j,rs in enumerate(R):
    A=Matrix([B[r] for r in rs]).T
    assert A.det()==(-1,3,3,1)[j]
    seq=[]
    for i,ls in enumerate(((1,4),(1,3),(2,3))):
        W=Matrix([ten(B[r],C(q[r])[k-1]) for r in rs for k in ls]).T
        ss=sm(W); assert ss==(Et[j] if i==0 else Right[j])
        for p in prime:
            prime[p]+=wR[j]*wL[i]*sum(d%p==0 for d in ss)
        seq.append(ss)
    print(rs,'det',A.det(),'actual three left-block Smith lists',seq)
assert prime=={2:Fraction(7,6),3:Fraction(1,3),7:Fraction(5,6)}
print('strict original normalized caps, already uncapped at positive depth:',{p:str(x) for p,x in prime.items()})

# For every original right triple the actual P1,R1,Q3 are pairwise
# disjoint by two-frame geometry; the following is exactly the rank
# excess blocking a pointwise classical simultaneous sign-atom model.
assert Fraction(2,3)+(1-Fraction(2,3))+(1-Fraction(5,6))==Fraction(7,6)

# Example type completion: both words use the same fixed global frequencies;
# all unchanged sites can choose their individual high cuts above a common
# bound, and the varying A/B sites use identical original S1 high cuts.
# This code need not evaluate Gaussian thresholds: the proof uses the bound
# D >= max_h(t_h)/(N+L), then takes high primitive inputs with both shifted
# scores >= D. The integer test is invariant in that high domain.
A=('1+',1); Bn=('1+',4)
N=48
eta=Fraction(1,4)  # finite bookkeeping check; not a claim about optimal tolerances
k=Counter({c:ceil(N*(d+eta)) for c,d in rho.items()})
L=sum(k.values())-N
for s in range(1,5):
    remain=k-Counter({A:2*s,Bn:s}); assert sum(remain.values())==N+L-3*s
    assert L>=2*s and k[A]>=2*s and k[Bn]>=s
    rest=list(remain.elements())
    eps=list(product((0,1),repeat=s))
    cols=[]
    for bits in eps:
        tail=list(a for e in bits for a in ((Bn,A) if e else (A,Bn)))
        word=[A]*s+rest[:N-s]+tail+rest[N-s:]
        assert Counter(word)==k
        assert word[:s]==[A]*s
        for j in range(s):word[j],word[N+2*j]=word[N+2*j],word[j]
        assert Counter(word)==k
        assert tuple(int(c==Bn) for c in word[:s])==bits
        # The e1 and e1+2e2 left vectors, after carrying the fixed
        # primitive b_{1+} and all unchanged primitive tensor factors.
        vec=(1,)
        for c in word[:s]:vec=ten(vec,(1,2*(c==Bn)))
        cols.append(vec)
    for j in range(s+1):
        chosen=[v for eps0,v in zip(eps,cols) if sum(eps0)<=j]
        M=Matrix(chosen).T
        SS=Counter(sm(M))
        assert SS==Counter({2**h:comb(s,h) for h in range(j+1)})
        for eps0,row in zip(eps,M.tolist()):
            if sum(eps0)>j: assert not any(row)
        assert len(chosen)==sum(comb(s,h) for h in range(j+1))
        # Verify the actual signed coordinate lift, not only its Smith list.
        for S in eps:
            if sum(S)>j:
                continue
            got=[0]*(2**s)
            for U,v in zip(eps,cols):
                if all(u<=z for u,z in zip(U,S)):
                    sign=(-1)**(sum(S)-sum(U))
                    for r,a in enumerate(v):
                        got[r]+=sign*a
            assert got==[2**sum(S) if T==S else 0 for T in eps]
    print('reserved prefix/tail pairs',s, 'same labelled prefixes before 1, image rank after',2**s,
          'ordinary cumulative Smith factors and signed lifts exact at all levels')
