"""Exact divisions of two-torsion in the discrete fine group of the dual lattice."""
from itertools import product
from check_fine_four import (U, PLACES, sym4, allowed_parameter, qkummer, packed,
                             add_conditions, canon, solve, dyadic_unit)
from math import prod

def dual(g,M):
    a,b,c,d=g
    inv=pow(a*d-b*c,-1,M)
    return list(zip(*sym4(tuple(i*inv%M for i in (d,-b,-c,a)),M)))

def diff(A):
    return [[x-int(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)]

def beta(w,B,k):
    return [row[1]*k(w[0])+row[3]*k(w[1]) for row in B]

def local(w,p,M):
    cusp,change=PLACES[p]; B=dual(change,4); opts=set()
    A=diff(dual((p,0,0,1),M))+diff(dual((1,2,0,1),M))
    for sign,fu,iu in product((1,-1),(1,3),(1,3)):
        t=sign*cusp/16
        if not allowed_parameter(p,t,change):continue
        vs=[];zs=[]
        for i,u in enumerate((fu,iu)):
            def k(d):return u*qkummer(d,p,t)[i]
            vs.extend(M//4*x for x in beta(w,B,k))
            zs.extend(packed(B,[k(e) for e in U]))
        opts.add(canon(add_conditions(A,vs,zs,M)))
    return opts

def at_two(w):
    B=dual((0,1,1,0),4)
    A=[];v=[];z=[]
    for g,a,b in ((-1,0,0),(5,1,0),(1,2,0),(1,0,1)):
        def k(d):
            ss,vv,h=dyadic_unit(d)
            return ss*((g-1)//2)+vv*a+h*b
        A.extend(diff(dual((g,2*(a+b),0,1),8)))
        v.extend(2*x for x in beta(w,B,k));z+=packed(B,[k(e) for e in U])
    return add_conditions(A,v,z,8)

def systems_for(w):
    # Include the inconsistent state. This distinguishes existence for some
    # orientation from existence for every combination of local orientations.
    systems={canon(at_two(w)+[1<<i for i in (0,14,28)])}
    for p in (3,5,7,17,43):
        systems={canon(base+case) for base in systems for case in local(w,p,32)}
    return systems


def run():
    bad=(1<<35,)
    generators=[(15,1),(1,15),(42,17),(42,42)]
    for mask in range(16):
        w=tuple(prod(b[j] for i,b in enumerate(generators) if mask>>i&1)
                for j in range(2))
        alternatives=systems_for(w)
        if mask in (0,1,12,13):
            assert bad not in alternatives
            assert all(solve(s) is not None for s in alternatives)
        else:
            assert alternatives=={bad}
    # Literal candidates using the squarefree residual representatives.
    for w in [(15,1),(1,714)]:
        print(w, [solve(s) for s in sorted(systems_for(w))])
    print("All 16 masks classified with independent allowed local orientations.")


if __name__=="__main__":
    run()
