from fractions import Fraction as F
from itertools import product
from random import Random

# Exact normalized BN margins and both BP fixture arrangements.
b = F(1, 48000)
eps = b/1000
mu = F(9, 10**13)/256000*(b/500)**2
s = mu/100
lo, hi = -b/2, b/2
left_edge, right_edge = -b/50, b/50
assert min(left_edge-lo, hi-right_edge) == 12*b/25 > 5*s/4 > 0
assert lo+b/4+5*s/4 < left_edge
assert b/8-5*s/4 > right_edge
assert F(24,5)*s == F(24,500)*mu < mu
assert F(8,5)*s < b/125
assert F(199,500)*F(29,48) > F(1,5)  # phi(1), from the alternating Taylor bound
assert F(95,100)-b/2-(F(44,100)+eps)-5*s/4 > 5*s/4

# Finite integral, deliberately noncommuting projection fixture.
# These coordinates test the exact algebra, not the existence or ranks of W.
Z0 = (0,0,0,0)
xs = (-13, -12, -11, -10)    # earlier-frame grade labels
ys = (30, 31, 32, 33)        # terminal-frame grade labels
def add(u,v): return tuple(a+b for a,b in zip(u,v))
def mul(k,u): return tuple(k*a for a in u)
def sub(u,v): return add(u,mul(-1,v))
def e_inv(z):
    a0=z[0]; a1=z[1]-a0; a2=z[2]-a1; a3=z[3]-a2
    return (a0,a1,a2,a3)
def e_out(a): return (a[0], a[0]+a[1], a[1]+a[2], a[2]+a[3])
def term(z,pred): return tuple(v if pred(x) else 0 for x,v in zip(ys,z))
def earlier(z,pred): return e_out(tuple(v if pred(x) else 0 for x,v in zip(xs,e_inv(z))))
def p_a(z,a): return earlier(z,lambda x: x>=-a)
def split(z, readings, tau):
    al=min(a for a,t in readings); ah=max(a for a,t in readings)
    tl=min(t for a,t in readings); th=max(t for a,t in readings)
    e=term(z,lambda x: x<=tl-tau)
    l=term(z,lambda x: x>=th+tau)
    g=sub(sub(z,e),l)
    n=lambda v: earlier(v,lambda x: -ah-tau<x<-al+tau)
    return al,ah,e,l,g,n
def gate(z, readings, tau, mod=0):
    al,ah,e,l,g,n=split(z,readings,tau)
    vals=g+n(l)
    return all((3*x)%mod==0 for x in vals) if mod else not any(vals)
def selectors(readings):
    return ((min(readings,key=lambda z:z[1]),max(readings,key=lambda z:z[1])),
            (min(readings,key=lambda z:z[0]),max(readings,key=lambda z:z[0])))

cols=((1,2,0),(1,0,0),(1,1,1),(0,1,0),(1,0,3),(0,0,1))
def synth(src):
    return tuple(tuple(sum(c[j]*x[k] for c,x in zip(cols,src)) for k in range(4))
                 for j in range(3))
def literal(z, readings, tau):
    al,ah,e,l,g,n=split(z,readings,tau)
    r=sub(z,e)
    w=n(r)
    rr=sub(r,w)
    p=p_a(rr,al)
    q=sub(rr,p_a(rr,ah))
    assert add(p,q)==rr
    assert not any(earlier(p,lambda x:x<-al+tau))
    assert not any(earlier(q,lambda x:x>-ah-tau))
    src=(mul(-3,p),q,mul(6,p),Z0,add(add(mul(-2,p),w),e),mul(3,l))
    y=synth(src)
    assert y==(z,Z0,add(mul(3,z),mul(3,sub(w,g))))
    return y

grid=list(product(range(9,14),range(29,35)))
rand=Random(27)
families=[[(9,30),(10,32),(13,31),(11,34)],
          [(11,29),(9,33),(12,34),(13,32)]]
families += [rand.sample(grid,k) for k in (3,4,5,6,7,8) for _ in range(6)]
noncommuting = (term(earlier((0,1,0,0), lambda x:x==-12),lambda y:y>=32)
                != earlier(term((0,1,0,0),lambda y:y>=32),lambda x:x==-12))
assert noncommuting
ordinary=fresh=0
for readings in families:
    tx,ax=selectors(readings)
    for tau in (F(1,2),F(1)):
        for z in product((-1,0,1), repeat=4):
            accept=gate(z,readings,tau)
            assert accept==(gate(z,tx,tau) and gate(z,ax,tau))
            y=literal(z,readings,tau)
            if accept: assert y==(z,Z0,mul(3,z))
            ordinary+=1
        for p,h in ((2,1),(2,3),(3,1),(3,2),(3,3),(5,2),(7,2)):
            m=p**h
            for _ in range(20):
                z=tuple(rand.randrange(m) for _ in range(4))
                accept=gate(z,readings,tau,m)
                assert accept==(gate(z,tx,tau,m) and gate(z,ax,tau,m))
                if p==3 and h==1: assert accept
                y=literal(z,readings,tau)
                if accept:
                    assert all((u-v)%m==0 for a,b_ in zip(y,(z,Z0,mul(3,z))) for u,v in zip(a,b_))
                fresh+=1
print("exact BP positive margins, rank-trim constants, and both actual fixture spacings passed")
print(f"{ordinary} ordinary two-pair/readout and literal synthesis controls passed")
print(f"{fresh} fresh two-pair/explicit modulo-depth witness controls passed")
