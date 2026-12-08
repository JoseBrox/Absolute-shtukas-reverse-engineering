"""CP-050 finite checks in exact truncated local Kummer algebras.

No Galois cohomology or period-ring computation is performed.  With p not
 dividing d, the algebra's generic field has a valuation basis pi^i U^j,
 so valuations below the truncation bound are exact.  We test the leading
 unit identities used in the mod-p Kummer filtration argument.
"""
from math import comb, factorial, gcd
from time import perf_counter
import sys


class Ring:
    # (Z/p^3)[z,U]/(z^p-1,U^p-t).  Specialize z to a primitive pth root
    # by eliminating z^(p-1) when computing the valuation in the field.
    def __init__(self, p, d, unit):
        self.p, self.d, self.unit = p, d, unit
        self.M, self.t = p**3, p**d * unit
        self.e = p*(p-1)
        self.stride = 2*p-1
        self.bits = (p*p*(self.M-1)**2).bit_length()+1
        self.mask = (1 << self.bits)-1
        self.zero = (0,)*(p*p)
        self.one = self.monomial(0,0)
        self.z = self.monomial(1,0)
        self.U = self.monomial(0,1)
        self.pi = self.sub(self.z,self.one)

    def monomial(self,i,j,c=1):
        p=self.p
        a=[0]*(p*p)
        a[(i%p)*p+j%p]=(c*pow(self.t,j//p,self.M))%self.M
        return tuple(a)

    def add(self,a,b):
        return tuple((x+y)%self.M for x,y in zip(a,b))

    def sub(self,a,b):
        return tuple((x-y)%self.M for x,y in zip(a,b))

    def scale(self,a,c):
        return tuple(x*c%self.M for x in a)

    def pack(self,a):
        p=self.p; bits=self.bits; s=self.stride
        return sum(x << (bits*(i*s+j)) for i in range(p) for j in range(p)
                   if (x:=a[i*p+j]))

    def mul(self,a,b):
        if a==self.zero or b==self.zero: return self.zero
        p=self.p; M=self.M; s=self.stride
        c=self.pack(a)*self.pack(b)
        out=[0]*(p*p)
        t=self.t%M
        for i in range(s):
            for j in range(s):
                x=c&self.mask; c >>= self.bits
                if x:
                    idx=(i%p)*p+j%p
                    out[idx]=(out[idx]+x*(t if j>=p else 1))%M
        assert c==0
        return tuple(out)

    def power(self,a,n):
        out=self.one
        while n:
            if n&1: out=self.mul(out,a)
            n//=2
            if n: a=self.mul(a,a)
        return out

    def inv_one_minus(self,z, zp):
        # z^p = zp in the scalar ring, (1-z)^-1 = sum(z^i)/(1-zp)
        out=self.zero; a=self.one
        for _ in range(self.p):
            out=self.add(out,a); a=self.mul(a,z)
        assert a==self.scale(self.one,zp)
        inv=self.scale(out,pow(1-zp,-1,self.M))
        assert self.mul(inv,self.sub(self.one,z))==self.one
        return inv

    def val(self,a):
        p=self.p; M=self.M; d=self.d; e=self.e
        # First use Phi_p(z)=0, then substitute z=1+pi.
        # All pi^i U^j have distinct valuations modulo e.
        vals=[]
        for j in range(p):
            col=[(a[i*p+j]-a[(p-1)*p+j])%M for i in range(p-1)]
            for i in range(p-1):
                x=sum(col[r]*comb(r,i) for r in range(i,p-1))%M
                if x:
                    v=0
                    while x%p==0: v+=1; x//=p
                    vals.append(e*v+p*i+d*(p-1)*j)
        return min(vals,default=3*e)

    def weighted_unit(self,l,j,eps):
        p=self.p; z=self.monomial(0,l,eps)
        c=self.mul(z,self.inv_one_minus(z,pow(self.t,l)*eps))
        out=self.one
        for a in range(p):
            # Removing the common (1-eps U^l) factor is valid modulo pth
            # powers, as is reducing the weights a^j modulo p.
            delta=self.sub(self.monomial(a,0),self.one)
            fac=self.sub(self.one,self.mul(c,delta))
            out=self.mul(out,self.power(fac,pow(a,j,p)))
        return out


def test_inflation_matrices():
    # Translation on the truncated symmetric-power Kummer module.
    # The norm is zero and S-1 has image exactly the positive grades.
    # These are matrix checks, not computations of group cohomology.
    ncheck=0
    for p in (5,7,11,13,17,19):
        for k in range(2,p-2,2):
            for r in range(k+1):
                S=[[0]*(r+1) for _ in range(r+1)]
                for i in range(r+1):
                    for j in range(i+1): S[i][j]=comb(k-j,i-j)%p
                assert all(S[j+1][j] for j in range(r))
                assert all(S[i][i]==1 for i in range(r+1))
                assert all(S[0][j]==(j==0) for j in range(r+1))
                # S^a is translation by a.  Its group norm vanishes.
                for i in range(r+1):
                    for j in range(i+1):
                        assert sum(comb(k-j,i-j)*pow(a,i-j,p)
                                   for a in range(p))%p==0
                        ncheck+=1
    return ncheck

def run():
    start=perf_counter()
    count={'shallow_unit':0,'deep_unit':0,'teich_scaling':0,
           'filtration_threshold':0,'character_coefficient':0}
    for p in (5,7,11,13):
        # This checks all possible grades j<p-2, with samples of depths
        # and both signs and l=1,2.  t=p^d times a unit (1 or 2^p).
        for j in range(1,p-2):
            m=p-1-j
            for i in range(m):
                assert sum(pow(a,j,p)*comb(a,i) for a in range(p))%p==0
                count['character_coefficient']+=1
            assert sum(pow(a,j,p)*comb(a,m) for a in range(p))%p==(-pow(factorial(m),-1,p))%p
            count['character_coefficient']+=1
        for d in range(1,p):
            assert gcd(d,p)==1
            R=Ring(p,d,1)
            # j extremes and the two threshold-near grades
            js=sorted({1,p-3,max(1,min(p-3,d-1)),max(1,min(p-3,d-2))})
            for j in js:
                m=p-1-j
                for l in (1,2):
                    for eps in (-1,1):
                        u=R.weighted_unit(l,j,eps)
                        diff=R.sub(u,R.one)
                        lead=p*m+l*d*(p-1)
                        if l*d<=j+1:
                            assert lead<p*p and lead%p!=0
                            assert R.val(diff)==lead,(p,d,j,l,eps,R.val(diff),lead)
                            coeff=eps*pow(factorial(m),-1,R.M)
                            target=R.scale(R.mul(R.monomial(0,l),R.power(R.pi,m)),coeff)
                            assert R.val(R.sub(diff,target))>lead
                            count['shallow_unit']+=1
                        else:
                            assert lead>p*p
                            assert R.val(diff)>p*p,(p,d,j,l,eps,R.val(diff),lead)
                            count['deep_unit']+=1
                        count['filtration_threshold']+=1
            # Changing the chosen root by a rational unit whose pth
            # power is used in the base parameter scales the leading
            # term by that unit (test factor 2; only residue matters).
            if d<=p-2:
                j=d-1 if d>1 else 1
                j=min(j,p-3)
                if d<=j+1:
                    m=p-1-j
                    base=R.weighted_unit(1,j,1)
                    # In the same field replace U by 2U, i.e. t by 2^p t.
                    R2=Ring(p,d,2**p)
                    scaled=R2.weighted_unit(1,j,1)
                    def transport(a):
                        return tuple(x*pow(2,i%p,R.M)%R.M for i,x in enumerate(a))
                    # valuation of (scaled-1)-2(base-1) must be higher
                    # than the common leading depth.
                    assert R.val(R.sub(R.sub(transport(scaled),R.one),R.scale(R.sub(base,R.one),2)))>p*m+d*(p-1)
                    count['teich_scaling']+=1
    count['inflation_matrices']=test_inflation_matrices()
    print('Python',sys.version.split()[0])
    print(count)
    print('Total counted exact checks',sum(count.values()))
    print('Seconds',round(perf_counter()-start,3))

if __name__=='__main__': run()
