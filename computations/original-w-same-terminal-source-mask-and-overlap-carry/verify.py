from fractions import Fraction as Q
from itertools import product
from math import gcd

def span(m,cols):
    S={(0,0)}
    for a,b in cols:
        S={((u+k*a)%m,(v+k*b)%m) for u,v in S for k in range(m)}
    return S

# Cyclic depths and unsaturated images. Prefix increments are recorded
# as their cardinality ratios, so no numerical logarithms enter.
n1=n2=n3=0
for m in (2,3,4,8,9):
    scalars=tuple(range(m))
    for s in range(13):
        cols=tuple(((i*i+s*(i+1))%m,(s*s+i*(s+2))%m) for i in range(4))
        pref=[len(span(m,cols[:i])) for i in range(5)]
        assert all(pref[i+1]%pref[i]==0 and pref[i+1]//pref[i]<=m for i in range(4))
        d=[pref[i+1]//pref[i] for i in range(4)]
        assert d[0]*d[1]*d[2]*d[3]==pref[-1]
        h=tuple((s+i*i)%m for i in range(4))
        # One-dimensional actual overlap image.
        overlap=m//gcd(m,*h)
        for mask in range(16):
            B=tuple(i for i in range(4) if (mask>>i)&1)
            M=span(m,tuple(cols[i] for i in B))
            mass=1
            for i in B: mass*=d[i]
            assert len(M)>=mass
            n1+=1
            # Only selected coordinates are visible under G. The deleted
            # coordinates permit exactly their subgroup of overlap values.
            deleted=gcd(m,*(h[i] for i in range(4) if i not in B))
            MK={value for value in product(scalars, repeat=len(B))
                if sum(h[i]*k for i,k in zip(B,value))%deleted==0}
            image={tuple(sum(cols[i][c]*k for i,k in zip(B,value))%m for c in (0,1))
                   for value in MK}
            assert len(M)%len(image)==0 and len(M)<=overlap*len(image)
            n2+=1
            if m in (3,9,27) and len(M)>1:
                PM={tuple(3*a for a in v) for v in M}
                assert len(PM)==len(M)
                assert {tuple(a%3 for a in v) for v in M}==span(3,tuple(cols[i] for i in B))
                n3+=1

geometry=0
for d in (Q(1,65),Q(1,100),Q(1,257),Q(1,480)):
    for theta in (-d/129,-d/200,Q(0),d/200,d/129):
        a=(-5,1,-1-d,5)
        t=(0,)*4
        tau=-1+theta
        def head(i,k): return min(a[i],a[k])-tau,max(a[i],a[k])+tau
        def tail(i,k): return max(t[i],t[k])+tau,min(t[i],t[k])-tau
        L,O,R=(head(i,k) for i,k in ((0,1),(1,2),(2,3)))
        assert (max(L[0],R[0]),min(L[1],R[1]))==O and O[0]<O[1]
        assert -2*d<O[0]<O[1]<2*d
        assert L[0]<-2-Q(1,16)<-2+Q(1,16)<O[0]
        assert O[1]<2-Q(1,16)<2+Q(1,16)<R[1]
        assert all(tail(i,k)==(tau,-tau) for i in range(4) for k in range(i+1,4))
        assert tau<-Q(1,64)<Q(1,64)<-tau
        assert Q(5,3)<Q(17,30)*3
        geometry+=1
widths=0
for gap in (Q(1,100),Q(1,7),Q(3,16),Q(9,10)):
    for old in (4,Q(7,1),Q(13,1)):
        lam=gap/old
        for frac in (Q(-1,2),Q(0),Q(1,2)):
            for edge in (-1,1):
                iota,jwid,zeta=Q(1,32),Q(1,8),Q(1,64)
                discrepancy=frac*zeta-edge*iota/(2*lam)
                assert abs(discrepancy)+zeta/2<jwid/(2*lam)
                assert iota+2*lam*zeta<jwid
                widths+=1
print("prefix mass vs selected image: %d exact cyclic masks"%n1)
print("actual kernel image capacity: %d; injective paid ambient layer: %d"%(n2,n3))
print("same-T proper/proper and source-read width controls: %d + %d"%(geometry,widths))
print("finite controls are not native W transition values")
