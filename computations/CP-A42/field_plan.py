"""Exact degree and defining polynomial for the binary correction fields.
The ray class calculation itself is not performed.
"""
import sympy as sp
from itertools import product
x,y=sp.symbols('x y')
U=(-1,2,3,5,7,17,43)
def mask(a):return sum((int(a<0) if p==-1 else int(a%p==0))<<i for i,p in enumerate(U))
def basis(vals):
 span={0};out=[]
 for a in vals:
  m=mask(a)
  if m not in span:out.append(a);span|={v^m for v in span}
 return out
# The verified gamma table in check_scalar_massey.py, order signs (--),(-+),(+-),(++).
for case,rows in [(2,[(51170,17,[1,129,301,21]),(357,42,[129,1,21,301])]),(3,[(51170,42,[129,1,21,301]),(357,17,[1,129,301,21])])]:
 for a,b,gs in rows:
  for (s,t),g in zip(product((-1,1),repeat=2),gs):
   rad=basis([25585,t*b,g]);P=x
   for v in rad:P=sp.resultant(y*y-v,P.subs(x,x-y),y)
   P=sp.Poly(P,x);assert P.degree()==2**len(rad) and P.is_irreducible
   print(case,s*a,t*b,g,'radicands',rad,'degree',P.degree(),'polynomial',P.as_expr())
