#!/usr/bin/env python3
"""Chosen raw lift defects under the actual primitive-27 widths and refinements."""

from check_higher_orbit_norm_marks import inv
from check_refined_width_guard_transport import (
    Stage, deck, inclusion, normalized_cube, coefficient_trace, coefficient_norm,
)
from check_raw_width_norm_guard import image, lmul, sub


def one(r,n):
    return (r.one,)+({},)*(n-1)


def raw_inv(r,u):
    n=len(u); a=inv(r,u[0])
    delta=({},)+tuple(r.mul(a,x) for x in u[1:])
    minus=tuple(r.scale(-1,x) for x in delta)
    s=one(r,n); h=s
    for _ in range(1,n):
        h=lmul(r,h,minus)
        s=tuple(r.add(x,y) for x,y in zip(s,h))
    return tuple(r.mul(a,x) for x in s)


def ratio(r,u,v):
    return lmul(r,u,raw_inv(r,v))


def du(r,u,k=1):
    return tuple(deck(r,x,k) for x in u)


def reduce(r,u):
    return tuple(r.evaluate(x) for x in u)


def mean(r,vals):
    u,v,w=vals
    error=lmul(r,ratio(r,v,u),ratio(r,w,u))
    # Square-zero kernel exponent divides 4; inverse of 3 mod 4 is 3.
    return lmul(r,u,lmul(r,lmul(r,error,error),error))


def corr(r,n,c,d={}):
    return (r.one,{},c,d) if n==4 else (r.one,{},c)


def test_lifts(a,n):
    p,m,e=Stage(4,1,a,3),Stage(4,-1,a,3),Stage(2,1,a,3)
    plus0=(p.one,p.t,p.xi,p.Y)[:n]
    minus0=(m.one,m.t,m.xi,m.Y)[:n]
    assert reduce(e,plus0)==reduce(e,minus0)
    # Force a prescribed nonzero vertical defect on one anchor.
    bump=corr(p,n,{},p.t) if n==4 else corr(p,n,p.t)
    a0=lmul(p,plus0,bump)
    modes=[]
    for r,base in ((p,a0),(m,minus0)):
        k1=corr(r,n,r.scale(2,r.xi),r.Z) if n==4 else corr(r,n,r.xi)
        k2=corr(r,n,r.scale(2,r.t),r.xi) if n==4 else corr(r,n,r.t)
        aligned=(base,lmul(r,base,k1),lmul(r,base,k2))
        children=tuple(du(r,u,i) for i,u in enumerate(aligned))
        assert all(image(r,z)==du(r,image(r,base),i) for i,z in enumerate(children))
        assert tuple(ratio(r,du(r,children[i],9-i),base) for i in (1,2))==(k1,k2)
        assert mean(r,aligned)==mean(r,aligned[1:]+aligned[:1])
        assert image(r,mean(r,aligned))==image(r,base)
        if n==4:
            assert tuple(ratio(r,du(r,children[i][:-1],9-i),base[:-1])
                          for i in (1,2))==(k1[:-1],k2[:-1])
            assert mean(r,aligned)[:-1]==mean(r,tuple(z[:-1] for z in aligned))
            assert all(not reduce(e,k)[2] and reduce(e,k)[3] for k in (k1,k2))
        modes.append(children)
    assert ratio(e,reduce(e,modes[0][0]),reduce(e,modes[1][0]))==(
        corr(e,n,{},e.t) if n==4 else corr(e,n,e.t)
    )
    if n==4:
        assert ratio(e,reduce(e,modes[0][0][:-1]),reduce(e,modes[1][0][:-1]))==one(e,3)
        # Descended and linked lower raw choice need not lift into a prescribed
        # upper repaired unit. All cubic choices give this nonzero 2D coefficient.
        low=corr(p,3,p.xi)
        assert image(p,low)==one(p,3)
        for d in ({},p.Y,p.t,p.xi):
            assert image(p,low+(d,))!=one(p,4)
        assert reduce(e,low)==reduce(e,corr(m,3,m.xi))

    # Actual physical sign: one-sided transport of a linked raw unit.
    jp=p.changes(t=p.mul(p.i,p.t))
    jm=m.changes(t=m.scale(-1,m.mul(m.i,m.t)))
    p.map_check(m,jp)
    m.map_check(p,jm)
    plus=corr(p,n,{},p.mul(p.t,p.xi)) if n==4 else corr(p,n,p.mul(p.t,p.xi))
    minus=corr(m,n,{},m.mul(m.t,m.xi)) if n==4 else corr(m,n,m.mul(m.t,m.xi))
    changed=tuple(p.evaluate(x,jp) for x in minus)
    assert reduce(e,plus)==reduce(e,minus)
    assert image(p,plus)==image(p,changed)==one(p,n)
    gap=ratio(e,reduce(e,plus),reduce(e,changed))
    assert gap[-1]==e.mul(sub(e,e.one,e.i),e.mul(e.t,e.xi)) and gap[-1]
    for i in (1,2):
        assert tuple(p.evaluate(x,jp) for x in du(m,minus,i))==du(p,changed,i)
    # Formal obstruction to a physical equivariant section in a target with
    # vertical lambda=1: the actual involution fixes every closed coefficient.
    from check_higher_orbit_norm_marks import closed
    for x in m.variables:
        assert closed(e,p.evaluate(x,jp))==closed(e,x)
    for x in p.variables:
        assert closed(e,m.evaluate(x,jm))==closed(e,x)
    # The same-hand square acts by -t and fixes every even correction;
    # every lift of the nonzero t residue is moved.
    j2=p.changes(t=p.scale(-1,p.t))
    assert p.evaluate(p.t,j2)!=p.t
    for x in (p.i,p.t,p.Y,p.Z,p.xi):
        lift=p.add(p.t,p.scale(2,x))
        assert p.evaluate(lift,j2)!=lift and e.evaluate(lift)==e.t


def test_tower(a,n):
    for sign,m in ((1,4),(-1,4),(1,2)):
        A,B,C=(Stage(m,sign,a,i) for i in (1,2,3))
        x=corr(A,n,A.scale(2,A.t),A.Z) if n==4 else corr(A,n,A.t)
        v=normalized_cube(B,tuple(inclusion(B,z) for z in x))
        w=normalized_cube(C,tuple(inclusion(C,z) for z in v))
        inc=lambda z:inclusion(C,inclusion(B,z))
        assert w==tuple(inc(z) for z in x)
        h=corr(B,n,B.scale(2,B.t),B.xi) if n==4 else corr(B,n,B.xi)
        k=normalized_cube(C,tuple(inclusion(C,z) for z in h))
        assert k==(
            corr(C,n,inclusion(C,h[2]),C.scale(-1,inclusion(C,h[3]))) if n==4 else
            corr(C,n,inclusion(C,h[2]))
        )
        assert all(du(C,k,3)[i]==k[i] for i in range(n))
        # A genuinely descended primitive-27 guard is outside the matched
        # order-nine coefficient image if its anchor is not sigma-fixed.
        new=corr(C,n,{},C.xi) if n==4 else corr(C,n,C.xi)
        assert du(C,new,3)!=new and image(C,new)==one(C,n)
        trio=tuple(du(C,new,i) for i in range(3))
        assert (trio[1],trio[2],du(C,trio[0],3))==tuple(du(C,u) for u in trio)
        # Stage-one O6 coefficients are copied diagonally to the three
        # middle linear factors; the middle named mu-conjugates are not diagonal.
        assert len({tuple(sorted(deck(B,B.xi,i).items())) for i in range(3)})==3
        level2=corr(B,n,{},B.xi) if n==4 else corr(B,n,B.xi)
        assert tuple(du(B,level2,i) for i in range(3))!=(level2,)*3
        # Correct backwards norm on hidden coordinates: coefficients first,
        # then inverse centered cube; first-principal transfer is not width.
        target=corr(C,n,C.scale(2,C.xi),C.t) if n==4 else corr(C,n,C.t)
        out=normalized_cube(C,coefficient_norm(C,target,3,3))
        assert out==(
            corr(C,n,coefficient_trace(C,target[2],3,3),
                 C.scale(-1,coefficient_trace(C,target[3],3,3))) if n==4 else
            corr(C,n,coefficient_trace(C,target[2],3,3))
        )


def test_hidden_norm(a,n):
    r=Stage(4,1,a,3)
    ident=one(r,n)
    T=lambda v:(v[1],v[2],du(r,v[0],3))
    def mismatch(v):
        return tuple(ratio(r,u,du(r,w)) for u,w in zip(T(v),v))
    def cross(v):
        return tuple(ratio(r,u,w) for u,w in zip(T(v),v))
    def total(v):
        out=ident
        for u in v: out=lmul(r,out,coefficient_norm(r,u,3,3))
        return out
    mu=r.power(r.xi,3)
    x=corr(r,n,{},r.scale(2,mu)) if n==4 else corr(r,n,r.scale(2,mu))
    w=mismatch((x,)*3)
    assert image(r,x)==one(r,n)
    assert cross(w)==(ident,)*3 and total(w)!=ident
    x=corr(r,n,r.const(2))
    w=mismatch((ident,x,ident))
    assert image(r,x)==one(r,n)
    assert total(w)==ident and all(du(r,y,3)==y for y in w)
    assert cross(w)!=(ident,)*3


if __name__=="__main__":
    for a in (1,2):
        for n in (3,4):
            test_lifts(a,n)
            test_tower(a,n)
            test_hidden_norm(a,n)
    print("Both primitive branches and raw widths: chosen lift lane, affine mean,")
    print("fixed-upper and actual coefficient-preimage failures, physical and norm controls passed.")

