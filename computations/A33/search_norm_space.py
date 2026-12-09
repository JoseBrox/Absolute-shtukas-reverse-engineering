"""Certify a local obstruction statement for quadratic S-units."""
from math import gcd, isqrt
from check_norm_lift import D, S, PLACES, verified_local, smooth_class


def reduce(v, coeff, piv):
    while v and v.bit_length() in piv:
        w, z = piv[v.bit_length()]
        v ^= w
        coeff ^= z
    return v, coeff


def split_tests():
    probes=[]
    for p in range(11,601,2):
        if p in S or any(p%i==0 for i in range(3,isqrt(p)+1,2)):
            continue
        r=next((x for x in range(1,p) if (x*x-D)%p==0),0)
        if r:
            probes.extend([(p,r),(p,-r)])
    return probes


def main():
    small = {13:(25,1),19:(7,1),23:(43,1),29:(23,1),31:(17,1),
             41:(85,3),47:(7,5),71:(5,1),73:(119,5)}
    primes = [p for p in range(2,80) if all(p%i for i in range(2,isqrt(p)+1))]
    assert set(small) == {p for p in primes if p not in S and pow(D,(p-1)//2,p)==1}
    for p,(x,y) in small.items():
        n=x*x-D*y*y
        assert n%p==0 and n%(p*p) and smooth_class(n//p) is not None
    print("Verified small norms for every split prime under the Minkowski bound.")
    probes=split_tests()
    piv={}
    basis=[]
    def test(x,y):
        v=0
        for i,(p,r) in enumerate(probes):
            w=(x+y*r)%p
            assert w
            v|=int(pow(w,(p-1)//2,p)!=1)<<i
        n=len(basis)
        v,c=reduce(v,1<<n,piv)
        if not v:return
        piv[v.bit_length()]=v,c
        basis.append((x,y))
    for x in (-1,*S):test(x,0)
    # This ordering favors small coefficients of displayed generators.
    for y in range(1,151):
        for x in range(0,20001):
            if gcd(x,y)!=1 or smooth_class(x*x-D*y*y) is None:continue
            for z in (x,-x):
                test(z,y)
                if len(basis)==10:break
            if len(basis)==10:break
        if len(basis)==10:break
    print("basis",len(basis),basis)
    assert len(basis)==10
    rows=[]
    complete=[]
    for x,y in basis:
        assert smooth_class(x*x-D*y*y) is not None
        loc=[verified_local(x,y,p)[0] for p in PLACES]
        assert all(sum(c)%2==0 for c in zip(*loc))
        squarefree=smooth_class(x*x-D*y*y)
        label=sum((squarefree<0 if p==-1 else not squarefree%p)<<i
                  for i,p in enumerate((-1,*S)))
        raw=sum(bit<<(3*j+i) for j,word in enumerate(loc) for i,bit in enumerate(word))
        complete.append((label,raw))
        vec=loc[2]+loc[4]+(loc[0][1]^loc[1][1]^loc[5][2],)
        rows.append(sum(z<<i for i,z in enumerate(vec)))
        print((x,y),loc,vec)
    kernel={}
    for mask in range(1<<len(basis)):
        lab=raw=0
        for i,(l,r) in enumerate(complete):
            if mask>>i&1:
                lab^=l;raw^=r
        if not raw:
            kernel.setdefault(lab,[]).append(mask)
    assert set(kernel)=={0,12,55,59} and all(len(v)==1 for v in kernel.values())
    print("Full obstruction rank 8; norm classes with zero obstruction: 1, 15, -714, -1190.")
    hits=[]
    vals={}
    for mask in range(1<<len(basis)):
        val=0
        for i,w in enumerate(rows):
            if mask>>i&1:val^=w
        vals[val]=mask
        if val==64:hits.append(mask)
    print("outputs",len(vals),"hits",len(hits),hits[:2])
    assert len(vals)==4 and not hits
    assert all(((v>>1)^(v>>2))&1==0 and ((v>>1)^(v>>6))&1==0 for v in vals)
    if not hits:
        relations=[u for u in range(64,128) if all((u&w).bit_count()%2==0 for w in rows)]
        print("relations",[(u,[i for i in range(7) if u>>i&1]) for u in sorted(relations,key=int.bit_count)[:4]])


if __name__=="__main__":main()
