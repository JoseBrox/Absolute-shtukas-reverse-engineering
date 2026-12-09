"""Finite-precision check directly from the raw AP35a harmonic series."""
from fractions import Fraction as Q
from itertools import product

alpha, beta, A4 = Q(-24), Q(252,5), Q(1,3)
# Actual raw frozen coefficients Ea,Eb,Ec.
X = (0, alpha, -alpha)
Z = (alpha-beta, -alpha/2-beta, -alpha/2-beta)


def sigma(n):
    return sum(i**5 for i in range(1,n+1) if n%i == 0)


def at(T, N, plus, minus, isolated, label):
    values = [Q(0)]*3
    for n in range(1, 2*N+1):
        harmonic = Q(sigma(n), n)
        if n%2:
            values[plus] += harmonic*T**n
            values[minus] -= harmonic*T**n
        # Ignore exponents above 2N. At p>=7 their valuations >=N.
        if 2*n <= 2*N:
            v = harmonic*T**(2*n)
            values[plus] += v/2
            values[minus] += v/2
            values[isolated] -= 16*v
        if 4*n <= 2*N:
            v = harmonic*T**(4*n)
            values[plus] -= 8*v
            values[minus] -= 8*v
            values[isolated] += 16*v
    return A4*sum(x*y for x,y in zip(values,label))


count=0
for p, d, a, i, orientation in product((7,11,13), (1,2), (1,2), (1,2), (1,-1)):
    N = d+3*a+1
    t, u = p**d, 1+p**a
    log_u = sum(Q((-1)**(n+1)*(u-1)**n, n) for n in range(1, 2*N+1))
    moving=[j for j in range(3) if j!=i][::orientation]
    chords=[]
    for label, residue in ((X, 1 if i==1 else -1), (Z, Q(-3,2))):
        vals=[at(t*u**m,N,*moving,i,label) + residue*m*log_u for m in (0,1,2)]
        chords.append((vals[1]-vals[0], vals[2]-vals[0]))
    D=chords[0][0]*chords[1][1]-chords[0][1]*chords[1][0]
    D /= p**(N-1)
    assert D.denominator%p and D.numerator%p
    count+=1
print("Raw AP35a frozen-chord valuations:", count)
