#!/usr/bin/env python3
"""Exact determinant-phase controls in Q2, W(F4), W(F4)[i], Q3(sqrt(-3))."""
from itertools import product


def vp(x,p):
    if not x:
        return float("inf")
    k=0
    while x%p==0:
        x//=p; k+=1
    return k


def gadd(x,y):
    return x[0]+y[0],x[1]+y[1]


def gscale(x,n):
    return x[0]*n,x[1]*n


def gmul(x,y):
    a,b=x
    c,d=y
    return a*c-b*d,a*d+b*c


def wa(x,y):
    return gadd(x[0],y[0]),gadd(x[1],y[1])


def ws(x,n):
    return gscale(x[0],n),gscale(x[1],n)


def wm(x,y):
    a,b=x
    c,d=y
    return gadd(gmul(a,c),gscale(gmul(b,d),-1)),gadd(gadd(gmul(a,d),gmul(b,c)),gscale(gmul(b,d),-1))


def wt(x):
    return gadd(x[0],gscale(x[1],-1)),gscale(x[1],-1)


def inertia2(x):
    a,b=x
    return (a[0],-a[1]),(b[0],-b[1])


def wi(n):
    return ((n,0),(0,0))


def wn(x):
    N=wm(x,wt(x))
    assert N[1]==(0,0)
    a,b=N[0]
    return a*a+b*b


def wv(x,e):
    a=vp(wn(x),2)
    if a==float("inf"):
        return a
    assert (e*a)%4==0
    return e*a//4


def ra(x,y):
    return gadd(x,y)


def rs(x,n):
    return gscale(x,n)


def rm(x,y):
    a,b=x
    c,d=y
    return a*c-3*b*d,a*d+b*c


def ri(n):
    return n,0


def rv(x,e):
    a,b=x
    t=vp(a*a+3*b*b,3)
    if t==float("inf"):
        return t
    assert (e*t)%2==0
    return e*t//2


def generic_prediction(S,T,add,scale,mul,v,e2):
    a,b=v(S),v(T)
    plus,minus=add(S,T),add(S,scale(T,-1))
    actual=tuple(sorted((v(plus),v(minus))))
    if a!=b:
        assert actual==(min(a,b),)*2
        return actual
    if a==float("inf"):
        assert actual==(a,a)
        return actual
    C=add(mul(S,S),scale(mul(T,T),-1))
    L=v(C)-2*a
    if L<=2*e2:
        assert L%2==0 and actual==(a+L//2,)*2
    else:
        assert actual==(a+e2,a+L-e2)
        # w_+-w_-=2T/S, including the dyadic ramified case.
        assert v(scale(T,2))-a==e2
        assert (v(plus)>a+e2)!=(v(minus)>a+e2)
    for k in (1,2,3,5,8,13):
        wanted=min(k,v(plus))
        if a>=k:
            assert wanted==k
            continue
        shallow=a+e2
        prec=k+min(k,shallow)
        cval=min(prec,v(C))
        if cval==prec:
            predicted=k if k<=shallow or v(plus)>shallow else shallow
        elif cval<=2*shallow:
            assert cval%2==0
            predicted=cval//2
        else:
            predicted=min(k,cval-shallow if v(plus)>shallow else shallow)
        assert predicted==wanted
    return actual


def actual_triangle(z,add,scale,mul,integ,v,e2,expected,smith,expected_frob=None,frob=None):
    ds=[integ(-24),add(integ(1),scale(mul(z,z),-1)),integ(-48)]
    S=add(add(ds[0],ds[1]),add(ds[2],integ(-2)))
    T=scale(z,70)
    Dplus,Dminus=add(S,T),add(S,scale(T,-1))
    vals=(v(Dplus),v(Dminus))
    assert vals==expected
    smith_actual=[]
    for sign,delta in zip((1,-1),vals):
        marked=scale(z,sign)
        minors=ds+[add(integ(35),scale(marked,-1)),add(scale(marked,5),integ(-7)),
                   add(scale(marked,7),integ(-5))]
        middle=min(map(v,minors))
        smith_actual.append((0,middle,delta-middle))
    assert tuple(smith_actual)==smith
    assert v(S)==v(T)==e2
    assert generic_prediction(S,T,add,scale,mul,v,e2)==tuple(sorted(expected))
    phase=v(Dplus)-v(S)
    assert phase>e2
    # Pair determinant data give the square, irrespective of the sign choice.
    P2=mul(mul(add(integ(1),scale(ds[0],-1)),add(integ(1),scale(ds[1],-1))),
           add(integ(1),scale(ds[2],-1)))
    assert mul(T,T)==scale(P2,4)
    if frob is not None:
        z2=frob(z)
        coeff=add(mul(T,frob(S)),scale(mul(frob(T),S),-1))
        order=v(coeff)-v(S)-v(frob(S))
        assert (v(add(z,scale(z2,-1))),order)==expected_frob
        assert v(frob(Dplus))==v(Dplus) and v(frob(Dminus))==v(Dminus)


def coarse_pair_failures():
    cases=((3,(2,2,25),(2,2,34),(3,4)),(2,(15,21,11),(15,21,43),(11,13)))
    for p,A,B,expected in cases:
        seen=[]
        vals=[]
        for x,y,z in (A,B):
            ds=tuple(1-w*w for w in (x,y,z))
            modulus=8 if p==2 else p
            # Equal depths and equal unit squareclasses of all three pair blocks.
            classes=tuple((vp(d,p),(d//p**vp(d,p))%modulus) for d in ds)
            S=sum(ds)-2;T=2*x*y*z
            e=vp(2,p);a=vp(S,p)
            assert a==vp(T,p) and vp(S+T,p)>a+e
            seen.append((classes,a,e))
            vals.append(vp(S+T,p))
        assert seen[0]==seen[1] and tuple(vals)==expected


if __name__=="__main__":
    for p in (2,3):
        for S,T in product(range(-16,17),repeat=2):
            generic_prediction(S,T,lambda x,y:x+y,lambda x,n:x*n,lambda x,y:x*y,
                               lambda x:vp(x,p),vp(2,p))
    # Additional genuine quadratic-native units, not only rational inputs.
    eg=0
    for S,T in product(product(range(-5,6),repeat=2),repeat=2):
        v=lambda a:vp(a[0]*a[0]+a[1]*a[1],2)
        generic_prediction(S,T,gadd,gscale,gmul,v,2)
        eg+=1
    # Q2 -> W(F4) -> W(F4)[i], with i+1 the ramified uniformizer.
    w=lambda e:lambda a:wv(a,e)
    om=((0,0),(1,0))
    pi=((1,1),(0,0))
    assert wv(pi,2)==1 and wv(ws(wa(pi,wi(-1)),2),2)==2
    base=wi(11)
    ur=wa(base,ws(om,4))
    rat=wa(base,wm(wm(wm(pi,pi),pi),om))
    actual_triangle(base,wa,ws,wm,wi,w(1),1,(6,2),((0,3,3),(0,1,1)))
    actual_triangle(ur,wa,ws,wm,wi,w(1),1,(4,2),((0,2,2),(0,1,1)),(2,3),wt)
    actual_triangle(ur,wa,ws,wm,wi,w(2),2,(8,4),((0,4,4),(0,2,2)),(4,6),wt)
    actual_triangle(rat,wa,ws,wm,wi,w(2),2,(6,4),((0,3,3),(0,2,2)),(3,4),wt)
    actual_triangle(rat,wa,ws,wm,wi,w(2),2,(6,4),((0,3,3),(0,2,2)),(4,6),inertia2)
    assert wt(inertia2(rat))==inertia2(wt(rat))
    # Q3 -> Q3(sqrt(-3)): the different is generated by 2*pi3.
    assert rv((0,1),2)==1 and rv((0,2),2)==1
    actual_triangle((11,0),ra,rs,rm,ri,lambda a:rv(a,1),0,(2,0),((0,1,1),(0,0,0)))
    actual_triangle((11,0),ra,rs,rm,ri,lambda a:rv(a,2),0,(4,0),((0,2,2),(0,0,0)))
    actual_triangle((11,1),ra,rs,rm,ri,lambda a:rv(a,2),0,(2,0),((0,1,1),(0,0,0)),
                    (1,3),lambda a:(a[0],-a[1]))
    coarse_pair_failures()
    print(f"PASS: 2178 rational and {eg} Gaussian phase tests; "
          "seven actual marked triangle cases, three Witt-Frobenius and "
          "two inertia depth tests, two exact coarse-pair failures")
