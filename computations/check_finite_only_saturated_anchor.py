#!/usr/bin/env python3
"""Independent CP406 finite projection/cross-term monic controls."""
from itertools import product


def lane_model(p, mode):
    step = 1 if mode == "old" else p
    emb = mode == "embedded"
    phase = (lambda r,d: step*r+7*d) if emb else (lambda r,d:r+7*d)
    val2 = int(p==2)
    I = {}
    for k in (4,7,8,10,11,12):
        start = k if emb else step*k
        I[k] = {r:(p if emb else 1)*((start-r+6)//7) for r in range(7)}
    J4={r:min(I[8][r]+val2,I[11][r]) for r in range(7)}
    J5={r:min(I[10][r]+val2,I[12][r]) for r in range(7)}
    seg=lambda A,B:{phase(r,d) for r in range(7) for d in range(A[r],B[r])}
    D,C,K=seg(I[7],J4),seg(I[7],J5),seg(J4,J5)
    H=seg({r:I[8][r]+val2 for r in range(7)},J5)
    wK={x+step for x in K}&C
    shortest=seg(I[4],{r:9 for r in range(7)})
    return step,D,C,K,H,wK,shortest


GAP={(2,"old"):{(10,11)}, (2,"embedded"):{(20,22),(21,23)},
     (2,"saturated"):{(20,22),(21,23)}, (3,"old"):{(7,8)},
     (3,"embedded"):{(21,24),(28,31),(35,38)},
     (3,"saturated"):{(21,24),(22,25),(23,26)}}


def test():
    tests=0
    for (p,mode), gap in GAP.items():
        step,D,C,K,H,wK,I4=lane_model(p,mode)
        assert not {e+step for e in D}&wK
        assert {(e,e+step) for e in D if e+step in C-D}==gap
        for a,b in product(range(46),repeat=2):
            sets=[]
            for dest in (D, C-wK):
                permitted={e for e in D if e>=a and
                           (e+step not in dest or e+step>=b)}
                crossed={e+g for e in permitted for g in I4}&K
                sets.append((permitted,crossed))
            assert sets[1][0]<=sets[0][0]
            if p==3:
                assert not sets[0][1] and not sets[1][1]
            elif mode=="old":
                expected={11} if a<=7 and b<=8 else set()
                assert sets[0][1]==sets[1][1]==expected
            else:
                expected={22} if a<=14 and b<=16 else set()
                if mode=="saturated" and a<=15 and b<=17:
                    expected.add(23)
                assert sets[0][1]==sets[1][1]==expected
            assert not ({e+step for e in sets[0][1]}&K)
            tests+=1
    # True unequal cap output: low coarse cutoff must be independently
    # imposed by the two long observations, not the short typed pair.
    for S,L,R in product(range(11,26),repeat=3):
        a,b=min(S,max(L,R)),min(L,R)
        if S+8>22: assert (a<=14 and b<=16)==(max(L,R)<=14)
        if S+8>23: assert (a<=15 and b<=17)==(max(L,R)<=15)
    print(f"PASS: {tests} finite projected rectangles; six boundary/origin tables and supported saturation checks")



def rectangular_lift_overlap(p,m,k):
    """Independent enumeration: actual lifted triples vs cap formula.

    C = Z/p^m, D = Z/p^k, w = p. This is a finite additive model,
    not an identification of the physical monic coefficient ring.
    """
    cm,dm=p**m,p**k
    K=range(0,cm,dm)
    testcount=0

    def obs(q, caps):
        return tuple(v % p**N for v,N in zip(q,caps))

    for S,L,R in product(range(m+1), repeat=3):
        caps=S,L,R
        a,b=min(S,max(L,R)),min(L,R)
        layers_G=set()
        layers_F=set()
        for X,ell,r in product(range(cm),repeat=3):
            if (X-ell)%dm or (X-r)%dm:
                continue
            o=obs((X,ell,r),caps)
            layers_G.add(o)
            if ell==r:
                layers_F.add(o)
        # Compare actual full old sources with four target choices.
        got = {(oldF,newF):set() for oldF,newF in product((False,True),repeat=2)}
        for z,j,k0 in product(range(cm),K,K):
            X,r=(p*z+j)%cm,(p*z+k0)%cm
            reset=obs((z,p*X % cm,r),caps)
            for newF,want in [(False,layers_G),(True,layers_F)]:
                if reset in want:
                    got[False,newF].add(z%dm)
                    if k0==0:
                        got[True,newF].add(z%dm)
        EG={d for d in range(dm) if d%p**min(a,k)==0 and p*d%p**min(b,k)==0}
        EF={d for d in range(dm) if d%p**min(a,k)==0 and p*d%p**min(b,k+1,m)==0}
        for source,target in product((False,True),repeat=2):
            assert got[source,target]==(EF if source and target else EG), (caps,source,target,got[source,target])
            testcount+=1
    return testcount

if __name__=="__main__":
    test()
    count=sum(rectangular_lift_overlap(*s) for s in [(2,3,1),(2,3,2),(3,2,1)])
    print(f"PASS: {count} independent four-policy direct rectangular lift/overlap profiles")
