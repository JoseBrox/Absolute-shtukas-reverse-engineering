"""An integral defining polynomial for the degree-64 corestriction scalar field.
The degree is certified independently by the marked group stabilizer in A248.
No class or ray group computed here.
"""
import sympy as sp
X,U,Y=sp.symbols('X U Y')
# A8 abscissa x_A, with r^2=lambda, u_A^2=-r, and
# x_A^2+(2(1-r)u_A-2r)x_A+r^2=0.
PA=sp.Poly(sp.resultant(U**4-96*215**3,X**2+2*(U**3+215*U**2+215**2*U)*X+215**2*U**4,U),X)
# Marked cyclic B16 kernel field, A231's two-isogeny tower.
PB=sp.Poly(sp.resultant(U**4-119*215**3,(X-U)**2-430*U*(215**2+U**2),U),X)
assert PA.degree()==PB.degree()==8 and PA.LC()==PB.LC()==1
assert PA.is_irreducible and PB.is_irreducible
# The actual subgroup stabilizer shows [Q(x_A,B16 kernel):Q]=64.
# Squarefreeness of this resultant then proves that the displayed sum
# generates the field (there are 64 distinct values at its embeddings).
PC=sp.Poly(sp.resultant(PA.as_expr().subs(X,Y),PB.as_expr().subs(X,X-Y),Y),X)
assert PC.degree()==64 and PC.LC()==1
assert sp.gcd(PC,PC.diff()).degree()==0
assert PC.is_irreducible
print('P_A =',PA.as_expr());print('P_B =',PB.as_expr())
print('degree-64 primitive polynomial verified irreducible; coefficients',len(PC.all_coeffs()),'maximum bits',max(abs(int(z)).bit_length() for z in PC.all_coeffs()))
# Print integral coefficients only when explicitly requested, for GP input.
if __name__=='__main__':
 import sys
 if '--polynomial' in sys.argv:print(str(PC.as_expr()).replace('**','^').replace('X','x'))
