"""Use A32's verified congruence solver on the next even-unit chamber."""
from argparse import ArgumentParser
from pathlib import Path
import sys


def main():
    parser = ArgumentParser()
    parser.add_argument("--a32", type=Path,
                        default=Path(__file__).resolve().parents[1] / "A32",
                        help="directory containing the A32 check_dyadic.py")
    sys.path.insert(0, str(parser.parse_args().a32))
    from check_dyadic import certify, cocycles, scalar, valuation

    cases = positive = negative = 0
    for d, ks in ((4, (8, 16, 24, 32, 40, 48, 64)),
                  (6, (32, 64, 96)), (8, (128,))):
        a = valuation(d, d)
        for k in ks:
            n = valuation(k, k)
            cap = n+1-a
            for v in (0, d, 2*d, 4*d, 8*d):
                h = valuation(scalar(v, n+2, d), n+2)
                b = min(cap, h + int(k & (k-1) == 0))
                for sign in (0, 1):
                    C, rows, rawx, zs, _ = cocycles(k, v, sign, d)
                    assert all(x % (1 << (d-2)) == 0 for x in rawx)
                    hcol = [x >> (d-2) for x in rawx]
                    assert not certify(rows, [x << C for x in hcol], C+1)
                    for B in range(1, b+2):
                        # A trivial-action row forces this bound on the scalar
                        # when v/d is even. For v/d odd, B never exceeds 2.
                        scale = max(0, B-2)
                        matrix = [row + [x << (C+scale)] for row, x in zip(rows, hcol)]
                        ok = certify(matrix, [z << C for z in zs], C+B)
                        assert ok == (B <= b), (d, k, v, sign, B, ok)
                        positive += ok
                        negative += not ok
                    cases += 1
    print(f"{cases} primitivity obstructions, {positive} verified quotient witnesses, "
          f"{negative} verified quotient obstructions.")


if __name__ == "__main__":
    main()
