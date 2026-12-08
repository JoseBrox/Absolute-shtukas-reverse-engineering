"""Exact (potentially very expensive) local splitting-data prototype.

Run with sage -python. Needs Sage/PARI. Not executed at A25 publication.
Builds a global normal field, then a certified finite quotient of G_Qp
using a decomposition subgroup. No p-adic approximation or cyclotomic
only restriction. The caller must supply actual marked coefficient maps
and finite moment truncations; raw_moment is one elementary driver.
"""
from sage.all import QQ, ZZ, PolynomialRing, NumberField, cyclotomic_polynomial, binomial, proof

class LocalSplitting:
    def __init__(self, p, N, C, q, parameters, abort_degree=None):
        proof.all(True)
        self.p, self.N, self.C = int(p), int(N), int(C)
        if not ZZ(p).is_prime() or N < 1 or C < 0:
            raise ValueError("invalid p,N,C")
        self.n, self.m = p**N, p**(N+C)
        self.q = QQ(q)
        self.parameters = tuple(dict.fromkeys(QQ(w) for w in parameters))
        if not self.q or any(w in (0,1) for w in self.parameters):
            raise ValueError("nonzero q; moment parameters different from 0,1")
        R = PolynomialRing(QQ, "x")
        x = R.gen()
        polys = [R(cyclotomic_polynomial(self.m)), x**self.m-self.q]
        for w in self.parameters:
            polys.extend([x**self.n-w, (1-x**self.n)**self.n-w])
        f = R.one()
        for h in polys:
            f *= h.monic()
        f = f.squarefree_part().monic()
        kw = {} if abort_degree is None else {"abort_degree": abort_degree}
        self.K = (NumberField(x-1, "a") if all(h.degree()==1 for h,_ in f.factor())
                  else f.splitting_field("a", **kw))
        K = self.K
        S = PolynomialRing(K, "y")
        self.y = y = S.gen()
        if len(S(f).roots(multiplicities=False)) != f.degree():
            raise ArithmeticError("not a splitting field")
        self.zeta = S(polys[0]).roots(multiplicities=False)[0]
        self.alpha = (y**self.m-self.q).roots(multiplicities=False)[0]
        self.zeta_n = self.zeta**(self.m//self.n)
        self.alpha_n = self.alpha**(self.m//self.n)
        self.mu = {self.zeta**j:j for j in range(self.m)}
        self.mu_n = {self.zeta_n**j:j for j in range(self.n)}
        if len(self.mu)!=self.m or len(self.mu_n)!=self.n:
            raise ArithmeticError("bad primitive root")
        P = self.P = K.primes_above(p)[0]
        aut = list(K.automorphisms())
        if len(aut)!=K.degree():
            raise ArithmeticError("field not normal")
        G = [s for s in aut if all(s(v) in P for v in P.gens())]
        G.sort(key=lambda s: s(K.gen())!=K.gen())
        if len(G)!=P.ramification_index()*P.residue_class_degree():
            raise ArithmeticError("decomposition group size mismatch")
        self.G = G
        self.index = {g(K.gen()):i for i,g in enumerate(G)}
        self.mul = [[self.index[g(h(K.gen()))] for h in G] for g in G]
        self.chi = [self.mu[g(self.zeta)] for g in G]
        self.c = [self.mu[g(self.alpha)/self.alpha] for g in G]

    def action(self, k, twist=1, modulus=None):
        m = self.m if modulus is None else modulus
        if self.m % m: raise ValueError("modulus must divide m")
        return [[[int((binomial(k-j,i-j)*c**(i-j)*chi**(j+twist))%m)
                  if i>=j else 0 for j in range(k+1)] for i in range(k+1)]
                for chi,c in zip(self.chi,self.c)]

    def moment(self, w, k, coefficient):
        """Trace of k-th coefficient-weighted Kummer cocycle of 1-z.

        coefficient(z) gives the k+1 coordinates of the actual untwisted
        Sym^k coefficient at z. Must be G-equivariant; checked below.
        Kummer twist is included in the output action, not coefficient.
        """
        w = QQ(w)
        if w not in self.parameters: raise ValueError("parameter not split")
        n, y, G = self.n, self.y, self.G
        roots = (y**n-w).roots(multiplicities=False)
        if len(roots)!=n: raise ArithmeticError("missing roots")
        beta = {z:(y**n-(1-z)).roots(multiplicities=False)[0] for z in roots}
        v = {z:[int(ZZ(a)%n) for a in coefficient(z)] for z in roots}
        if any(len(u)!=k+1 for u in v.values()):
            raise ValueError("coefficient rank mismatch")
        U = self.action(k,twist=0,modulus=n)
        for g,A in zip(G,U):
            for z in roots:
                if [sum(a*b for a,b in zip(row,v[z]))%n for row in A]!=v[g(z)]:
                    raise ValueError("coefficient map is not equivariant")
        out = []
        for g in G:
            row = [0]*(k+1)
            for z in roots:
                gz = g(z)
                a = self.mu_n[g(beta[z])/beta[gz]]
                for i in range(k+1):
                    row[i] = (row[i]+a*v[gz][i])%n
            out.append(row)
        self.verify_cocycle(k,out)
        return out

    def raw_moment(self,k):
        """P_k(q), without any auxiliary scalar normalization."""
        def coeff(z):
            j = self.mu_n[z/self.alpha_n]
            return [binomial(k,i)*j**i for i in range(k+1)]
        return self.moment(self.q,k,coeff)

    def verify_cocycle(self,k,c):
        A = self.action(k,modulus=self.n)
        n = self.n
        for g in range(len(self.G)):
            for h in range(len(self.G)):
                rhs = [(c[g][i]+sum(a*b for a,b in zip(A[g][i],c[h])))%n
                       for i in range(k+1)]
                if rhs!=c[self.mul[g][h]]:
                    raise ArithmeticError("cocycle identity failed")
        return True

    def export(self,k,cocycles):
        """Decimal strings avoid JS Number precision loss for large moduli."""
        for c in cocycles.values(): self.verify_cocycle(k,c)
        return {"p":self.p,"N":self.N,"C":self.C,
                "degree":self.K.degree().__int__(),"local_degree":len(self.G),
                "actions":[[[str(a) for a in row] for row in A] for A in self.action(k)],
                "cocycles":{key:[[str(a) for a in row] for row in c]
                            for key,c in cocycles.items()}}

if __name__=="__main__":
    # Smoke-test only; not run at A25 publication.
    import json
    F = LocalSplitting(2,1,1,2,[2],abort_degree=256)
    print(json.dumps(F.export(1,{"P1":F.raw_moment(1)})))
