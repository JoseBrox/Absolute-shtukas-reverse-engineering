"""Exact ordered pointwise graphs and physical incidence columns."""
from collections import defaultdict
from itertools import permutations, product
from math import gcd

I=tuple(range(4)); V=list(permutations(I)); ROOT=(5,6,9,10)
M=('01|23','02|13','03|12')
SW=(((1,2),(0,3)),((2,3),(0,1)),((1,3),(0,2)))
PAIRS=({6,9},{3,12},{5,10})

def W(p):
    return tuple(sum(((w>>(3-j))&1)<<(3-p[j]) for j in I) for w in ROOT)
def kind(p):
    return M.index('|'.join(sorted(''.join(map(str,sorted(q))) for q in (p[:2],p[2:]))))
def s(p,a,b):
    return tuple(b if i==a else a if i==b else i for i in p)
def info(p,j):
    k=tuple(i for i,w in enumerate(W(p)) if w in PAIRS[j])
    assert k in ((0,3),(1,2))
    return (5 if k==(0,3) else 4,k)

edges=[]
for p in V:
    j=kind(p)
    for a,b in SW[j]:
        q=s(p,a,b); m,k=info(p,j)
        assert kind(q)==(j+1)%3 and info(q,j)==(m,k)
        assert tuple(W(p)[i] for i in k)==tuple(W(q)[i] for i in k)
        assert tuple((i%2,i//2) for i in k)==(((0,0),(1,1)) if m==5 else ((1,0),(0,1)))
        edges.append((p,q,m,j,k))
assert len(edges)==48 and len(set((p,q) for p,q,_,_,_ in edges))==48

def graph(vertices,ee):
    g={v:[] for v in vertices}
    for i,(p,q) in enumerate(ee):
        g[p].append((q,i,1)); g[q].append((p,i,-1))
    return g
def components(g):
    lab={}
    for v in g:
        if v in lab:
            continue
        Q=[v]; lab[v]=v
        for p in Q:
            for q,_,_ in g[p]:
                if q not in lab:
                    lab[q]=v; Q.append(q)
    return lab
base=[(p,q) for p,q,_,_,_ in edges]; G=graph(V,base)
assert len(set(components(G).values()))==1 and all(len(G[v])==4 for v in G)
pv=list(product(V,(4,5)))
pe=[((p,m),(q,m)) for p,q,m,_,_ in edges]
P=graph(pv,pe); L=components(P)
squares=defaultdict(list)
for u,v in pe:
    assert L[u]==L[v]; squares[L[u]].append((u,v))
assert len(squares)==12
tag={}
for c,B in squares.items():
    u={p for p,_ in B}; v={q for _,q in B}
    assert len(u)==len(v)==2 and set(B)==set(product(u,v))
    p,m=next(iter(u)); j=kind(p); _,k=info(p,j); tag[c]=(m,j,W(p)[k[0]])
assert set(tag.values())=={(m,j,w) for m in (4,5) for j in range(3) for w in PAIRS[j]}
macro=[(L[(p,4)],L[(p,5)]) for p in V]
assert len(set(macro))==24
assert set(macro)=={(c,d) for c in squares for d in squares if tag[c][0]==4 and tag[d][0]==5 and tag[c][1]!=tag[d][1]}
assert len(set(components(graph(squares,macro)).values()))==1
p=I; seed=[]
for i in range(6):
    q=s(p,*SW[i%3][0]); seed.append(base.index((p,q))); p=q
assert p==I
seen={L[pe[k][0]] for k in seed}
assert len(seen)==6 and {(tag[c][0],tag[c][1]) for c in seen}==set(product((4,5),range(3)))

def integrable(g,b,n):
    t={}
    for v in g:
        if v in t:
            continue
        Q=[v]; t[v]=0
        for p in Q:
            for q,i,d in g[p]:
                x=(t[p]-d*b[i])%n
                if q not in t:
                    t[q]=x; Q.append(q)
                elif t[q]!=x:
                    return False
    return True
v=I; cs,cl=L[(v,4)],L[(v,5)]
other_s,other_l=L[((2,3,0,1),4)],L[((3,2,1,0),5)]
assert [macro[V.index(w)] for w in (I,(2,3,0,1),(1,0,3,2),(3,2,1,0))]==[(cs,cl),(other_s,cl),(other_s,other_l),(cs,other_l)]
assert {p for p,q,m,j,k in edges if q==I and L[(p,m)]==cl}=={(0,3,2,1),(2,1,0,3)}
for n in (4,9):
    b=[int(L[(p,m)]==cl)*6*(int(p==v)-int(q==v)) % n for p,q,m,j,k in edges]
    assert integrable(P,b,n) and not integrable(G,b,n)
    a=[int((p,q)==(I,(0,2,1,3))) for p,q in base]
    assert not integrable(P,a,n)

def U(x,n):
    return ((6*x[-1])%n,)+x[:-1]
def masks(m,n):
    d=[n]*7
    for j in range(7):
        a=tuple(int(i==j) for i in range(7))
        for _ in range(m):
            a=U(a,n)
        for i,x in enumerate(a):
            d[i]=gcd(d[i],x)
    return d
def h(p,A,L,B,n):
    return dict(zip(W(p),(L,A,(B-A)%n,(B-L)%n)))
def column(v,k,z,n):
    actual=h(v,z if k==4 else 0,z if k==5 else 0,z if k==7 else 0,n)
    for p,q,m,j,slots in edges:
        sign=int(p==v)-int(q==v)
        a,b=(actual.get(W(p)[r],0)*sign%n for r in slots)
        assert (a,(a+b)%n)==((sign*z if k==m else 0)%n,(sign*z if k==7 else 0)%n)
for p,d in product((2,3,5,7),range(1,5)):
    n=p**d; D={m:masks(m,n) for m in (4,5,7)}
    for j in range(7):
        for v,m in product(V,D):
            column(v,m,D[m][j]%n,n)
    Lk={m:sum(next(e for e in range(d+1) if p**e==n//x) for x in D[m]) for m in D}
    assert sum(c*Lk[k] for k,c in ((4,6),(5,6),(7,1)))==91*d-(61 if p<4 else 0)
    assert sum(c*Lk[k] for k,c in ((4,6),(5,6),(7,25)))==259*d-(229 if p<4 else 0)
print('24 states, 48 pointwise arrows, 12 port squares, 13 residual cycles, 8064 physical columns.')
