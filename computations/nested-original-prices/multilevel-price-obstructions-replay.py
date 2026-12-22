"""Finite checks only for the three price levels on the AP26L native rare block."""
from collections import Counter
from itertools import product, combinations_with_replacement
from sympy import Matrix, ZZ, kronecker_product
from sympy.matrices.normalforms import smith_normal_form

def k(x,y): return kronecker_product(x,y)
I=Matrix.eye(5); u,x,y,w,z=(I[:,i] for i in range(5)); C=(w,z)
for d in (2,14):
    arms=((*C,u,x),(*C,u,y),(*C,u+d*y,x+y))
    same=Matrix.hstack(*(k(i,j) for B in arms for i,j in product(B,repeat=2)))
    full=Matrix.hstack(*(k(i,j) for B in arms for H in arms for i,j in product(B,H)))
    for mat,t in ((same,d),(full,1)):
        S=smith_normal_form(mat,domain=ZZ); assert sorted(abs(S[i,i]) for i in range(25))==[1]*24+[t]
    f1=k(x,y)+k(y,x); f2=k(x,y)
    assert f1==k(x+y,x+y)-k(x,x)-k(y,y)
    assert d*f2==k(x+y,u+d*y)-k(x,u)-k(y,u)-d*k(y,y)
    # The other 23 old axes, f1,f2 form a unimodular frame.
    axes=[k(I[:,i],I[:,j]) for i,j in product(range(5),repeat=2) if (i,j) not in ((1,2),(2,1))]
    assert abs(Matrix.hstack(*axes,f1,f2).det())==1
    # The one congruence is in f2 in this very frame, not just an abstract Smith equality.
    T=Matrix.hstack(*axes,f1,f2).inv()*same
    assert all(int(r)%d==0 for r in T[-1,:]); assert abs(S[24,24])==1
# All 3^7 independent choices of rare arm i and six designated names admit
# actual pads on eight free C positions. The two rare names must both be i.
labels=(-1,0,1); nh=Counter()
for i,t,r,s,v,j,w in product(labels,repeat=7):
    residual=-(i+t+r+s+v+j+w); pad=([1 if residual>0 else -1]*abs(residual)+[0]*(8-abs(residual)))
    assert len(pad)==8 and i+t+r+s+v+j+w+sum(pad)==0
    nh[2 if (t==r and s==v and j==w) else (1 if s==v and j==w else 0)]+=1
assert nh=={2:81,1:162,0:1944}
# Sparse arithmetic exact check: c=0 two middle and one expensive axis.
mods=(2,2,8); allvec=list(product(*[range(n) for n in mods])); mid=[v for v in allvec if v[2]%4==0]
def subgroup(vs): return frozenset(tuple(sum(c[j]*vs[j][i] for j in range(len(vs)))%mods[i] for i in range(3)) for c in product(range(8),repeat=len(vs)))
def gain(g,h): return len({tuple(x[i]%min(1<<h,mods[i]) for i in range(3)) for x in g}).bit_length()-1
options={subgroup([x]) for x in allvec}|{subgroup([x,y]) for x,y in combinations_with_replacement(mid,2)}
gains={(gain(g,1),gain(g,3)) for g in options}; frontier=sorted(v for v in gains if not any(w!=v and all(wi>=vi for wi,vi in zip(w,v)) for w in gains)); assert frontier==[(1,3),(2,2)]
multiplicity=Counter((int(a==0),int(b==0)+int(c==0)) for a,b,c in product(range(25),repeat=3))
assert multiplicity[(1,2)]==1 and multiplicity[(1,0)]==576
print('literal pairs: d=2,14; 2187 literal pads:',sorted(nh.items()),'; exact three-axis groups:',len(options),'frontier:',frontier,'; six multiplicities:',sorted(multiplicity.items()))
from fractions import Fraction
from math import comb
r=94
B=Fraction(sum(comb(r,j)*2**j*3**(r-j) for j in range(8)),5**r)
s_ratio=(1-B)*Fraction(24,25**4)
assert B<Fraction(1,10**12) and s_ratio-8*B>Fraction(6,100000)
print('n=100: bad proportion < 10^-12; gap in sum of depthwise gains > 6/100000 of ambient rank')
