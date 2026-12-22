"""Exact replay of four native overlapping name tests. Python 3 + SymPy.
Actual native A frame c,x,z; c,C_0,C_1 inert for pair reductions.
Check ordinary integer Smith forms H⊂P and H⊂I on all physical
A masks, and independently compare general finite-graph forest counts.
"""
from collections import Counter
from functools import reduce
from itertools import product,combinations
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

def masks(n):
    return [tuple(i for i in range(n) if (s>>i)&1) for s in range(1<<n)]
def classes(words,edges,x,z):
    loc={w:i for i,w in enumerate(words)}
    par={v:v for v in range(len(words))}
    def root(a):
        if par[a]!=a: par[a]=root(par[a])
        return par[a]
    for v,b in enumerate(words):
        for i,j in edges:
            if {b[i],b[j]}=={x,z}:
                a=list(b); a[i],a[j]=a[j],a[i]
                u=loc[tuple(a)]; par[root(v)]=root(u)
    cs={}
    for v in range(len(words)): cs.setdefault(root(v),[]).append(v)
    return list(cs.values())

def tensor(a,b): return [x*y for x in a for y in b]
def inv(M):
    S=smith_normal_form(M,domain=ZZ)
    return Counter(abs(S[i,i]) for i in range(min(S.shape)) if S[i,i]!=0)

# The actual native mark must track graph positions: in the whole rank
# 625 it is not legal to reassign the A-positions to a contiguous run.
for d in (2,14,4):
    Htotal=Counter(); RI=Counter(); Iexponent=0
    details=[]
    for A in masks(4):
        k=len(A)
        e=[(i,i+1) for i in range(k-1) if A[i+1]==A[i]+1]
        comp=k-len(e)
        if not k:
            D=Dr=Counter({1:1});nI=0
        else:
            words=list(product(range(3),repeat=k))
            comps=classes(words,e,1,2)
            roots={i:L[0] for L in comps for i in L}
            nI=len(words)-len(comps)
            U=[[(1,0,0),(0,1,0)],[(1,d,0),(0,-1,1)],[(1,0,0),(0,0,1)]]
            H=[reduce(tensor,w) for D0 in U for w in product(D0,repeat=k)]
            Hrel=[]
            for a in H:
                assert all(i==roots[i] or (a[i]-a[roots[i]])%d==0 for i in roots)
                Hrel.append([a[i] if roots[i]==i else (a[i]-a[roots[i]])//d
                             for i in range(len(words))])
            D=inv(Matrix(H).T); Dr=inv(Matrix(Hrel).T)
            rank=3 if k==1 else 3*2**k-3
            dat=Counter({1:rank-(k-1)})
            if k>1: dat[d]=k-1
            rel=Counter({1:rank-(comp-1)})
            if comp>1: rel[d]=comp-1
            assert D==dat and Dr==rel
        Cmult=2**(4-k)
        for t,n in D.items(): Htotal[t]+=n*Cmult
        for t,n in Dr.items(): RI[t]+=n*Cmult
        Iexponent+=nI*Cmult
        details.append((A,comp,nI,dict(D),dict(Dr)))
    assert Iexponent==74 and Htotal==Counter({1:498,d:43}) and RI==Counter({1:525,d:16})
    print('d=',d,'(native 2,14; composite abstract control 4): H ambient',dict(Htotal),
          'H in I',dict(RI),'I d exponent=',Iexponent,'missing rank',625-sum(Htotal.values()))
    if d==2:
        print('physical A sectors (axes 0..3, A-component count, I exponents, H Smith ambient, relative):',details)

def connected(n,vertices,E):
    V=set(vertices);sizes=[]
    while V:
        s={V.pop()}
        while True:
            reach={j for i,j in E if i in s and j in V}|{i for i,j in E if j in s and i in V}
            if not reach:break
            V-=reach;s|=reach
        sizes.append(len(s))
    return sizes
from math import prod
words=list(product(range(5),repeat=4))
edges=list(combinations(range(4),2))
for mask in masks(6):
    E=[edges[i] for i in mask]
    lhs=len(classes(words,E,3,4))
    rhs=sum(3**(4-len(S))*prod(k+1 for k in connected(4,S,E)) for S in masks(4))
    assert lhs==rhs
print('all 64 simple four-site graph congruence counts agree')

edges=[(0,1),(1,2),(2,3)]; loc={w:i for i,w in enumerate(words)}
rows=[[] for i in edges]
for il,(i,j) in enumerate(edges):
    for w in words:
        if w[i]!=3 or w[j]!=4:continue
        row=[0]*625;row[loc[w]]=1
        z=list(w);z[i],z[j]=z[j],z[i];row[loc[tuple(z)]]=-1
        rows[il].append(row)
# The four marked square sides, with actual x,z on the other outside pair.
def row(i,j,v):
    a=[-1]*4;a[i]=3;a[j]=4
    for h,t in zip((h for h in range(4) if h not in (i,j)),v):a[h]=t
    b=a[:];b[i],b[j]=b[j],b[i]
    r=[0]*625;r[loc[tuple(a)]]=1;r[loc[tuple(b)]]=-1
    return r
a,b=row(0,1,(3,4)),row(0,1,(4,3))
c,d=row(2,3,(3,4)),row(2,3,(4,3))
theta=[u-v for u,v in zip(a,b)]
assert theta==[u-v for u,v in zip(c,d)]
assert all(len(R)==25 for R in rows)
reduced=[r for R in rows for r in R if r not in (b,d)]+[theta]
assert len(reduced)==74
assert inv(Matrix(reduced))==Counter({1:74})
print('common square row is primitive: exact 74-row ordinary Smith units')

# All original rare + four chosen name assignments, with every branch of
# the native running-score integral basis through up to 5 free A-tensors;
# six genuine C slots are the same vectors in all original names.
checks=[0]*5;cores=[0]
for k in range(6):
    for rare,s1,s2,s3,s4 in product((-1,0,1),repeat=5):
        edge=[s1==s2,s2==s3,s3==s4]
        for c0 in cores:
            need=-(rare+s1+s2+s3+s4+c0)
            assert abs(need)<=6
            ps=[(1 if need>=0 else -1)]*abs(need)+[0]*(6-abs(need))
            assert len(ps)==6 and sum(ps)+rare+s1+s2+s3+s4+c0==0
            for i,yes in enumerate([True,*edge,all(edge)]):checks[i]+=yes
    cores=[c0+a for c0 in cores for a in ((-1,-1,0) if c0>=0 else (0,0,1))]
print('original padding checks unrestricted / three single tests / all joint:',checks)

# Compare the true joint image for the outside predicates with their
# separate-image meet. In each actual C/A mask tensor literal pair
# source columns after retaining the physical partition (12)|(34).
for d in (2,14,4):
    U=[[(1,0,0),(0,1,0)],[(1,d,0),(0,-1,1)],[(1,0,0),(0,0,1)]]
    pair_H={
        k:[reduce(tensor,w) if k else (1,) for arm in U for w in product(arm,repeat=k)]
        for k in range(3)
    }
    out=Counter()
    meet_nonunit=0
    rel=Counter()
    for A in masks(4):
        k=len(A)
        left=len([i for i in A if i<2])
        right=k-left
        E=[(A.index(i),A.index(j)) for i,j in [(0,1),(2,3)] if i in A and j in A]
        ww=list(product(range(3),repeat=k))
        cc=classes(ww,E,1,2)
        roots={i:L[0] for L in cc for i in L}
        B=[tensor(u,v) for u,v in product(pair_H[left],pair_H[right])]
        I=[]
        for a in B:
            assert all(i==roots[i] or (a[i]-a[roots[i]])%d==0 for i in roots)
            I.append([a[i] if roots[i]==i else (a[i]-a[roots[i]])//d
                      for i in range(len(ww))])
        mult=2**(4-k)
        out.update({x:mult*n for x,n in inv(Matrix(B).T).items()})
        rel.update({x:mult*n for x,n in inv(Matrix(I).T).items()})
        meet_nonunit+=mult*(len(ww)-len(cc))
    assert out==Counter({1:576,d:48,d**2:1})
    assert meet_nonunit==49 and rel==Counter({1:624,d:1})
    print('outer predicates, d=',d,'joint in ambient:',dict(out),
          'meet d axes:',meet_nonunit,'joint in meet:',dict(rel))
