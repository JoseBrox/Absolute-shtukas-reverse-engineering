"""An explicit degree-16 field of the subgroup b=0 mod16,c=0 mod4.
Field identification is the cyclic 2-isogeny-chain proof in A41.
"""
import sympy as s
from math import gcd
U,V,R,Z=s.symbols('U V R Z')
A=119*215**3
P=U**4-A
Q=(Z-U)**2-430*U*(215**2+U**2)
P8=s.Poly(s.resultant(P,Q,U),Z)
assert P8.degree()==8 and P8.is_irreducible
P16=s.Poly(s.resultant(R**2-1290,P8.as_expr().subs(Z,Z-R),R),Z)
assert P16.degree()==16 and P16.is_irreducible
for p in (P8,P16):
 print('polynomial',p.as_expr(),flush=True)
 d=abs(p.discriminant());f={}
 for q in (2,3,5,7,17,43):
  e=0
  while d%q==0:d//=q;e+=1
  if e:f[q]=e
 print('polynomial discriminant exponents at S',f,'remaining',d,flush=True)
print('Tower: u^4=119/215, v^2=2u(1+u^2), r^2=96/215.')
