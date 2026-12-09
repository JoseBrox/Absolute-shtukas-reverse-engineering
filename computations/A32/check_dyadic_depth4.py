"""Check dyadic plane witnesses after clearing their 2-adic denominator."""
from math import comb


def tests():
    count = 0
    for k in range(32, 513, 32):
        for v in (1, 3):
            for sign in (0, 1):
                d = 4
                t = (-1)**sign * (2**d) * (5**v)
                logs = [next(i for i in range(2**(d+2)) if pow(5,i,2**(d+4)) == a % 2**(d+4))
                        for a in (1-t,1+t)]
                plus, minus = [x // (2**(d-2)) for x in logs]
                h = [((j == 0)*plus - minus*comb(k,j))*pow(v,-1,16) % 16 for j in range(k+1)]
                for mod in (4,8) if k & (k-1) == 0 else (4,):
                    lam = next(i for i in range(1,mod,2) if i*h[0] % mod == 2)
                    twice = [lam * sign * y for y in h]
                    for j in range(1,k+1):
                        r = -lam*h[j] % mod
                        if r:
                            assert j % 8 == 0
                            twice[j-1] += r*pow(k-j+1,-1,2*mod)
                    for chi,c2,c in [(-1,0,0),(5,1,0),(1,2,0),(1,0,1)]:
                        z = c - d*c2 - sign*((chi-1)//2)
                        for i in range(k+1):
                            v2x = (pow(chi,i+1,2*mod)-1)*twice[i]
                            for j in range(max(0,i-3),i):
                                v2x += twice[j]*comb(k-j,i-j)*((2*c)**(i-j))*pow(chi,j+1,2*mod)
                            target = 2*c*(i == 0) + 4*c2*(i == k) - lam*z*h[i]
                            assert (v2x - 2*target) % (2*mod) == 0
                    count += 1
                if k & (k-1):
                    assert any(h[j]%2 for j in range(4,k,4))
    return count


if __name__ == "__main__":
    print(f"{tests()} direct rational-cochain witness tests")
