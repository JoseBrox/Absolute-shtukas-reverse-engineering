"""Explicit positive modulus-sixteen certificates on the marked Legendre fiber."""
from fractions import Fraction
from check_strict_selmer import PLACES, UNITS, LAMBDA, ONE_MINUS, hilbert, row_basis
from check_sixteen import primary, symbols

CASES = ((1290,-10,1),(25585,-17,7),(1290,-24,1),(25585,-85,1))


def squareclass_mask(n):
    assert n
    mask=int(n<0)
    for j,p in enumerate(UNITS[1:],1):
        while n%p==0:
            n//=p
            mask ^= 1<<j
    assert abs(n)==1
    return mask


def rational_symbols(a,b):
    # The individual terms in the projection formula can have auxiliary ramification.
    a,b=Fraction(a),Fraction(b)
    return sum(hilbert(p,a.numerator*a.denominator,b.numerator*b.denominator)<<i
               for i,p in enumerate(PLACES))


def transferred(z_norm,A,B,t_norm):
    # t=A+Bz and Steinberg applied to -Bz/A, 1+Bz/A.
    assert A and B
    return rational_symbols(z_norm,A)^rational_symbols(-A*B,t_norm)


def obstruction(D,x,y):
    h=1 if D==25585 else 4
    s2=Fraction(D*h*h,215**2)
    B=Fraction(y*215,h)
    n=x*x-D*y*y
    row=[rational_symbols(1-s2,n),transferred(1-s2,x-B,B,n),
         transferred(-s2,x,B,n),0,0]
    if h==4:
        row.reverse()
    assert all(v.bit_count()%2==0 for v in row)
    return sum(v<<(7*i) for i,v in enumerate(row))


def build_corrections():
    columns=[primary(j,s) for j in range(5) for s in UNITS]
    columns += [sum(symbols(ONE_MINUS,s)<<(7*j) for j in (2,3)) for s in UNITS]
    columns += [sum(symbols(LAMBDA,s)<<(7*j) for j in (1,2)) for s in UNITS]
    pivots={}
    for i,r in enumerate(columns):
        witness=1<<i
        while r:
            key=r.bit_length()
            if key not in pivots:
                pivots[key]=(r,witness)
                break
            v,w=pivots[key]
            r ^= v
            witness ^= w
    assert len(pivots)==23
    return columns,pivots


def mask_witness(target,columns,pivots):
    rem=target
    result=0
    while rem:
        v,w=pivots[rem.bit_length()]
        rem ^= v
        result ^= w
    verify=0
    for i,c in enumerate(columns):
        if (result>>i)&1:
            verify ^= c
    assert verify==target
    return result


def elliptic_defect_test():
    for a in range(1,16,2):
        for d in range(1,16,4):
            for b in range(0,16,4):
                for c in range(0,16,2):
                    det=a*d-b*c
                    # Coefficient of Q in (dP-cQ)^(4-i)(-bP+aQ)^i, using det^-4=1.
                    col=[]
                    for i in range(5):
                        v=0
                        if i<4:
                            v += (4-i)*(-c)*d**(3-i)*(-b)**i
                        if i:
                            v += i*a*(-b)**(i-1)*d**(4-i)
                        col.append((v-(det if i==1 else 0))%16)
                    assert col==[8*((c//2)%2),8*(((d-1)//4)%2),8*((b//4)%2),0,0]


def compute():
    elliptic_defect_test()
    cols,piv=build_corrections()
    l=squareclass_mask(LAMBDA)
    r=squareclass_mask(ONE_MINUS)
    vectors=[1,1<<7,r,l<<7,l|(r<<7)]
    assert len(row_basis(vectors))==5
    for D,x,y in CASES:
        n=x*x-D*y*y
        residual=squareclass_mask(n)<<(0 if D==25585 else 7)
        target=obstruction(D,x,y)
        witness=mask_witness(target,cols,piv)
        vectors.append(residual)
        blocks=[(witness>>(7*j))&127 for j in range(7)]
        print(D,x,y,n,"correction masks",blocks)
    assert len(row_basis(vectors))==9
    print("Independent globally liftable residuals:",len(row_basis(vectors)))


if __name__=="__main__":
    compute()
