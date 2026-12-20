"""Finite Fano and exponential barrier checks for the AP-006.13a proof."""
from itertools import combinations
from fractions import Fraction as Q

def bits(x): return tuple((x >> i) & 1 for i in range(3))
def det(a,b,c):
    return sum(a[i]*(b[(i+1)%3]*c[(i+2)%3]-b[(i+2)%3]*c[(i+1)%3])
               for i in range(3))
independent=[(a,b,c) for a,b,c in combinations(range(1,8),3) if a^b^c]
assert len(independent)==28
assert all(det(*map(bits,t))!=0 for t in independent)
# Lift A_1,A_2,A_3,B_1,B_2,B_3,D to their binary coordinate columns.
a,b,c=1,2,4
relations=[(a,b^c,a^b^c),(b,a^c,a^b^c),(c,a^b,a^b^c),
           (b,c,b^c),(a,c,a^c),(a,b,a^b),(b^c,a^c,a^b)]
assert all(x^y^z==0 for x,y,z in relations)
assert [abs(det(*map(bits,t))) for t in relations]==[0,0,0,0,0,0,2]
eps,J,l=Q(1,100),Q(1,50),Q(1,10_000)
rhs=1/(1-3*l)-1+14*(1/(1-2*l)-1)*(1+J)+7/(1-l)*(eps+J)**2
assert rhs==Q(13127247319,1388055708325)
assert rhs<Q(1,100)<Q(88,100)*J
print("28 Fano controls, seven line determinants and exact moment barrier passed.")
