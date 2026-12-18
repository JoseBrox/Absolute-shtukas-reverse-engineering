#!/usr/bin/env python3
"""Exact native root forms, signed bit incidence, and marked root square."""

from itertools import combinations, permutations, product
from sympy import Matrix, ZZ, zeros
from sympy.matrices.normalforms import smith_normal_form


def mul(x,y):
    a,b=x; c,d=y
    return a*c+2*b*d, a*d+b*c


def v2(a):
    assert a
    return (abs(a)&-abs(a)).bit_length()-1


def pi_depth(x):
    a,b=x
    return v2(a*a-2*b*b)


def dot_root_controls():
    u=(3,2)
    assert mul(u,(3,-2))==(1,0)
    a=(11,0)
    b0,b1=(9,0),(5,-4)
    sub=lambda x,y:(x[0]-y[0],x[1]-y[1])
    norm=lambda b: tuple(2*c for c in sub(a,b))
    assert norm(b0)==(4,0) and norm(b1)==mul((4,0),u)
    det0,det1=[sub(mul(a,a),mul(b,b)) for b in (b0,b1)]
    assert det0==(40,0) and det1==mul(mul((4,0),u),sub((11,0),u))==(64,40)
    assert pi_depth(a)==0 and [pi_depth(z) for z in (det0,det1)]==[6,7]
    for s in range(2,6):
        m=Matrix(s-1,s-1,lambda i,j:1+(i==j))
        S=smith_normal_form(m,domain=ZZ)
        assert [abs(S[i,i]) for i in range(s-1)]==[1]*(s-2)+[s]


n=4
edges=list(combinations(range(n),2))


def row(config):
    """Actual bit incidence columns (pins and signed hops)."""
    cols=[]
    for (i,j),eps in zip(edges,config):
        if not eps:
            continue
        for S in range(1<<n):
            ui,uj=(S>>i)&1,(S>>j)&1
            c=[0]*(1<<n)
            if ui and uj:
                c[S]=1
            elif ui and not uj:
                c[S],c[S^(1<<i)^(1<<j)]=1,-eps
            else:
                continue
            cols.append(tuple(c))
    return cols


def components(config):
    adj=[[] for _ in range(n)]
    for (i,j),s in zip(edges,config):
        if s:
            adj[i].append((j,s));adj[j].append((i,s))
    c=b=0
    marked={}
    for i in range(n):
        if i in marked:
            continue
        marked[i]=1
        stack=[i]; good=True; c+=1
        while stack:
            j=stack.pop()
            for k,s in adj[j]:
                t=marked[j]*s
                if k in marked:
                    good=good and marked[k]==t
                else:
                    marked[k]=t;stack.append(k)
        b+=good
    return c,b


def canon(c):
    return tuple(c) if next(x for x in c if x)!=-1 else tuple(-x for x in c)


def incidence_controls():
    configs=list(product((0,1,-1),repeat=len(edges)))
    perms=list(permutations(range(n)))
    mapping=lambda S,perm:sum(1<<perm[i] for i in range(n) if (S>>i)&1)
    perm_data=[([mapping(S,perm) for S in range(1<<n)],
                [edges.index(tuple(sorted((perm[i],perm[j])))) for i,j in edges]) for perm in perms]
    gauges=list(product((1,-1), repeat=n))
    gauge_data=[([prod_sign(signs[i] for i in range(n) if (S>>i)&1) for S in range(1<<n)],
                 [signs[i]*signs[j] for i,j in edges]) for signs in gauges]
    control={cfg:sorted(map(canon,row(cfg))) for cfg in configs}
    for cfg in configs:
        cols=row(cfg)
        M=Matrix(cols).T if cols else zeros(1<<n,0)
        SNF=smith_normal_form(M,domain=ZZ)
        actual=[abs(SNF[i,i]) for i in range(min(SNF.rows,SNF.cols)) if SNF[i,i]]
        c,b=components(cfg)
        assert actual==[1]*((1<<n)-(1<<c))+[2]*((1<<c)-(1<<b))
        for sp,ep in perm_data:
            cfg2=[0]*len(edges)
            for i,j in enumerate(ep):
                cfg2[j]=cfg[i]
            inv=[sp.index(S) for S in range(1<<n)]
            assert sorted(canon([col[S] for S in inv]) for col in cols)==control[tuple(cfg2)]
        for sp,ep in gauge_data:
            cfg2=tuple(a*b for a,b in zip(cfg,ep))
            assert sorted(canon([x*y for x,y in zip(col,sp)]) for col in cols)==control[cfg2]
    return len(configs),len(configs)*len(perms),len(configs)*len(gauges)


def prod_sign(things):
    a=1
    for b in things:
        a*=b
    return a


def directed_controls():
    e=[Matrix([int(i==j) for i in range(n)]) for j in range(n)]
    def P(i,j,s):
        return (e[i]-s*e[j])*e[i].T
    assert P(0,1,-1)*P(1,2,-1)==zeros(n,n)
    assert P(1,0,-1)*P(1,2,-1)==(e[0]+e[1])*e[1].T
    checks=0
    # Verify a mixed-sign word and its restriction-compatible gauge against matrices.
    for words in product(((0,1,1),(1,2,-1),(2,0,1),(3,0,-1)),repeat=4):
        a=Matrix.eye(n); coefficient=1
        for i,j,s in words:
            a=P(i,j,s)*a
        for (i,j,s),(u,_,_) in zip(words,words[1:]):
            coefficient*=int(u==i)-s*int(u==j)
        i,j,s=words[-1]
        assert a==coefficient*(e[i]-s*e[j])*e[words[0][0]].T
        checks+=1
    return checks


def square_controls():
    ceil=lambda x,k:(x+k-1)//k
    # Work in exponents. All root-ring inclusions preserve these valuation tests.
    controls=[]
    for fine in ((2,4),(1,5)):
        coarse=tuple(ceil(i,3) for i in fine) # exponents of 2 after restriction
        strict=tuple(2*i for i in coarse) # exponents of w after pullback
        fine_horizontal=tuple(2*i for i in fine) # exponents of rho
        target=tuple(ceil(i,3) for i in fine_horizontal) # exponents of w
        offsets=tuple(3*i-j for i,j in zip(coarse,fine))
        comp=tuple(i-j for i,j in zip(strict,target))
        assert comp==tuple(2*i//3 for i in offsets)
        assert sum(target)+sum(comp)==sum(strict) # exact Gram pullback cross term
        gram_exponents=(sum(fine),sum(coarse),sum(fine_horizontal),sum(target),sum(strict))
        assert gram_exponents==(6,3,12,5,6)
        controls.append((comp,2*comp[0]))
    assert controls==[((0,1),0),((1,0),2)]
    return controls


if __name__=='__main__':
    dot_root_controls()
    print('signed Smith / site permutations / tensor gauges:',incidence_controls(),
          '; directed words:',directed_controls(),'; marked relative squares:',square_controls())
