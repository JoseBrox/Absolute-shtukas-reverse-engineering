#!/usr/bin/env python3
"""Exact coefficient replay for the transported metric on native CD sign deletions."""
from collections import Counter
from itertools import combinations, product
from random import Random

def words(k, alphabet):
    return ["".join(w) for w in product(alphabet, repeat=k)]

def flip(v,i):
    return v[:i] + ("a" if v[i]=="b" else "b") + v[i+1:]

def add(c,row,v):
    c[row] += v
    if not c[row]:
        del c[row]

def axpy(c,d,a=1):
    for row,v in d.items():
        add(c,row,a*v)

coef = {"j":{"j":1},"a":{"a":1},"b":{"b":1},"g":{"j":-2,"a":-3,"b":3}}

def synth(col):
    dst=Counter()
    for (p,w),a in col.items():
        term={"":a}
        for c in w:
            term={u+j:v*b for u,v in term.items() for j,b in coef[c].items()}
        for w,b in term.items():
            add(dst,(p,w),b)
    return dst

def edge(u,v,p):
    i,=tuple(i for i,(l,r) in enumerate(zip(u,v)) if l!=r)
    a=1 if v[i]=="b" else -1
    return Counter({(p,v[:i]+"g"+v[i+1:]):a,
                    (p,v[:i]+"j"+v[i+1:]):2*a})

def fixture(k):
    V=words(k,"ab")
    D=["b"*q+"a"*(k-q) for q in range(k+1)]
    roots={v:flip(v,k-1 if q<=k-2 else 0) for q,v in enumerate(D)}
    assert len(set(roots.values()))==k+1 and not (set(D)&set(roots.values()))
    tests=0
    for q in range(k+1):
        sq=-(2*q-k)
        lam=2*q*(q-k)+(2*q-k)*sq+1
        for v in V:
            G=sum((2*i-k-1)*(1 if c=="b" else -1) for i,c in enumerate(v,1))
            s=G+sq*(2*v.count("b")-k)-lam
            assert 8*abs(s)>3  # strict margin 3/(64k^2) at denominator 8k^2
            assert (s<0)==(v==D[q])
            tests+=1
    return D,roots,tests

def original_sections(k, D, roots, f, E):
    W=words(k,"jab")
    L=[(p,w) for p in range(f) for w in W]
    rows={D[q] for q in E}
    common={}
    chosen={}
    for p,w in L:
        if w in D:
            common[p,w]=edge(roots[w],w,p)
            add(common[p,w],(p,roots[w]),3)
        else:
            common[p,w]=Counter({(p,w):1})
        out=Counter()
        if w in D and w not in rows:
            add(out,(p,w),6)
            axpy(out,common[p,w],-1)
        else:
            axpy(out,common[p,w])
        chosen[p,w]=out
    return L,common,chosen,rows

def transport(x,D,s=1):
    z=x.copy()
    out=synth(x)
    for (p,v) in set(out)|set(x):
        if v in D:
            add(z,(p,v),s*2*(out.get((p,v),0)-x.get((p,v),0)))
    return z

def gram(cols):
    return [[sum(a*b.get(r,0) for r,a in x.items()) for b in cols] for x in cols]

def det(a):
    a=[u[:] for u in a]
    n=len(a)
    if n==0: return 1
    prev,sgn=1,1
    for k in range(n-1):
        ii=next((i for i in range(k,n) if a[i][k]),None)
        if ii is None: return 0
        if ii!=k:
            a[k],a[ii]=a[ii],a[k]
            sgn=-sgn
        m=a[k][k]
        for i in range(k+1,n):
            v=a[i][k]
            for j in range(k+1,n):
                z,rem=divmod(m*a[i][j]-v*a[k][j],prev)
                assert rem==0
                a[i][j]=z
            a[i][k]=0
        prev=m
    return sgn*a[-1][-1]

def minor(a, removed):
    keep=[j for j in range(len(a)) if j not in removed]
    return [[a[i][j] for j in keep] for i in keep]

def all_checks(L, common, chose, rejected, D, exact, expand):
    H=[]
    R=[]
    forced=[]
    for j,(p,w) in enumerate(L):
        v=chose[p,w]
        assert all(t not in rejected for (_,t) in v)
        assert synth(v)=={(p,w):3 if w in D else 1}
        h=transport(v,D)
        assert transport(h,D,-1)==v
        target_part={k:a for k,a in h.items() if k[1] in rejected}
        assert target_part==({(p,w):6} if w in rejected else {})
        r=Counter({k:a for k,a in h.items() if k[1] not in rejected})
        H.append(h)
        R.append(r)
        if w in rejected: forced.append(j)
        if exact:
            sign=-1 if w in D and w not in rejected else 1
            base=Counter()
            axpy(base,common[p,w],sign)
            assert base==r
    g,b=gram(H),gram(R)
    for i,j in product(range(len(L)),repeat=2):
        assert g[i][j]==b[i][j]+(36 if i==j and i in forced else 0)
    actual=det(g)
    floor=37**len(forced)
    assert actual==floor if exact else actual>=floor
    assert det(b)>=1
    principal=0
    if expand:
        total=0
        for r in range(len(forced)+1):
            for J in combinations(forced,r):
                q=det(minor(b,J))
                assert q==1 if exact else q>=1
                total+=(36**r)*q
                principal+=1
        assert total==actual
    return len(H),principal

def random_competitor(L, common, original, rejected, D, rng):
    k=len(D)-1
    f=1+max(p for p,_ in L)
    X={z:col.copy() for z,col in original.items()}
    roots=[]
    for p in range(f):
        for v in D:
            if v not in rejected:
                q=Counter({(p,v):3})
                axpy(q,common[p,v],-1)
                roots.append(q)
        a,b="a"*(k-1)+"b","a"*(k-2)+"bb"
        assert a not in D and b not in D
        q=edge(a,b,p)
        add(q,(p,a),3)
        add(q,(p,b),-3)
        roots.append(q)
    assert all(not synth(q) for q in roots)
    for z,col in X.items():
        for q in roots:
            c=rng.randrange(-2,3)
            if c:
                axpy(col,q,c)
    return X

mask_tests=volume_checks=columns=principal=mixed=0
for k in range(3,8):
    D, roots, cases=fixture(k); mask_tests+=cases
    families=list(combinations(range(k+1),2))+[tuple(range(k+1))]
    if k<=4:
        for E in families:
            L,S,T,R=original_sections(k,D,roots,1,E)
            n,b=all_checks(L,S,T,R,D,True,k==3)
            columns+=n
            principal+=b
            volume_checks+=1
    else:
        for E in families:
            L,S,T,R=original_sections(k,D,roots,1,E)
            for x in L:
                y=transport(T[x],D)
                assert synth(T[x])=={x:3 if x[1] in D else 1}
                assert transport(y,D,-1)==T[x]
                assert {z:a for z,a in y.items() if z[1] in R}==({x:6} if x[1] in R else {})
                columns+=1

k=3
D, roots, _ = fixture(k)
rng=Random(17027)
for E in [(0,),(1,3),(0,1,2),(0,1,2,3)]:
    for f in (1,2):
        L,S,T,R=original_sections(k,D,roots,f,E)
        C=random_competitor(L,S,T,R,D,rng)
        n,b=all_checks(L,S,C,R,D,False,f==1)
        columns+=n
        principal+=b
        mixed+=1

print(f"{mask_tests} original strict singleton-mask inequalities passed")
print(f"{columns} true coefficient lifts and integral inverse checks passed")
print(f"{volume_checks} exact pair/full Gram optima and {principal} principal-minor sums passed")
print(f"{mixed} arbitrary-mixing original-role integer competitors satisfied the same exact Gram floor")
