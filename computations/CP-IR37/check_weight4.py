"""Exact finite checks for the fixed weight-four discriminant bound. Standard library only."""
from fractions import Fraction as F
from functools import cache
from math import comb, factorial, isqrt, lcm

def primes(n):
    return [p for p in range(2, n + 1) if all(p % i for i in range(2, isqrt(p) + 1))]


def mod(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def val(x, p):
    def order(n):
        v = 0
        while n % p == 0:
            n //= p
            v += 1
        return v
    return order(x.numerator) - order(x.denominator) if x else 10**9


def ev(a, r, t, sign):
    return F(1, t + a) ** r + sign * F(1, a - t) ** r


def coeffs(a, r, b, l):
    """Expand only the negative poles. The positive poles follow by oddness."""
    c = {}
    for u, eu in ((a, 1), (-a, (-1) ** r)):
        for v, ov in ((b, 1), (-b, -(-1) ** l)):
            if u == v:
                if u > 0:
                    c[u, r + l] = c.get((u, r + l), 0) + eu * ov
                continue
            for z, k, f, h in ((u, r, v, l), (v, l, u, r)):
                if z > 0:
                    for j in range(k):
                        term = F(eu * ov * (-1) ** j * comb(h + j - 1, j), (f - z) ** (h + j))
                        c[z, k - j] = c.get((z, k - j), 0) + term
    assert sum(co for (_, k), co in c.items() if k == 1) == 0
    return c


def det(mat):
    """Bareiss with row denominators cleared."""
    n = len(mat)
    z = []
    den = 1
    for row in mat:
        d = lcm(*(x.denominator for x in row))
        z.append([int(x * d) for x in row])
        den *= d
    prev = 1
    for i in range(n - 1):
        a = next((t for t in range(i, n) if z[t][i]), None)
        if a is None:
            return F(0)
        if a != i:
            z[i], z[a] = z[a], z[i]
            den = -den
        for t in range(i + 1, n):
            for j in range(i + 1, n):
                num = z[t][j] * z[i][i] - z[t][i] * z[i][j]
                assert num % prev == 0
                z[t][j] = num // prev
        prev = z[i][i]
    return F(z[-1][-1], den)


JUMPS = ((F(1,4), 1), (F(1,3), -1))


def mask(t, q):
    return 4*t//q - 3*t//q - 2*t//q


@cache
def boundary(u, i):
    return -sum(h/abs(j-x)**i for x,h in JUMPS for j in range(1-u,1+u))


def germ(a, t):
    if a < 0:
        return germ(-a, -t)
    return sum(h*(1/(t-j-x)+1/(t-j-1+x)) for j in range(a) for x,h in JUMPS)


def check_translates():
    count = 0
    for a in range(-19,20):
        for t in (F(0),F(2),F(-11),F(1,5),F(13,17)):
            rhs = sum(h*(1/(t+x)+1/(t+1-x)) for x,h in JUMPS)
            assert germ(a+1,t+1)-germ(a,t) == rhs
            count += 1
        if a>0:
            for i in range(1,7):
                z = sum(h*((a-j-x)**(-i)+(a-j-1+x)**(-i))
                        for j in range(a) for x,h in JUMPS)
                assert z == -boundary(a,i)
                count += 1
    return count


@cache
def pencil(m):
    idx = [(a,r) for a in range(1,m+1) for r in range(1,3+(4*a<=3*m))]
    cc = [[coeffs(a,r,b,l) for b,l in idx] for a,r in idx]
    a = [[sum(y*boundary(u,i) for (u,i),y in c.items()) for c in row] for row in cc]
    def co(k):
        return [[sum((y for (u,i),y in c.items() if i==k),F(0)) for c in row] for row in cc]
    return idx,a,co(3),co(5)


def bernoulli(n):
    b = [F(1)]
    for i in range(1,n+1):
        b.append(-sum(comb(i+1,j)*y for j,y in enumerate(b))/(i+1))
    return b


@cache
def measure(p):
    q = p*p
    lam = [mask(t,q) for t in range(q)]
    for c in range(p//2+1):
        for j in range(p):
            x = mask(j,p)+sum(h for u,h in JUMPS if u*p<c and mod(j+u,p)==0)
            assert lam[c+p*j] == x
    values=[]
    bern = bernoulli(2*p)
    root = next(a for a in range(2,p) if len({pow(a,j,p) for j in range(p-1)})==p-1)
    for i in (3,5):
        mu = sum(v*pow(t,-i,q) for t,v in enumerate(lam) if v and t%p)%q
        # x^(-k)=2*x^(p-1-k)-x^(2(p-1)-k) mod p^2 on units.
        k = i-1
        coleman = F(0)
        for w,sign in ((p-1-k,2),(2*(p-1)-k,-1)):
            coleman += sign*(root**w-1)*(1-p**(w-1))*bern[w]/w
        residual = coleman/(F(root)**(-k)-1)
        assert mod((3**i+2**i-4**i-1)*residual,q) == mu
        values.append(mu)
    return tuple(values)


def rank1(rows,p):
    pivots={}
    for row in rows:
        a=[x%p for x in row]
        for j in sorted(pivots):
            if a[j]:
                a=[(x-a[j]*y)%p for x,y in zip(a,pivots[j])]
        if any(a):
            k=next(j for j,x in enumerate(a) if x)
            z=pow(a[k],-1,p)
            pivots[k]=[x*z%p for x in a]
    return len(pivots)


def two_ranks(rows,p):
    # Number of Smith exponents below 1 and below 2.
    q=p*p
    a=[[(x%q) for x in row] for row in rows]
    n=len(rows)
    h=0
    for j in range(n):
        k=next((k for k in range(h,n) if a[k][j]%p),None)
        if k is None:
            continue
        a[h],a[k]=a[k],a[h]
        z=pow(a[h][j],-1,q)
        a[h]=[x*z%q for x in a[h]]
        for k in range(h+1,n):
            a[k]=[(x-a[k][j]*y)%q for x,y in zip(a[k],a[h])]
        h+=1
    assert all(x%p==0 for row in a[h:] for x in row)
    r=rank1([[x//p for x in row] for row in a[h:]],p)
    return h,h+r


def combine(A,C,T):
    return [[x+T*y for x,y in zip(row,co)] for row,co in zip(A,C)]


def scale(A,V):
    return [[x*w*y for x,y in zip(row,V)] for row,w in zip(A,V)]


def ball(p,m):
    return [t for t in range(1,m+1) if t<p-m]


def atoms_for(p,k):
    return [(t,x,h) for t in range(1,k+1) for x,h in JUMPS if p*x<t]


def removes(H,idx,P,p,k,start=0):
    out=[list(row) for row in H]
    for t,x,h in atoms_for(p,k):
        if t<=start:
            continue
        e=[u*ev(a,r,t-p*x,1) for (a,r),u in zip(idx,P)]
        o=[u*ev(b,l,t-p*x,-1) for (b,l),u in zip(idx,P)]
        for i,E in enumerate(e):
            for j,O in enumerate(o):
                out[i][j]-=h*E*O
    return out


def bounds(p,m):
    idx,_,_,_=pencil(m)
    J=ball(p,m)
    full=2*sum(r for a,r in idx)
    V=full-2*sum(a in J and a*4<p and r==3 for a,r in idx)
    U=2*sum(r for a,r in idx if a not in J)
    for a in J:
        s=2+(4*a<=3*m)
        count=sum(p*x<a for x,h in JUMPS)
        U+=2*sum(s-j for j in range(count))
    return U,V


def check_pencils():
    stats={k:0 for k in ('scaled_entries','isolated_entries','mixed_columns','ranks_mod_p',
                           'ranks_mod_p2','atoms_removed','translations','moments')}
    for m in (4,8,12):
        idx,A,C,C5=pencil(m)
        D=len(idx)
        for p in primes(47):
            if p*p<=4*m or p<=7:
                continue
            q=p*p
            M3,M5=measure(p)
            J=ball(p,m)
            k=len(J)
            isolated=sum(a in J for a,r in idx)
            P=[1 if a in J else p**r for a,r in idx]
            Q=[p**(r-int(a in J and 4*a<p and r==3)) for a,r in idx]
            H=combine(combine(A,C,M3),C5,M5)
            if p>2*m:
                # Restore the actual fifth moment to test the identity independently
                # of the unknown distribution of the exceptional primes.
                exact=removes(H,idx,[1]*D,p,p//2)
                assert all(val(x,p)>=2 for row in exact for x in row)
                stats['isolated_entries']+=D*D
            assert all(val(x,p)>=0 for row in scale(A,Q) for x in row)
            assert all(val(x,p)>=3 for row in scale(C,Q) for x in row)
            assert all(val(x,p)>=0 for row in scale(C,P) for x in row)
            H=removes(scale(H,P),idx,P,p,k)
            assert all(val(x,p)>=0 for row in H for x in row)
            stats['scaled_entries']+=D*D
            stats['atoms_removed']+=len(atoms_for(p,k))
            rows=[[mod(x,q) for x in row] for row in H]
            r1,r2=two_ranks(rows,p)
            assert r1==rank1(rows,p)
            if m<p<2*m:
                assert r1<=D-isolated+(2*m-p+1)//2
                for j,(b,l) in enumerate(idx):
                    if b in J:
                        continue
                    v=[mod(ev(a,r,-b,1),p) for a,r in idx[:isolated]]
                    assert rank1([v,[row[j] for row in rows[:isolated]]],p)<=1
                    stats['mixed_columns']+=1
                stats['ranks_mod_p']+=1
            if p>2*m:
                assert r1<=sum(p<4*t and 3*t<p for t in range(m+1,p//2+1))
                assert r2<=len(atoms_for(p,p//2))-len(atoms_for(p,m))
                stats['ranks_mod_p']+=1
                stats['ranks_mod_p2']+=1
    stats['translations']=sum(p*(p//2+1) for p in primes(47) if p>7)
    stats['moments']=2*measure.cache_info().currsize
    return stats


def detpoly(A,C):
    # Interpolate using forward differences.
    n=len(A)
    values=[det(combine(A,C,t)) for t in range(n+1)]
    out=[F(0)]*(n+1)
    basis=[F(1)]
    for j in range(n+1):
        for i,e in enumerate(basis):
            out[i]+=values[0]*e/factorial(j)
        values=[x-y for x,y in zip(values[1:],values)]
        basis=[x-j*y for x,y in zip([F(0),*basis],[*basis,F(0)])]
    return out


def discriminant(poly):
    n=len(poly)-1
    assert poly[-1]
    deriv=[i*x for i,x in enumerate(poly)][1:]
    z=F(0)
    sylvester=[[z]*i+poly+[z]*(n-2-i) for i in range(n-1)]
    sylvester+=[[z]*i+deriv+[z]*(n-1-i) for i in range(n)]
    # Only the valuation is used.
    return det(sylvester)/poly[-1]


def shifted(f,t):
    return [sum(c*comb(j,i)*t**(j-i) for j,c in enumerate(f) if j>=i)
            for i in range(len(f))]


def check_disc():
    stats={k:0 for k in ('pencils','discriminant_valuations','coefficient_bounds','rank_gains')}
    for m in (4,8):
        idx,A,C,C5=pencil(m)
        n=len(idx)-9
        a=[row[:n] for row in A[:n]]
        c=[row[:n] for row in C[:n]]
        d=[row[:n] for row in C5[:n]]
        f=detpoly(a,c)
        disc=discriminant(f)
        assert disc
        stats['pencils']+=1
        for p in primes(43):
            if p<=7:
                continue
            U,V=bounds(p,m)
            M3,M5=measure(p)
            for synthetic in (False,True):
                if synthetic:
                    g=detpoly(combine(a,d,M5),c)
                    delta=discriminant(g)
                    assert delta
                    stats['pencils']+=1
                else:
                    g=f
                    delta=disc
                coeff=shifted(g,M3)
                assert discriminant(coeff)==delta
                t=len(ball(p,m))
                T=len(atoms_for(p,t))
                B=(2*m-p+1)//2 if p<2*m else sum(p<4*u and 3*u<p for u in range(m+1,p//2+1))
                noniso=sum(a>t for a,r in idx)
                R=max(0,n-T-B-noniso) if synthetic and p>m else 0
                S=max(0,n-len(atoms_for(p,p//2))) if synthetic and p>2*m else 0
                L=[max(-U+max(0,R-j)+max(0,S-j),3*j-V) for j in range(n+1)]
                assert all(val(x,p)>=l for x,l in zip(coeff,L))
                assert val(delta,p)>=2*sum(L[1:-1])
                stats['discriminant_valuations']+=1
                stats['coefficient_bounds']+=len(L)
                stats['rank_gains']+=int(R>0)+int(S>0)
    return stats


def check_constants():
    cuts=[F(t) for t in (0,1,'8/7','4/3','3/2','7/4',2,'9/4',3,'13/4',4,'33/5',33)]
    d=F(11,4)
    def po(x):
        return max(F(0),x)
    def row(t):
        v=min(F(1),po(t-1))
        b=min(v,F(3,4))
        U=F(21,2)-6*v-6*b+4*po(v-t/4)+2*po(v-t/3)+2*po(b-t/4)+2*po(b-t/3)
        V=F(21,2)-2*min(b,t/4)
        I=2*v+b
        T=po(v-t/4)+po(v-t/3)
        B=1-t/2 if t<2 else t/12-po(min(F(1),t/3)-t/4)
        R=po(I-T-B)
        S=po(d-5*t/12) if t>=2 else F(0)
        assert S<=R and 3*R<=V-U
        assert R*R+S*S<=F(17,2)
        return U,po(3*d-V+U),R
    I0=Iw=Ir=F(0)
    for t,b in zip(cuts,cuts[1:]):
        z0,w0,r0=row(t)
        z1,w1,r1=row(b)
        for q in (F(1,4),F(1,2),F(3,4)):
            assert row(t+q*(b-t))==tuple((1-q)*x+q*y for x,y in zip((z0,w0,r0),(z1,w1,r1)))
        I0+=(z0+z1)*(b-t)/2
        Iw+=(w0*w0+w0*w1+w1*w1)*(b-t)/9
        Ir+=(r0*r0+r0*r1+r1*r1)*(b-t)/3
    Is=F(4,5)*F(23,12)**3
    assert (I0,Iw,Ir,Is)==(19,F(158057,5184),F(3331249,48384),F(12167,2160))
    gain=-2*d*I0+Iw+Ir+Is
    lower=gain/F(17,2)/33
    assert gain==F(342907,725760)
    assert lower>F(1,600)
    return dict(surplus=str(gain),density=str(lower))


if __name__=="__main__":
    print("Germ checks",check_translates())
    print(check_pencils())
    print(check_disc())
    print(check_constants())
