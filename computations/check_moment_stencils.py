"""Exact residue-character and divided-moment tests for finite mirror stencils."""
from math import comb
from random import Random
import sympy as S


def valuation(n,p):
    if n==0:return float('inf')
    e=0
    while n%p==0:n//=p;e+=1
    return e


def moments(weights,p):
    # The first |support| moments per class detect all nonzero weights.
    groups={a:[(j,w) for j,w in weights.items() if j%p==a and w] for a in range(p)}
    data={a:[sum(w*(j-a)**n for j,w in g) for n in range(len(g))] for a,g in groups.items() if g}
    # Higher moments can never have valuation below their order (integer weights).
    e0=min(valuation(v,p) for seq in data.values() for v in seq)
    allm={a:[sum(w*(j-a)**n for j,w in g) for n in range(e0+1)] for a,g in groups.items() if g}
    e=min(valuation(v,p) for seq in allm.values() for v in seq)
    return e,allm


def check():
    s=S.symbols('s'); chars=0
    for p in (5,7,11,13,17,19,23,29,31):
        m=(p-1)//2; half=pow(2,-1,p)
        H=S.Poly(sum(comb(m,i)**2*s**i for i in range(m+1)),s,modulus=p)
        assert S.gcd(H,H.diff()).degree()==0 and H.eval(0)!=0 and H.eval(1)!=0
        # Character classes modulo mth powers: cancel all multiplicities divisible by m.
        ps=[]
        for a in range(p):
            P=S.Poly(sum(comb(m,i)**2*(s*(1-a*half*s))**i*(1-half*s)**(m-i) for i in range(m+1)),s,modulus=p)
            fs={str(f.monic().as_expr()):e%m for f,e in S.factor_list(P)[1] if e%m}
            assert fs
            ps.append(fs)
        for a in range(p):
            for b in range(a):
                assert ps[a]!=ps[b], (p,a,b)
                chars+=1
    print(chars,'pairwise distinct Hasse character classes')
    rng=Random(2026);count=0
    for p in (5,7,11):
        # Includes stencil orders beyond p^2, plus arbitrary signed weights.
        weights=[{j:(-1)**(r-j)*comb(r,j) for j in range(r+1)} for r in (1,p-1,p,p+1,p*p-p,p*p,p*p+1,2*p*p+3)]
        for _ in range(10):
            labels=rng.sample(range(3*p*p),10)
            weights.append({j:rng.randint(-100,100) for j in labels})
        for w in weights:
            if not any(w.values()):continue
            e,mm=moments(w,p); mod=p**(e+1)
            assert any(v%(p**(e+1)) for seq in mm.values() for v in seq)
            for l in range(0,2*p+5):
                a=sum(v*pow(j,l,mod) for j,v in w.items())%mod
                b=sum(comb(l,n)*pow(j,l-n,mod)*v for j,seq in mm.items() for n,v in enumerate(seq) if n<=l)%mod
                assert a==b
                assert a%p**e==0
                count+=1
    print(count,'exact divided-moment polynomial identities')


if __name__=='__main__':check()
