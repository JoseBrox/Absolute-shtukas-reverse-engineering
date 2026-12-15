"""CP-110. Exact finite tests. Python 3.12 with SymPy 1.14."""
from fractions import Fraction as F
from itertools import product, permutations, combinations
from math import gcd
from functools import reduce
import sympy as s
from sympy import Matrix as M, eye, zeros


def harmonic(n):
    return sum((F(1, k) for k in range(1, n+1)), F(0))


def fusion():
    counts = 0
    for v in [(1, 2), (1, 3, 5), (1, 2, 1, 6), (7, 11, 23), (1,)]:
        c = [F(x, sum(v)) for x in v]
        for n in range(1, 32):
            a = sorted((x/i for x in c for i in range(1, n+1)), reverse=True)
            assert all(y <= F(1, i+1) for i, y in enumerate(a))
            assert sum(a) == harmonic(n)
            assert sum(a[n:]) <= sum(x*(harmonic(n)-harmonic(int(n*x))) for x in c)
            counts += 1
    print("fusion, sorted domination and tails", counts)


def instance(w):
    r = lambda i: sum(v*(-1 if i>>j & 1 else 1) for j, v in enumerate(w))
    H = sorted((i for i in range(1 << len(w)) if r(i)>0), key=lambda i:-r(i))
    h = len(H)
    assert 2*h == 1 << len(w)
    X = M([[int(j&i == j) for j in H] for i in H])
    Y = M([[int(j&i == 0) for j in H] for i in H])
    S = s.diag(*[(-1)**i.bit_count() for i in H])
    assert Y == X*S*X.T and abs(X.det()*Y.det()) == 1
    K = Y*X.inv()
    assert K*K == eye(h)
    # Direct tensor product expansion in the two row halves.
    A = reduce(s.kronecker_product, [M([[1, 0], [1, 1]])]*len(w))
    assert A.extract(H+[(1 << len(w))-1-i for i in H], H) == X.col_join(Y)
    return H, X, K, [r(i) for i in H]


def trace_mult(U,V,D,R,t):
    # Independent trace pairing on forward and reverse diagram maps.
    d = U.rows
    def annih(A):
        ker = A.T.nullspace()
        return M.hstack(*ker).T if ker else s.zeros(0,d)
    A,B = annih(U),annih(V)
    f = M.vstack(M.hstack(A,zeros(A.rows,d)), M.hstack(zeros(B.rows,d),B),
                 M.hstack(annih(D),annih(D)), M.hstack(annih(R), t*annih(R)))
    g = M.hstack(M.vstack(zeros(d,U.cols),U), M.vstack(V,zeros(d,V.cols)),
                 M.vstack(D,-D), M.vstack(t*R,-R))
    Fwd = f.nullspace()
    return g.row_join(M.hstack(*Fwd)).rank()-g.rank() if Fwd else 0


def pencil():
    count = 0
    for w in [[1,1,1], [4,3,2], [8,7,5,3], [8,7,5,4,3], [8,7,5,3,2,2]]:
        H,X,K,r = instance(w)
        d = len(H)
        for k in range(1,d):
            if r[k] == r[k-1] or (d>16 and k>5):
                continue
            U,V = eye(d)[:,:k],eye(d)[:,k:]
            Z = X[k:,:k]*X[:k,:k].inv()
            P,Q = K[:k,:k],K[k:,:k]
            for t in (s.Rational(1,2), s.Integer(-1), s.Integer(2)):
                B = Q - t*Z*P
                # Compute rank on kernel, followed by cokernel, by a doubled pencil.
                J = M.vstack(M.hstack(B,zeros(*B.shape)),M.hstack(Z*P,B))
                mu = J.rank()-2*B.rank()
                assert mu == trace_mult(U,V,X[:,:k],K[:,:k],t)
                count += 1
    print("simple scalar multiplicities, doubled pencil vs trace", count)
    H,X,K,r = instance([1,1,1])
    U,V = eye(4)[:,:1],eye(4)[:,1:]
    D,R = X[:,:1],K[:,:1]
    assert D == M([1,1,1,1]) and R == M([-2,-1,-1,-1])
    assert trace_mult(U,V,D,R,s.Rational(1,2)) == 1
    indices = []
    for A,B in combinations([U,V,D,R],2):
        X0 = A.row_join(B)
        assert X0.rank() == X0.cols
        indices.append(gcd(*(abs(int(X0[list(I),:].det()))
                             for I in combinations(range(4),X0.cols))))
    assert indices == [1,1,1,1,2,1]
    print("three-packet primitive pair indices", indices)


def parity():
    # For one binary label, triangular sweep identity verified by elimination
    # at all cuts induced by several projected directions in the free box.
    def rank(rows):
        piv = {}
        for x in rows:
            while x:
                k = x.bit_length()
                if k not in piv:
                    piv[k] = x
                    break
                x ^= piv[k]
        return len(piv)
    counts = 0
    for k in (2,3,4):
        for R in [1,2,3]:
            origins = list(product(range(R), repeat=k))
            def shift(b,i):
                return tuple(v+int(i==j) for j,v in enumerate(b))
            ports = {}
            for m,b in enumerate(origins):
                for i in range(k):
                    ports.setdefault(shift(b,i),{})[i] = m
            ext = []
            eq = []
            n = len(origins)
            for x,info in ports.items():
                row = sum(1<<j for j in info.values())
                for i in range(k):
                    if i not in info:
                        row |= 1<<(n+len(ext))
                        ext.append(x)
                eq.append(row)
            base = rank(eq)
            assert base == len(eq) and rank([v & ((1<<n)-1) for v in eq])==n
            for v in [tuple(range(1,k+1)),tuple((-2)**i for i in range(k))]:
                height = lambda p: sum(a*b for a,b in zip(p,v))
                for t in sorted(set(map(height,ports)))[:-1]:
                    def projection(side):
                        return rank(eq+[1<<(i+n) for i,x in enumerate(ext)
                                        if (height(x)>t) == side])-base
                    logrank = projection(True)+projection(False)-(len(ext)+n-base)
                    crossing = sum(height(b)+min(v)<=t<height(b)+max(v) for b in origins)
                    assert logrank == crossing
                    counts += 1
    print("binary code cut ranks",counts)


def packets():
    # Example with unused anisotropic factor and nontrivial quotient kernel.
    G = M([[2,-1],[-1,2]])/s.sqrt(3)
    for t in range(-10,11):
        u,v = M([1,t]),M([0,1])
        a,b,c = (u.T*G*u)[0],(u.T*G*v)[0],(v.T*G*v)[0]
        assert s.simplify((c-b*b/a)*a) == 1 and a>=1
    print("inactive lattice quotient volume checks",21)
    # Arithmetic order example and rectangular content with different prime optimizers.
    z = s.symbols('z')
    for m,l in product(range(5),repeat=2):
        f = [1, 2**m*z**2, 3**l*z**5]
        A = M([[s.diff(g,z,i)/s.factorial(i) for i in range(3)] for g in f])
        assert s.expand(A.det()) == 15*2**m*3**l*z**4
        B = A[:,0:2].row_join(2*A[:,2]).row_join(3*A[:,2])
        contents = [abs(int(s.expand(B[:,J].det()).coeff(z,4)))
                    for J in combinations(range(4),3)]
        assert gcd(*contents) == 15*2**m*3**l < min(x for x in contents if x)
    print("Wronskians and rectangular contents",25)
    # S3, standard two-dimensional representation on sum-zero triples.
    # psi(g)=<e1-e2, g(e1-e2)>/2
    group = list(permutations(range(3)))
    mul = lambda a,b: tuple(a[b[i]] for i in range(3))
    def inv(g):
        return tuple(g.index(i) for i in range(3))
    u = (1,-1,0)
    psi = lambda a:F(sum(u[i]*u[a[i]] for i in range(3)),2)
    assert sum(psi(a)**2 for a in group) == 3
    for g in group:
        chi = sum(i==g[i] for i in range(3))-1
        v = sum(psi(mul(mul(mul(a,g),inv(a)),b))*psi(b)
                for a in group for b in group)/36
        assert v == F(chi,4)
    print("S3 matrix coefficient class averages",6)
    # Exponentiated entropy bound on the maximal slope of diagonal(1,m).
    for m in range(1,251):
        assert 2*m <= 1+m*m
    print("maximal slope entropy correction, rational cases",250)


if __name__ == "__main__":
    fusion()
    pencil()
    parity()
    packets()
