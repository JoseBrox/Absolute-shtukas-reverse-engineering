"""Exact controls for the Hermite congruence and field norm on the pure-period slice."""
import sympy as S

X = S.Symbol("X")
def G(Y):
    return Y**10+8*Y**8+22*Y**6+28*Y**4+17*Y**2+4

for ell, expected in ((3,0),(5,4),(9,6)):
    f = S.Poly((2*X)**(ell-1)*G(2*X)**ell/S.factorial(ell-1), X)
    V = f
    while f.degree() > 0:
        f = f.diff()
        V += f
    J = S.expand(6*V.eval(0)+4*V.eval(S.I/2)+4*V.eval(-S.I/2)+V.eval(S.I)+V.eval(-S.I))
    assert J.is_Integer
    assert int(J)%ell == 6*2**(ell-1)*4**ell%ell == expected
F = 105*11**2*((1+S.sqrt(2))/3*(2*X/11)**2+(S.sqrt(2)-1)/5*(2*X/11)+(3+2*S.sqrt(2))/7)
N = S.Poly(S.expand(F*F.subs(S.sqrt(2),-S.sqrt(2))), X)
assert N.all_coeffs() == [-19600,-388080,-721644,-11739420,3294225]
print("Exact Hermite residues and algebraic field norm verified.")
