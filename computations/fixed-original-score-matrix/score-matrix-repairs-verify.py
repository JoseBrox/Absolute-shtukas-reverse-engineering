"""Small exact regression fixtures for the fixed score matrix proof; standard library."""
from collections import Counter
from itertools import product
from math import comb

def rank_mod(rows, p):
    basis = {}
    for row in rows:
        rem = {i: x % p for i, x in row.items() if x % p}
        while rem:
            j = min(rem)
            if j not in basis:
                a = pow(rem[j], -1, p)
                basis[j] = {i: x*a % p for i, x in rem.items()}
                break
            c = rem[j]
            for i, x in basis[j].items():
                a = (rem.get(i, 0) - c*x) % p
                if a:
                    rem[i] = a
                else:
                    rem.pop(i, None)
    return len(basis)

def strip_test():
    width2 = rows_seen = checks = 0
    for k in range(1, 7):
        words = list(product((-1, 0, 1), repeat=k))
        for L in range(1, k+1):
            for U in range(L+2, k+3):
                names = {w:i for i, w in enumerate(w for w in words if L <= sum(w) <= U)}
                rels = []
                def emit(w,i,j,terms):
                    a = Counter()
                    for c,u,v in terms:
                        t = list(w)
                        t[i] = u
                        if j is not None:
                            t[j] = v
                        if tuple(t) not in names:
                            return
                        a[names[tuple(t)]] += c
                    rels.append(a)
                for w in words:
                    for i in range(k):
                        if w[i] != 1:
                            continue
                        emit(w,i,None,[(1,1,None),(-1,-1,None),(-1,0,None)])
                        for j in range(i+1,k):
                            if w[j] != 1:
                                continue
                            if sum(w) == U+1:
                                emit(w,i,j,[(1,-1,1),(1,0,1),(-1,1,-1),(-1,1,0)])
                            if sum(w) == U+2:
                                emit(w,i,j,[(1,-1,1),(1,0,-1),(-1,1,-1),(-1,-1,0)])
                expected = sum(comb(k,i) for i in range(L,k+1))
                for p in (2,3,7):
                    dim = len(names)-rank_mod(rels,p)
                    assert dim == expected, (k,L,U,p,dim,expected)
                    checks += 1
                    width2 += (U-L == 2)
                rows_seen += len(rels)
    print("Off-center upper strip: %d rank checks (%d at width 2), %d circuit instances."
          % (checks,width2,rows_seen))

def native_move(d):
    # q=g=(1,-3,2) primitively spans the kernel of A; Aq'=0 also at q'=0.
    A=((1,1,1),(0,2,3)); q=(1,-3,2)
    s=(4,-6,5); m=(3,3,3)
    seq=[(g,1 if q[g]>0 else -1) for g in range(3) for _ in range(abs(q[g]))]
    u=(1,0,0);up=(1,0,d);x=(0,1,0);y=(0,0,1);z=(0,1,1)
    line={-1:x,0:y,1:z}
    def preimage(label,v):
        a,b,c=v
        # Coefficients in the ordinary original basis of the named arm.
        n = b if label != 0 else c
        basis0=up if label==1 else u
        out=tuple(a*b0+n*b1 for b0,b1 in zip(basis0,line[label]))
        assert out==v
        return a,n
    def tensor(vecs):
        vals={0:1}
        for v in vecs: # position-coded base-three sparse tensor indices
            vals={3*k+i:n*a for k,n in vals.items() for i,a in enumerate(v) if a}
        return vals
    names=set()
    def term(repl):
        score=[0]*3
        extra=[abs(s[g])-abs(q[g]) for g in range(3)]
        for g in range(3):
            e=1 if q[g]>0 else -1
            score[g]=e*(extra[g]-(m[g]-abs(q[g])))
        vs=[]; sign=1; nam=[]
        for i,(g,e) in enumerate(seq):
            b=-e;common=u if e==1 else up
            if repl is None: new=e; nb=b
            elif repl[i]==0:
                new=0; nb=b; sign*=e # z -> +y, x -> -y
            else:
                new=-e; nb=0
            score[g]+=new+nb
            preimage(new,line[new]);preimage(nb,common)
            vs.extend((line[new],common))
            nam.extend((new,nb))
        assert tuple(score)==(q if repl is None else (0,0,0))
        assert all(sum(a*b for a,b in zip(row,score))==0 for row in A)
        assert tuple(nam) not in names
        names.add(tuple(nam))
        return tensor(vs),sign
    acc=Counter(term(None)[0])
    for repl in product((0,1),repeat=len(seq)):
        v,sg=term(repl)
        for t,x0 in v.items():acc[t]-=sg*x0
    assert not any(acc.values()) and len(names)==65
    print("Native d=%d: 65 distinct admitted names, 780 actual active-site arm preimages, exact tensor zero." % d)

strip_test()
for d in (2,14):native_move(d)
