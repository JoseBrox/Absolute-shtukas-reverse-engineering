"""CP-122. Exact local checks. Python 3.12.16 standard library, assertions on."""
from math import isqrt, prod
from fractions import Fraction as Q
from itertools import product


def cutoff():
    count = 0
    for m,s in product(range(1,101),repeat=2):
        t = (m*s+2)//2
        old = 4*t >= 2*m*s+2
        intended = 2*t >= 2*m*s+2
        new_t = 2*t
        assert old and not intended and new_t >= m*s+1
        count += 1
    print("Jet threshold, insufficient and repaired",count)


def factors(n):
    k = 2
    while k*k <= n:
        if n%k==0:
            e=0
            while n%k==0:
                e+=1
                n//=k
            yield k,e
        k+=1
    if n>1:
        yield n,1


def val(n,p):
    assert n>0
    a=0
    while n%p==0:
        n//=p
        a+=1
    return a


def quadratic(x):
    # x^2-1 = d y^2, O=Z[w], w=(1+sqrt(d))/2 if d=1 mod 4.
    f=list(factors(x*x-1))
    d=prod(q for q,r in f if r%2)
    y=prod(q**(r//2) for q,r in f)
    assert d>1 and x*x-d*y*y==1
    half=d%4==1
    T,C=(1,(d-1)//4) if half else (0,d)  # w^2 = T*w+C
    def mult(a,b):
        u,v=a
        r,s=b
        return u*r+v*s*C, u*s+v*r+v*s*T
    def find_unit():
        # A unit e>1 has positive trace a and 2e=a+b sqrt(d).
        # Test both norms for every b in the possible range.
        sols=[]
        for b in range(1,2*y+1):
            for sig in (-1,1):
                z=d*b*b+4*sig
                if z<=0:
                    continue
                a=isqrt(z)
                if a*a!=z or (a-b)%2 or (not half and b%2):
                    continue
                sols.append(((a-b)//2,b) if half else (a//2,b//2))
        # Compare (a+b sqrt(d))/2 exactly by sign of a difference.
        def pos(pair):
            r,s=pair
            A,B=2*r+T*s,(2-T)*s
            if B>=0:
                return A>=0 or d*B*B>A*A
            return A>0 and A*A>d*B*B
        u=sols[0]
        for v in sols[1:]:
            if pos((u[0]-v[0],u[1]-v[1])):
                u=v
        return u
    e=find_unit()
    target=(x-y,2*y) if half else (x,y)
    g=(1,0)
    for k in range(1,100):
        g=mult(g,e)
        if g==target:
            return d,e,k,mult
    raise AssertionError(x)


def local():
    # Compute p-parts of (O/p^j)^*/<e,-1> by exact powers.
    # Subtract j-1 for the cyclotomic quotient, no class number included.
    test=primepow=dyadic=simul=0
    for x in range(2,401):
        d,e,k,mult=quadratic(x)
        ff=list(factors(x))
        if len(ff)>1 and x%4!=2:
            simul+=1
        for p,m in ff:
            if p==2 and m<2:
                continue
            if len(ff)==1 and m>=2:
                assert val(k,p)==int((p,m)==(3,2))
                primepow+=1
            if p==2:
                assert d%8==7 and k%2
            else:
                assert m>=val(k,p)+1
                if val(k,p):
                    assert p**((m-val(k,p))*p**val(k,p)) <= 2**(p**val(k,p))*2*x
            pred=m-1-val(k,p)
            for j in (m+3,m+5):
                mod=p**j
                def power(n):
                    a,b=(1,0),e
                    while n:
                        if n%2:
                            a=tuple(t%mod for t in mult(a,b))
                        b=tuple(t%mod for t in mult(b,b))
                        n//=2
                    return a
                if p==2:
                    size=2**(2*j-1)
                else:
                    split=pow(d,(p-1)//2,p)==1
                    size=p**(2*j-2)*((p-1)**2 if split else p*p-1)
                order=size
                assert power(order)==(1,0)
                for q,_ in factors(size):
                    while order%q==0 and power(order//q)==(1,0):
                        order//=q
                has_minus=order%2==0 and power(order//2)==(mod-1,0)
                generated=order if has_minus else 2*order
                assert size%generated==0
                actual=val(size//generated,p)-(j-1)
                assert actual==pred,(x,p,j,d,e,k,actual,pred)
                test+=1
                dyadic+=p==2
    print("Quadratic local tests, dyadic tests, prime powers, mixed inputs",
          test,dyadic,primepow,simul)


def arrays():
    # Zero sums on every prime fibre for ternary-valued coefficient lists.
    # Check the minimal support without using the prime-by-prime proof.
    seen=0
    for m in (1,2,3,4,5,6,8,9,10):
        primes=[p for p,_ in factors(m)]
        best=m+1
        for row in product((-1,0,1),repeat=m):
            wt=sum(c!=0 for c in row)
            if wt==0 or wt>=best:
                continue
            if all(sum(row[j::m//p])==0 for p in primes for j in range(m//p)):
                best=wt
        assert best==2**len(primes)
        seen+=1
    # The positive-degree example: compare squared constants.
    assert 4*143==22*26 and Q(3,4)**2*22>4
    print("Fourier support minima and metric separation",seen)


def conic():
    # At theta^20=2 compute x, y via a finite geometric sum and test the
    # evaluation rank of the 6 x 6 box. A nonzero minor mod 101 suffices.
    n=20
    def add(a,b):
        return [(u+v)%101 for u,v in zip(a,b)]
    def mul(a,b):
        c=[0]*n
        for i,u in enumerate(a):
            for j,v in enumerate(b):
                c[(i+j)%n]+=u*v*(1 if i+j<n else 2)
        return [v%101 for v in c]
    one=[1]+[0]*(n-1)
    t=[0,1]+[0]*(n-2)
    inv=[0]*n
    for i in range(10):
        inv[2*i]=(-1)**(1+i)
    tt=mul(t,t)
    assert mul(add(one,tt),inv)==one
    x=mul(add(one,[-v for v in tt]),inv)
    y=mul(add(t,t),inv)
    assert add(mul(x,x),mul(y,y))==one
    rows={}
    u=one
    for i in range(6):
        w=u
        for j in range(6):
            v=list(w)
            for k in range(n):
                if not v[k]:
                    continue
                if k not in rows:
                    rows[k]=[z*pow(v[k],-1,101)%101 for z in v]
                    break
                v=[(z-v[k]*t0)%101 for z,t0 in zip(v,rows[k])]
            w=mul(w,y)
        u=mul(u,x)
    assert len(rows)==n
    print("Conic box rank modulo 101",len(rows))


def alphabet():
    B,R=Q(1,320),Q(1,16)
    eta=Q(3,40)
    delta=B/eta+R
    assert delta==Q(5,48) and 5*delta+6*eta<1 and 2*delta+eta<Q(1,2)
    eta=Q(43,100)
    delta=B/eta+R
    assert delta==Q(3,43) and 2*delta+2*eta<1
    # Finite field F_4=F_2[t]/(t^2+t+1). K={0,1}.
    def mul(a,b):
        a0,a1=a%2,a//2
        b0,b1=b%2,b//2
        return (a0*b0+a1*b1)%2+2*((a0*b1+a1*b0+a1*b1)%2)
    def times(a,b):
        x,y,z=a
        u,v,w=b
        return x^u,y^v,z^w^mul(x,v)
    def inside(t):
        x,y,z=t
        return (y<2 and z<2) or (x<2 and (z^mul(x,y))<2)
    ok=0
    for w in product(range(4),repeat=3):
        if not inside(w):
            continue
        for a,b in product(range(1,4),repeat=2):
            for u,v in product(range(4),repeat=2):
                r,t=(a,0,mul(a,v)),(0,b,mul(u,b))
                wr,wt=times(w,r),times(w,t)
                if inside(wr) and a==1:
                    assert (w[1]^v)<2
                if inside(wt) and b==1:
                    assert (w[0]^u)<2
                if all(map(inside,(wr,wt,times(wr,t),times(wt,r)))):
                    assert a==b==1
                    ok+=1
    print("Two-root loss constants and valid F4 rectangles",delta,ok)


if __name__=="__main__":
    assert __debug__
    cutoff()
    local()
    arrays()
    conic()
    alphabet()
