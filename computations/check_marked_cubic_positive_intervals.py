"""Exact same-cylinder branch controls, not tests of the released cutoffs."""
from fractions import Fraction as Q

def f(x):
    return x**3+x*x-2*x-1

controls = (
    ((267335362713281462119813918907032364555330,
      749057040901417040539660138166298972405660,
      333361744655873037462061514795205093192220), ((7, 9), (84, 86))),
    ((260602046485058873520744394521693388890274,
      730190708074453067098081047468603822061984,
      324965436653899643929778275629288616621896), ((61, 63), (269, 271))),
)
for (a, b, c), widths in controls:
    def u(x):
        return a+b*x+c*x*x
    assert (a%4,b%4,c%4) == (2,0,0)
    for p, roots, marked in ((29,(409,511,761),(0,-1,-1)),
                             (13,(34,140,163),(0,1,2))):
        assert len({x%p for x in roots}) == 3
        for x, leg in zip(roots,marked):
            assert f(x)%(p*p) == 0 and (3*x*x+2*x-2)%p != 0
            z=u(x)
            for i, j in enumerate((z,z+1,2*z+1)):
                assert (j%p==0) == (i==leg) and j%(p*p) != 0
    bounds = [(10**41,10**43), *((Q(l,100),Q(h,100)) for l,h in widths)]
    for i, (ends, (lo, hi)) in enumerate(zip(((1,2),(-1,0),(-2,-1)),bounds)):
        l, h = map(Q, ends)
        assert f(l)*f(h)<0
        for _ in range(800):
            m=(l+h)/2
            if f(l)*f(m)<0:
                h=m
            else:
                l=m
        assert (b+2*c*l)*(b+2*c*h)>0
        assert lo<min(u(l),u(h))<=max(u(l),u(h))<hi
        if i==1:
            assert 2*hi**2<1
        if i==2:
            assert 2*lo**2>1
print("Verified 36 finite orders, six embedding brackets, and the two deletion branches.")
