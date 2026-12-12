"""Rigorous numerical lower bounds for the archimedean savings in IR45.
Run "python3 check_arch.py". All estimates use integer or rational arithmetic.
"""
from fractions import Fraction as F
from math import isqrt, comb

WEIGHTS = {
    (F(1), F(3,4)): ((10000, 1923,-100,603,-110,-315),
                     (10000,-7011,3533,-893,-272,213)),
    (F(3,4), F(1,2)): ((10000,2698,-152,443,262,-432),
                       (10000,-2456,-2159,1748,364,-912)),
}


def value_lower(x, J, w, S):
    # g(x) = sqrt(1-z^2) sum_j w_j U_{j-1}(z), z=1-2x/J.
    z = 1 - 2*x/J
    a,b = z.numerator,z.denominator
    assert 0 < b and abs(a) <= b
    u0,u1,body = 0,1,0
    for v in w:
        body = b*body + v*u1
        u0,u1 = u1,2*a*u1 - b*b*u0
    # body / b^{N-1} is the indicated polynomial sum.
    t = isqrt((b*b-a*a)*(body*S)**2)//(b**len(w))
    # A lower bound for S*g(x), losing at most one unit.
    return t if body >= 0 else -t-1


def finite(l,r,J,w,n=8192,S=10**8):
    L = r-l
    q = sum((j+1)*v*v for j,v in enumerate(w))
    d = sum((j+1)*abs(v) for j,v in enumerate(w))
    # On a cell the oscillation of g is at most d times the angle increment.
    # The increments telescope over the interval to at most pi < 22/7.
    # Thus for k cells P_w(k L/n) >= L/(n*S) (sum a[:k] - 22 d S/7).
    a = sorted(value_lower(l+F(2*i+1,2*n)*L,J,w,S) for i in range(n))
    s = -22*d*S
    lower = 0
    for ai in a:
        lower += max(0,s)**2
        s += 7*ai
    # Left endpoints suffice by monotonicity of the positive part.
    return F(4*lower,49*S*S*q)*(L/n)**3


def log_between_1_and_2(x,N=20):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    lo = 2*sum(z**(2*i+1)/(2*i+1) for i in range(N))
    hi = lo + 2*z**(2*N+1)/((2*N+1)*(1-z*z))
    return lo,hi


def log_lo(x):
    x=F(x)
    assert x>0
    k=0
    while x>2:
        x/=2
        k+=1
    while x<1:
        x*=2
        k-=1
    return log_between_1_and_2(x)[0] + k*log_between_1_and_2(F(2))[int(k<0)]


def infinite(alpha,beta):
    M = beta**2/(alpha**2*(alpha**2-beta**2))
    if alpha == 1:
        assert 8 >= M*beta
        return 2*beta**3/3*(F(11,6)+log_lo(8/(M*beta)))
    h = 1-alpha
    V = alpha**2*(1-alpha**2)
    lamlo = 1-h*alpha/(F(314,100)*V)
    assert lamlo>0 and M*V<=1
    G = log_lo(16/(M*V))/4
    H = log_lo(1/(M*V))/2
    P = G + F(3,2) + log_lo(2*V*lamlo/alpha)
    assert P + log_lo(1/beta) >= F(1,2)
    b = beta-h
    assert b > 0 and P + log_lo(1/b) >= F(3,2)
    return 2*(G*(beta+h)**3/3 + H*(b**3/3+h*b**2)
              + b**3/3*(P+F(1,3)+log_lo(1/b)))


def check_local_quadratics():
    cmin = F(314,100)**2/6
    rmax = 750*(1 + F(1,32)+F(1,243)+F(1,4*3**4))
    assert rmax*rmax < 51072*cmin**5
    # Check the displayed determinant as a polynomial of degree at most two
    # in both independent variables y and r. Weighted homogeneity reduces to c=1.
    p,q,e,u = -4,-64,F(7,10),-F(26432,35)
    for r in range(3):
        for y in range(3):
            a,b,c,d,e1,f=p,y,q+p,q-2*p,r-y,u+6*e*p
            det = a*d*f+2*b*c*e1-a*e1**2-d*c**2-f*b**2
            assert det == 912*y*y-144*r*y+86016+4*r*r
        assert (144*r)**2-4*912*(86016+4*r*r)==6144*(r*r-51072)


def signed_C(a,r,b,l):
    # Compute the order-three coefficients of normalized positive principal parts.
    ans=F(0)
    for u,x in ((a,1),(-a,(-1)**r)):
        for v,y in ((b,1),(-b,(-1)**(l+1))):
            if u==v:
                if u>0 and r+l==3:
                    ans+=x*y
                continue
            for z,k,t,h in ((u,r,v,l),(v,l,u,r)):
                if z>0 and k>=3:
                    j=k-3
                    ans+=F(x*y*(-1)**j*comb(h+j-1,j),(z-t)**(h+j))
    return ans


def check_schur():
    for A in range(2,8):
        def schur(a,r,b,l):
            corr=sum(signed_C(a,r,c,i)*signed_C(c,3-i,b,l)
                     for c in range(1,A+1) for i in (1,2))
            return (signed_C(a,r,b,l)-corr)/a
        def D(a,c,j):
            return F(1,(a-c)**j) if a!=c else F(0)
        for a in range(1,A+1):
            for b in range(1,A+1):
                for i in (1,2):
                    for j in (1,2):
                        assert signed_C(a,i,b,j)==int(a==b and i+j==3)
                assert signed_C(a,3,b,3)==0
                def term(c):
                    return D(a,c,1)*(D(b,c,2)+D(-b,c,2))+D(a,c,2)*(D(b,c,1)+D(-b,c,1))
                assert schur(a,3,b,3)==-sum(term(c)+term(-c) for c in range(1,A+1))/a
                assert term(0)==F(2,a*b*b)
                for c in range(A+1,A+5):
                    f,g = F(1,a*a-c*c), F(1,b*b-c*c)
                    assert term(c)+term(-c)==4*a*f*g*(1+2*c*c*(f+g))
                    assert schur(a,3,c,1)==schur(c,1,a,3)==F(2,a*a-c*c)
                    assert schur(c,1,c+1,1)==0


def decimal_floor(x,n=6):
    y = (x*10**n)//1
    return f"{y//10**n}.{y%10**n:0{n}}"


if __name__=="__main__":
    check_local_quadratics()
    check_schur()
    for (a,b),(w3,w2) in WEIGHTS.items():
        terms=finite(F(0),b,a,w3),finite(b,a,F(1),w2),infinite(a,b)
        assert sum(terms) > (F(1512,1000) if a==1 else F(473,1000))
        print(a,b,*(decimal_floor(t) for t in terms),"=>",decimal_floor(sum(terms)))
