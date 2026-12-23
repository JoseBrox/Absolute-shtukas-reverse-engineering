#!/usr/bin/env python3
"""Exact common-cutoff certificates for the original count-row union.

Uses only the Python standard library. The two independent interval
calculations certify the score reserves and the stated common-cutoff
bracket; they do not simulate score admission or physical graph maps.
"""


def verify_common_cutoff():
    from fractions import Fraction as F
    from math import factorial
    from decimal import Decimal, localcontext
    def plus(a,b): return a[0]+b[0],a[1]+b[1]
    def neg(a): return -a[1],-a[0]
    def sub(a,b): return plus(a,neg(b))
    def scale(a,k): return (a[0]*k,a[1]*k) if k>=0 else (a[1]*k,a[0]*k)
    def summ(*items):
     out=(F(0),F(0))
     for a in items:out=plus(out,a)
     return out
    def mulpos(a,b):
     assert a[0]>=0 and b[0]>=0
     return a[0]*b[0],a[1]*b[1]
    def alt(terms,n=22):
     s=sum((terms(i) for i in range(n)),F(0));t=s+terms(n)
     return min(s,t),max(s,t)
    at=lambda x:alt(lambda i:(-1)**i*x**(2*i+1)/F(2*i+1))
    pi=sub(scale(at(F(1,5)),16),scale(at(F(1,239)),4))
    norm=(F(2506628274,10**9),F(2506628275,10**9))
    assert norm[0]**2 < 2*pi[0] and norm[1]**2>2*pi[1]
    k=(1/norm[1],1/norm[0])
    def phi(x):return mulpos(k,alt(lambda i:(-1)**i*(x*x/2)**i/factorial(i)))
    def cdf(x):
     assert 0<=x<=F(6,5)
     y=mulpos(k,alt(lambda i:(-1)**i*x**(2*i+1)/(2**i*factorial(i)*(2*i+1))))
     return plus((F(1,2),F(1,2)),y)
    def inv(a):
     l,b=F(0),F(6,5)
     assert cdf(l)[1]<a<cdf(b)[0]
     for j in range(25):
      m=(l+b)/2; v=cdf(m)
      if v[1]<a:l=m
      elif v[0]>a:b=m
      else:
       # Derivative Phi >= 19/100 on [0,6/5].
       assert phi(F(6,5))[0]>F(19,100)
       e=(v[1]-v[0])*F(100,19)
       return max(l,m-e),min(b,m+e)
     return l,b
    def g_point(x):
     assert x>=0
     q=sub(scale(cdf(x),2),(F(1),F(1)))
     return plus(scale(phi(x),2),scale(q,x))
    def g(x):return g_point(x[0])[0],g_point(x[1])[1]

    def corner(a2,m):
     A=[inv(F(a,480)) for a in (408,a2,400)]
     V=[inv(F(3200+m*d,4800)) for d in (7,-2,-5)]
     U=A[2]
     c=[sub(a,U) for a in A]
     full=scale(summ(*(plus(cj,scale(plus(g(a),g(v)),F(1,2)))
                           for a,v,cj in zip(A,V,c))),F(1,3))
     return A,V,U,c,full

    def eval_score(a2,m,T,theta,improved):
     A,V,U,c,full=corner(a2,m)
     H=cdf(T)
     S2=scale(phi(T),2)
     m1=scale(summ(*(summ(cj,S2,mulpos(plus(a,v),H),neg(v))
                          for a,v,cj in zip(A,V,c))),F(1,3))
     if improved:
      m2=plus(neg(U),scale(summ(*(mulpos(sub(a,v),H)
                                         for a,v in zip(A,V))),F(1,3)))
     else:
      m2=neg(U)
     assert sub(m1,m2)[0]>0
     return sub(plus(scale(m1,theta),scale(m2,1-theta)),full)

    tests=[
     ('baseline', F(3,4), F(887,1000), False, F(1,500)),
     ('improvement', F(3,4), F(859,1000), True, F(3,5000)),
     ('refined improvement', F(763,1000), F(17173,20000), True, F(9,1000000))
    ]
    for caption,T,theta,improved,margin in tests:
     for a2,m in ((406,0),(404,1)):
      v=eval_score(a2,m,T,theta,improved)
      assert v[0]>margin
      with localcontext() as ctx:
       ctx.prec=12
       print(caption,a2,m,Decimal(v[0].numerator)/Decimal(v[0].denominator))
     print('Certified fixed common cutoff',T,'first row fraction',theta,'margin >',margin)

    # Both selected native triangular pairs are unit over Z. At two slots the
    # count-one principal block need not be diagonal in the improved chart.
    U=((1,1),(0,1));L=((1,0),(1,1));I=((1,0),(0,1))
    W=[(0,1),(1,0)]
    def count1(A,B):
     return [[A[i][j]*B[k][ell] for j,ell in W] for i,k in W]
    assert count1(I,L)==[[1,0],[0,1]]
    assert count1(U,L)==[[1,1],[0,1]]
    print('Native two-slot count-one blocks: baseline identity, improved unit with within-count off-diagonal.')


    # Hostile safe-chart comparison only: even optimizing the common split cannot
    # give a positive left margin to the moved-central reading at theta=8586/10000.
    # This is not a lower bound for other literal selections or for actual images.
    theta=F(4293,5000)
    A,V,U,c,full=corner(404,1)
    abar=scale(summ(*A),F(1,3))
    vbar=scale(summ(*V),F(1,3))
    coef=plus(abar,scale(vbar,2*theta-1))
    tstar=scale(coef,1/(2*theta))
    ph=(phi(tstar[1])[0],phi(tstar[0])[1])
    cdfstar=(cdf(tstar[0])[0],cdf(tstar[1])[1])
    sup=summ(neg(U),scale(sub(abar,vbar),theta),
             scale(ph,2*theta),mulpos(coef,cdfstar),neg(full))
    assert sup[1]<-F(8,100000)
    print('Hostile θ=8586/10000: even optimized fixed split in this two-piece family loses >8/100000 of left mean in t.')


    # A round-number benchmark comfortably inside the sufficient region.
    for a2,m in ((406,0),(404,1)):
     v=eval_score(a2,m,F(76323,100000),F(43,50),True)
     assert v[0]>F(1,500)
     with localcontext() as ctx:
      ctx.prec=12
      print('Robust improvement at 0.86',a2,m,Decimal(v[0].numerator)/Decimal(v[0].denominator))


def verify_optimized_bracket():
    from fractions import Fraction as F
    from math import factorial

    def atan_bracket(x,n=42):
        S=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
        w=x**(2*n+1)/(2*n+1)
        return (S,S+w) if n%2==0 else (S-w,S)
    a,b=atan_bracket(F(1,5)); c,d=atan_bracket(F(1,239))
    pi_lo,pi_hi=16*a-4*d,16*b-4*c
    c0,c1=F(39894228040143267,10**17),F(39894228040143269,10**17)
    assert 2*pi_hi*c0*c0<1<2*pi_lo*c1*c1

    def exp_bracket(x):
        theta=x*x/2
        partial=sum((-theta)**k/F(factorial(k)) for k in range(25))
        return partial-theta**25/factorial(25),partial

    def Phi_bracket(x):
        j=sum((-1)**k*x**(2*k+1)/(2**k*factorial(k)*(2*k+1)) for k in range(25))
        err=x**51/(2**25*factorial(25)*51)
        return F(1,2)+c0*(j-err), F(1,2)+c1*j

    def quantile(prob):
        D=10**8
        a,b=0,2*D
        while b-a>1:
            m=(a+b)//2
            l,h=Phi_bracket(F(m,D))
            if h<prob: a=m
            elif l>prob: b=m
            else: raise AssertionError('increase series precision')
        return F(a,D),F(b,D)

    def g(x):
        p,q=exp_bracket(x); l,h=Phi_bracket(x)
        return 2*c0*p+x*(2*l-1),2*c1*q+x*(2*h-1)

    def add(*a):
        return sum(x[0] for x in a),sum(x[1] for x in a)
    def mult(c,a):
        return (c*a[0],c*a[1]) if c>=0 else (c*a[1],c*a[0])
    def sub(a,b):
        return add(a,mult(-1,b))
    def gi(x):
        return g(x[0])[0],g(x[1])[1]  # g monotone on the positive half-line
    def avg(x):
        return mult(F(1,len(x)),add(*x))

    fixtures=[('s',(4080,4060,4000),(3200,3200,3200)),
              ('t',(4080,4040,4000),(3207,3198,3195))]
    T=F(76323,100000)
    theta=F(17173,20000)
    prob=Phi_bracket(T); ex=exp_bracket(T)
    density=(c0*ex[0],c1*ex[1])
    def mul(a,b):
        v=[x*y for x in a for y in b];return min(v),max(v)
    for name,As,Vs in fixtures:
        f=[]; first=[]; second=[]
        U=quantile(F(5,6))
        for A0,V0 in zip(As,Vs):
            A,V=quantile(F(A0,4800)),quantile(F(V0,4800))
            c=sub(A,U)
            f.append(add(c,mult(F(1,2),add(gi(A),gi(V)))))
            first.append(add(sub(c,V),mult(2,density),mul(add(A,V),prob)))
            second.append(add(mult(-1,U),mul(sub(A,V),prob)))
        surplus=sub(add(mult(theta,avg(first)),mult(1-theta,avg(second))),avg(f))
        assert surplus[0]>F(1,125000)
        print(name, "theta",theta, "T",T,"common-count unit surplus certified >1/125000",float(surplus[0]),float(surplus[1]))

    # Upper certificate for the whole common-T family at smaller theta.
    theta0=F(85864,100000)
    A=[quantile(F(j,4800)) for j in (4080,4040,4000)]
    V=[quantile(F(j,4800)) for j in (3207,3198,3195)]
    U=A[-1]
    abar=avg(A); bbar=avg([sub(a,v) for a,v in zip(A,V)])
    Topt=add(abar,mult((1-2*theta0)/(2*theta0),bbar))
    prob_opt=(Phi_bracket(Topt[0])[0],Phi_bracket(Topt[1])[1])
    density_opt=(c0*exp_bracket(Topt[1])[0],c1*exp_bracket(Topt[0])[1])
    total=add(mult(-1,U),mult(theta0,bbar),mult(2*theta0,density_opt),
              mul(add(mult(2*theta0,abar),mult(1-2*theta0,bbar)),prob_opt))
    full=avg([add(sub(a,U),mult(F(1,2),add(gi(a),gi(v)))) for a,v in zip(A,V)])
    upper=sub(total,full)
    assert upper[1]<-F(1,125000)
    print("t, theta=85864/100000, exact optimum common T bracket",
          float(Topt[0]),float(Topt[1]),"surplus upper",float(upper[1]))


if __name__ == "__main__":
    verify_common_cutoff()
    verify_optimized_bracket()
