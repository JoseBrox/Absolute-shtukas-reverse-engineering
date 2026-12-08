"""Symbolic relative multiplication on the normalized genus-two double cover.
Requires SymPy. All coefficient operations in Q[u1,...,u5].
"""
from itertools import combinations_with_replacement
from sympy.polys.rings import ring
from sympy.polys.domains import QQ

R,*u=ring('u1,u2,u3,u4,u5',QQ)
Z=R.zero; O=R.one
F=[O]+u

def mul(a,b):
    z=[Z]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:z[i+j]+=x*y
    return z

def add(a,b):return [(a[i] if i<len(a) else Z)+(b[i] if i<len(b) else Z) for i in range(max(len(a),len(b)))]
def scale(a,c):return [c*x for x in a]
def sub(a,b):return add(a,scale(b,-O))
def shift(a,j):return [Z]*j+a
def product(A,B):
    a,b=A;c,d=B
    return add(mul(a,c),mul(mul(b,d),F)),add(mul(a,d),mul(b,c))

def sqrt_series(n):
    a=[O]
    for k in range(1,n):a.append(((F[k] if k<len(F) else Z)-sum((a[i]*a[k-i] for i in range(1,k)),Z))/2)
    return a
Y=sqrt_series(10)
A=[(shift([O],j+3),[Z]) for j in range(4)]+[([Z],shift([O],3))]
for j in range(1,4):A.append((shift(scale(Y[:j],O/2),3-j),shift([O/2],3-j)))

def fixed_length_sum(a,b,n):
    x=add(a,b);return (x+[Z]*n)[:n]

def calculate(d):
    N=3*d; mons=list(combinations_with_replacement(range(8),d)); products={}
    for J in mons:
        v=([O],[Z])
        for j in J:v=product(v,A[j])
        products[J]=v
    P={}
    for k in range(1,3*d+1):
        l,r=divmod(k,3); J=[7]*l+([4+r] if r else [])
        P[k]=tuple(sorted(J+[0]*(d-len(J))))
    def xpowers(j,k):
        q,r=divmod(j,3); a=[3]*q+([r] if r else []);assert len(a)<=k
        return a+[0]*(k-len(a))
    X={j:tuple(sorted(xpowers(j,d))) for j in range(3*d+1)}
    V={j:tuple(sorted([4]+xpowers(j,d-1))) for j in range(3*(d-1)+1)}
    chosen=set(P.values())|set(X.values())|set(V.values());assert len(chosen)==9*d-1
    for k,J in P.items():
        a,b=products[J]; v=fixed_length_sum(a,mul(b,Y),N)
        assert all(not c for c in v[:N-k]) and v[N-k]==O
    relations=0
    for J,(a,b) in products.items():
        if J in chosen:continue
        for k in range(N,0,-1):
            v=fixed_length_sum(a,mul(b,Y),N)[N-k]
            if v:
                c,e=products[P[k]];a=sub(a,scale(c,v));b=sub(b,scale(e,v))
        assert not any(a[:N]) and not any(b[:N])
        a=a[N:];b=b[N:]
        assert not any(a[3*d+1:]) and not any(b[3*(d-1)+1:])
        for j,v in enumerate(a):
            if v:assert j in X
        for j,v in enumerate(b):
            if v:assert j in V
        relations+=1
    assert relations==len(mons)-len(chosen)
    print(f'degree {d}: {len(mons)} monomials, {len(chosen)} unit-pivot sections, {relations} symbolic kernel relations verified')

if __name__=='__main__':
    calculate(2);calculate(3)
