"""Exact cyclotomic difference probes, monic lane masks, and residue minima."""
from itertools import combinations, product

basis=list(product(range(2), range(4)))
gates=list(product(combinations(range(3),2), combinations(range(5),2)))

def gate(u,v,b):
    (i,j),(k,l)=u,v
    return (int(b==(i,k))-int(b==(j,k))-int(b==(i,l))+int(b==(j,l)))

G=[[gate(aa,bb,b) for b in basis] for aa,bb in gates]
for i,(a,b) in enumerate(basis):
    for j,(c,d) in enumerate(basis):
        assert sum(row[i]*row[j] for row in G)==(3*int(a==c)-1)*(5*int(b==d)-1)
assert sum(row[0]==1 for row in G)==8
assert all(any(row[i]==1 and not row[0] and sum(map(abs,row))==1
               for row in G) for i in range(1,8))

from math import gcd
I=lambda k:[6**((k-j+6)//7) for j in range(7)]
J=lambda k:[gcd(2*a,b) for a,b in zip(I(2*k),I(k+7))]
assert I(4)==[6,6,6,6,1,1,1] and I(5)==[6,6,6,6,6,1,1]
assert J(4)==[36,12,12,12,6,6,6] and J(5)==[36,36,36,12,12,6,6]

for j,k,r in product(range(7),(4,5),range(6)):
    L,D=I(k)[j],J(k)[j]
    least=min(abs(t) for t in range(-36,37) if (t-6*r)%D==0)
    pred=(least**2+L**2*((least//L)%2))//2
    ex=min(a*a+b*b for a,b in product(range(-36,37,L),repeat=2)
           if (a+b-6*r)%D==0)
    assert pred==ex

def d6(x): return min(x%6,(-x)%6)
tab=[]
for m in (1,2,3):
    tab.append([min(m*d6(r-n)**2+(3-m)*(d6(r)**2+r%2)//2
                    for r in range(6)) for n in range(4)])
assert tab==[[0,1,3,5],[0,1,2,4],[0,0,0,0]]
print("64 cyclotomic Gram entries, seven monic lanes, 84 residue/split controls.")
