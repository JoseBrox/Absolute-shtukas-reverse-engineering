#!/usr/bin/env python3
"""AP27AN exact finite controls (SymPy). Not a Gaussian realization."""
from itertools import permutations
from sympy import Matrix, Rational as Q, eye, zeros, kronecker_product
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

s12 = Matrix([[0, 1], [1, 0]])
s23 = Matrix([[1, -1], [0, -1]])
G = Matrix([[2, -1], [-1, 2]])
lines = [Matrix([1, 0]), Matrix([0, 1]), Matrix([1, 1])]
def cat(mats):
    return Matrix.hstack(*mats)
def perp_projector(P, H):
    return eye(H.rows) - P * (P.T*H*P).inv() * P.T*H
def proj(P, H):
    return eye(H.rows) - perp_projector(P, H)
def sq_quotient(P, D, H):
    B = perp_projector(P, H)
    return (D.T*H*D).inv() * D.T*H*B*D
def fnorm_sq(X):
    # For H-selfadjoint X, tr(X²) is its induced Hilbert-Schmidt norm squared.
    return (X*X).trace()
def intersect_dim(Ps):
    return Ps[0].rows - cat([cat(p.T.nullspace()) for p in Ps]).rank()

assert s12**2 == s23**2 == (s12*s23)**3 == eye(2)
group = [eye(2), s12, s23, s12*s23, s23*s12, s12*s23*s12]
flags = set()
for g in group:
    assert g.T*G*g == G
    eps = []
    for line in lines:
        idx = next(i for i, oth in enumerate(lines) if (g*line).row_join(oth).rank() == 1)
        assert [int(e) % 2 for e in g*line] == list(lines[idx])
        eps.append(idx)
    flags.add(tuple(eps))
assert flags == set(permutations(range(3)))
print("6 integral S3 lifts / exact physical bit-form permutations / invariant A2 metric")

cases = 0
for mode in ("aligned", "twisted"):
    Us = [kronecker_product(line,eye(2)) for line in lines]
    Bs = [lines[0]]*3 if mode == "aligned" else lines
    Ls = [lines[1]]*3 if mode == "aligned" else lines
    Ds = [kronecker_product(l,b) for l,b in zip(lines,Bs)]
    # Select an integral basis, not just an arbitrary rational columnspace.
    Ps = [cat([U,kronecker_product(lines[(i+1)%3],L)])
          for i,(U,L) in enumerate(zip(Us,Ls))]
    H = kronecker_product(G,eye(2) if mode == "aligned" else G)
    for g in group:
        h = kronecker_product(g,eye(2) if mode == "aligned" else g)
        assert h.T*H*h == H
        for i in range(3):
            j = next(j for j in range(3) if cat([h*Us[i],Us[j]]).rank() == 2)
            assert cat([h*Ds[i],Ds[j]]).rank() == 1
            assert cat([h*Ps[i],Ps[j]]).rank() == 3
            cases += 1
    for i,j in permutations(range(3),2):
        assert abs(cat([Us[i],Us[j]]).det()) == 1
        assert abs(cat([Ps[i],Ds[j]]).det()) == 1
        # Primitive pair intersections and joins across the four marked levels.
        X,Y,Z = zeros(4,0),eye(4),4
        low = [X, Ds[i], Us[i], Ps[i], Y]
        high = [X, Ds[j], Us[j], Ps[j], Y]
        for M in low:
            for N in high:
                C = cat([M,N])
                smith = smith_normal_form(C,domain=ZZ)
                r = C.rank()
                assert all(abs(smith[k,k])==1 for k in range(r))
                assert r == min(Z, M.cols+N.cols)
                cases += 1
    assert (intersect_dim(Ps),cat(Ds).rank()) == ((2,2) if mode=="aligned" else (1,3))
    A = [proj(d,H) for d in Ds]
    B = [perp_projector(p,H) for p in Ps]
    Xs = [a-b for a,b in zip(A,B)]
    Ys = [a+b for a,b in zip(A,B)]
    c = sum((A[j]*B[i]).trace() for i,j in permutations(range(3),2))
    E = fnorm_sq(sum(Xs, zeros(4))) + sum(fnorm_sq(Ys[i]-Ys[j]) for i in range(3) for j in range(i))
    assert 18-4*c == E
    for i,j in permutations(range(3),2):
        assert sq_quotient(Ps[i],Ds[j],H) == Matrix([[Q(3,4) if mode=="aligned" else Q(9,16)]])
        cases += 1
    print(mode, "zero/positive rank and all-depth pair grids pass; positive triple dimensions",
          (intersect_dim(Ps),cat(Ds).rank()))
print(cases, "exact positive-step action, grid and quotient checks")

# Selected graph shrinkage in the native AP20d line chart and omitted-pair penalty.
T = cat([lines[0], lines[0]+2*lines[1]])
for L in (1,2,3,8,15,32,127,1024):
    H = T.inv().T * Matrix.diag(2, 6*L*L) * T.inv()
    assert s23.T*H*s23 == H
    for j in (1,2):
        assert sq_quotient(lines[0],lines[j],H) == Matrix([[Q(3*L*L,3*L*L+1)]])
    assert sq_quotient(lines[1],lines[2],H) == Matrix([[Q(12*L*L,(3*L*L+1)**2)]])
print("24 fixed-stabilizer gauge/rotated-penalty exact quotient checks")

# Original W coefficient determinants and physical floor, not a Gaussian replay.
rightplus = [Matrix(v) for v in [(1,2,0),(1,1,1),(1,0,3)]]
rightminus = [eye(3)[:,i] for i in range(3)]
assert [cat(rightminus[:i]+rightplus[i:]).det() for i in range(4)] == [-1,3,3,1]
q = (2,3,7,2,3,7)
for z in q:
    l = [Matrix(v) for v in [(1,0),(0,1),(1,1),(1,z)]]
    assert [cat([l[i-1],l[j-1]]).det() for i,j in [(1,4),(1,3),(3,2)]] == [z,1,1]
a = [Q(2,3),Q(3,4),Q(5,6)]
alpha = [Q(408,480),Q(404,480),Q(400,480)]
v = [Q(2,3)]*3
dR,dL=12,240
right_tail = sum(dR*(1-x) for x in a)
left_tail = sum(dL*(2-f-g) for f,g in zip(alpha,v))
B = (dL*right_tail + dR*left_tail/2)/(6*dR*dL)
assert (right_tail,left_tail,B) == (9,354,Q(119,480))
print("10 literal coefficient blocks; center normalized physical lower factor =",B)
