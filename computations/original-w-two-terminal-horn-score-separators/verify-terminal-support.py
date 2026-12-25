from fractions import Fraction as Q
from itertools import product,combinations

def proj_b(v):return (*v[:4],0,0)
def u1(x):return (x,0,2*x,-x,0,0)
def u2(y):return (0,y,3*y,y,0,y)
def plus(x,y):return tuple(a+b for a,b in zip(x,y))
def graph(x,y):return plus(u1(x),u2(y))
def chi_b(v):return graph(v[0],v[1])
def rho_c(v):return plus(v,tuple(-a for a in u2(v[5])))
def th(v):return proj_b(rho_c(chi_b(v)))
def mod(v,r):return tuple(x%r for x in v)
splitcases=0
for r in (2,3,4,5,7,9,27):
    for x,y,a,b,c,d in product(range(min(r,3)),repeat=6):
        w=proj_b(graph(x,y))
        z=plus(w,(0,0,a,b,c,d))
        assert mod(chi_b(w),r)==mod(graph(x,y),r)
        assert mod(th(z),r)==mod(proj_b(u1(x)),r)
        assert mod(th(th(z)),r)==mod(th(z),r)
        assert mod(chi_b(plus(proj_b(z),(0,0,0,0,0,0))),r)==mod(graph(x,y),r)
        splitcases+=1

maskcases=0
for m in range(1,6):
    n=m+1
    J=[(Q(3*i,3*n),Q(3*i+2,3*n)) for i in range(n)]
    endpoints=[0,1]+[z for a,b in J for z in (a,(a+b)/2,b)]
    for cut in combinations(endpoints,m):
        untouched=[(a,b) for a,b in J if not any(a<c<b for c in cut)]
        assert untouched
        a,b=untouched[0]
        for q in (0,1,2,3,4,8):
            assert q%3 or (1-q)%3
            # One selected score cell reads a full first digit from both synthetic horns.
            for h in (1,2,3):
                r=3**h
                em={3*(1-q)*x%r for x in range(r)}
                ep={3*q*y%r for y in range(r)}
                assert max(len(em),len(ep))==3**(h-1)
            maskcases+=1

# Pure logic check: both coordinate reads can be nonzero while images are disjoint.
# This is a finite split example, NOT a W common-image or a W splitting claim.
for h in range(1,5):
    r=3**h
    am={mod((3*x,3*x),r) for x in range(r)}
    ap={mod((3*y,6*y),r) for y in range(r)}
    assert am&ap=={(0,0)}
    for x,y in am|ap:
        s=(2*x-y)%r
        q=(s,s)
        assert q==((x,y) if (x,y) in am else (0,0))
    assert {x for x,y in am}=={x for x,y in ap}
    assert {y for x,y in am}=={y for x,y in ap}
geometry=0
for So in (Q(1,10),Q(1,500),Q(1,1200)):
    r=So/4
    for theta in (-r/256,Q(0),r/256):
        hh=( -r/2-theta, r/2+theta)
        tl=(-7*r/8+theta,-r/2-theta)
        tr=(r/2+theta,7*r/8-theta)
        a,b=(-r/4,r/4)
        l1,l2=(-3*r/4,-5*r/8)
        u1_,u2_=(5*r/8,3*r/4)
        assert hh[0]<a<b<hh[1] and tl[0]<l1<l2<tl[1] and tr[0]<u1_<u2_<tr[1]
        assert tl[1]<0<tr[0]
        assert (r/2+theta)<Q(5,2)*So+l1 # strong earlier / terminal separation margin fixture
        geometry+=1
print(f'{splitcases} exact native-type split graph and transported support projector controls.')
print(f'{maskcases} finite-cut mask and paid-layer readout controls; 4 disjoint-image algebra guards.')
print(f'{geometry} rational retained-head and two-horn margin controls; no native common class inferred.')
