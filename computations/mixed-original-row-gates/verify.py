"""Exact rational certificates for the original mixed coefficient row gates.

Run with Python 3; only the standard library is needed. The two
independent bracketing calculations check numerical margins, not the
three-frame join or admission of a finite collection of Gaussian words.
"""


def verify_all_four_corners():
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
    r2=(F(2,3),F(1,4),F(5,6));r7=(F(1,3),F(3,4),F(1,6))
    minima=[F(1)]*4
    for a2 in (404,406):
     A=[inv(F(a,480)) for a in (408,a2,400)]
     for central in (0,1):
      V=[inv(F(3200+central*v,4800)) for v in (7,-2,-5)]
      d1=[];dm=[];dp=[];du=[]
      for a,v in zip(A,V):
       a_minus_v=sub(a,v);a_plus_v=plus(a,v)
       d1.append(summ(scale(a_minus_v,F(1,2)),g(scale(a_plus_v,F(1,2))),
                      scale(plus(g(a),g(v)),F(-1,2))))
       dm.append(scale(sub(a,g(v)),F(1,2)))
       dp.append(scale(sub(g(a),g(v)),F(1,2)))
       du.append(summ(scale(a_plus_v,F(1,2)),scale(plus(g(a),g(v)),F(1,2)),
                      neg(g(scale(a_minus_v,F(1,2))))))
      D,lo,hi=[scale(summ(*x),F(1,3)) for x in (d1,dm,dp)]
      P2,P7=[scale(summ(*(plus(scale(y,f),scale(x,1-f)) for x,y,f in zip(dp,du,r))),F(1,3)) for r in (r2,r7)]
      tests=[sub(scale(lo,F(4,5)),scale(D,F(1,5))),sub(scale(D,F(3,8)),scale(hi,F(5,8))),
             sub(scale(D,F(7,10)),scale(P2,F(3,10))),sub(scale(D,F(13,20)),scale(P7,F(7,20)))]
      minima=[min(w,v[0]) for w,v in zip(minima,tests)]
      assert all(t[0]>m for t,m in zip(tests,(F(1,4000),F(1,250),F(1,200),F(1,200))))
      with localcontext() as ctx:
       ctx.prec=8
       print(a2,central,[(Decimal(t[0].numerator)/Decimal(t[0].denominator)) for t in tests])
    print('All four corners: collapse at 1/5; generic survival at 3/8; p2 unit survival at 7/10; p7 unit survival at 13/20.')


def verify_crossed_endpoints():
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
    for name,As,Vs in fixtures:
        f=[]; a=[]; l=[]; u=[]; p2=[]; p7=[]
        for j,(A0,V0) in enumerate(zip(As,Vs)):
            A,V=quantile(F(A0,4800)),quantile(F(V0,4800))
            gA,gV=gi(A),gi(V)
            f.append(mult(F(1,2),add(gA,gV)))
            a.append(add(mult(F(1,2),sub(A,V)),gi(mult(F(1,2),add(A,V)))))
            l.append(gV); u.append(add(gV,mult(F(1,2),sub(gA,A))))
            unit=add(mult(-F(1,2),add(A,V)),gi(mult(F(1,2),sub(A,V))))
            w2=(F(2,3),F(1,4),F(5,6))[j]; w7=(F(1,3),F(3,4),F(1,6))[j]
            p2.append(add(mult(w2,unit),mult(1-w2,gV)))
            p7.append(add(mult(w7,unit),mult(1-w7,gV)))
        full,one,two,up=map(avg,(f,a,l,u))
        cold=sub(full,add(mult(F(1,5),one),mult(F(4,5),up)))
        hot=sub(add(mult(F(3,8),one),mult(F(5,8),two)),full)
        assert cold[0]>F(1,4000) and hot[0]>F(1,250)
        print(name, "collapse at theta=1/5 margin certified >1/4000; safe primitive phase at theta=3/8 certified >1/250",float(cold[0]),float(hot[0]))

        safe2=sub(add(mult(F(7,10),one),mult(F(3,10),avg(p2))),full)
        safe7=sub(add(mult(F(13,20),one),mult(F(7,20),avg(p7))),full)
        assert safe2[0]>F(1,200) and safe7[0]>F(1,200)
        print(name, "unit at p2 theta=7/10, p7 theta=13/20:",float(safe2[0]),float(safe7[0]))


if __name__ == "__main__":
    print("All four compensated corners")
    verify_all_four_corners()
    print("The two specified crossed endpoints")
    verify_crossed_endpoints()
