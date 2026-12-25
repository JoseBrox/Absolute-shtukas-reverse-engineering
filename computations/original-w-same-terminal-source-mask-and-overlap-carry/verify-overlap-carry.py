from fractions import Fraction as Q
from itertools import product


def transpose(A):
    return tuple(zip(*A))


def mm(A,B):
    return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in transpose(B)) for r in A)


def determinant(A):
    A=[list(map(Q,l)) for l in A]
    out=Q(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None:return Q(0)
        if k!=i:
            A[k],A[i]=A[i],A[k];out=-out
        out*=A[i][i]
        for j in range(i+1,len(A)):
            c=A[j][i]/A[i][i]
            A[j]=[x-c*y for x,y in zip(A[j],A[i])]
    return out


const=0
for b in (0,1,2,3,7,10,30):
    width=6+b
    A=((1,-1,0,0,0,0)+(0,)*b,(0,0,1,-1,0,0)+(0,)*b,
       (1,0,-1,0,-1,-1)+(0,)*b)
    A+=tuple(tuple((i==0)-(i==6+j) for i in range(width)) for j in range(b))
    V=A+((0,0,1,0,0,0)+(0,)*b,)
    for B,target in ((A,2**b*(11*b+39)),(V,2**b*(17*b+61))):
        G=mm(B,transpose(B))
        assert determinant(tuple(tuple(x+(i==j) for j,x in enumerate(r)) for i,r in enumerate(G)))==target
        const+=1


def power_index(n,p):
    k=0
    while n>1:
        assert n%p==0
        n//=p;k+=1
    return k


# A rank-one stock with ordinary gluing but actual high-depth transfer
# changes the fresh images through differing ambient coordinate floors.
carry=full=0
for p,j,k,a,b,K in product((2,3),(1,2,3),(0,1,2,3),
                            (0,1,2),(0,1,2),(0,1,2,4,7)):
    if p**(j+k)>81:continue
    M=p**(j+k); m=p**j
    tstep=p**max(j+k-K,0)
    image=set()
    for x in range(M):
        for d in range(M//tstep):
            y=(x+d*tstep)%M
            image.add(((p**a*x)%m,(p**K*x)%m,(p**b*y)%m))
    usual={((p**a*x)%m,(p**K*x)%m,(p**b*x)%m) for x in range(m)}
    common=set(usual)  # ordinary overlap equality on these two source coordinates.
    assert common<=image
    floorA=max(0,j-min(a,K));floorB=max(0,j-min(b,K))
    d_exponent=K+min(floorA,floorB)
    RHS=max(0,d_exponent-max(K,j+k))
    assert power_index(len(image)//len(common),p)==RHS
    assert RHS<=min(K,j+k)-min(K,k)
    assert Q(RHS)<=Q(j,j+k)*K
    if a==0 and b==0:
        assert RHS==min(j,max(K-k,0))
        full+=1
    if k>=K:
        assert image==usual
    carry+=1

# Test the kernel of (4), too: here the common ordinary image can be
# strictly smaller than ordinary compatibility on genuine ambient reductions.
mixed=0
for p,j,k,K,a,b in product((2,3,5),(1,2),(0,1),(1,2),(0,1),(0,1)):
    M=p**(j+k);m=p**j
    if M>27:continue
    L={(p**a*s%M,p**K*t%M) for s,t in product(range(M),repeat=2)}
    R={(p**K*t%M,p**b*s%M) for s,t in product(range(M),repeat=2)}
    graph={(x%m,o%m,z%m) for (x,o) in L for (op,z) in R if o==op}
    ordinary={(p**a*s%m,p**K*t%m,p**b*u%m) for s,t,u in product(range(m),repeat=3)}
    common={(p**a*s%m,p**K*t%m,p**b*s%m) for s,t in product(range(m),repeat=2)}
    assert common<=ordinary<=graph
    assert power_index(len(graph)//len(common),p)==(
        power_index(len(graph)//len(ordinary),p)+power_index(len(ordinary)//len(common),p))
    assert graph==ordinary  # independent ordinary wings; no carry obstruction in this control.
    mixed+=1

print(f"{const} exact native presentation determinant controls; {carry} higher-depth subgroup checks, including {full} sharp conductor examples")
print(f"{mixed} ordinary-vs-fresh quotient checks; no native W sign or conductor evaluated")
