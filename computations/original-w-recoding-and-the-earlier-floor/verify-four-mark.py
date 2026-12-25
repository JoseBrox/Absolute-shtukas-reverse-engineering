from fractions import Fraction as Q
from itertools import product


def transpose(A):
    return tuple(zip(*A))


def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in transpose(B)) for r in A)


def add(A,B):
    return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(A,B))


def scale(a,A):
    return tuple(tuple(a*x for x in r) for r in A)


def diagonal(d):
    return tuple(tuple(x if i==j else 0 for j in range(len(d))) for i,x in enumerate(d))


def basis(n,i):
    return diagonal(tuple(int(j==i) for j in range(n)))


def inv_upper(U):
    D=[[0]*len(U) for _ in U]
    for j in range(len(U)):
        for i in reversed(range(len(U))):
            D[i][j]=(i==j)-sum(U[i][k]*D[k][j] for k in range(i+1,len(U)))
    return tuple(tuple(r) for r in D)


def check_positive(A):
    A=[list(map(Q,l)) for l in A]
    for i in range(len(A)):
        if A[i][i]<=0:return False
        for j in range(i+1,len(A)):
            c=A[j][i]/A[i][i]
            A[j]=[u-c*v for u,v in zip(A[j],A[i])]
    return True


r=Q(1,192000000)
sep=0
for a,t,b,c,e in product((Q(42,100),Q(44,100)),(Q(95,100),Q(98,100)),
                         (129,256),(17,63),(-1,0,1)):
    delta=r/b
    theta=e*delta/(8*c)
    s=a-2*r;v=t-2*r
    full=(a-r/2-theta,a+r/2+theta)
    A=(full[0],full[0]+delta+2*theta)
    B=(A[1],full[1]);T=(t-r+theta,t+r-theta)
    assert 0<s<full[0]<A[1]<full[1]<v<T[0]<T[1]
    sep+=1

for a,b in product((0,1),repeat=2):
    g=lambda u,v:(u,u^v)
    z=q=g(a,b)
    assert g(*z)==(a,b)
    assert (z[0],z[1],z[0]^z[1])==(a,a^b,b)

triang=0
for n,seed in product((2,3,4,5),range(5)):
    U=tuple(tuple(0 if i>j else 1 if i==j else ((3*i+7*j+seed)%7)-3
                  for j in range(n)) for i in range(n))
    D=diagonal(tuple((-1)**(i+seed//2) for i in range(n)))
    g=mm(mm(U,D),inv_upper(U))
    E=[basis(n,i) for i in range(n)]
    assert mm(g,g)==diagonal((1,)*n)
    levels={(i,j):mm(mm(E[i],g),E[j]) for i,j in product(range(n),repeat=2)}
    for i,j in product(range(n),repeat=2):
        Q1=levels[i,j]
        if i>j:assert not any(x for R in Q1 for x in R)
        if i==j:assert mm(Q1,Q1)==E[i]
        # Three same-grade runs reduce exactly to parity at both ends.
        if i<j:
            W=mm(mm(levels[i,i],Q1),mm(levels[j,j],levels[j,j]))
            assert W==mm(levels[i,i],Q1)
        triang+=1

# In a genuine finite calculation saturation must be taken in the ambient module,
# not in the original unclosed Z-span. These are exact basis templates only.
sat=0
for n,h,m,a,b in product((3,4),(1,2,3),(1,2),(0,1,2),(0,2,4)):
    if m>=n:continue
    mod=3**h
    U=tuple(tuple(0 if i>j else 1 if i==j else (2*i+3*j)%5-2
                  for j in range(n)) for i in range(n))
    V=inv_upper(U)
    def image(p):
        return tuple(sum(u*x for u,x in zip(row,p))%mod for row in U)
    imgs=set()
    uns=set()
    for val in product(range(mod),repeat=m):
        seed=val+(0,)*(n-m)
        rep=image(seed)
        assert tuple(sum(u*x for u,x in zip(row,rep))%mod for row in V)==seed
        imgs.add(rep)
        scaled=tuple(v*3**(a if i==0 else b) for i,v in enumerate(val))+(0,)*(n-m)
        uns.add(image(scaled))
    assert len(imgs)==mod**m and len(uns)==3**sum(max(0,h-(a if i==0 else b)) for i in range(m))
    assert uns<=imgs
    sat+=1

metrics=0
S=((0,0,1,0),(0,0,0,1),(1,0,0,0),(0,1,0,0))
for a,b,c,d,e in product(range(-1,2),repeat=5):
    G=((Q(3),Q(a,2)),(Q(a,2),Q(4)))
    C=((Q(b,3),Q(c,2)),(Q(d,2),Q(e,3)))
    block=tuple(G[i]+C[i] for i in range(2))+tuple(transpose(C)[i]+G[i] for i in range(2))
    invariant=mm(mm(transpose(S),block),S)==block
    assert invariant==(C==transpose(C))
    if invariant:
        assert check_positive(block)==(check_positive(add(G,C)) and check_positive(add(G,scale(-1,C))))
    metrics+=1

rows=0
for prime,h,a,b,c in product((2,3,7),(1,2,3),range(-1,2),(-2,1),(-1,1)):
    z=(a,b,c);pa=(a,0,0);H=(0,b,0);rb=(0,0,c)
    plus=lambda *args:tuple(sum(x) for x in zip(*args))
    times=lambda a,x:tuple(a*u for u in x)
    A,B,C,D,E,F=times(-3,pa),rb,times(6,pa),(0,0,0),plus(times(-1,z),times(-2,pa)),times(3,z)
    q=prime**h
    out=(plus(A,B,C,E),plus(times(2,A),C,D),plus(C,times(3,E),F))
    assert tuple(tuple(x%q for x in line) for line in out)==(
            tuple(x%q for x in times(-1,H)),(0,0,0),(0,0,0))
    rows+=1

print(f"{sep} fixed original separator guards; 4 literal recodings; {triang} finite triangular closure checks")
print(f"{sat} exact primitive vs ambient reduction controls; {metrics} four-mark Gram checks; {rows} literal paid row checks")
print("No simultaneous native ambient W Gram asserted.")
