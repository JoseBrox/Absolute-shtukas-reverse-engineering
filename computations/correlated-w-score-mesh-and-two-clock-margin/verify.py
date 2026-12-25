from fractions import Fraction as Q
from random import Random

rng=Random(270404)
assert all(((j//2) in (0,1,2)) for j in range(6))
right=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
qright=(2,3,7,2,3,7)
assert tuple((1,q) for q in qright)==((1,2),(1,3),(1,7),(1,2),(1,3),(1,7))

# Finite arithmetic controls, not finite physical/W score models.
grid_count=0
for k in range(1,7):
    step=Q(1,2**k)
    for n in (1,2,4,19):
        for _ in range(80):
            b=[(Q(rng.randrange(-801,802),256),Q(rng.randrange(-801,802),256)) for __ in range(n)]
            u,v=(Q(rng.randrange(-801,802),256) for __ in range(2))
            a,c=map(max,zip(*b))
            assert all(u>=x and v>=y for x,y in b)==(u>=a and v>=c)
            lo=lambda x: (x//step)*step
            hi=lambda x: -lo(-x)
            assert all(x-step<=lo(x)<=x<=hi(x)<=x+step for x in (a,c))
            assert not (u>=a+step and v>=c+step) or (u>=hi(a) and v>=hi(c))
            assert not (u>=hi(a) and v>=hi(c)) or (u>=a and v>=c)
            assert not (u>=a and v>=c) or (u>=lo(a) and v>=lo(c))
            assert not (u>=lo(a) and v>=lo(c)) or (u>=a-step and v>=c-step)
            grid_count+=1

n=13
add=lambda a,b,m: tuple((x+y)%m for x,y in zip(a,b))
mul=lambda k,a,m: tuple(k*x%m for x in a)
sub=lambda a,b,m: add(a,mul(-1,b,m),m)
tail=lambda x,i: (0,)*i+x[i:]
head=lambda x,i: x[:i]+(0,)*(n-i)
cell=lambda x,i: tuple(t if j==i else 0 for j,t in enumerate(x))
zero=(0,)*n
def late(x,m):
    x=list(x)
    for i,c,j in ((2,2,11),(8,1,11),(3,1,12),(6,-2,12)):
        x[i]=(x[i]+c*x[j])%m
    return tuple(x)
def source_out(s,m):
    return tuple(tuple(sum(right[i][j]*s[i][k] for i in range(6))%m
                       for k in range(n)) for j in range(3))
def forced(y,m):
    y1,y2,y3=y
    f=late(tail(y3,11),m)
    w=sub(y3,f,m)
    a=head(add(add(mul(-3,y1,m),mul(2,y2,m),m),w,m),3)
    c=sub(head(y2,7),mul(2,a,m),m)
    d=tail(y2,7)
    return (a,c,d,f,sub(sub(y1,a,m),c,m),sub(w,c,m))
case_count=0
for m in (2,3,9,27,5,7,49):
    valid,invalid=0,0
    for _ in range(160):
        # One variable in each lost strip; random zeros ensure many survivors.
        def word(lo,hi):
            return tuple(rng.randrange(m) if lo<=i<=hi and rng.randrange(3)==0 else 0 for i in range(n))
        a,b,c,d,e,f=word(0,1),word(3,12),word(0,5),word(7,12),word(0,9),late(word(11,12),m)
        tup=(a,b,c,d,e,f)
        y=source_out(tup,m)
        A,C,D,F,x,g=forced(y,m)
        assert (A,C,D,F,x,g)==(a,c,d,f,add(b,e,m),mul(3,e,m))
        paid_b=(3*x[3]-g[3])%m
        paid_e=g[9]
        assert paid_b==3*b[3]%m and paid_e==3*e[9]%m
        looks_good=not any((A[1],C[5],D[7],F[11],paid_b,paid_e))
        # Independent elimination: enumerate all E choices per active grade.
        solving=not any((A[1],C[5],D[7],F[11])) and all(
            any(3*v%m==g[j] and (j<=8 or v==0) and (j>=4 or v==x[j])
                for v in range(m)) for j in range(n))
        assert solving==looks_good
        if solving:
            bnew=add(sub(b,cell(b,3),m),cell(e,9),m)
            enew=add(sub(e,cell(e,9),m),cell(b,3),m)
            assert bnew[:4]==(0,)*4 and enew[9:]==(0,)*4
            assert source_out((a,bnew,c,d,enew,f),m)==y
            valid+=1
        else:
            invalid+=1
        case_count+=1
    assert valid>0 and invalid>0

# Exact unit and paid distinction in the same fixed target/control.
for m,paid in ((3,0),(9,3),(27,3),(5,3)):
    v=tuple(1 if i==3 else 0 for i in range(n))
    w=late(tuple(1 if i==11 else 0 for i in range(n)),m)
    a,c,d,f,x,g=forced(source_out((zero,v,zero,zero,zero,w),m),m)
    assert (3*x[3]-g[3])%m==paid and f[11]==1
print(f"Exact correlated-cut floor/ceiling controls: {grid_count}; inclusive endpoints.")
print(f"Full W coefficient and oblique-frame arithmetic controls: {case_count}; independent fresh elimination.")
print("Unit and paid strips separated at mod 3/9; no finite word/metric claim.")
