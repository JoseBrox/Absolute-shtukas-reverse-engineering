"""Finite exact checks for subthreshold-dyadic.md."""
from fractions import Fraction
from math import comb
from pathlib import Path
import sys


def root_checks():
    count=0
    for j in range(1,8):
        alpha=Fraction(1,2**j)
        coefficients=[Fraction(1)]
        for m in range(1,65):
            coefficients.append(coefficients[-1]*(alpha-(m-1))/m)
        for k in range(65):
            actual=sum((-1)**i*coefficients[i]*coefficients[k-i] for i in range(k+1))
            expected=(-1)**(k//2)*coefficients[k//2] if not k%2 else 0
            assert actual==expected
            count+=1
    return count


def sign_checks():
    count=0
    for k in (4,8,12,16,20,24,28,32):
        m=k+1
        for d in (4,6,8,16,48,128,256):
            for W in (-5*d,0,d,3*d):
                for chi in (-1,1,5,25):
                    for sign in (0,1):
                        # Direct action on the degree-k rational cochain.
                        q=[Fraction(comb(m,i)*sign**(m-i),2*m) for i in range(k+1)]
                        for i,qi in enumerate(q):
                            cob=sum(q[j]*chi**(m-j)*comb(j,i)*(2*W)**(j-i)
                                    for j in range(i,k+1))-qi
                            orig=Fraction(comb(m,i)*((2*W+chi*sign)**(m-i)-sign**(m-i)),2*m)
                            cleared=orig-cob
                            assert cleared==Fraction(comb(m,i)*(2*W)**(m-i),2*m)
                            assert (cleared/(d&-d)).denominator%2
                            count+=1
    return count


def borderline_checks(a32):
    sys.path.insert(0,str(a32))
    from check_dyadic import certify,cocycles,scalar,unit_log,valuation
    count=0
    patterns=[(4,4),(4,12),(6,8),(6,24),(6,48),(8,32),(8,96),(8,64),(10,192)]
    for d,k in patterns:
        a=valuation(d,d); n=valuation(k,k); N=n+1-a
        g=(d-1).bit_length()-2
        assert n>=max(a,d-2-g)
        precision=2 if n>=d-1-g else 1
        for v in (0,d,2*d):
            h=valuation(scalar(v,n+2,d),n+2)
            power=k&(k-1)==0
            if precision==1 and power and h<N:continue
            expected=min(N,h+int(power))
            for sign in (0,1):
                c,rows,_,zs,_=cocycles(k,v,sign,d)
                # Positive row at the certified increased precision;
                # the A32 generator action and cyclotomic Z keep their
                # original precision through n+1.
                raw=d-2+precision
                t=(-1)**sign*(1<<d)*pow(5,v,1<<(raw+2))
                plus=unit_log(1-t,raw)>>(d-2)
                minus=unit_log(1+t,raw)>>(d-2)
                poly=[((plus if j==0 else 0)-minus*comb(k,j))%(1<<precision)
                      for j in range(k+1)]
                hcol=[0]*(3*(k+1))+poly
                assert not certify(rows,[x<<c for x in hcol],c+1)
                count+=1
                for B in range(1,expected+2):
                    scale=max(0,B-precision)
                    matrix=[row+[x<<(c+scale)] for row,x in zip(rows,hcol)]
                    assert certify(matrix,[z<<c for z in zs],c+B)==(B<=expected)
                    count+=1
    return count


if __name__=="__main__":
    a32=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parents[1]/"A32"
    print("Exact root norm identities:",root_checks(),flush=True)
    print("Exact signed reference coefficients:",sign_checks(),flush=True)
    print("Four-generator quotient and primitivity certificates:",borderline_checks(a32))
