
#!/usr/bin/env python3
"""Exact finite controls for Beal slot partition compression.

Checks ordered scalar product valuations against the pair formula, the
actual piecewise profiles, and the explicit tail bound. The general
non-scalar comparison is proved in the note, not assumed by simulation.
"""
from fractions import Fraction as F
from itertools import product

def partitions(n, seq=(0,)):
    if len(seq)==n:
        yield seq
    else:
        for j in range(max(seq)+2):
            yield from partitions(n,seq+(j,))

def interleavings(left, acc=()):
    if not any(left):
        yield acc
    else:
        for i,r in enumerate(left):
            if r:
                rem=list(left)
                rem[i]-=1
                yield from interleavings(rem,acc+(i,))

def base_value(p,i,j):
    assert i!=j
    return min(F(1),F(p)**(j-i))

def ordered(p,slots,part,word):
    seen=[0]*len(slots)
    total=F(0)
    for j in word:
        s=slots[j]
        # Product of the outside previous-slot factors at the current receiver.
        extra=sum(n*base_value(p,k,s) for i,(k,n) in enumerate(zip(slots,seen))
                  if part[i]!=part[j])
        total+=F(p)**(-s)*extra
        seen[j]+=1
    return total

def pair(p,slots,orders,parts):
    return sum(F(orders[i]*orders[j],p**slots[j])
               for i,j in product(range(len(slots)),repeat=2)
               if i<j and parts[i]!=parts[j])

def check_interleavings():
    count=0
    for slots in ((0,1),(0,1,2),(0,2,5),(0,1,2,3)):
        for p,rs in product((2,3,5),product((1,2),repeat=len(slots))):
            for pa in partitions(len(slots)):
                want=pair(p,slots,rs,pa)
                for w in interleavings(rs):
                    assert ordered(p,slots,pa,w)==want
                    count+=1
    return count

def frequencies(profile,p,split_all):
    def order_at(z):
        return next((r for lo,hi,r in profile if lo<=z<hi),0)
    kmax=4
    endpoints=sorted({F(1),F(p)}|{F(x,p**k) for lo,hi,_ in profile
                                     for x in (lo,hi) for k in range(kmax)
                                     if 1<F(x,p**k)<p})
    mass=F(0)
    for u,v in zip(endpoints,endpoints[1:]):
        sample=(u+v)/2
        rs=[order_at(sample*p**k) for k in range(kmax)]
        part=tuple(range(kmax)) if split_all else (0,0,1,2)
        mass+=(1/u-1/v)*pair(p,tuple(range(kmax)),rs,part)
    return mass

def check_profiles():
    d=((1,2,2),(2,5,1))
    x=((1,4,2),)
    assert frequencies(d,2,False)==F(3,20)
    assert frequencies(d,2,True)==F(13,20)
    assert frequencies(d,3,True)==F(4,15)
    assert frequencies(x,2,True)==1
    assert frequencies(x,3,True)==F(1,3)
    for p in (5,7,11):
        assert frequencies(d,p,True)==frequencies(x,p,True)==0

def check_tails():
    n=0
    for p,m,N in product((2,3,5,7),range(2,9),range(3,18)):
        if m>N:
            continue
        part=tuple(0 if i<m else i-m+1 for i in range(N))
        for orders in ((2,)*N,tuple(1+i%2 for i in range(N))):
            gap=pair(p,tuple(range(N)),orders,part)
            limit=4*F(1,p**m)*(F(m,1-F(1,p))+
                                 F(1,p)/(1-F(1,p))**2)
            assert gap<=limit<=8*(m+1)*F(1,p**m)
            n+=1
    return n

if __name__=="__main__":
    print("scalar interleaving exact comparisons:",check_interleavings())
    check_profiles()
    print("actual Beal profiles passed; finite cutoff comparisons:",check_tails())
