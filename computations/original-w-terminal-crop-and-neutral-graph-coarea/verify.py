from fractions import Fraction as F
from math import comb

r = F(1, 48000*4000)
maxdelta = r/64
deltas = [maxdelta/8192, maxdelta/77, maxdelta]
checked = 0
for d in deltas:
    for th in [-d/128, -d/300, F(0), d/300, d/128]:
        tau = -r+th
        a = {1:5*r/2, 2:-r/2, 3:3*r/2+d, 4:-r/2-d}
        def head(ids):
            values = [a[i] for i in ids]
            return min(values)-tau,max(values)+tau
        h12,h23,h34 = head((1,2)), head((2,3)),head((3,4))
        h = head((1,2,3,4))
        assert h12==(r/2-th,3*r/2+th)
        assert h23==(r/2-th,r/2+d+th)
        assert h34==(r/2-d-th,r/2+d+th)
        assert h == head((1,3,4)) == (h34[0],h12[1])
        assert h23==(max(h12[0],h34[0]),min(h12[1],h34[1]))
        assert h23[0]<h23[1] and h34[1]<h[1]
        assert h[1]-h34[1] == r-d
        j=(7*r/8,9*r/8)
        ja=(r/2-d/2,r/2+d/2)
        neck=(r/2-2*d,r/2+2*d)
        assert h34[1]<j[0]<j[1]<h[1]
        assert h34[0]<ja[0]<ja[1]<h34[1]
        assert neck[0]<h34[0]<h34[1]<neck[1]<j[0]
        assert tau<-r/8<r/8<-tau
        assert (r/2+3*r/2+d) < 6*r
        assert 0 < -2*tau < F(22,100)
        checked += 1
assert F(5,6)*r < F(17,30)*2*r
assert F(2,5)*max(5*r/2,2*r,F(1,96000))<F(1,48000)
assert F(7,10)-F(42,100)+2*r<F(29,100)
assert F(98,100)-F(42,100)+2*r<F(57,100)
assert F(29,100)<2*F(22,100)
assert F(57,100)<3*F(22,100)
assert 2*(2-F(98,100))>2 and 2*F(66,100)>F(13,10)

# Exact formal coefficients of (5) in (pi_a(z),x,z) coordinates.
G = [(1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1)]
U = [(3,0,0),(1,1,-1),(-6,0,0),(0,0,0),(2,0,1),(0,0,-3)]
prod = tuple(tuple(sum(G[k][i]*U[k][j] for k in range(6))
                   for j in range(3)) for i in range(3))
assert prod == ((0,1,0),(0,0,0),(0,0,0))
assert G[1] == (1,0,0)
q=(2,3,7,2,3,7)
assert q[5]==7 and q[1]==3
a,b=F(-4,3),F(7,3)
assert a+b==1 and b*q[1]==q[5]
trace,det=1+a*a+b*b,b*b
assert trace==F(74,9) and det==F(49,9)
assert trace**2-4*det==F(64*58,81)
assert 81-37>0 and (81-37)**2>16*58
for n in [20,32,55,100,200]:
    m=n-2
    roster=sum(sum(4**j*comb(m,j) for j in range(k+1))
               for k in [0,1,2])
    assert roster==3+8*m+16*comb(m,2)
print(f"EG OK: {checked} reflected endpoint cases, original guarded score and roster constants.")
print("EG OK: full literal six-slot synthesis, unit anchor, actual q=7 to q=3 transfer, exact two-column Gram.")
print("Native crossing and the common real transport norm are not evaluated by these exact controls.")
