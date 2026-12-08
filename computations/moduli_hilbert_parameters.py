"""Exact dimensions for the log-tricanonical Gotzmann Hilbert atlas."""
from math import comb
import argparse
import json


def parameters(g,n):
    # n is the number of omitted marks; there is one distinguished mark.
    if g < 0 or n < 0 or 2*g+n <= 1:
        raise ValueError('Require stable (g,n+1).')
    D=3*(2*g+n-1)
    N=D-g
    k=comb(D-1,2)-g
    if k < 0:
        raise ValueError('Negative constant part of Gotzmann expansion.')
    r=D+k
    P=lambda t:D*t+1-g
    B=lambda t:comb(N+t,N)
    assert sum(r+1-j for j in range(D))+k==P(r)
    assert r==comb(D,2)+1-g
    s=B(r)-P(r); sr=B(r+1)-P(r+1)
    return dict(genus=g,omitted=n,degree=D,ambient_dimension=N,
                gotzmann_number=r,monomials_r=B(r),quotient_dimension=P(r),
                ideal_dimension=s,monomials_r1=B(r+1),product_rank=sr,
                multiplication_columns=(N+1)*s,
                affine_grassmann_chart_parameters=s*P(r))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--genus',type=int);p.add_argument('--omitted',type=int,default=0)
    a=p.parse_args()
    if a.genus is not None: print(json.dumps(parameters(a.genus,a.omitted),indent=2))
    else:
        for g,n in [(0,3),(1,0),(2,0),(2,1),(3,0)]:
            v=parameters(g,n)
            print(g,n,v['degree'],v['ambient_dimension'],v['gotzmann_number'],v['monomials_r'],v['quotient_dimension'])


if __name__=='__main__':main()
