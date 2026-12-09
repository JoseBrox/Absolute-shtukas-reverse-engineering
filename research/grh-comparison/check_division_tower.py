"""Exact congruences for the complete elliptic division group at 96/215."""
from math import comb
from itertools import product


def multiply(x, y, n):
    return [[sum(a*b for a,b in zip(row,col)) % n for col in zip(*y)] for row in x]


def sym(basis,n):
    a,b,c,d=basis
    return [[sum(comb(4-j,s)*comb(j,t)*a**(4-j-s)*c**s*b**(j-t)*d**t
                 for s in range(5-j) for t in range(j+1) if s+t==i) % n
             for j in range(5)] for i in range(5)]


def dual(g,n):
    a,b,c,d=g
    u=pow(a*d-b*c,-1,n)
    return list(map(list,zip(*sym((u*d,-u*b,-u*c,u*a),n))))


def congruence_lengths(rows,n):
    """Smith pivot valuations smaller than log2(n) over Z/n."""
    vals=[]
    while rows and rows[0]:
        nonzero=[((x&-x),i,j) for i,row in enumerate(rows) for j,x in enumerate(row) if x%n]
        if not nonzero:break
        d,i,j=min(nonzero)
        rows[0],rows[i]=rows[i],rows[0]
        for row in rows:row[0],row[j]=row[j],row[0]
        u=pow(rows[0][0]//d,-1,n//d)
        pivot=[(x*u)%n for x in rows[0]]
        assert pivot[0]==d and all(x%d==0 for x in pivot)
        rows=[[(v-row[0]//d*w)%n for v,w in zip(row[1:],pivot[1:])] for row in rows[1:]]
        vals.append(d.bit_length()-1)
    return vals


def relators(n):
    identity=[[int(i==j) for j in range(5)] for i in range(5)]
    neutral=identity,[[0]*20 for _ in range(5)]
    def mul(f,g):
        a,b=f;c,d=g
        return multiply(a,c,n),[[(v+w)%n for v,w in zip(row,col)] for row,col in zip(b,multiply(a,d,n))]
    def prod(*terms):
        value=neutral
        for g in terms:value=mul(value,g)
        return value
    def power(g,k):
        value=neutral
        while k:
            if k%2:value=mul(value,g)
            g=mul(g,g)
            k//=2
        return value
    # Power 2n annihilates each generator in the universal affine lifts here.
    exponent=2*n
    def inv(g):
        v=power(g,exponent-1)
        assert mul(v,g)==neutral
        return v
    def comm(f,g):return prod(f,g,inv(f),inv(g))
    A,B,C,D=[(dual(g,n),[[int(j==5*k+i) for j in range(20)] for i in range(5)])
             for k,g in enumerate([(-1,0,0,1),(1,2,0,1),(1,0,2,1),(5,0,0,1)])]
    m=(-pow(5,-1,exponent))%exponent
    H=prod(power(C,m),B,C,power(B,m))
    Z=prod(D,D,inv(H))
    rs=[prod(A,A),comm(A,D),prod(A,B,A,B),prod(A,C,A,C),
        prod(D,B,inv(D),power(inv(B),5)),prod(D,power(C,5),inv(D),inv(C))]
    rs += [comm(Z,g) for g in (A,B,C,D)]
    assert all(a==identity for a,b in rs)
    return [row for a,b in rs for row in b]


def check_positive_eight():
    """The specified generator values extend on the full elliptic E[16] group."""
    from collections import deque
    gs=[(-1,0,0,1),(1,2,0,1),(1,0,2,1),(5,0,0,1)]
    def times(f,g):
        a,b,c,d=f;x,y,z,w=g
        return tuple(v%16 for v in (a*x+b*z,a*y+b*w,c*x+d*z,c*y+d*w))
    identity=(1,0,0,1)
    seen={identity:(0,)*5}
    queue=deque([identity])
    while queue:
        f=queue.popleft()
        rho=dual(f,8)
        for j,g in enumerate(gs):
            h=times(f,g)
            v=tuple((seen[f][i]+(rho[i][1] if j==2 else 0))%8 for i in range(5))
            if h in seen:
                assert v==seen[h]
            else:
                seen[h]=v
                queue.append(h)
    assert len(seen)==2048
    for (a,b,c,d),v in seen.items():
        assert tuple(x%2 for x in v)==(0,c//2%2,0,0,0)
    print("Cayley edges checked for the extra mod-eight direction:",4*len(seen))


def primal(j,d,unit,one,la,symbols,step):
    v=[0]*5
    if step==1 and j%2:
        v[j-1],v[j],v[j+1]=symbols(one,d),symbols(-1,d),symbols(la,d)
    if step==2 and j==2:
        v[0]=v[1]=symbols(one,d)
        v[3]=v[4]=symbols(la,d)
    return sum(x<<(7*i) for i,x in enumerate(v))


def check_primal():
    from check_gt_pencil_fiber import UNITS,ONE_MINUS,LAMBDA,symbols,rank
    cols=lambda step,js:[primal(j,d,UNITS,ONE_MINUS,LAMBDA,symbols,step) for j in js for d in UNITS]
    first=cols(1,range(5))
    assert rank(first)==14 and rank(first+cols(2,(0,2,4)))==17
    # All choices of mod-eight lift of all eight actual elliptic mod-four matrices.
    for a,b,c in product(range(2),repeat=3):
        for h in product((0,4),repeat=4):
            aa,bb,cc,dd=g=[x+y for x,y in zip((1+2*a,2*b,2*c,1),h)]
            mat=sym(g,8);det=aa*dd-bb*cc
            for j in (0,2,4):
                adj=[det*(mat[i][j]-int(i==j))%8 for i in range(5)]
                assert adj==([4*b,4*b,0,4*c,4*c] if j==2 else [0]*5)
    print("primal primary and joint cup ranks: 14, 17")


if __name__=="__main__":
    for n in (4,8,16):
        vals=congruence_lengths(relators(n),n)
        assert 20-len(vals)==(5 if n==16 else 6)
        print("modulus",n,"nonzero Smith pivot valuations",vals,"residual dimension",20-len(vals))
    check_positive_eight()
    check_primal()
