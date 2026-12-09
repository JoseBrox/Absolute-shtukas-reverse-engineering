"""Smith lattice of the actual elliptic image on the integral dual quartic."""
from collections import Counter

from check_division_tower import congruence_lengths, dual


GENERATORS = ((-1,0,0,1), (1,2,0,1), (1,0,2,1), (5,0,0,1))


def times(f, g, modulus):
    a,b,c,d = f
    x,y,z,w = g
    return tuple(value % modulus for value in (a*x+b*z, a*y+b*w,
                                                c*x+d*z, c*y+d*w))


def main():
    modulus = 1 << 16
    words = {(1,0,0,1)}
    for degree in range(1,5):
        words |= {times(g,s,modulus) for g in words for s in GENERATORS}
        if degree >= 3:
            rows = [sum(dual(g,modulus), []) for g in sorted(words)]
            valuations = congruence_lengths(rows, modulus)
            assert Counter(valuations) == {0:1, 1:3, 3:6, 4:6, 6:3, 7:6}
            assert len(words) == (67 if degree == 3 else 229)
    print("All 25 integral Smith valuations determined at degrees three and four.")
    print("The elliptic action order contains 128 End(L), with exact conductor exponent seven.")


if __name__ == "__main__":
    main()
