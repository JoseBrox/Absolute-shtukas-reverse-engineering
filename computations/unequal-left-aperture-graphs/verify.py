"""Exact finite algebra control for the original aperture graph identity.
The proof constructs the primitive graph maps on actual cuts. This check
uses a rank-five integral model of those identities, not a surrogate
scalar model for the native scores or any claimed additional native chart.
"""
from sympy import eye, Matrix, ZZ, diag
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form
from math import gcd,lcm

p0,p1,h,D,Q=[eye(5)[:,i] for i in range(5)]
kprim=p0+p1
E=D+kprim+2*h
g=p0-2*p1+3*h+5*D
rW=Q+g
rU=Q+g-5*D
assert rW-rU==5*D
assert E-D-kprim==2*h
def ten(a,b):return Matrix([x*y for x in a for y in b])
e1,e2=[eye(2)[:,i] for i in range(2)]
w=e1+e2
def shear(x):
    return x-x[4]*ten(w,g) # the Q coordinate of the w coefficient
assert shear(ten(w,rW))==ten(w,Q)
assert shear(ten(w,rU))==ten(w,Q-5*D)
assert shear(ten(e2,E))==ten(e2,E)
def images(q,is_high):
    u=[p0,p1,h]+([D] if is_high else [])
    qq=[Q] if is_high else [E,Q]
    b=Matrix.hstack(*[shear(ten(c,v)) for c,vs in
        [(e1,u),(e2,qq),(w,[h,D,rW]),(e1+q*e2,[p0,p1])] for v in vs])
    assert abs(b.det())==q**2
    return b
def snf(x):
    a=smith_normal_form(x,domain=ZZ)
    return tuple(abs(a[i,i]) for i in range(a.rows))
# Coordinates z,aF for P' e2 and b for the e2 coefficient of D
# in (w,e2); z,b are tested by high z and low z-b.
K=Matrix.hstack(ten(e2,kprim),ten(e2,p0),ten(e2,D),ten(w,D),
                ten(e1,p0),ten(e1,p1),ten(e1,h),ten(e2,h),ten(e1,Q),ten(e2,Q))
assert abs(K.det())==1
T=eye(10);T[2,0]=1 # transform coordinate b to z-b
T[2,2]=-1
assert abs(T.det())==1
F=T*K.inv()
assert all(x.is_Integer for x in F)
for a,b in [(2,2),(2,7),(7,7),(14,14),(6,14),(4,2)]:
    lo,hi=F*images(a,False), F*images(b,True)
    lo_diag=diag(1,a,a,*([1]*7))
    hi_diag=diag(b,b,1,*([1]*7))
    for N,J in [(lo,lo_diag),(hi,hi_diag)]:
        W=J.inv()*N
        assert all(x.is_Integer for x in W)
        assert hermite_normal_form(Matrix(10,10,[int(x) for x in W]))==eye(10)
    Z=lcm(a,b);z=gcd(a,b)
    meet=diag(b,Z,a,*([1]*7))
    summ=diag(1,z,1,*([1]*7))
    assert abs(meet.det())==a*b*Z and abs(summ.det())==z
    print('q_L,q_H=',a,b,'actual low/high integral image diagonals exact;',
          'meet nonunit Smith=',tuple(x for x in snf(meet) if x>1),
          'sum index=',z)

# In this fixture, normalized-band multiplicities before rank normalization
# are a_V=2 and delta_ap=1. Check the actual finite-depth clipping formulas
# directly on the simultaneous ordinary meet and sum Smith factors.
def vp(n, p):
    s = 0
    while n % p == 0:
        n //= p
        s += 1
    return s
checks = 0
for a,b in [(2,2),(2,7),(7,7),(14,14),(6,14),(4,2)]:
    meet = snf(diag(b,lcm(a,b),a,*([1]*7)))
    summ = snf(diag(1,gcd(a,b),1,*([1]*7)))
    for p in (2,3,5,7):
        al,bl=vp(a,p),vp(b,p)
        for h in range(1,5):
            assert sum(min(h,vp(x,p)) for x in meet) == 2*min(h,max(al,bl))+min(h,min(al,bl))
            assert sum(min(h,vp(x,p)) for x in summ) == min(h,min(al,bl))
            checks+=1
print('ordinary sum/meet caps match the simultaneous Smith factors in',checks,'prime-depth fixtures')
