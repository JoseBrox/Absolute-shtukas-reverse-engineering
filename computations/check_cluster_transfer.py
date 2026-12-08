"""Exact combinatorial checks of the marked-cluster transfer."""
from fractions import Fraction as Q
from math import comb

def partitions(n, top=None):
    if n==0:
        yield ()
    else:
        if top is None: top=n
        for k in range(min(n,top),0,-1):
            for t in partitions(n-k,k):yield (k,)+t

if __name__=='__main__':
    cases=0
    for m in range(3,41):
        for parts in partitions(m):
            if len(parts)<2:continue
            p2=Q(sum(comb(j,2) for j in parts),comb(m,2))
            p3=Q(sum(comb(j,3) for j in parts),comb(m,3))
            s=max(parts)
            if s>=2:
                assert p3<=Q(s-2,m-2)*p2
                assert p2<=Q(m-2,m-s)*(p2-p3)
            else:assert p2==p3==0
            cases+=1
    print(f'{cases} exact proper-cluster partition inequalities.')
