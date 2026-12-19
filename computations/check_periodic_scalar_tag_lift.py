"""Exact finite and phase controls for the dyadic scalar-tag comparison."""
from fractions import Fraction as F
from itertools import product

# Kernel of induced scalar extension: both actual residue factors.
def mulraw(x,y):
    z=0
    while y:
        if y&1: z^=x
        x<<=1; y>>=1
    return z
def rem(x,y):
    while x and x.bit_length()>=y.bit_length():
        x^=y<<(x.bit_length()-y.bit_length())
    return x
g=0b10011; h=0b11001
assert mulraw(g,h)==sum(1<<j for j in (0,1,3,4,5,7,8))
for f in (g,h):
    assert all(rem(f,d) for d in (0b10,0b11,0b111))
    fm=lambda x,y:rem(mulraw(x,y),f)
    inv={x:next(y for y in range(1,16) if fm(x,y)==1) for x in range(1,16)}
    for v in product(range(16),repeat=4):
        k=next((i for i in range(4) if v[i]),4)
        if k>=3: continue
        w=(0,)*(2-k)+v[:2+k]
        x=fm(w[3],inv[w[2]])
        # multiply by 1+xU to remove the tail, leaving pure U^2 delta
        assert w[3]^fm(w[2],x)==0 and w[2]!=0
# E_ind = (a,Ua,b,Ub,U^2 b,U^3 b); use bitsets of unit coordinates.
a,Ua,b,Ub,U2b,U3b=(1<<j for j in range(6))
def linear(x,cols):
    z=0
    for i,c in enumerate(cols):
        if x>>i&1: z^=c
    return z
U=(Ua,0,Ub,U2b,U3b,0)
pi=(1,2,2,0,0,0)
delta=b^Ua
du=[delta]
for i in range(3): du.append(linear(du[-1],U))
assert du==[delta,Ub,U2b,U3b]
ker={q for q in range(64) if linear(q,pi)==0}
assert ker=={linear(q,du) for q in range(16)}
embedded={linear(q,(a,b,U2b)) for q in range(8)}
assert ker&embedded=={0,U2b}
assert all(linear(linear(q,U),pi)==linear(linear(q,pi),(2,0)) for q in range(64))
# Both individual reads split but cannot globally commute on delta.
retr=(1,0,2,0,4,0)
assert linear(delta,retr)==2 and linear(linear(delta,U),U)==U2b
assert linear(linear(delta,U),U)==U2b and linear(U2b,retr)==4
assert linear(linear(delta,retr),(1,2,0))!=linear(delta,pi)

def lengths(N,anchors):
    return sum(min(m,max(0,N-q)) for m,q in anchors)
coh=[lengths(N,((2,22),(3,23))) for N in range(22,30)]
emb=[sum(e<N for e in (22,23,25)) for N in range(22,30)]
sat=[sum(e<N for e in (22,23)) for N in range(22,30)]
pt=[x if y<3 else 5 for x,y in zip(sat,emb)]
assert coh==[0,1,3,4,5,5,5,5] and pt==[0,1,2,2,5,5,5,5]
assert F(sum(coh),7)==4 and F(sum(pt),7)==F(25,7)
assert [x+y for x,y in zip(coh,emb)][:5]==[0,2,5,6,8]
for k,N in product(range(-4,5),range(20,31)):
    assert lengths(N+7*k,((2,22+7*k),(3,23+7*k)))==lengths(N,((2,22),(3,23)))

# Discrete phase pulse cardinalities, including a partial CRT action.
for ph in range(1,8):
    N,d=ph+23,ph+20
    D={e for e in (22,23) if e<N and e>=d}
    assert D==({22,23} if ph<=2 else {23} if ph==3 else set())
    assert (22 in D or (22<N and 23 in D))==(ph<=3)
assert [F(10+r,14) for r in range(3)]==[F(5,7),F(11,14),F(6,7)]
for summed,base,extra in ((False,F(11,7),F(13,7)),(True,F(4,7),F(6,7))):
    costs=[]
    for t in range(1,8):
        d=t+(22 if summed else 15)
        D={e for e,k in zip((22,23,25),(23,24,26) if summed else (23,17,19)) if d<k}
        costs.append((len(D),len(D|({23} if 25 in D else set()))))
    assert tuple(F(sum(z[i] for z in costs),7) for i in (0,1))==(base,extra)

# Actual chosen incomparable caps. In the range tested the monic
# observed lanes are independent coefficient residue rows. Compute
# row spaces in explicit u_e, v_e coefficient variables.
S={2*i+7*j for i in range(25) for j in range(8)}
def observations(kind,N,d):
    sat_in=kind=="saturated"; shift=set(range(60)) if sat_in else S
    U={16+e for e in shift}; V={22+e for e in shift}
    tags=(22,23,25) if kind=="embedded" else (22,23)
    def u(e): return 1<<e if e in U else 0
    def v(e): return 1<<(40+e) if e in V else 0
    return [r for e in range(d) for r in (u(e),u(e)^v(e)) if r]+[
            v(e)^u(e-7) for e in tags if e<N]
def rank(rows):
    piv={}
    for r in rows:
        while r:
            j=r.bit_length()
            if j in piv: r^=piv[j]
            else: piv[j]=r; break
    return len(piv)
for kind,expected in (("embedded",[1,0,1,0,0,0,0]),
                       ("hybrid",[1,0,0,0,0,0,0]),
                       ("saturated",[0]*7)):
    actual=[]
    for t in range(1,8):
        X=observations(kind,t+23,t+15); Y=observations(kind,t+22,t+16)
        M=observations(kind,t+22,t+15); J=observations(kind,t+23,t+16)
        assert rank(X+Y)==rank(J)==rank(X+Y+J)
        assert rank(M+X)==rank(X) and rank(M+Y)==rank(Y)
        actual.append(rank(X)+rank(Y)-rank(J)-rank(M))
    assert actual==expected

# True native phase/wrap of the three named monic representatives.
for e,j,k in ((22,4,2),(23,1,3),(25,2,3)):
    assert e==2*j+7*k and (2*j)%7+7*(k+(2*j)//7)==e
for k in range(-4,5):
    for j,N in product(range(7),range(14,32)):
        assert max(k,(N+7*k-2*j+6)//7)==k+max(0,(N-2*j+6)//7)
print("Actual induced scalar extension, clipped universality, native phase, supplement pulses and both overlap witnesses passed.")
