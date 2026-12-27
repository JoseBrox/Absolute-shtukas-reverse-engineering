#!/usr/bin/env python3
"""Replay the AP26p full-source then good-output restriction with exact rationals."""
from fractions import Fraction as F
from itertools import permutations, product

P=((0,-1,0,1),(0,1,0,0),(-1,0,-1,0),(0,0,-1,-1),(0,0,0,0))
Q=((0,1,0,0),(1,0,0,1),(0,0,0,-1),(0,0,0,0),(0,0,-1,1))
PQ=tuple(tuple(a+b for a,b in zip(p,q)) for p,q in zip(P,Q))
C_lifts=(
    ((1,1,-1,1),(-1,0,0,0)),
    ((1,0,0,0),(1,0,-1,-1)),
    ((0,1,0,0),(-1,1,0,0)),
)
g=((2,-1),(-1,2))
base=tuple(tuple(F(g[i//2][j//2]*g[i%2][j%2],3) for j in range(4)) for i in range(4))
AZ=(-1,0,1)
E2=(0,1,0,0,0)
E3=(0,0,1,0,0)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

def matvec(A,x):
    return tuple(dot(row,x) for row in A)

def mulform(A,x,y):
    return dot(x,matvec(A,y))

def inv(A):
    n=len(A)
    a=[list(map(F,row))+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if a[k][j])
        a[j],a[k]=a[k],a[j]
        b=a[j][j]
        a[j]=[x/b for x in a[j]]
        for k in range(n):
            if k!=j and a[k][j]:
                b=a[k][j]
                a[k]=[x-b*y for x,y in zip(a[k],a[j])]
    return tuple(tuple(row[n:]) for row in a)

def times(a,b):
    c={}
    for i,x in a.items():
        for j,y in b.items():
            c[i+j]=c.get(i+j,0)+x*y
    return c

def powp(a,n):
    c={0:1}
    for _ in range(n):
        c=times(c,a)
    return c


def overlap_words():
    words=tally=0
    for w in product(range(3),repeat=10):
        rare=10-sum(w)
        if abs(rare)>1 or w[0]!=w[1] or w[2]==w[3]:
            continue
        words+=1
        val=(1,4,4)[rare+1]**2
        for label in w:
            val*=(1,4,4)[label]
        tally+=val
    return words,tally

U=(1,0,0,0,0)
u_lifts=((1,0,-1,1),(0,1,0,0))
for a,lifts in zip((P,Q,PQ),C_lifts):
    assert [matvec(a,t) for t in lifts]==[E2,E3]
for a,u in zip((P,Q),u_lifts):
    assert matvec(a,u)==U

# The two genuine joint witnesses: actual shared positions 1,...,10,
# directions -1,0,1, both rare names 0.
left=(0,0,0,0,-1,0,1,0,0,0)
right=(0,0,0,0,0,-1,1,0,0,0)
assert all(sum(w)==0 and w[0]==w[1] and w[2]==w[3] for w in (left,right))
assert (left[4],right[4],left[5],right[5])==(-1,0,0,-1)
# At the two conflicting blocks the entire holdout y_* is the common
# primitive u output at site 5 and the common primitive w2 at all others.
def emit(w,slot,coeff):
    a=(P,Q,PQ)[w[slot]+1]
    return matvec(a,coeff)
for w in (left,right):
    for k,i in enumerate(w):
        lift=u_lifts[i+1] if k==4 else C_lifts[i+1][0]
        assert emit(w,k,lift)==(U if k==4 else E2)

count, t=overlap_words()
A={-1:1,0:4,1:4}
B={-2:1,0:16,2:16}
R={-1:1,0:16,1:16}
A2=powp(A,2)
assert t==times(times(R,powp(A,6)),times(B,{i:z-B.get(i,0) for i,z in A2.items()}))[0]
assert (count,t)==(5350,1100627968)
added=(F(3,16)**12)*t
assert added==F(35700612057,17179869184)
print("balanced added whole-source words",count,"weighted tally",t,"norm-gap lower bound",added)

seen=set()
result=[]
for pi in permutations(range(4)):
    G=tuple(tuple(base[i][j] for j in pi) for i in pi)
    if G in seen:
        continue
    seen.add(G)
    assert tuple(mulform(G,l[0],l[0]) for l in C_lifts)==(F(16,3),F(4,3),F(4,3))
    mus=[]
    energies=[]
    for w in (left,right):
        color=w[4]+1
        basis=C_lifts[color]
        u=u_lifts[color]
        small=tuple(tuple(mulform(G,x,y) for y in basis) for x in basis)
        coeff=matvec(inv(small),tuple(mulform(G,x,u) for x in basis))
        # Individually optimal extension evaluates w2 to 1 on every
        # other site, so its value on the full holdout is this coefficient.
        mus.append(coeff[0])
        ans=mulform(G,u,u) * F(4,3)**2  # both unchanged rare labels are 0
        for k,i in enumerate(w):
            if k!=4:
                w2src=C_lifts[i+1][0]
                ans*=mulform(G,w2src,w2src)
        energies.append(ans)
    excess=(mus[0]-mus[1])**2 / sum(energies)
    assert excess>0
    result.append((tuple(mus),sum(energies),excess))
    print("spectator order",pi,"holdout comparisons",*mus,
          "normalized energy sum",sum(energies),"pre/post gap lower bound",excess)
assert len(result)==3
assert result==[
    ((F(11,13),F(-1)), F(159383552,531441), F(4782969,420872192)),
    ((F(5,7),F(-1)), F(109051904,531441), F(4782969,333971456)),
    ((F(8,13),F(-3,4)), F(109051904,531441), F(2678994081,294876348416)),
]
print("ordinary preimages verified on all local factors; both real gaps strict")
