"""Simultaneous first division in the discrete fine Selmer group on E_96/215."""
from itertools import product
from math import comb
from check_gt_pencil_fiber import UNITS, local_squareclass_at_two
from check_tame8 import pack, punit, sym4, local_char
from check_strict_sixty_four import PLACES, unit_log, matrix
from check_strict_thirty_two import LAM, SWAP, dyadic_unit

# Nonzero entries in primal positions 0,2,4, in multiplicative notation.
BASIS=((-1,1,1),(7,1,1),(17,1,1),(1,-1,1),(1,714,1),
       (215,1290,1),(1,1,-1),(1,15,15),(215,15,86))
INPUTS=[(j,d) for j in range(5) for d in UNITS]


def rref(rows):
    piv={}
    for v in rows:
        while v:
            k=v.bit_length()-1
            if k not in piv:
                piv[k]=v
                break
            v^=piv[k]
    for k in sorted(piv):
        for j in piv:
            if j>k and (piv[j]>>k)&1:piv[j]^=piv[k]
    return tuple(piv[k] for k in sorted(piv))


def law(j,d,p):
    def local(q):
        if p==2:return local_squareclass_at_two(q)
        a,b=punit(q,p)
        return (int(pow(b,(p-1)//2,p)!=1) | ((a%2)<<1))
    if p in (2,3,7,43):
        n=3 if p==2 else 2
        a,b,c=(local(q) for q in (-1,25585,1290))
        masks=[a,b|(c<<(2*n)),a<<(2*n),(b<<(2*n))|(c<<(4*n)),a<<(4*n)]
        span=rref(masks)
        assert len(span)==5
        v=local(d)<<(n*j)
        for t in reversed(span):
            if (v>>(t.bit_length()-1))&1:v^=t
        return v
    if p=='real':return int(j%2 and d<0)<<j
    t,B=PLACES[p]
    f,i=local_char(d,p,t)
    L=[row[j] for row in sym4(B,2)]
    a=[z*f for z in L];b=[z*i for z in L]
    return (pack((b[1]^a[2],b[3],b[4],a[1],a[3])) if p==5 else
            pack((b[4],a[1],a[2],a[3],a[4])))


def local_fine(j,d):
    return sum(law(j,d,p)<<(15*i) for i,p in enumerate((2,3,5,7,17,43,'real')))


def coarse():
    allcols=[local_fine(j,d) for j,d in INPUTS]
    assert len(rref(allcols))==26
    def unitbits(d):return pack([int(d<0)]+[int(d%p==0) for p in UNITS[1:]])
    vectors=[sum(unitbits(d)<<(14*j) for j,d in enumerate(xs)) for xs in BASIS]
    assert len(rref(vectors))==9
    for d,e,f in BASIS:assert (local_fine(0,d)^local_fine(2,e)^local_fine(4,f))==0


def null_rows(A,mod):
    """Integer row operations returning the bottom rows of U with UA=0 mod mod."""
    size=len(A)
    rows=[[x%mod for x in row]+[int(i==j) for j in range(size)] for i,row in enumerate(A)]
    for k in range(5):
        d,i,j=min((x&-x,i,j) for i in range(k,size) for j in range(k,5) if (x:=rows[i][j]))
        rows[k],rows[i]=rows[i],rows[k]
        for row in rows:row[k],row[j]=row[j],row[k]
        fac=pow(rows[k][k]//d,-1,mod//d)
        pivot=[x*fac%mod for x in rows[k]]
        for i in range(k+1,size):
            f=rows[i][k]//d
            rows[i]=[(a-f*b)%mod for a,b in zip(rows[i],pivot)]
    assert all(not any(row[:5]) for row in rows[5:])
    return [row[5:] for row in rows[5:]]


def simultaneous(q,values):
    def col(x,scale):
        vals=[sum(a*b for a,b in zip(row,x))%4 for row in q]
        assert all(v%scale==0 for v in vals)
        return pack([v//scale for v in vals])
    cols=[col(values([(0,d),(2,e),(4,f)]),2) for d,e,f in BASIS]
    cols.extend(col(values([(j,d)]),1) for j,d in INPUTS)
    return rref([pack([c>>i for c in cols]) for i in range(len(q))])


def tame(p,t_sign,f_sign):
    t,B=PLACES[p]
    t=t*t_sign/16
    S=sym4(B,4)
    q=null_rows(matrix(p),16)
    def values(pairs):
        out=[0]*10
        for j,d in pairs:
            v,b=punit(d,p);_,c=punit(t,p)
            k=f_sign*unit_log(b*pow(c,-v,p)%p,p)
            for i,row in enumerate(S):
                out[i]+=k*row[j];out[i+5]+=v*row[j]
        return out
    return simultaneous(q,values)


def dyadic():
    S=sym4(SWAP,4)
    generators=((7,0,0),(5,1,0),(1,2,0),(1,0,1))
    def k(d,g,a,b):
        s,v,e=dyadic_unit(d);return s*((g-1)//2)+v*a+e*b
    A=[]
    for g,a,b in generators:
        off=2*k(LAM/16,g,a,b)
        M=sym4((g,off,0,1),8)
        A.extend([[(g*z-int(i==j))//2 for j,z in enumerate(row)] for i,row in enumerate(M)])
    q=null_rows(A,4)
    def values(pairs):
        return [sum(S[i][j]*k(d,g,a,b) for j,d in pairs)
                for g,a,b in generators for i in range(5)]
    return simultaneous(q,values)


if __name__=="__main__":
    coarse()
    spaces={dyadic()}
    for p in (5,7,43):
        local={tame(p,s,f) for s in ((1,-1) if p==5 else (1,)) for f in (1,-1)}
        spaces={rref(a+b) for a,b in product(spaces,local)}
    assert len(spaces)==2
    for spc in spaces:
        assert [x for x in spc if x < (1<<9)]==[0x006,0x180]
    print("Nine primary fine preimages; two projected obstructions in every local orientation.")
