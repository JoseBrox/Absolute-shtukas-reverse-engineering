#!/usr/bin/env python3
"""Exact tests of linked raw unit width through marked primitive-27 descent."""

from check_higher_orbit_norm_marks import Higher, tau, inv


def sub(r,x,y):
    return r.add(x,r.scale(-1,y))


def one(r):
    return r.one,{},{}


def mul(r,u,v,upper):
    a,b,d=u; A,B,D=v
    return (r.mul(a,A),r.add(b,B),
            r.add(r.add(d,D),r.scale(2,r.mul(b,B))) if upper else {})


def inverse(r,u,upper):
    a,b,d=u
    return inv(r,a), r.scale(-1,b), sub(r,r.scale(2,r.power(b,2)),d) if upper else {}


def ratio(r,u,v,upper):
    return mul(r,u,inverse(r,v,upper),upper)


def deck(r,u,k=1):
    return tuple(tau(r,x,k) for x in u)


def reduce(r0,u):
    return r0.evaluate(u[0]),r0.evaluate(u[1]),{}


def halves(r0,x):
    assert set(x.values())<={2}
    return r0.evaluate({k:1 for k in x})


def guard(r,r0,u,upper):
    return (halves(r0,sub(r,u[0],r.one)),halves(r0,u[1]))+(
        (halves(r0,u[2]),) if upper else ()
    )


def hidden(r,a,b,e,upper):
    return r.add(r.one,r.scale(2,a)),r.scale(2,b),r.scale(2,e) if upper else {}


def Delta(r0,u,v):
    return sub(r0,halves(r0,u[2]),halves(r0,v[2]))


def shift(r,v): # pure CP370 cross cycle
    return v[1],v[2],deck(r,v[0],3)


def mismatch(r,v,upper):
    return tuple(ratio(r,x,deck(r,y),upper) for x,y in zip(shift(r,v),v))


def cross(r,v,upper):
    return tuple(ratio(r,x,y,upper) for x,y in zip(shift(r,v),v))


def pairwise_norm(r,v,upper):
    out=one(r)
    for u in v:
        for j in (0,3,6): out=mul(r,out,deck(r,u,j),upper)
    return out


def trace_total(r,vals):
    ans={}
    for v in vals:
        for j in (0,3,6): ans=r.add(ans,tau(r,v,j))
    return ans


def cyclic_inverse(r,vals):
    T=lambda v:(v[1],v[2],tau(r,v[0],3))
    trace=trace_total(r,vals)
    diff=tuple(sub(r,a,b) for a,b in zip(T(vals),vals))
    x=diff
    acc=[trace]*3
    for j in range(9):
        acc=[r.add(z,r.scale(j,y)) for z,y in zip(acc,x)]
        x=T(x)
    return tuple(r.scale(pow(9,-1,r.m),y) for y in acc)


def actual(marks):
    p,m,e=marks
    for upper in (False,True):
        b=r0b=e.add(e.Y,e.mul(e.t,e.xi))
        labels=(e.xi,b,e.power(e.Z,2))
        u=hidden(p,*labels,upper)
        v=hidden(m,*labels,upper)
        for r,z in ((p,u),(m,v)):
            assert reduce(e,z)==one(e)
            g=guard(r,e,z,upper)
            assert g==labels[:len(g)]
            assert mul(r,z,z,upper)==one(r)
        # Independent conditional common-lift differences on each sign.
        rootp=(p.xi,p.t,p.scale(2,p.xi) if upper else {})
        rootm=(m.xi,m.t,{})
        assert reduce(e,rootp)==reduce(e,rootm)
        if upper: assert Delta(e,rootp,rootm)==e.xi
        triples=[]
        for r,root,k in ((p,rootp,u),(m,rootm,v)):
            # Use two distinct normalized differences on the two non-anchor components.
            target=(root,deck(r,mul(r,root,k,upper)),deck(r,root,2))
            assert all(reduce(e,deck(r,w,(-i)%9))==reduce(e,root) for i,w in enumerate(target))
            assert ratio(r,deck(r,target[1],8),root,upper)==k
            assert ratio(r,deck(r,target[2],7),root,upper)==one(r)
            triples.append(target)
        # Trace and full cross-cocycle exactly recover an actual hidden comparison.
        for r,target in zip((p,m),triples):
            w=mismatch(r,target,upper)
            assert all(reduce(e,z)==one(e) for z in w)
            lanes=tuple(zip(*(guard(r,e,z,upper) for z in w)))
            norm=guard(r,e,pairwise_norm(r,w,upper),upper)
            coc=tuple(zip(*(guard(r,e,z,upper) for z in cross(r,w,upper))))
            for samples,t,diffs in zip(lanes,norm,coc):
                assert t==trace_total(e,samples)
                assert diffs==(sub(e,samples[1],samples[0]),sub(e,samples[2],samples[1]),
                                sub(e,tau(e,samples[0],3),samples[2]))
                assert cyclic_inverse(e,samples)==samples
        # Hidden norm-only and cross-only controls stay at both widths.
        mu=p.power(p.xi,3)
        f=hidden(p,mu,{}, {},upper)
        w=mismatch(p,(f,)*3,upper)
        assert w!=(one(p),)*3 and cross(p,w,upper)==(one(p),)*3
        assert pairwise_norm(p,w,upper)!=one(p)
        w=mismatch(p,(one(p),hidden(p,p.one,{}, {},upper),one(p)),upper)
        assert tuple(guard(p,e,z,upper)[0] for z in w)==(e.one,e.one,{})
        assert all(deck(p,z,3)==z for z in w)
        assert pairwise_norm(p,w,upper)==one(p) and cross(p,w,upper)!=(one(p),)*3

        if upper:
            # Distinct Delta lanes are visible on truly descended repaired tuples.
            for x,trace_only in ((p.one,True),(p.xi,False)):
                a=(p.one,{},p.scale(2,x))
                desc=tuple(deck(p,a,i) for i in range(3))
                q=tuple(Delta(e,z,one(m)) for z in desc)
                assert q[0] and mismatch(p,desc,True)==(one(p),)*3
                assert (trace_total(e,q)!={})==trace_only
                assert (cross(p,desc,True)==(one(p),)*3)==trace_only
                assert Delta(e,pairwise_norm(p,desc,True),one(m))==trace_total(e,q)
            # Pair-group Delta cancels the normalized bb' cross terms before tracing.
            yp=(p.one,p.t,p.scale(2,p.xi))
            ym=(m.one,m.t,m.scale(2,m.Y))
            zp=(p.xi,p.Z,p.scale(2,p.t))
            zm=(m.xi,m.Z,m.scale(2,m.xi))
            assert reduce(e,yp)==reduce(e,ym) and reduce(e,zp)==reduce(e,zm)
            assert Delta(e,mul(p,yp,zp,True),mul(m,ym,zm,True))==e.add(
                Delta(e,yp,ym),Delta(e,zp,zm))
            # The genuine physical one-handed change, invisible on common repaired
            # images, has nonzero divided Delta even after genuine coefficient descent.
            base=(p.one,{},p.scale(2,p.mul(p.t,p.xi)))
            opposite=(m.one,{},m.scale(2,m.mul(m.t,m.xi)))
            js=p.changes(t=p.mul(p.i,p.t))
            after=tuple(p.evaluate(z,js) for z in opposite)
            assert reduce(e,base)==reduce(e,after)==one(e)
            defect=sub(e,halves(e,base[2]),halves(e,after[2]))
            assert defect==e.mul(sub(e,e.one,e.i),e.mul(e.t,e.xi)) and defect
            assert trace_total(e,tuple(tau(e,defect,i) for i in range(3)))=={}
            assert tau(e,defect)!=defect
    assert 18*2*2*3*3==648


if __name__=="__main__":
    for a in (1,2):
        actual((Higher(4,1,a),Higher(4,-1,a),Higher(2,1,a)))
    print("Both primitive-27 branches: common hidden lanes, exact cross-norm probes,")
    print("divided sign defects, physical one-hand mismatch and relative descent passed.")

