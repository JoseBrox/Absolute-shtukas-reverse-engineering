#!/usr/bin/env python3
"""Coupled N,D readout over Q(zeta_12), both marked ramified power channels."""
from bisect import bisect_right
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from runpy import run_path

BASE = run_path(str(Path(__file__).with_name("check-beta-compact-prime-readout.py")))
GC = run_path(str(Path(__file__).with_name("check-biquadratic-guard.py")))
S, CZ, LOG2, LOG3, H1, H2, MASS, R1, R2 = (
    BASE[k] for k in ("S","CZ","LOG2","LOG3","H1","H2","MASS","R1","R2"))
rat, add, scale, mul, sq, cadd, cscale, crat, negc, cis, recip, abs_bound = (
    BASE[k] for k in ("rat","add","scale","mul","sq","cadd","cscale","crat","negc","cis","recip","abs_bound"))
boxes, height = GC["BOXES"],GC["T"]
sieve, log_int, moment = (BASE[k] for k in ("prime_sieve","log_integer","moment"))
R3 = Q(81,16)
H3 = scale(add(scale(LOG3,2),scale(LOG2,-2)),2)
TUNES = {4:Q(6021,1000),3:Q(8040,1000)}


def traces(p,j):
    a = 0 if p==2 else (1 if p%4==1 else (-1)**j)
    b = 0 if p==3 else (1 if p%3==1 else (-1)**j)
    return a+b,a-b


def prefixes(N,t,ramified_only=False):
    entries = []
    for p in ((2,3) if ramified_only else (2,*sieve(N))):
        lp = log_int(p)
        j,n=1,p
        while n<=N:
            logn = scale(lp,j)
            c = cscale(cis(scale(logn,-t)),lp)
            entries.append((n,logn,c,traces(p,j)))
            j+=1
            n*=p
    entries.sort()
    keys, pref = [], [[[CZ] for k in range(6)] for i in range(2)]
    for n,logn,c,local in entries:
        keys.append(n)
        basis = [c,cscale(c,logn)] + [crat(c,Q(1,n**k)) for k in range(1,5)]
        for i in range(2):
            for col,data in enumerate(pref[i]):
                data.append(cadd(data[-1],crat(basis[col],local[i])))
    return keys,pref


def observed(t,ramified_only=False):
    N = int(96*64*R1**8*R2**8*R3)
    keys,pref = prefixes(N,t,ramified_only)
    out = [CZ,CZ]
    b = [-16,78,-Q(247,2),Q(281,4),-15,1]
    for a in range(9):
        for c in range(9):
            for d in range(2):
                T = 64*R1**a*R2**c*R3**d
                logT = add(add(scale(LOG2,6),scale(H3,d)),add(scale(H1,a),scale(H2,c)))
                start,stop = bisect_right(keys,T),bisect_right(keys,96*T)
                rootT = 8*Q(9,8)**a*Q(17,16)**c*Q(9,4)**d
                w = Q(comb(8,a)*comb(8,c),2**17)*rootT
                for k in range(2):
                    val=CZ
                    for i,bi in enumerate(b):
                        s = 2**i*T
                        ls = add(logT,scale(LOG2,i))
                        pair = cadd(moment(2*s,add(ls,LOG2),keys,pref[k],start,stop),
                                    moment(3*s,add(ls,LOG3),keys,pref[k],start,stop))
                        pair = cadd(pair,crat(moment(s,ls,keys,pref[k],start,stop),-2))
                        val = cadd(val,crat(pair,bi))
                    out[k] = cadd(out[k],crat(val,w))
    return tuple(cscale(c,recip(MASS)) for c in out),N,len(keys)


def line_leakage(q,which):
    t=TUNES[which]
    positive = [(Q(a,1000),Q(b,1000)) for a,b in boxes[q]]
    locations = (positive[1:] if q==which else positive)+[(-b,-a) for a,b in positive]
    near = Q(0)
    for a,b in locations:
        width=(b-a)/4
        hi=0
        for j in range(4):
            lo,up=a+j*width-t,a+(j+1)*width-t
            y=(rat(lo)[0],rat(up)[1])
            J=BASE["band_modulus"]((lo,up))[1]
            cosines=[min(S,abs_bound(cis(scale(mul(y,h),Q(1,2)))[0])) for h in (H1,H2,H3)]
            current=Q(J,S)*Q(cosines[0],S)**8*Q(cosines[1],S)**8*Q(cosines[2],S)
            hi=max(hi,current)
        near+=hi
    return near


def correct_order(z,n,err):
    lo,hi=map(lambda x:Q(x,S),z[0])
    assert hi-lo<Q(1,10**8), (lo,hi)
    # A in (0.36,0.38). If n=0 prove all n>=1 incompatible;
    # if n=1 rule out n=0 and n>=2, without inspecting the target multiplicity.
    if n==0:
        assert lo>-Q(9,25)+err
    else:
        assert n==1 and hi<-err and lo>-2*Q(9,25)+err
    return Q(lo),Q(hi)


if __name__=="__main__":
    for j in range(1,9):
        assert traces(2,j)==((-1)**j,-(-1)**j) and traces(3,j)==((-1)**j,(-1)**j)
        assert traces(5,j)==(1+(-1)**j,1-(-1)**j) and traces(7,j)==(1+(-1)**j,(-1)**j-1)
    BASE["analytic_budgets"]()  # recheck the remote transfer and the old base contour bound
    remote=17*4*Q(1,1250)*Q(800,3000)*Q(9,4)
    contour=(Q(25,2)+Q(800)*Q(252,5)/(5*5**5))/(3*180)
    assert LOG2[1]<rat(Q(7,10))[0] and H3[1]<rat(Q(17,10))[0]
    assert Q(37,100)*(1-Q(15,1000)**2/2)>Q(9,25)
    for which in (4,3):
        t=TUNES[which]
        assert height>t+12
        errs={q:line_leakage(q,which)+remote+contour for q in (4,3)}
        assert max(errs.values())<Q(3,25),errs
        (N_C,D_C),N,npowers=observed(t)
        err_pair = errs[4]+errs[3]
        n,d=(1,1) if which==4 else (1,-1)
        for C,look_for in ((N_C,n),(D_C,d)):
            lo,hi = map(lambda x:Q(x,S),C[0])
            if look_for == -1:
                lo,hi = -hi,-lo
            assert lo > -2*Q(9,25)+err_pair and hi < -err_pair
        rec={4:crat(cadd(N_C,D_C),Q(1,2)),3:crat(cadd(N_C,negc(D_C)),Q(1,2))}
        rs={q:correct_order(rec[q],int(which==q),errs[q]) for q in (4,3)}
        print(f"PASS tune {t}: (n,d)=({n},{d}); {npowers} prime powers through {N}; "
              f"Re(U),Re(V) intervals {rs}; error < 3/25",flush=True)
        ram,_,nr=observed(t,True)
        assert all(z[0][0]*z[0][1]>0 for z in ram)
        print(f"  {nr} ramified prime powers: nonzero Re(N),Re(D) contribution intervals "
              f"{[tuple(Q(v,S) for v in z[0]) for z in ram]}",flush=True)
