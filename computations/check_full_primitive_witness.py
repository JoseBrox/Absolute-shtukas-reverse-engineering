#!/usr/bin/env python3
"""A17: exact scalar q-Witt, primitive, and character-cocycle tests.
These are finite algebraic/model tests, not computations of motivic classes.
Standard library only.
"""
from fractions import Fraction as Q
from math import factorial, isqrt


def vp(x, p):
    x = Q(x)
    if not x:
        return float('inf')
    def v(n):
        n = abs(n); j = 0
        while n % p == 0:
            j += 1; n //= p
        return j
    return v(x.numerator)-v(x.denominator)


def sigma(m, k):
    return sum(d**k for d in range(1, m+1) if m % d == 0)


def B(p, i):
    if p == 2:
        return 0
    b = 0; j = 1
    while True:
        b = max(b, (i+1)*j - p**j + 2)
        if (p-1)*p**j >= i+1:
            return b
        j += 1


def crt_coeff(values, p):
    """Constant ghost values in Z_p[Q]/(Q^(p^s)-1)[1/p]."""
    s = len(values)-1; N = p**s
    out = [Q(0)]*N
    # sum (v_i-v_{i+1}) E_{<=i} + v_s, E_{<=i} an orbit average
    out[0] = Q(values[s])
    for i in range(s):
        coeff = Q(values[i]-values[i+1], p**(s-i))
        for j in range(0,N,p**i):
            out[j] += coeff
    return out


def check_scalar_ideals():
    count=0
    for p in (2,3,5,7,11):
        for s in range(4 if p<=5 else 3):
            for d in (1,2,3):
                A = [Q(p**(d*p**(s-i))) for i in range(s+1)]
                c = crt_coeff(A,p)
                assert min(vp(x,p) for x in c)==(d if s==0 else d-1)
                for m in set((1,2,p-1)):
                    ci=crt_coeff([x**(-m) for x in A],p)
                    assert all(vp(x,p)==-m*d*p**s-s for x in ci)
                    dims=[1]+[p**i-p**(i-1) for i in range(1,s+1)]
                    det=m*d*sum(dims[i]*p**(s-i) for i in range(s+1))
                    assert Q(det,p**s)==m*d*(1+s*Q(p-1,p))
                    count+=1
    print('exact scalar ideal inverse/divisibility and determinant cases:', count)


def check_coefficients():
    count=0
    for k in (2,4,6,8,12,16):
        for p in (2,3,5,7,11,13,17,19):
            for i in range(k+1):
                b=B(p,i)
                for n in range(1,100,2):
                    s=sigma(n,k+1)
                    a=Q(s,n**(i+1))
                    if i:
                        assert n*a==Q(s,n**i)
                    # At each ghost offset, bound the shifted-series term,
                    # including an idempotent denominator when p|n.
                    if n%p==0:
                        t=vp(n,p)
                        for o in range(6):
                            assert (n-1)*p**o-(i+1)*t+b>=o+1
                    # The true single-step Frobenius defect, not double depletion.
                    if p!=2:
                        defect=Q(s-(sigma(n//p,k+1) if n%p==0 else 0),n**(i+1))
                        assert vp(defect,p)>=0
                    else:
                        # (-2)^i (k)_i times the even-index Frobenius term
                        c=(-2)**i*factorial(k)//factorial(k-i)
                        assert vp(Q(c,2**(i+1))*a,p)>=-1
                    count+=1
    print('primitive, clearing and full Frobenius coefficient cases:',count)


def check_exponential():
    count=0
    # Truncate the actual positive-power primitive at odd index 9. Test exact
    # coefficients in the scalar cyclotomic basis of the individual exp terms.
    for p in (2,3,5,7):
        for s in (0,1,2):
            for k in (2,6):
                for i in range(k+1):
                    b=B(p,i)
                    for d in (1,2):
                        t=p**d
                        G=[]
                        for o in reversed(range(s+1)):
                            z=t**(p**o)
                            G.append(sum((Q(sigma(m,k+1),m**(i+1))*z**m
                                          for m in range(1,10,2)), Q(0)))
                        assert min(vp(x,p) for x in crt_coeff([p**b*g for g in G],p))>=0
                        for a in range(1,p+3):
                            vals=[Q((-16*p**b*g)**a,factorial(a)) for g in G]
                            assert min(vp(x,p) for x in crt_coeff(vals,p))>=0
                            count+=1
    print('exact truncated primitive exponential term tests:',count)


def isprime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def check_characters():
    count=0
    for p,r in ((5,1),(5,2),(5,3),(7,2),(11,2)):
        n=p**r
        P=next(P for P in range(4*n+1,100000,n) if isprime(P))
        z=next(z for z in range(2,P) if pow(z,n,P)==1 and pow(z,n//p,P)!=1)
        theta=[pow(z,p**a,P) for a in range(r+1)]
        ds=[p**(r-a) for a in range(r+1)]
        # Formal cyclic units with a specified central transformation;
        # central shift is imposed by the character, not inferred from a split prime.
        for j in range(1,13):
            f=[(j+2*a+1)%P or 1 for a in range(r)]+[1]
            ms=[(p**a*(j+1)+int(a==0))%ds[a] for a in range(r)]+[0]
            fm=[pow(x,m,P) for x,m in zip(f,ms)]
            shifted=[x*pow(th,-1,P)%P for x,th in zip(f,theta)]
            fms=[pow(x,m,P) for x,m in zip(shifted,ms)]
            def R(a,b,arr=f):
                return arr[b]*pow(arr[a],-p**(b-a),P)%P
            def D(a,b,arr=fm):
                return arr[b]*pow(arr[a],-p**(b-a),P)%P
            for a in range(r):
                for b in range(a+1,r+1):
                    assert R(a,b,shifted)==R(a,b)
                    corr=pow(f[b],ms[b]-ms[a],P)
                    assert D(a,b)==pow(R(a,b),ms[a],P)*corr%P
                    assert D(a,b,fms)==D(a,b)*pow(theta[b],ms[a]-ms[b],P)%P
                    for c in range(b,r+1):
                        assert D(a,c)==D(b,c)*pow(D(a,b),p**(c-b),P)%P
                        lhs=pow(R(a,c),ms[a],P)
                        rhs=pow(R(b,c),ms[b],P)*pow(R(a,b),ms[a]*p**(c-b),P)*pow(R(b,c),ms[a]-ms[b],P)%P
                        assert lhs==rhs%P
                        count+=1
                    # Multiplicative lift of a graded p^(i+1) log defect.
                    for i in (0,1,2,4):
                        d,e=ds[a],ds[b]; nu=d//e; Pwr=p**((b-a)*(i+1))
                        ya,yb=fm[a],fm[b]
                        Va,Vb=pow(ya,d,P),pow(yb,e,P)
                        M=pow(ya,Pwr*nu,P)*pow(yb,-1,P)%P
                        assert pow(M,e,P)==pow(Va,Pwr,P)*pow(Vb,-1,P)%P
                        count+=1
    print('character, multi-step defect and graded root-power cases:',count)


if __name__=='__main__':
    check_scalar_ideals();check_coefficients();check_exponential();check_characters()
