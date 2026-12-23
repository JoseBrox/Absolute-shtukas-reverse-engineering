"""Exact right-section Smith and actual original e1 extra-offer coefficient check."""
from collections import Counter
from itertools import product
from sympy import Matrix, ZZ, eye, zeros
from sympy.matrices.normalforms import smith_normal_form

n=12
E=[eye(n)[:,j] for j in range(n)]
R={j:E[j]+E[n-1-j] for j in range(8,12)}
right_plus=[Matrix([1,2,0]),Matrix([1,1,1]),Matrix([1,0,3])]
right_minus=[eye(3)[:,j] for j in range(3)]
def tens(a,b):
    return Matrix.vstack(*(u*b for u in a))
cols=[]
for r, a in enumerate((8,9,10)):
    cols += [tens(right_plus[r],E[j]) for j in range(a)]
    cols += [tens(right_minus[r], R[j] if r<2 else E[j]) for j in range(a,n)]
F=Matrix.hstack(*cols)
D=smith_normal_form(F,domain=ZZ)
smith=tuple(sorted(abs(D[j,j]) for j in range(3*n)))
assert smith==(1,)*34 + (3,3)
two=Counter((0 if a==1 else 1)+(0 if b==1 else 1) for a,b in product(smith,repeat=2))
assert two=={0:1156,1:136,2:4}
assert tuple(sum(min(h,e)*cnt for e,cnt in two.items()) for h in (1,2)) == (140,144)

B=Matrix.hstack(*E[:8],R[8],R[9],E[10],E[11]); inv=B.inv()
assert abs(B.det())==1
def common_chart(z):
    signed=[]
    for i in range(3):
        x=z[i*n:(i+1)*n,0]
        if i<2: x=x-x[10]*E[1]-x[11]*E[0]
        signed.append(inv*x)
    return signed
def test(z):
    _,y,z=common_chart(z)
    return (y[8]-z[8])%3
assert all(test(c)==0 for c in cols)
v=tens(right_plus[0],R[8]) # literal inactive 1+ on H12, not an inverse at 3
assert test(v)==2
_, _, vv_0 = common_chart(tens(right_plus[0],E[0]))
assert vv_0[0]==0
assert common_chart(tens(right_plus[0],E[0]))[0][0]==1
print('one-slot original right Smith 1^34,3^2; two-slot exponent counts',dict(sorted(two.items())))
print('strict raw caps at p=3: h=1 gives 140, h=2 gives 144 (before physical normalization)')
print('literal H12 1+ offer has y-z=2 mod 3; primitive P1 filler preserves this in tensor slot.')
