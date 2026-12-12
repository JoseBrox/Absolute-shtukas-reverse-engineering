"""Defining polynomial for the index-32 restricted scalar-readout field.
The degree/stabilizer identification is proved in the checkpoint.
No ray class group is computed.
"""
import sympy as sp
X,U,V,R,Z=sp.symbols('X U V R Z')
F=U**4-96*215**3
QX=X**2+2*(U**3+215*U**2+215**2*U)*X+215**2*U**4
QV=V**2-430*U*(215**2+U**2)
P16=sp.Poly(sp.resultant(F,sp.resultant(QX,QV.subs(V,Z-X),X),U),Z)
P32=sp.Poly(sp.resultant(R**2-25585,P16.as_expr().subs(Z,Z-R),R),Z)
for n,P in [(16,P16),(32,P32)]:
 assert P.degree()==n and P.LC()==1 and P.is_irreducible
 assert sp.gcd(P,P.diff()).degree()==0
 print('degree',n,'irreducible, max coefficient bits',max(abs(int(z)).bit_length() for z in P.all_coeffs()))
if __name__=='__main__':
 import sys
 if '--polynomial' in sys.argv:print(str(P32.as_expr()).replace('**','^').replace('Z','x'))
