"""A212 exact certificate: a new bad prime in each of the 12 FL4 lifts."""
from fractions import Fraction
S = (2,3,5,7,17,43)
for p,x in ((2,Fraction(96,215)),(3,Fraction(96,215)),
            (5,Fraction(215,96)),(7,Fraction(119,215)),
            (17,Fraction(119,215)),(43,Fraction(215,96))):
    a,c=x.numerator,x.denominator
    rows=[]
    for b in (a,c-a):
        n=abs(c**p-b**p)
        m=n
        vals=[]
        for q in S:
            k=0
            while m%q==0:
                m//=q
                k+=1
            vals.append(k)
        assert m>1
        rows.append((vals,m))
    print(p,rows)
