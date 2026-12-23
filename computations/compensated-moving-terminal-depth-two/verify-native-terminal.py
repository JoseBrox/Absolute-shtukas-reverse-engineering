#!/usr/bin/env python3
"""Finite original signed-source control for the terminal spill modulo nine."""
from fractions import Fraction as F

NR, NL = 4800, 7200
t1, t2, lo, hi = 3200, 3600, 4000, 4001
A, v_lo, v_hi = 6000, 4800, 4799
rcols = ((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
lcols = ((1,0),(0,1),(1,1),(1,3))

def e(j):
    return {j:1}

def rr(j):
    v={j:1,NR-1-j:1}
    if j==4000:
        v[3500]=1
    assert all(k<=j for k in v) and v[j]==1
    return v

def rl(j):
    v={j:1,NL-1-j:1}
    assert all(k<=j for k in v) and v[j]==1
    return v

def low_form(b,v):
    return (b[1]-b[2])*v.get(3500,0)-b[1]*v.get(4000,0)

def high_form(b,v):
    return b[2]*v.get(4000,0)

def left_detector(b,v):
    return b[1]*v.get(3000,0)

def right_gen(t3):
    domain=((0,t1,e),(t1,NR,rr),(0,t2,e),(t2,NR,rr),
            (0,t3,e),(t3,NR,e))
    return [(b,f(j)) for b,(a,c,f) in zip(rcols,domain) for j in range(a,c)]

def left_gen(V):
    domain=((0,A,e),(A,NL,e),(V,NL,rl),(0,V,e))
    return [(b,f(j)) for b,(a,c,f) in zip(lcols,domain) for j in range(a,c)]


def main():
    R0,R1,L0,L1=right_gen(lo),right_gen(hi),left_gen(v_lo),left_gen(v_hi)
    assert len(R0)==len(R1)==3*NR and len(L0)==len(L1)==2*NL
    assert all(low_form(b,v)%3==0 for b,v in R0)
    assert all(high_form(b,v)%3==0 for b,v in R1)
    assert all(left_detector(b,v)%3==0 for b,v in L0+L1)
    assert (rcols[-1],e(4000)) in R0
    assert all((lcols[j],e(3000)) in L0 for j in (0,3))
    assert low_form(rcols[-1],e(4000))==0
    assert low_form(rcols[-1],rr(4000))==-1
    assert high_form(rcols[-1],e(4000))==1
    assert 3*low_form(rcols[-1],rr(4000))%9==6
    assert 3*high_form(rcols[-1],e(4000))%9==3
    assert (F(t1, NR), F(t2, NR), F(lo, NR)) == (F(2, 3), F(3, 4), F(5, 6))
    assert F(hi, NR) == F(5, 6) + F(1, 4800)
    assert F(A, NL) == F(5, 6)
    assert F(v_lo, NL) == F(2, 3)
    assert F(v_hi, NL) == F(2, 3) - F(2, 3) * F(1, 4800)
    assert (F(hi - t1, NR) - F(lo - t1, NR)) / 3 == (F(v_lo - v_hi, NL)) / 2
    print(f"exact endpoint masses and {sum(map(len, (R0, R1, L0, L1)))} sparse original generators checked")
    print("literal low minus3 x left paid axis admitted; graph substitute rejected mod 9")
    print("higher terminal also rejects the literal low minus3 x left paid axis mod 9")


if __name__ == "__main__":
    main()
