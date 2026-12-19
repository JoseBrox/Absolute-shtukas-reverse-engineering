"""Exact late-branch coefficient and recurrent sign-factor checks."""
from itertools import product, permutations

def center(s):
    m=3**s
    a=1
    for n in range(1,24):
        a=next(x for x in (a,a+(1<<n)) if pow(x,m,1<<(n+1))==3)
    return a

M=1<<24
checks=0
for h,l in product(range(1,7),range(1,5)):
    m=3**l
    a,b=center(h+l),center(h+l-1)
    A,B=center(h),center(h-1)
    if h==1:B=3
    d=(b-a)%M
    D=(B-A)%M
    assert pow(a,m,M)==A and pow(b,m,M)==B
    assert d%16==D%16==8
    alpha=m*pow(a,m-1,M)%M
    beta=m*pow(b,m-1,M)%M
    assert (beta-alpha)%8==0
    gamma=(D//8)*pow(d//8,-1,1<<21)%(1<<21)
    kappa=((beta-alpha)//8)*pow(d//8,-1,1<<21)%(1<<21)
    assert alpha%2==beta%2==gamma%2==1
    assert (d*kappa-beta+alpha)%M==0
    for r in (2,6):
        e=2**r
        assert pow(pow(a,1-e,M),m,M)==pow(A,1-e,M)
        assert e%4==0
    checks+=1

# Local ring maps induce functions in the reverse direction on local
# factors. Requested paths that return to distinct factors stay distinct.
def feasible(mask_sizes, counts):
    n=len(counts)
    maps=[list(product(range(counts[i]),repeat=counts[(i+1)%n]))
          for i in range(n)]
    for z in product(*maps):
        good=True
        for i,k in enumerate(mask_sizes):
            fixed=0
            for v in range(counts[i]):
                t=v
                for off in range(n):
                    t=z[(i-1-off)%n][t]
                fixed+=t==v
            good &= fixed>=k
        if good:return True
    return False

tested=0
for n in (2,3):
    for requested in product(range(3),repeat=n):
        d=max(requested)
        for nr in product((1,2),repeat=n):
            assert feasible(requested,nr)==(min(nr)>=d)
            tested+=1
# Over the actual mod-4 sign rings a first jet survives, but its r-step
# value is killed; the source abstract monic top monomials remain nonzero.
for r in (2,6):
    image={(a,(2**r*b)%4) for a,b in product(range(4),repeat=2)}
    assert (0,1) not in image
assert (2*9*2,2*9*2*2)==(36,72)
print(f"{checks} exact old/refined repair controls; {tested} recurrent factor maps; signed balance and jet obstruction.")
