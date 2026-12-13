"""CP-H07: exact checks of reference fields, good-model scaling, and Pell divisibility.
Requires Python 3 and SymPy. No computation of maximal orders is claimed.
"""
from fractions import Fraction as Q
from math import gcd
import sympy as s

z, x, A, B = s.symbols('z x A B')
f = x**3+A*x**2+B*x
assert s.expand(4*f*(3*x+A)-s.diff(f,x)**2) == 3*x**4+4*A*x**3+6*B*x**2-B**2

def val(n,p):
    n=abs(n); assert n
    v=0
    while n%p==0: n//=p; v+=1
    return v

refs=[(k,a,b,m,p) for k,a,b,m,p in [
 (1,3,2,3,11),(1,3,6,3,5),(1,7,2,3,5),(1,7,6,3,5),
 (2,3,4,3,5),(2,7,4,3,5),
 (3,3,8,4,5),(3,7,8,4,17),(3,11,8,4,5),(3,15,8,4,11)]]
for k,a,b,m,p in refs:
    aa,bb=b-a,-a*b
    P=z**4+4*aa*z**3+18*bb*z**2-27*bb**2
    C=108*(z**3+3*aa*z**2+9*bb*z)
    disc=abs(int(s.discriminant(P,z))); res=abs(int(s.resultant(P,C,z)))
    assert s.Poly(P,z,modulus=p).is_irreducible
    assert disc**2*6**24*res**5 < 2**640
    assert min(Q(m)-Q(k+2,3),Q(m)-Q(2*(k+2),3),Q(m)-2-Q(k,2))>=0
    print(k,a,b,p,disc,res)
assert len(refs)==10
print('all ten quartics irreducible; all root-discriminant upper bounds < 2^80')

def pell(n):
    x,y=1,0
    for _ in range(n): x,y=3*x+4*y,2*x+3*y
    assert x*x-2*y*y==1 and gcd(x,y)==1
    return x,y

for n in [2,3,7,15]:
    X,Y=pell(n)
    print('seed',n,X,Y)
assert val(pell(7)[1],13)>=2 and val(pell(15)[1],31)>=2
for n in [210,420,840,105,315,945]:
    X,Y=pell(n)
    # Certified factor of the power part, without factoring X or Y.
    D=1
    for p in [2,3,5,7,13,31]: D*=p**max(0,val(X*Y,p)-1)
    assert D>=403*n and val(Y,2)==1+val(n,2)
    assert val(2*Y*Y,2)==(3 if n%2 else 3+2*val(n,2))
    print('Pell index',n,'certified power-part / n',Q(D,n),'dyadic gap exponent',val(2*Y*Y,2))

# The rational parametrization underlying the IR30 cubic family.
w=s.symbols('w'); t=(1+w)**3/(2*(1+3*w*w)); sh=(1+w)/2
assert s.cancel(t-1-(w-1)**3/(2*(1+3*w*w)))==0
assert s.limit(sh/t,w,s.oo)==3
assert s.diff(t,w).subs(w,0)==Q(3,2)
print('IR30 rational-map compatibility and local derivative checked')
