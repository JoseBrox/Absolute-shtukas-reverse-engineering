"""Exact multiplication checks for the separating genus-two smoothing frame.
A fixed branch family; not a computation of the universal Hilbert locus.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement

def mul(a,b):
    z=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):z[i+j]+=x*y
    return z

def add(a,b):return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b)))]
def scale(a,c):return [c*x for x in a]
def xpow(n):return [0]*n+[1]
def poly(roots):
    r=[1]
    for a in roots:r=mul(r,[-a,1])
    return r

def cmul(u,v,F):
    a,b=u;c,d=v
    return add(mul(a,c),mul(mul(b,d),F)),add(mul(a,d),mul(b,c))

zero=([0],[0]);one=([1],[0]);b=2
s=[-b,1];s2=mul(s,s)

def rank_kernel(cols):
    n=len(cols);piv={};relations=[]
    for j,c in enumerate(cols):
        v=list(map(Q,c));w=[Q(int(i==j)) for i in range(n)]
        for k,(u,h) in sorted(piv.items()):
            c=v[k]
            if c:v=[x-c*y for x,y in zip(v,u)];w=[x-c*y for x,y in zip(w,h)]
        k=next((k for k,x in enumerate(v) if x),None)
        if k is None:relations.append(w)
        else:
            c=v[k];piv[k]=([x/c for x in v],[x/c for x in w])
    assert len(piv)+len(relations)==n
    return len(piv),relations

def check(t):
    if t:
        roots=[-t*t,0,t*t,2,3,5];assert len(set(roots))==6
        Fs=[poly(roots)]
        # Common denominator (x-b)^2 in the generic differential frame.
        A=[(scale(s2,t**3),[0]),(scale(mul(xpow(1),s2),t),[0]),
           (mul(xpow(2),s2),[0]),(mul(xpow(3),s2),[0]),(mul(xpow(2),s),[0]),
           ([0],mul(xpow(1),s)),([0],xpow(1)),([0],s2)]
        A=[(u,) for u in A]
    else:
        Fs=[poly([0,2,3,5]),scale(poly([-1,0,1]),-30)]
        # Main-component denominator x^2(x-b)^2; cluster denominator 1.
        A=[(zero,one),(zero,(xpow(1),[0])),((mul(xpow(1),s2),[0]),zero),
           ((mul(xpow(2),s2),[0]),zero),((mul(xpow(1),s),[0]),zero),
           (([0],mul(xpow(1),s)),zero),(([0],xpow(1)),zero),(([0],s2),([0],[1]))]
    kernels={};mons={};ranks=[]
    for d in (1,2,3):
        mon=list(combinations_with_replacement(range(8),d));products=[]
        for J in mon:
            v=[one for _ in Fs]
            for j in J:v=[cmul(x,y,F) for x,y,F in zip(v,A[j],Fs)]
            products.append([u for x in v for u in x])
        sizes=[max(len(x[j]) for x in products) for j in range(2*len(Fs))]
        cols=[sum((list(a)+[0]*(s-len(a)) for a,s in zip(x,sizes)),[]) for x in products]
        rank,ker=rank_kernel(cols);assert rank==9*d-1
        for w in ker:assert all(sum(a*c[i] for a,c in zip(w,cols))==0 for i in range(sum(sizes)))
        ranks.append(rank);kernels[d]=ker;mons[d]=mon
    pos={x:i for i,x in enumerate(mons[3])};cols=[]
    for w in kernels[2]:
        for i in range(8):
            v=[Q(0)]*len(pos)
            for J,a in zip(mons[2],w):v[pos[tuple(sorted(J+(i,)))]]+=a
            cols.append(v)
    r,_=rank_kernel(cols)
    assert r==(93 if t==0 else 94)
    print(f't={t}: ranks {ranks}; quadratic relations {len(kernels[2])}; cubic relations {len(kernels[3])}; cubic products of quadrics {r}')
if __name__=='__main__':
    for t in (Q(0),Q(1,2),Q(1),Q(2)):check(t)
