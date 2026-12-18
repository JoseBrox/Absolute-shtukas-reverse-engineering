"""Independent exact audit of the shared-triad 2-edge chart with linked fillers.

Work with genuine named partitions and their conditional split/carry biases.
Shared-bit orientation is x on both edges. Other C orientations are not here.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product

# Extra fourth bit only duplicates the entries and does not change keys.
rows=list(product((-1,1),repeat=4))
edges={0:1,1:2}
zero=F(0)


def bit(k):
    return tuple(z[k] for z in rows)


def J(inds):
    return tuple(tuple(z[k] for k in inds) for z in rows)


def C(edge,sigma):
    y=edges[edge]
    return tuple((z[0], z[y] if z[0]==sigma else 0) for z in rows)


def U(edge,sigma,label):
    y=edges[edge]
    return tuple(z[0]==sigma and z[y]==label for z in rows)


def L(edge,sigma):
    return tuple(zip(C(edge,sigma),bit(3-edges[edge])))


def transpose(t):
    return tuple(zip(*t))


def small_columns(t):
    return min(tuple(sorted(tuple(row[j] for j in pi) for row in t))
               for pi in permutations(range(len(t[0]))))


def key(t):
    a,b=len(t),len(t[0])
    if a<b:
        t=transpose(t); a,b=b,a
    if a==b:
        return a,b,min(small_columns(t),small_columns(transpose(t)))
    return a,b,small_columns(t)


def table(P,Q):
    counts=Counter(zip(P,Q))
    return tuple(tuple(counts[u,v] for v in sorted(set(Q))) for u in sorted(set(P)))


def determines(finer,coarse):
    obs={}
    for p,q in zip(finer,coarse):
        if p in obs:
            assert obs[p]==q
        obs[p]=q


def colors():
    D=[]
    # Each full bit state has 20 rows. Types assign raw E coefficient and D's.
    ledger=(
        ((1,1,1),8,12,0,0),
        ((1,1,-1),0,20,0,0),
        ((1,-1,1),0,16,4,0),
        ((1,-1,-1),4,0,16,0),
        ((-1,1,1),0,0,20,0),
        ((-1,1,-1),0,0,20,0),
        ((-1,-1,1),0,0,20,0),
        ((-1,-1,-1),0,0,0,20),
    )
    for bits,res,same,op,zz in ledger:
        assert res+same+op+zz==20
        if bits==(1,1,1):
            D.extend((bits,d,d,-1) for d in [-1]*4+[1]*4)
        elif bits==(1,-1,-1):
            D.extend((bits,0,0,2) for _ in range(4))
        D.extend((bits,d,d,0) for d in [F(-1,2)]*(same//2)+[F(1,2)]*(same//2))
        D.extend((bits,d,-d,0) for d in [F(-1,2)]*(op//2)+[F(1,2)]*(op//2))
        D.extend((bits,0,0,0) for _ in range(zz))
    t=F(1,40)
    assert len(D)==160
    E=[F(raw)+4*t*(bits[1]+bits[2]) for bits,d1,d2,raw in D]
    dot=lambda a,b:sum(u*v for u,v in zip(a,b))/160
    for s in (1,2):
        d=[z[s] for z in D]
        assert dot(d,d)==F(1,4)
        for bits in set(z[0] for z in D):
            assert sum(z[s] for z in D if z[0]==bits)==0
        assert dot(d,E)==0
    assert dot([z[1] for z in D],[z[2] for z in D])==0
    for b in range(3):
        assert dot(E,[z[0][b] for z in D])==0
    assert sum(E)==0 and dot(E,E)==t*(6-32*t)
    return t

t=colors()
marks={}
for k in range(3):
    marks[('B',k)]=bit(k)
for inds in ((0,1),(0,2),(1,2),(0,1,2)):
    marks[('J',inds)]=J(inds)
for e,s in product((0,1),(-1,1)):
    marks[('C',e,s)]=C(e,s)
    marks[('L',e,s)]=L(e,s)
    for b in (-1,1):
        marks[('U',e,s,b)]=U(e,s,b)
        determines(C(e,s),U(e,s,b))
        determines(L(1-e,1),U(e,s,b))
        determines(L(1-e,-1),U(e,s,b))
    for a in (-1,1):
        determines(L(1-e,a),C(e,s))
    determines(L(e,s),C(e,s))
    determines(L(e,s),bit(3-edges[e]))


def vec(mark,p):
    ans=[zero]*5 # x,y,z,D_f,D_g
    if mark[0]=='B':
        ans[mark[1]]=1
    elif mark[0]=='J':
        for i in mark[1]:
            ans[i]=1
    elif mark[0] in ('C','L'):
        e,s=mark[1:]
        ans[0]=1;ans[edges[e]]=F(1,2);ans[3+e]=s
        if mark[0]=='L':
            ans[3-edges[e]]=1
    else:
        e,s,_=mark[1:]
        ans[0]=ans[edges[e]]=p;ans[3+e]=2*p*s
    return ans


def cov(a,b,p):
    j0sq=(3-16*t)**2*p*(5*p-2)/(t*(3-64*t+256*t*t))
    Es=t*(6-32*t)*p*(5*p-2)/(t*(3-64*t+256*t*t))
    b2=2*p-3*p*p-Es
    T=t*j0sq
    assert 0<T<2*b2
    if a[0]==b[0]=='U':
        if a==b:
            return 2*p
        if a[1]!=b[1] and a[2]==b[2]:
            return p*p+Es-T/2
        return p*p+Es
    v,w=vec(a,p),vec(b,p)
    return sum(x*y*s for x,y,s in zip(v,w,(1,1,1,F(1,4),F(1,4))))


classes={}
for a,b in combinations_with_replacement(marks,2):
    k=key(table(marks[a],marks[b]))
    classes.setdefault(k,[]).append((a,b))

for plist in classes.values():
    for p in (F(81,200),F(13,32),F(19,47)):
        vals={cov(a,b,p) for a,b in plist}
        assert len(vals)==1,(plist,vals)
print("Named marks:",len(marks),"; unordered comparisons:",sum(map(len,classes.values())),
      "; exact contingency classes:",len(classes))
print("Corrected same-bit cross-covariance table classes all match.")
