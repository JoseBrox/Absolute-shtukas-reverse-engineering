#!/usr/bin/env python3
"""FE exact structured-flag controls; no native W model or price assumed."""
from fractions import Fraction as F
from itertools import product

def rank(cols,N,p=None):
    if not cols:return 0
    A=[[x%p for x in v] if p else list(map(F,v)) for v in cols]
    t=0
    for j in range(N):
        k=next((k for k in range(t,len(A)) if A[k][j]),None)
        if k is None:continue
        A[t],A[k]=A[k],A[t]
        if p:
            b=pow(A[t][j],-1,p)
            A[t]=[(x*b)%p for x in A[t]]
        else:
            A[t]=[x/A[t][j] for x in A[t]]
        for k in range(t+1,len(A)):
            c=A[k][j]
            if c:
                A[k]=[(x-c*y)%p if p else x-c*y for x,y in zip(A[k],A[t])]
        t+=1
        if t==len(A):return t
    return t

def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def dotrow(cs,x):
    out=(0,)*len(x)
    for a,col in zip(x,cs): out=add(out,scale(a,col))
    return out

pairs=flags=residue=0
for m,p,N in product(range(1,5),(2,3,7),range(2,5)):
    # Earlier basis ordered: u-block, c, disposable core d-block, v-block,
    # terminal lower q_j, q, disposable terminal upper z-block, very high qplus.
    base=tuple([('u',i) for i in range(m)]+[('c',0)]+
               [('d',i) for i in range(2*m)]+[('v',i) for i in range(m)]+
               [('qj',i) for i in range(m)]+[('q',0)]+
               [('z',i) for i in range(2*m)]+[('top',0)])
    dim=len(base); e=[tuple(int(i==j) for j in range(dim)) for i in range(dim)]
    ix={a:i for i,a in enumerate(base)}
    def unit(name,i=0): return e[ix[(name,i)]]
    c=unit('c')
    g=[]
    for a,j in base:
        x=unit(a,j)
        if a=='qj':x=add(add(scale(-1,x),unit('u',j)),scale(-p**(N-1),c))
        if a=='q':x=add(scale(-1,x),scale(p**N,c))
        if a=='top':x=add(scale(-1,x),c)
        if a=='z':x=scale(-1,x)
        g.append(x)
    assert all(dotrow(g,x)==e[i] and not any(x[i+1:]) for i,x in enumerate(g))
    # Cross R/Q pair join: pivot part on retained high indices, coordinate
    # submodule supplied by lost high indices. Check the only relevant p.
    for b,f in product(range(dim+1),repeat=2):
        cols=[x[:b] for x in g[f:]]
        assert rank(cols,b,p)==rank(cols,b)
        pairs+=1

    L=ix['c',0]; R=ix['v',0]; endH=ix['qj',0]
    Bleft=tuple(range(L)); BRight=tuple(range(R,endH))
    A=[]; Ws=[]
    for i in range(2*m):
        if i<m:
            a=i; b=ix['d',i]+1
            f=ix['qj',i]
        else:
            a=ix['d',i]; b=ix['v',i-m]+1
            f=ix['q',0]
        u=ix['z',2*m-1-i]+1
        assert 0<=a<b<f<u<dim
        assert (a<L and b<R) if i<m else (a>=L and b>R)
        # Terminal interval is g R_f∩P_u, since g preserves actual common P.
        T=g[f:u]
        A.append((a,b,f,u))
        W=T+e[b:]; Ws.append(W)
        vcols=[tuple(v[j] for j in range(a,b)) for v in T]

        # Left early coordinate images are the actual unit u_j with a
        # p^(N−1) c spill; p^N c is the only remaining nonzero column.
        if i<m:
            assert vcols[:m-i]==[
                tuple(int(j==l)-p**(N-1)*int(j==L) for j in range(a,b))
                for l in range(i,m)]
            assert vcols[m-i]==tuple(p**N*int(j==L) for j in range(a,b))
            assert all(not any(x) for x in vcols[m-i+1:])
        else:
            assert vcols[0]==tuple(p**N*int(j==L) for j in range(a,b))
            assert all(not any(x) for x in vcols[1:])

    C=(L,R,ix['q',0],ix['q',0]+1)
    assert g[C[2]:C[3]]==[add(scale(-1,unit('q')),scale(p**N,c))]
    assert A[m-1][0]<C[0]<A[m][0] and A[m-1][1]<C[1]<A[m][1]
    assert set(Bleft).isdisjoint(BRight)
    # Adding c gives the saturation and makes old torsion credit reusable,
    # with a single p^N index at the end.
    for i,W in enumerate(Ws):
        Sat=W+[c]
        assert rank(Sat,dim,p)==rank(Sat,dim)
        assert rank(W,dim)==rank(Sat,dim)
        assert rank(W,dim,p)+1==rank(Sat,dim,p)
        if i+1<len(Ws):
            assert rank(W+Ws[i+1]+[c],dim)==rank(Sat,dim)
            assert rank(W+Ws[i+1]+[c],dim,p)==rank(Sat,dim,p)
        flags+=1
    # On a literal anchor-zero B target, the left conditions are consecutive
    # suffix sums of its u coefficients, and all right digits must be zero.
    for j in range(1,N+2):
        for k in range(0,N+2):
            J=j+k
            modulus=p**min(N,J)
            vecs=product(range(p),repeat=m)
            passed=[x for x in vecs if all((p**(N-1)*sum(x[i:]))%modulus==0 for i in range(m))]
            assert len(passed)==(p**m if J<N else 1)
            assert all((sum(x[i:])-sum(x[i+1:])-x[i])==0 for x in passed for i in range(m))
            residue+=1

print(f"FE {pairs} exact cross-pair primitivity rank comparisons; {flags} nested flag checks.")
print(f"FE {residue} depth-control cases with one inherited toll and an m-coordinate diagonal carry.")
print("FE finite literal-incidence diagnostic only, not a realized W or weighted AP table.")
