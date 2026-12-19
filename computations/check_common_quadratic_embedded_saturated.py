"""CP407 actual matched-input comparison of embedded and saturated products."""
from itertools import product

from check_literal_bit_pasting import W, P, E, word

decode = dict(zip((3,5,6,9,10,12), "abcdef"))
names = {''.join(sorted(decode[x] for x in t)): j for j,t in enumerate(E)}
p,q=(0,1,2,3),(0,2,1,3)
labs=tuple(names[x] for x in ("cd","be","af"))
for g in ((0,2,1,3),(0,1,3,2),(0,3,2,1)):
    p,q=tuple(g[i] for i in p),tuple(g[i] for i in q)
    labs=tuple(next(j for j,t in enumerate(E) if t=={word(g,x) for x in E[l]})
               for l in labs)
assert (p,q)==((0,1,3,2),(0,3,1,2))
assert labs==tuple(names[x] for x in ("be","cd","af"))
for chart,label,k,slots in ((p,labs[0],4,(1,2)),(q,labs[0],4,(1,2)),
                            (p,labs[1],5,(0,3)),(q,labs[2],5,(0,3))):
    assert tuple(W[chart].index(i) for i in P[chart][(label,k)])==slots

cap=63
def masks(embedded):
    sem=({2*j+7*i for i in range(10) for j in range(7)}
         if embedded else set(range(cap)))
    I=lambda k:{e+2*k for e in sem if e+2*k<cap}
    up=lambda M,k:{e+k for e in M if e+k<cap}
    J4=up(I(8),7)|I(11)
    J5=up(I(10),7)|I(12)
    C=I(7)-J5
    D=I(7)-J4
    K=J4-J5
    H=up(I(8),7)-J5
    Kp=up(H,2)-J5
    return I,J4,J5,C,D,K,H,Kp

IB,J4B,J5B,CB,DB,KB,HB,WB=masks(True)
IT,J4T,J5T,CT,DT,KT,HT,WT=masks(False)
assert J4B<=J4T and J5B<=J5T and min(J4T)==22
assert (KB,HB,WB)==({22,23,25},{23,25},{25})
assert (KT,HT,WT)==({22,23},{23},set())
assert 9 in IT(4)-IB(4) and 15 in IT(7)-IB(7)
assert {8,10} <= IB(4) and 14 in IB(7)
assert {17,19} <= DT
assert {22,23} == KB & CT and {25} == KB & J5T
assert 25 not in KT
assert {(x+y) for x,y in product(IB(7),IB(4)) if x+y in KB} == {22}
assert {(x+y) for x,y in product(IT(7),IT(4)) if x+y in KT} == {22,23}
assert 23==8+15==9+14 and 25==7+8+10

# Physical seven-slot U-order. Scalar controls replay actual inputs in
# a Z/2^h coefficient factor; the same monic ideal calculations work over O.
n=2**8
zero=(0,)*7
def monomial(e,c=1):
    d,j=divmod(e,7)
    return tuple(c*6**d%n if i==j else 0 for i in range(7))
def add(a,b):
    return tuple((x+y)%n for x,y in zip(a,b))
def sc(k,a):
    return tuple(k*x%n for x in a)
def mul(a,b):
    z=[0]*7
    for i,j in product(range(7),repeat=2):
        d,k=divmod(i+j,7)
        z[k]+=a[i]*b[j]*6**d
    return tuple(x%n for x in z)
def wordprod(A,B):
    return tuple(mul(x,y) for x,y in zip(A,B))
def pairtotal(A):
    return add(*A)
def phasebit(x,e):
    d,j=divmod(e,7)
    # This is extraction at the named coefficient residue. For each
    # product class in this check no lower coefficient in that slot occurs.
    return (x[j]>>d)&1
def clip(x,N):
    return tuple(c % (2**max(0,(N-j+6)//7)) for j,c in enumerate(x))
def read(A,cap):
    return tuple(clip(x,cap) for x in A)

w=monomial(2)
def whole(z,nu,rho,first_A):
    # This realizes an original old E profile: all original totals w*z.
    v=add(monomial(8,nu),monomial(10,rho))
    D=(v,add(z,sc(-1,v)))
    old_total=mul(w,z)
    a=monomial(8,first_A)
    A=(a,add(old_total,sc(-1,a)))
    R=(zero,old_total)
    # After the known type-changing reset.
    return D,tuple(mul(w,x) for x in A),R,A

def records(prof,S,L,R):
    return tuple(read(prof[i],c) for i,c in enumerate((S,L,R)))

def quadratic(prof1,prof2,mode):
    q=sc(-1,pairtotal(wordprod(prof1[0],prof2[0])))
    ap=pairtotal(wordprod(prof1[3],prof2[3]))
    wde=mul(w,ap)
    es=(22,23,25) if mode=='B' else (22,23)
    return tuple(phasebit(q,i) for i in es), phasebit(wde,25) if mode=='B' else 0

# Sealing any one of the three raw readouts stops the unique new
# saturated total phase. Monic original/converted profiles are checked.
matched_checks=0
for S,L,R in product(range(15,21),range(13,22),range(13,22)):
    z=monomial(14)
    B=whole(z,1,1,1)
    T=whole(add(z,monomial(15)),1,1,1)
    assert (records(B,S,L,R)==records(T,S,L,R)) == (S==15 and L<=19 and R<=17)
    matched_checks+=1

# Construct every permitted joint tag tuple in one scalar factor,
# evaluating the actual products (including separate high B long defect)
# and literal clipped inputs at all three adjacent fixture caps.
expected_sizes={14:64,15:32,16:16}
for S in (14,15,16):
    seen=set()
    for uB,bB,dB,kB,uT,bT in product(range(2),repeat=6):
        if S>=15 and uB!=uT:
            continue
        if S>=16 and bB!=bT:
            continue
        b1=whole(monomial(14,uB),bB,dB,kB)
        b2=whole(zero,1,0,1)
        t1=whole(add(monomial(14,uT),monomial(15,bT^bB)),bB,dB,kB)
        t2=whole(zero,1,0,1)
        assert records(b1,S,14,14)==records(t1,S,14,14)
        assert records(b2,S,14,14)==records(t2,S,14,14)
        obsB,k=quadratic(b1,b2,'B')
        obsT,k0=quadratic(t1,t2,'T')
        assert (obsB,k,obsT,k0)==((uB,bB,dB),kB,(uT,bT),0)
        mapped,_=quadratic(b1,b2,'T')
        assert mapped==(uB,bB)
        seen.add((obsB,k,obsT))
    assert len(seen)==expected_sizes[S]

# Adversarial check of the conditional formula with fixed B coefficients;
# neither saturated hidden degree-15 total is determined by the short
# raw cap 15. Its effect on the middle tag is independent of the two
# old high labels.
fibres=0
for l1,l2,v1,v2,r1,r2,k1 in product(range(2),repeat=7):
    b1=whole(monomial(14,l1),v1,r1,k1)
    b2=whole(monomial(14,l2),v2,r2,1)
    obsB,kB=quadratic(b1,b2,'B')
    for free1,free2 in product((False,True),repeat=2):
        found=set()
        L1,L2=(14 if free1 else 20),(14 if free2 else 20)
        for u1,u2 in product(range(2),repeat=2):
            t1=whole(add(monomial(14,l1),monomial(15,u1)),v1,r1,k1)
            t2=whole(add(monomial(14,l2),monomial(15,u2)),v2,r2,1)
            if records(b1,15,L1,14)!=records(t1,15,L1,14) or \
               records(b2,15,L2,14)!=records(t2,15,L2,14):
                continue
            obsT,kT=quadratic(t1,t2,'T')
            assert obsT==(obsB[0],obsB[1]^(u1*v2)^(u2*v1)) and kT==0
            found.add(obsT[1]^obsB[1])
        assert found=={0,1} if (free1 and v2) or (free2 and v1) else found=={0}
        fibres+=1
print(f'CP407 actual carried pairs; {matched_checks} matched raw cap profiles, '
      f'{fibres} conditional drift fibres, three complete adjacent joint '
      'images and two independent embedded high tags passed.')
