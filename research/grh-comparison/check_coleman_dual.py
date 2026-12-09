"""CP-056: exact scalar tests, independent tame mod-p Kummer tests, dual-row models.
The Coleman formula is proved in the note; the numerical orders use that theorem.
No computation of general joint/triple Galois cohomology or comparison functors.
"""
from fractions import Fraction as F
from math import comb, gcd, lcm, isqrt
from collections import Counter


def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,isqrt(p)+1))]


def vp(a,p):
    a=F(a)
    if not a: return float('inf')
    def v(n):
        n=abs(n); j=0
        while n%p==0: n//=p; j+=1
        return j
    return v(a.numerator)-v(a.denominator)


def bernoullis(n):
    B=[F(1)]
    for m in range(1,n+1):
        B.append(-sum(comb(m+1,j)*B[j] for j in range(m))/(m+1))
    return B


def scalar(p,k,N):
    """Half alternating inverse-power sum mod p^N, using AP49's recurrence."""
    q=p**N; n=k+1; M=p**(N-1)
    A=[]
    for j in range(N):
        z=M**j+(j==0)-sum(comb(j,i)*A[i] for i in range(j))
        assert z%2==0
        A.append(z//2)
    s=0
    for a in range(1,p):
        s+=(-1)**a*sum((-1)**j*comb(n+j-1,j)*p**j*pow(a,-n-j,q)*A[j]
                       for j in range(N))
    return s*pow(2,-1,q)%q


def scalar_direct(p,k,N):
    q=p**N
    return sum((-1)**a*pow(a,-k-1,q) for a in range(1,q) if a%p)*pow(2,-1,q)%q


def order_bound(p,k,N):
    x=scalar(p,k,N)
    e=1+vp(k,p) if k%(p-1)==0 else 0
    return (e+vp(x,p),True) if x else (e+N,False)


class Cyclotomic:
    """Z/p^2[T]/Phi_p(1+T), an exact quotient of O_{Q_p(zeta_p)}."""
    def __init__(self,p):
        self.p=p;self.q=p*p;self.e=p-1
        self.f=[comb(p,j+1)%self.q for j in range(self.e)]
        self.one=[1]+[0]*(self.e-1)
        self.z=[1,1]+[0]*(self.e-2)
    def mul(self,a,b):
        e=self.e;q=self.q;u=[0]*(2*e-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):u[i+j]=(u[i+j]+x*y)%q
        for i in range(2*e-2,e-1,-1):
            c=u[i]
            if c:
                for j,f in enumerate(self.f):u[i-e+j]=(u[i-e+j]-c*f)%q
        return u[:e]
    def power(self,a,n):
        b=self.one[:]
        while n:
            if n&1:b=self.mul(b,a)
            n//=2
            if n:a=self.mul(a,a)
        return b
    def valuation_lower(self,a):
        return min((self.e*vp(c,self.p)+i for i,c in enumerate(a) if c),default=2*self.e)
    def raw_modp_primitive(self,k):
        u=self.one[:];z=self.one[:]
        for a in range(1,self.p):
            z=self.mul(z,self.z)
            f=z[:];f[0]=(f[0]+1)%self.q
            u=self.mul(u,self.power(f,pow(a,k,self.p)))
        v=self.power(u,self.p-1);v[0]=(v[0]-1)%self.q
        # All roots of a residue-one unit have residue one. Removing zeta_p
        # makes a hypothetical pth root lie in U_2, whose pth powers are U_{p+1}.
        # Conversely U_{p+1} consists of pth powers by log/exp. p^2 precision
        # has pi-valuation >=p+1, so the test is exact.
        return self.valuation_lower(v)<self.p+1


def main():
    B=bernoullis(102);P=primes(101)[1:];counts=Counter();examples=[]
    # Efficient scalar recurrence versus direct finite sums.
    for p in primes(19)[1:]:
        for N in (1,2,3):
            for k in range(2,22,2):
                assert scalar(p,k,N)==scalar_direct(p,k,N)
                counts['scalar_crosscheck']+=1
    # Every even branch has a nonzero negative anchor with the claimed bound.
    max_anchor=(0,0,0)
    for p in P:
        for m in range(2,p,2):
            a=(1-2**m)*(1-p**(m-1))*B[m]/m
            assert a and 0<=vp(a,p)<=3*p
            max_anchor=max(max_anchor,(vp(a,p),p,m))
            counts['negative_anchor']+=1
    # Exact raw mod-p cohomological test (tame restriction is injective).
    for p in primes(31)[1:]:
        C=Cyclotomic(p)
        for k in range(2,4*(p-1)+1,2):
            b,_=order_bound(p,k,1)
            assert C.raw_modp_primitive(k)==(b==0),(p,k,b)
            counts['tame_modp']+=1
    # Higher scalar certificates, on the proved Coleman specialization formula.
    hist=Counter();unresolved=[]
    for p in P:
        for k in range(2,42,2):
            j,exact=order_bound(p,k,4)
            if exact:hist[int(j)]+=1
            else:unresolved.append((p,k,int(j)))
            if p==3:assert exact and j==1+vp(k,3)
            if p>k+2:
                # AP48b independent Bernoulli primitivity criterion.
                m=p-k-1
                assert (j==0)==(vp((2**k-1)*B[m],p)==0)
                counts['bernoulli_crosscheck']+=1
            counts['higher_scalar']+=1
            if (p,k) in [(3,2),(3,6),(3,18),(5,4),(7,6),(11,4),(13,4),(17,8),(37,4)]:
                examples.append((p,k,j,exact))
    # Global marked relation and local compensation: exact integer model.
    for a in range(1,41):
        for b in range(a+1,81):
            if gcd(a,b)!=1:continue
            c=a+b; f=(-a-2*b,2*a+b,b-a)
            assert sum(f)==0 and a*f[0]+b*f[1]-c*f[2]==0
            assert gcd(gcd(abs(f[0]),abs(f[1])),abs(f[2])) in (1,3)
            counts['marked_row']+=1
            for ell in (2,3,5,7):
                ds=(1+vp(a,ell),1+vp(b,ell),1+vp(c,ell))
                M=lcm(*ds)
                ys=[-M*fi//d for fi,d in zip(f,ds)]
                assert all(d*y==-M*fi for d,y,fi in zip(ds,ys,f))
                counts['compensation_model']+=1
    print('negative-anchor maximum (valuation,p,m):',max_anchor)
    print('raw-order certificates (p,k,j,exact):',examples)
    print('order histogram:',dict(sorted(hist.items())),'unresolved at precision four:',unresolved)
    print(dict(counts),'total',sum(counts.values()))

if __name__=='__main__':main()
