"""Independent residue-algebra audit of the two ramified norm orbits."""
from fractions import Fraction


def run(p):
    G = next(g for g in range(2,p) if len({pow(g,k,p) for k in range(p-1)})==p-1)
    def log(x):
        return next(i for i in range(p-1) if pow(G,i,p)==x%p)
    def constant(n):
        return (n%p,)+(0,)*15
    ONE, NEG = constant(1), constant(-1)
    P = (0,1)+(0,)*14
    def times(a,b):
        u=[0]*16
        for i,x in enumerate(a):
            for j,y in enumerate(b):
                u[(i+j)%16]+=x*y*(G if i+j>=16 else 1)
        return tuple(v%p for v in u)
    def power(a,n):
        n %= 16*(p-1)
        r=ONE
        while n:
            if n%2:r=times(r,a)
            a=times(a,a)
            n//=2
        return r
    def quotient(a,b):
        return times(a,power(b,-1))
    i=power(P,4*(p-1))
    assert times(i,i)==NEG
    cusp=Fraction(215,96*16)
    residues=(constant(-96),times(constant(384),i))
    results=[]
    for y,d,R in zip((4,1),(25585,20640),residues):
        u=Fraction(d)/cusp
        k=log(u.numerator*pow(u.denominator,-1,p))
        # Choose either root of yR. Changing both signs preserves the answers.
        A=next(power(P,k) for k in range(16*(p-1)) if power(P,2*k)==times(constant(y),R))
        B=quotient(power(P,8*k),A)
        assert times(B,B)==times(NEG,times(constant(y),R))
        # Arithmetic Frobenius fixes t^(1/4); inertia sends it to i*t^(1/4).
        if power(R,p)==R:
            f=quotient(power(B,p),B)
        else:
            assert power(R,p)==times(NEG,R)
            f=quotient(power(A,p),B)
        t=quotient(times(i,A),B)
        assert f in (ONE,NEG) and t in (ONE,NEG)
        results.append((int(f==NEG),int(t==NEG)))
    return tuple(results)


if __name__=='__main__':
    assert run(5)==((0,0),(1,0))
    assert run(43)==((0,0),(0,0))
    print("Independent residue algebra verifies both ramified norm orbits at 5 and 43.")
