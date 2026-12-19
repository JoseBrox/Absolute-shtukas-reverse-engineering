#!/usr/bin/env python3
"""Actual centered cube/ninth transport of CP371 raw-width unit guards."""

from itertools import product

from check_physical_sign_swap_and_coefficient_norm import Chart
from check_raw_width_norm_guard import gamma3, image, lmul, sub


class Stage(Chart):
    """The actual order 3^j orbit xi_j^(3^(j-1))=zeta^a."""

    def __init__(self,m,sign,a,j):
        super().__init__(m,sign)
        self.j=j
        self.a=a
        self.degree=3**(j-1)
        self.order=3**j
        z=self.power(self.zeta,a)
        self.exponents=self.exponents[:5]+(self.degree,)+self.exponents[6:]
        self.rules=self.rules[:5]+(z,)+self.rules[6:]
        if j==1:
            self.xi=z


def deck(r,x,k=1):
    return r.evaluate(x,r.changes(xi=r.power(r.xi,pow(4,k,r.order))))


def coefficient_trace(r,x,d,step=1):
    out={}
    for i in range(d):
        out=r.add(out,deck(r,x,i*step))
    return out


def coefficient_norm(r,u,d,step=1):
    out=(r.one,)+({},)*(len(u)-1)
    for i in range(d):
        out=lmul(r,out,tuple(deck(r,x,i*step) for x in u))
    return out


def inclusion(dst,x):
    return dst.evaluate(x,dst.changes(xi=dst.power(dst.xi,3)))


def normalized_cube(r,u):
    polynomial=({}, r.const(3), r.one, r.one)[:len(u)]
    power=(r.one,)+({},)*(len(u)-1)
    result=({},)*len(u)
    for a in u:
        result=tuple(r.add(b,r.mul(a,c)) for b,c in zip(result,power))
        power=lmul(r,power,polynomial)
    return result


def normalized_repair_cube(r,p):
    x,c,n=p[:3]
    out=x,r.scale(3,c),r.scale(3,n)
    return out+(r.add(r.scale(2,n),p[3]),) if len(p)==4 else out


def shear(r,u):
    _,b,c=u[:3]
    return sub(r,r.add(b,r.power(b,2)),r.scale(2,c))


def guards(r,u):
    return gamma3(r,u),shear(r,u)


def marked(r,u):
    h,A=guards(r,u)
    return (sub(r,h,A),A) if r.j%2==0 else (h,A)


def common(r,u):
    return tuple(r.evaluate(x) for x in u)


def closed(r,x):
    return r.evaluate(x,r.changes(i=r.one,t=r.one,Y={},Z={},N={}))


def hensel(s,height=8):
    a=1
    for i in range(1,height):
        choices=[v for v in (a,a+2**i) if pow(v,3**s,2**(i+1))==3%(2**(i+1))]
        assert len(choices)==1
        a=choices[0]
    return a


def centers():
    assert [hensel(j) for j in (1,2,3,4)]==[123,35,219,67]
    for j in (1,2):
        a,b=hensel(j+2),hensel(j+1)
        assert a**3%256==b and b**3%256==hensel(j)
        assert (b-a)%16==8
        L=a*a+a*b+b*b
        alpha,beta,k=3*a*a,3*b*b,3*(b+a)
        assert (alpha%4,(3*a)%4,1)==(3,1,1)
        assert (L%4,alpha%4,k%4,(L*beta)%4)==(3,3,2,1)


def raw_fixtures(r):
    return (
        (r.one,r.t,{},{}),
        (r.one,r.xi,r.Y,r.Z),
        (r.one,{},r.xi,r.t),
        (r.one,{},{},r.xi),
        (r.one,r.zeta,{},{}),
    )


def edge(p,r):
    r0=Stage(2,r.sign,r.a,r.j)
    q=r.degree//p.degree
    assert q==3
    r.map_check(p,r.changes(xi=r.power(r.xi,3)))
    for u in raw_fixtures(p):
        inc=tuple(inclusion(r,c) for c in u)
        v=normalized_cube(r,inc)
        assert normalized_cube(r,v)==inc
        assert v[:3]==normalized_cube(r,inc[:3])
        assert image(r,v)==normalized_repair_cube(r,image(r,inc))
        assert image(r,v[:3])==normalized_repair_cube(r,image(r,inc[:3]))
        h,A=guards(r,inc)
        assert guards(r,v)==(sub(r,A,h),A)
        x,B=marked(p,u)
        assert marked(r,v)==(r.scale(-1,inclusion(r,x)),inclusion(r,B))
        assert tuple(deck(r,c) for c in inc)==tuple(inclusion(r,deck(p,c)) for c in u)
        n=coefficient_norm(r,v,r.degree)
        oldN=normalized_cube(r,tuple(inclusion(r,c) for c in coefficient_norm(p,u,p.degree)))
        assert n==lmul(r,lmul(r,oldN,oldN),oldN)
        assert guards(r,n)==(
            coefficient_trace(r,sub(r,A,h),r.degree),
            coefficient_trace(r,A,r.degree),
        )
        # Correctly typed reverse norm: coefficient norm, then inverse centered cube.
        nr=coefficient_norm(r,v,q,p.degree)
        back=normalized_cube(r,nr)
        assert back==lmul(r,lmul(r,inc,inc),inc)
        assert guards(r,back)==(r.scale(q,h),r.scale(q,A))

    # Transported norm on *arbitrary child* units need not equal a norm on a pullback.
    for u in raw_fixtures(r):
        n=coefficient_norm(r,u,q,p.degree)
        assert all(exp[5]%3==0 for x in n for exp in x)
        h,A=guards(r,u)
        th=coefficient_trace(r,h,q,p.degree)
        tA=coefficient_trace(r,A,q,p.degree)
        assert guards(r,normalized_cube(r,n))==(sub(r,tA,th),tA)

    # Explicit trace-zero/lift control in the actual relative cubic.
    z=sub(r,deck(r,r.xi,p.degree),r.xi)
    assert z and not coefficient_trace(r,z,q,p.degree)
    y={}
    for i in range(q): y=r.add(y,r.scale(i,deck(r,z,i*p.degree)))
    y=r.scale(pow(q,-1,r.m),y)
    assert sub(r,deck(r,y,p.degree),y)==z

    # Over the fixed O6 child the first edge is coefficient-degree 1, yet the
    # cubic coordinate still shears; the second edge above is coefficient-degree 3.
    if r.j==2:
        for i in range(3):
            u=(r.one,deck(r,r.xi,i),r.t,r.Y)
            assert guards(r,normalized_cube(r,u))==(sub(r,shear(r,u),gamma3(r,u)),shear(r,u))

    # One exact before/after determinant norm distinction over F4, at a real sign.
    if r.j==3:
        u=(r.one,r.t,{},{}); v=normalized_cube(r,u)
        a=gamma3(r,v)
        assert closed(r0,a)==r0.one
        if r.m==4:
            assert r.scale(9,a)!=r.scale(3,a)
            assert gamma3(r,coefficient_norm(r,v,9))==r.scale(9,a)


def composite(r1,r2,r3):
    for u in raw_fixtures(r1):
        m=normalized_cube(r2,tuple(inclusion(r2,x) for x in u))
        t=normalized_cube(r3,tuple(inclusion(r3,x) for x in m))
        direct=tuple(inclusion(r3,inclusion(r2,x)) for x in u)
        assert t==direct
    for u in raw_fixtures(r3):
        trace9=lambda x: coefficient_trace(r3,x,9)
        t=coefficient_norm(r3,u,3,3)
        t=normalized_cube(r3,t)
        t=coefficient_norm(r3,t,3,1)
        t=normalized_cube(r3,t)
        h,A=guards(r3,u)
        assert guards(r3,t)==(trace9(h),trace9(A))


def obstruction(r):
    if r.m==4:
        u=(r.one,r.one,{},{})
        v=normalized_cube(r,u)
        assert lmul(r,u[:3],v[:3])==(r.one,{},{})
        assert shear(r,u)==r.const(2)
    else:
        z=r.zeta
        u=(r.one,z,{},{})
        T=normalized_cube(r,u)
        g=(r.one,r.power(z,2),{})
        inverse=(r.one,z,r.power(z,2))
        assert lmul(r,u[:3],inverse)==(r.one,{},{})
        assert lmul(r,T[:3],inverse)==lmul(r,g,g)==(r.one,{},z)
        assert shear(r,u)==r.one


def trace_and_link(a):
    p,m,e=Stage(4,1,a,3),Stage(4,-1,a,3),Stage(2,1,a,3)
    # Constructively invert Artin-Schreier on a real nilpotent ideal fixture.
    n=e.add(sub(e,e.i,e.one),e.add(e.Y,e.mul(e.t,e.Z)))
    both={}; y=n
    while y:
        both=e.add(both,y); y=e.power(y,2)
    assert e.add(both,e.power(both,2))==n
    # Independent even-pair shifts change A by the full linked reduction kernel.
    up=(p.one,p.t,p.xi,p.Y)
    um=(m.one,m.t,m.xi,m.Y)
    for r,u,z in ((p,up,p.xi),(m,um,m.Y)):
        v=(r.one,r.add(u[1],r.scale(2,z)),u[2],u[3])
        assert sub(r,shear(r,v),shear(r,u))==r.scale(2,z)
    # Divided quadratic and cubic discrepancies are transported separately.
    um=(m.one,m.t,{},m.Z)
    vp,vm=normalized_cube(p,up),normalized_cube(m,um)
    assert sub(e,e.evaluate(up[2]),e.evaluate(um[2]))==sub(e,e.evaluate(vp[2]),e.evaluate(vm[2]))
    assert sub(e,e.evaluate(gamma3(p,vp)),e.evaluate(gamma3(m,vm)))==e.scale(
        -1,sub(e,e.evaluate(gamma3(p,up)),e.evaluate(gamma3(m,um)))
    )
    j=p.changes(t=p.mul(p.i,p.t))
    assert tuple(p.evaluate(x,j) for x in normalized_cube(m,um))==normalized_cube(
        p,tuple(p.evaluate(x,j) for x in um)
    )
    # This pair does not recover the whole raw quadratic guard.
    for r in (p,m,e):
        c=r.scale(2,r.xi) if r.m==4 else r.xi
        u=(r.one,{},c,{})
        assert c and guards(r,u)==({},{})
        assert tau_diff(r,c)


def sharp_linked_probe(a):
    p,m,e=Stage(4,1,a,2),Stage(4,-1,a,2),Stage(2,1,a,2)
    stage3=Stage(2,1,a,3)
    def u(r):
        b=r.mul(r.t,r.xi)
        return r.one,b,{},r.scale(-pow(3,-1,r.m),r.power(b,3))
    up,um=u(p),u(m)
    j=p.changes(t=p.mul(p.i,p.t))
    v=tuple(p.evaluate(c,j) for c in um)
    one=(p.one,{},{},{})
    assert coefficient_norm(p,up,3)==coefficient_norm(p,v,3)==one
    assert coefficient_norm(m,um,3)==one
    assert gamma3(p,up)==gamma3(p,v)=={}
    assert common(e,up)==common(e,um)
    delta=sub(e,shear(e,common(e,v)),shear(e,common(e,up)))
    assert delta==e.mul(sub(e,e.i,e.one),e.mul(e.t,e.xi)) and delta
    y=normalized_cube(stage3,tuple(inclusion(stage3,c) for c in common(e,v)))
    x=normalized_cube(stage3,tuple(inclusion(stage3,c) for c in common(e,up)))
    assert sub(stage3,gamma3(stage3,y),gamma3(stage3,x))==inclusion(stage3,delta)


def AS_rank(r):
    basis=list(product(*(range(n) for n in r.exponents[:-1])))
    slots={e+(0,):i for i,e in enumerate(basis)}
    pivots={}
    for index,e in enumerate(basis):
        v=(1<<index)^sum(
            1<<slots[g] for g,a in r.monomial(tuple(2*i for i in e)+(0,)).items() if a
        )
        while v:
            h=v.bit_length()-1
            if h not in pivots:
                pivots[h]=v
                break
            v^=pivots[h]
    assert len(pivots)==len(basis)-1


def tau_diff(r,x):
    return sub(r,deck(r,x),x)


if __name__=="__main__":
    centers()
    for a in (1,2):
        for m,s in ((4,1),(4,-1),(2,1)):
            stages=[Stage(m,s,a,j) for j in (1,2,3)]
            for p,r in zip(stages,stages[1:]): edge(p,r)
            for r in stages: obstruction(r)
            composite(*stages)
        trace_and_link(a)
        sharp_linked_probe(a)
        for j in (1,2,3): AS_rank(Stage(2,1,a,j))
    print("Both literal cube maps and direct ninth: exact width, repair, guard and norm transport.")
    print("Both signs/common: intrinsic-split obstruction, affine correction and linked fixtures passed.")

