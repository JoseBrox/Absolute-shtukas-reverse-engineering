"""CP406: actual named receiver, monic finite-only admission and tag controls."""
from itertools import product

from check_literal_bit_pasting import W, P, E, word

decode = dict(zip((3, 5, 6, 9, 10, 12), "abcdef"))
names = {''.join(sorted(decode[x] for x in t)): j for j, t in enumerate(E)}
p, q = (0,1,2,3),(0,2,1,3)
labs = tuple(names[x] for x in ("cd","be","af"))
for g in ((0,2,1,3),(0,1,3,2),(0,3,2,1)):
    p,q = tuple(g[i] for i in p),tuple(g[i] for i in q)
    labs = tuple(next(j for j,t in enumerate(E) if t=={word(g,x) for x in E[l]})
                 for l in labs)
assert (p,q)==((0,1,3,2),(0,3,1,2))
assert labs==tuple(names[x] for x in ("be","cd","af"))
for chart, label, k, slots in (
    (p,labs[0],4,(1,2)),(q,labs[0],4,(1,2)),
    (p,labs[1],5,(0,3)),(q,labs[2],5,(0,3)),
):
    assert tuple(W[chart].index(i) for i in P[chart][(label,k)])==slots

LIMIT = 70
def ideals(p, kind):
    s = 1 if kind=='old' else p
    allowed = (set(range(LIMIT)) if kind!='emb' else
               {s*j+7*d for j in range(7) for d in range(LIMIT//7+1)})
    I = lambda k: {u+s*k for u in allowed if u+s*k<LIMIT}
    v = 7 if p==2 else 0
    shift=lambda X,t:{u+t for u in X if u+t<LIMIT}
    J4=shift(I(8),v)|I(11)
    J5=shift(I(10),v)|I(12)
    C,D,K = I(7)-J5,I(7)-J4,J4-J5
    H,wK = shift(I(8),v)-J5, shift(K,s)&K
    return s,I,J4,J5,C,D,K,H,wK

def mulmask(A,B):
    return {i+j for i in A for j in B if i+j<LIMIT}

phases=0
for p,kind in product((2,3),("old","emb","sat")):
    s,I,J4,J5,C,D,K,H,wK=ideals(p,kind)
    assert mulmask(I(4),J4 | I(8)) <= J5
    assert mulmask(I(7),I(7)) <= J5
    assert all(e+s in J5 for e in I(11) if e+s<LIMIT)
    for a,b in product(range(46),repeat=2):
        # Direct w(1-w) on the two monic phase positions, once projected
        # through all free old absolute correction. Compare filtered unit.
        g = {e for e in D if e>=a and not ({e+s,e+2*s}&D&set(range(b)))}
        f = {e for e in D if e>=a and
             not (({e+s,e+2*s}&C&set(range(b)))-wK)}
        assert g=={e for e in D if e>=a and (e+s not in D or e+s>=b)}
        assert f=={e for e in D if e>=a and (e+s not in C-wK or e+s>=b)}
        for admitted in (g,f):
            contribution=mulmask(I(4), admitted)&K
            if p==3:
                assert not contribution
            else:
                first=11*s
                permission1=(a<=7*s and b<=8*s)
                permission2=(a<=7*s+1 and b<=8*s+1)
                expected=({first} if permission1 else set())
                if kind=='sat' and permission2:
                    expected.add(23)
                assert contribution==expected
                assert (contribution-H)==({first} if permission1 else set())
        phases+=1

# Test the independent lowest-coefficient variations from actual clipped
# E sections over F2 coefficients: old x=r=wz, after reset left=w^2 z.
# The same monic values describe variation for any compatible fibre.
fibre_cases=0
for s in (1,2):
    caps=sorted({0,4*s,4*s+1,7*s,7*s+1,8*s,8*s+1,9*s,9*s+1})
    for S,L,R in product(caps,repeat=3):
        a,b=min(S,max(L,R)),min(L,R)
        allow=a<=7*s and b<=8*s
        raw={}
        for lam,nu in product(range(2),repeat=2):
            # x=r=wz and l=z are actual old common-total factors.
            if lam and (a>7*s or b>8*s):
                continue
            obs=(nu if S>4*s else None,lam if S>7*s else None,
                 lam if R>8*s else None,lam if L>9*s else None)
            raw.setdefault(obs,set()).add((lam,nu))
        for obs,V in raw.items():
            lu=allow and S<=7*s and R<=8*s and L<=9*s
            vu=S<=4*s
            assert V=={(l^dl,n^dn) for l,n in V for dl,dn in
                       product(range(1+lu),range(1+vu))}
            assert len(V)==(1+lu)*(1+vu)
            fibre_cases+=1

# F16 coefficients on each of the two actual dyadic CRT factors.
def poly(a,b):
    v=0
    for j in range(b.bit_length()):
        if b>>j&1:
            v^=a<<j
    return v

assert poly(0b10011,0b11001)==sum(1<<j for j in (0,1,3,4,5,7,8))

def mul16(a,b):
    v=poly(a,b)
    for j in range(v.bit_length()-1,3,-1):
        if v>>j&1:
            v^=0b10011<<(j-4)
    return v

F=range(16)
inv={x:next(y for y in F if mul16(x,y)==1) for x in range(1,16)}
def trace(x):
    v=x
    for _ in range(3):
        x=mul16(x,x)
        v^=x
    assert v in (0,1)
    return v

trace_profiles=0
for l1,l2 in product(F,repeat=2):
    # For fixed first values, the high signed coefficient is unrestricted
    # if at least one first value is nonzero, and zero otherwise.
    seen={}
    for u,v in product(F,repeat=2):
        a,b=mul16(l1,v)^mul16(l2,u),mul16(u,v)
        seen.setdefault((a,b),set()).update(F if u or v else (0,))
    expected={}
    for a,b in product(F,repeat=2):
        if l1 and l2:
            if a:
                factor=mul16(mul16(l1,l2),mul16(inv[a],inv[a]))
                ok=trace(mul16(factor,b))==0
            else:
                ok=True
            if ok:
                expected[a,b]=set(F if a or b else (0,))
        elif l1 or l2:
            if a or not b:
                expected[a,b]=set(F)
        elif not a:
            expected[a,b]=set(F)
    assert seen==expected
    count=sum(map(len,seen.values()))
    assert count==(2161 if l1 and l2 else 3856 if l1 or l2 else 256)
    trace_profiles+=1

# Literal integral U^7=6 pair products. A complete permitted old E
# operand of total w*z is paired with an old signed E operand of total 0.
def ring(p,h):
    q=p**h
    def m(e):
        v,j=divmod(e,7)
        return tuple(6**v%q if i==j else 0 for i in range(7))
    def sc(k,x):
        return tuple(k*a%q for a in x)
    def mul(x,y):
        c=[0]*7
        for i,j in product(range(7),repeat=2):
            n,t=divmod(i+j,7)
            c[t]+=6**n*x[i]*y[j]
        return tuple(a%q for a in c)
    def lead(x):
        es=[]
        for j,c in enumerate(x):
            if c==0:
                continue
            n=0
            while c%p==0:
                n+=1
                c//=p
            es.append(j+7*n)
        return min(es,default=None)
    return m,sc,mul,lead

m,sc,mul,lead=ring(2,7)
for kind,s,z,S,L,R,out in (("old",1,7,8,7,7,11),
                           ("emb",2,14,15,14,14,22),
                           ("sat",2,15,16,15,15,23)):
    _,I,J4,J5,C,D,K,H,wK=ideals(2,kind)
    assert z in D and z>=min(S,max(L,R))
    assert z+s>=min(L,R) # full once-reset F not assumed
    assert min(S+4*s,R+5*s)>out
    down=(sc(0,m(0)),m(z))
    signed=(m(4*s),sc(-1,m(4*s)))
    P=tuple(mul(x,y) for x,y in zip(down,signed))
    assert not any(P[0]) and lead(P[1])==out
    assert out in K and (out in H)==(kind=="sat")
    assert lead(mul(m(s),P[1])) in J5
for kind,s,z in (('old',1,10),('emb',2,20),('emb',2,21)):
    _,I,J4,J5,C,D,K,H,wK=ideals(2,kind)
    e=z+s
    assert z in D and e not in D and e in C-wK
    assert lead(mul(m(4*s),m(z))) in J5
print(f'CP406: actual carried pairs; {phases} projected phase checks, '
      f'{fibre_cases} lowest-coordinate fibres and {trace_profiles} '
      'F16 fixed-total profiles, with actual monic hostile products passed.')
