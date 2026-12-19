"""Finite exact controls for the three scoped CP384 comparisons."""
from fractions import Fraction as Q
from itertools import product, permutations, combinations

# The signed-defect repair average on the full mixed probe grid.
for k in product(range(3),repeat=5):
    E0=sum((k[i]-k[j])**2 for i,j in combinations(range(5),2))
    E=[]
    for a,b,c in permutations(range(3)):
        def col(m):
            vals=[m,0,0]
            vals[a]-=int(m>=1)
            vals[b]-=int(m>=2)
            return vals
        P=list(map(col,k))
        assert all(sum(x)==0 for x in P)
        E.append(sum(sum((a-b)**2 for a,b in zip(P[i],P[j]))
                     for i,j in combinations(range(5),2)))
    n=[k.count(i) for i in range(3)]
    d=Q(n[1]*(n[0]+n[2])-2*n[0]*n[2],3)
    assert Q(sum(E),6)-E0==d<=2

def d6(x): return min(x%6,(-x)%6)
for t in (Q(5,3),Q(17,10)):
    for pair,want in [((-1,-1),0),((0,1),0),((-1,0),0),((1,1),0),
                      ((-1,-2),-1),((1,0),0),((-2,-2),-1),((0,0),0)]:
        costs=[sum(t*d6(r-a)**2 for a in pair)+(t+3)*d6(r)**2
               for r in range(-2,4)]
        assert costs.index(min(costs))-2==want and costs.count(min(costs))==1

# Whole-glued triadic diagonals and literal masks.
words=dict(zip("abcdef",(3,5,6,9,10,12)))
def cut(*constraints):
    return {s for s,w in words.items() if all((w>>(3-i))&1==b for i,b in constraints)}
assert cut((0,1),(3,1))=={"d"}
assert cut((0,1),(2,1))=={"e"}
assert cut((0,1),(1,0))=={"d","e"}
for h in range(1,11):
    embedded={21+3*j+7*i for i,j in product(range(h),range(7))
              if 7*(h-1)<=21+3*j+7*i<7*h}
    image={7*(h-1)+3*j for j in range(7) if 7*(h-1)+3*j<7*h and h>=4}
    assert image<=embedded
    assert len(embedded)==({4:3,5:5}.get(h,7 if h>=6 else 0))
    assert len(image)==(3 if h>=4 else 0)
for p,h in product((2,3),range(1,5)):
    n=p**h
    for s,t in product(range(n),repeat=2):
        u=(4*pow(5,-1,n)*(s+t))%n
        assert (5*u-4*s-4*t)%n==0
        if s==t:
            assert (2*u-8*pow(5,-1,n)*2*s)%n==0

# Cumulative minor orders and the moving two-wall controls.
for m,alpha,beta,rho in product(map(Q,range(8)),range(1,3),range(3,5),
                              (Q(0),Q(1,2),Q(1))):
    if rho>=beta-alpha:
        continue
    B1=min(m,Q(alpha))
    B2=min(m+rho+alpha,m+beta,alpha+beta)
    assert B2==alpha+min(m+rho,beta)
    assert (B1,B2-B1)==((m,alpha+rho) if m<=alpha else
                       (alpha,m+rho) if m<=beta-rho else (alpha,beta))

for n in range(1,13):
    K=sum(i.bit_count()<=n//5 for i in range(2**n))
    assert 0<K<2**n
print("CP384 exact coupled shifts, finite joint masks, and Gauss cut controls passed.")
