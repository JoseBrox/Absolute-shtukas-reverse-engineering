"""Exact defining polynomial and tower-order discriminant for A265's K1."""
import sympy as s
from sympy.polys.numberfields import round_two
X,U,V,W=s.symbols('X U V W')
f=U**4-46440
q=s.resultant(V**2-(144+U**2),(X-U-V)**2-(144-U**2),V)
P=s.Poly(s.resultant(f,q,U),X)
assert P.degree()==16 and P.is_irreducible
print('polynomial',P.as_expr())
# Discriminant of the monomial tower order Z[U,V,W], not of the
# one-generator suborder Z[U+V+W], and not asserted maximal at S.
D0=256*46440**3
Drel=256*(144**2-46440)**2
D=D0**4*Drel**4
assert s.factorint(D)=={2:124,3:60,5:12,7:8,17:8,43:12}
print('tower-order disc factors',s.factorint(D))
print('monogenic disc factors',s.factorint(P.discriminant()))
print('round two start')
try:
 ZK,dK=round_two(P)
 print('field disc',s.factorint(dK))
 print('ZK',ZK)
except Exception as e:
 print('error',repr(e))
