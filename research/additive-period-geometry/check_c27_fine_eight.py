"""Finite strict and fine heights on both actual weight-four coefficients."""
from functools import cache
from itertools import product
from math import comb, prod

from check_c26_fine_four import ODD, UNITS, TABLE, bits, coordinate_columns, dyadic, local_two, loc_odd, quartic, quotient, rref, symmetric_column, v2
ELLIPTIC = {
    3: ((9,0,2,9),(15,8,4,13)),
    5: ((5,2,14,9),(13,6,6,13)),
    7: ((5,6,8,13),(7,8,12,1)),
    17: ((13,6,8,5),(1,8,0,1)),
    43: ((13,10,6,1),(11,0,2,1)),
}
POSITIVE = {
    3: ((0,0),(2,0)), 5: ((1,0),(3,1)), 7: ((1,0),(6,1)),
    17: ((1,0),(2,1)), 43: ((1,0),(2,1)),
}
NEGATIVE = {
    3: ((1,1),(0,1)), 5: ((0,1),(2,1)), 7: ((1,0),(7,1)),
    17: ((1,1),(6,1)), 43: ((1,1),(1,1)),
}

FRAMES = {
    3: ((4,1,1,0),2), 5: ((1,1,5,4),3), 7: ((1,0,2,3),4),
    17: ((1,0,6,3),4), 43: ((1,1,5,0),3),
}
UNITS_SQUAREFREE = [prod(u for j,u in enumerate(UNITS) if m&(1<<j)) for m in range(128)]
PRIMAL_FINE = [(-7,1,1,1,1),(17,1,1,1,1),(-215,1,25585,1,1),(1,1,-15,1,-15)]


def mul2(a,b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) %16 for i in range(2) for j in range(2))


def inv2(a):
    x,y,z,t = a
    d = pow(x*t-y*z,-1,16)
    return tuple(c*d%16 for c in (t,-y,-z,x))


def verify_frames():
    for p,(s,h) in FRAMES.items():
        u,f = (mul2(mul2(inv2(s),g),s) for g in ELLIPTIC[p])
        f = mul2((1,2*h,0,1),f)
        for actual,expected in [(u,(1,2,0,1)),(f,(p,0,0,1))]:
            assert any(all((sg*x-y)%16==0 for x,y in zip(actual,expected)) for sg in (-1,1))


def squarefree(d):
    out = -1 if d<0 else 1
    d = abs(d)
    for p in UNITS[1:]:
        while d%p==0:
            d//=p
            out=out//p if out%p==0 else p*out
    assert d==1
    return out


def root_mod(d, power):
    return next(x for x in range(1,power,2) if (x*x-d)%power==0)


def tate_squareclass():
    # 1/j = q * product(1-q^n)^24/E4(q)^3; v2(q)=2.
    modulus = 2**18
    lam = 96*pow(215,-1,modulus)%modulus
    invj = (6*pow(215,-1,modulus)*(1-lam))**2 * pow(1-lam+lam*lam,-3,modulus)%modulus
    q=invj
    for _ in range(10):
        sigma = [sum(a**3 for a in range(1,n+1) if n%a==0) for n in range(1,10)]
        e4 = 1+240*sum(s*pow(q,n,modulus) for n,s in enumerate(sigma,1))
        delta = prod(pow(1-pow(q,n,modulus),24,modulus) for n in range(1,10))
        q=invj*pow(e4,3,modulus)*pow(delta,-1,modulus)%modulus
    assert (invj,q)==(75364,250340)
    candidates={645*pow(t//2,-1,8192)%8192 for t in range(2,modulus,4) if (t*t-q)%modulus==0}
    assert candidates=={1105,7087}
    return next(x for x in candidates if x%8==1)


@cache
def null_test(p, dual, padding, level):
    """Lower-digit representatives and the remaining binary correction space."""
    rows=[]
    for j in range(4 if dual else 5):
        row=[0]*10
        if dual:
            for i in range(j+1,5):
                row[i]=comb(i,j)*(-2)**(i-j)
            row[5+j]=pow(p**(4-j),-1,128)-1
            s=min(1+v2(j+1),v2(p**(4-j)-1))
        else:
            for i in range(j):
                row[i]=comb(j,i)*2**(j-i)
            row[5+j]=p**(5-j)-1
            s=min(1+v2(j),v2(row[5+j])) if j else v2(row[5])
        rows.append((s,[x//2**s for x in row]))
    mod=2**level
    reps={}
    choices=[range(2**max(0,level-1-max(s-padding,0))) for s,_ in rows]
    for coeff in product(*choices):
        value=tuple(sum(a*(2**max(s-padding,0))*v[i] for a,(s,v) in zip(coeff,rows))%mod for i in range(10))
        key=tuple(x%(mod//2) for x in value)
        assert key not in reps
        reps[key]=value
    final=rref(bits(x%2 for x in v) for s,v in rows if s<=padding+level-1)
    return reps,final


@cache
def corrections(dual,padding,level):
    cols=[]
    for j,d in product(range(5),UNITS):
        c=0
        for p in ODD:
            n,f=loc_odd(d,p)
            col=coordinate_columns(p,dual)[j]
            f=(f+FRAMES[p][1]*n)%2
            val=bits((n*x)%2 for x in col) | (bits((f*x)%2 for x in col)<<5)
            c=(c<<10)|quotient(val,null_test(p,dual,padding,level)[1])
        c=(c<<15)|dyadic(j,local_two(d),dual)
        cols.append((c<<5)|(int(d<0 and j%2!=int(dual))<<j))
    return rref(cols)


def local_remainder(p,v,dual,padding,level):
    lift,lower=null_test(p,dual,padding,level)
    half=2**(level-1)
    base=lift.get(tuple(x%half for x in v))
    if base is None:
        return None
    return quotient(bits((x-y)//half%2 for x,y in zip(v,base)),lower)


def scalar_kummer(p,d,level):
    if level<3 or p!=17:
        return quartic(p,d)
    n=0
    while d%p==0:
        n+=1
        d//=p
    return n,next(i for i in range(8) if pow(8,i,17)==pow(d%17,2,17))


@cache
def scalar_pair(p,j,d,level,dual):
    n,f=scalar_kummer(p,d,level)
    a=coordinate_columns(p,dual)[j]
    return tuple(k*v for k in (n,f+FRAMES[p][1]*n) for v in a)


def dual_base(p,negative):
    s,h=FRAMES[p]
    # The dual change of global coordinates to local is Sym^4(S)^t.
    mat=[symmetric_column(*s,j) for j in range(5)]
    def evaluate(k,sign):
        v=[0,k,4*sign,4*sign,0] if negative else [0,4*sign,4*sign,k,0]
        return [sum(x*y for x,y in zip(row,v))%8 for row in mat]
    co=(NEGATIVE if negative else POSITIVE)[p]
    w,y=[evaluate(*value) for value in co]
    for _ in range(h):
        y=[(w[i]+sum(comb(i,j)*(-2)**(i-j)*y[j] for j in range(i+1)))%8 for i in range(5)]
    return tuple(w+y)


def primal_low(k,level,padding):
    rows=[squarefree(prod(row[j] for i,row in enumerate(PRIMAL_FINE) if k&(1<<i))) for j in range(5)]
    err=0
    for p in ODD:
        pairs=[scalar_pair(p,j,d,2,False) for j,d in enumerate(rows)]
        v=tuple(sum(col) for col in zip(*pairs))
        diff=local_remainder(p,v,False,padding,level) if level==2 else None
        if level==1:
            basis=null_test(p,False,padding,1)[1]
            diff=quotient(bits(x%2 for x in v),basis)
        if diff is None:
            return False
        err=(err<<10)|diff
    if level==1:
        return err==0
    dyad=sum(dyadic(j,local_two(root_mod(d,32)),False) for j,d in enumerate(rows))
    return quotient(((err<<15)|dyad)<<5,corrections(False,padding,level))==0


def check_eight(dual, inputs, padding):
    """Enumerate all possible middle corrections; solve jointly for the final 35 bits."""
    if dual:
        negative=inputs[0]<0
        index=1 if negative else 3
        root=next(x for x in range(1,8192,2) if (x*x-inputs[0])%8192==0 and (x+215)%4==0)
        unit=5117+root if negative else 215+root
        assert unit%512
        signchar=local_two(unit)
        rows=(1,3)
        roots=tuple(root if j==index else 1 for j in rows)
    else:
        d0,d4=inputs
        rows=(0,2,4)
        roots=tuple(root_mod(a,128) for a in (d0,1,tate_squareclass() if d4!=1 else 1))
    candidates=[[d for d in UNITS_SQUAREFREE if local_two(d)==local_two(root)] for root in roots]
    options=list(product(*candidates))
    errors={t:0 for t in options}
    for p in ODD:
        if dual:
            start=dual_base(p,negative)
        else:
            start=tuple(x+y for x,y in zip(scalar_pair(p,0,d0,3,False),scalar_pair(p,4,d4,3,False)))
        for t in list(errors):
            pairs=[scalar_pair(p,j,d,2,dual) for j,d in zip(rows,t)]
            value=tuple(x+2*sum(col) for x,col in zip(start,zip(*pairs)))
            diff=local_remainder(p,value,dual,padding,3)
            if diff is None:
                del errors[t]
            else:
                errors[t]=(errors[t]<<10)|diff
    passed=[]
    for t,err in errors.items():
        entries=[local_two(root_mod(x*y,32)) for x,y in zip(roots,t)]
        dyad=sum(dyadic(j,a,dual) for j,a in zip(rows,entries))
        if dual:
            dyad^=dyadic(2,signchar,True)^dyadic(3 if negative else 1,signchar,True)
        if not quotient(((err<<15)|dyad)<<5,corrections(dual,padding,3)):
            passed.append(t)
    return len(errors),passed


def main():
    verify_frames()
    assert tate_squareclass()==1105
    for level,spaces in [(1,[[7,8],[2,5,8],[2,5,8],[1,2,4,8]]),
                         (2,[[7],[7],[7],[3,4]])]:
        for padding,expected in enumerate(spaces,1):
            actual=rref(k for k in range(16) if primal_low(k,level,padding))
            assert actual==rref(expected)
    for padding in range(1,5):
        expected=[False,False,True] if padding<4 else [True,True,True]
        inputs=[(-119,1),(-215,1290),(25585,1290)]
        assert [bool(check_eight(False,ds,padding)[1]) for ds in inputs]==expected
    for d,should_lift in [(25585,True),(-15351,False)]:
        before,after=check_eight(True,(d,),4)
        assert before==32 and len(after)==(8 if should_lift else 0)
    print('K(T)[8]: 2,2,8,8. K(L)[8]: 2,2,4,8.')
    print('Primal strict residual basis masks by padding 1,2,3,4:')
    print('order 2: (7,8), (2,5,8), (2,5,8), (1,2,4,8)')
    print('order 4: (7), (7), (7), (3,4)')
    print('order 8: (7), (7), (7), (3,4)')


if __name__=='__main__':
    main()
