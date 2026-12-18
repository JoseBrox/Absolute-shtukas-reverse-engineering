
#!/usr/bin/env python3
"""Exact finite group checks for raw and projective Kummer marking bounds."""
from itertools import product
from math import gcd,lcm,prod,factorial

def epsilon3(u):
    return int(u%12 in (5,7))

def allowed(n,g):
    a,b,u=g
    return (gcd(n,u)==1 and (n%12!=0 or (a+b)%2==epsilon3(u)))

def group(n):
    return [(a,b,u) for a,b,u in product(range(n),range(n),range(1,n))
            if allowed(n,(a,b,u))]

def mul(n,g,h):
    a,b,u=g
    A,B,U=h
    return ((a+u*A)%n,(b+u*B)%n,u*U%n)

def inv(n,g):
    a,b,u=g
    U=pow(u,-1,n)
    return (-U*a%n,-U*b%n,U)

def proj(n,g):
    a,b,u=g
    t=pow(u,-1,n)
    return (a*t%n,b*t%n)

def additive_order(n,w):
    return lcm(*(n//gcd(n,v) for v in w))

def compressed_checks():
    moduli=(2,3,4,6,8,9,12,18,24,30,36)
    count=intersections=reductions=0
    for n in moduli:
        g=group(n)
        phi=sum(gcd(n,u)==1 for u in range(n))
        assert len(g)==phi*n*n//(2 if n%12==0 else 1)
        pck={}
        for x in g:
            pck.setdefault(proj(n,x),set()).add(x)
        hz=pck[(0,0)]
        assert len(pck)==n*n and all(len(s)==len(hz) for s in pck.values())
        assert len({(1,*x) for x in g})==len(g)
        for w in ((0,0),(1,0),(0,1),(1,1),(n-1,n-1)):
            target=pck[w]
            x=next(iter(target))
            left={mul(n,h,x) for h in hz}
            twisted={(a,b,u) for a,b,u in g
                     if ((a-u*w[0])%n,(b-u*w[1])%n)==(0,0)}
            assert left==target==twisted
            cg={mul(n,inv(n,x),mul(n,h,x)) for h in hz}
            assert cg=={((t-1)*w[0]%n,(t-1)*w[1]%n,t) for _,_,t in hz}
            assert {mul(n,x,h) for h in cg}==target
            count+=1
        for ws in (((0,0),(1,0),(0,1)),((0,0),(2%n,0)),
                   ((1,1),(3%n,1)),((0,0),)):
            cand=set(g)
            for w in ws:
                x=next(iter(pck[w]))
                cand&={mul(n,inv(n,x),mul(n,h,x)) for h in hz}
            w0=ws[0]
            m=lcm(*(additive_order(n,(a-w0[0],b-w0[1])) for a,b in ws))
            formula={((t-1)*w0[0]%n,(t-1)*w0[1]%n,t) for _,_,t in hz if (t-1)%m==0}
            assert cand==formula
            if len(ws)==3:
                assert cand=={(0,0,1)}
            intersections+=1
        for m in moduli:
            if n%m:
                continue
            target=set(group(m))
            reduction={}
            for x in g:
                r=tuple(v%m for v in x)
                reduction[r]=reduction.get(r,0)+1
            assert set(reduction)==target
            assert set(reduction.values())=={len(g)//len(target)}
            reductions+=1
    return count,intersections,reductions

def newton_checks():
    # Direct monic Newton evaluation on the integer projective simplex.
    count=0
    for D in range(1,9):
        ind=[(i,j) for i in range(D+1) for j in range(D+1-i)]
        for u,v in ind:
            for i,j in ind:
                val=prod(u-x for x in range(i))*prod(v-x for x in range(j))
                if (u,v)<(i,j):
                    assert val==0
                if (u,v)==(i,j):
                    assert val==factorial(i)*factorial(j)
                    count+=1
    return count

if __name__=="__main__":
    print("left cosets, exact common stabilizers and reduction packets:",compressed_checks())
    print("projective Newton diagonals:",newton_checks())
