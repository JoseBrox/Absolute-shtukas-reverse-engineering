"""Checks for consequences/sum-product.md.

    python3 computations/check_sum_product_input.py /path/to/statements_only.tar.gz
    python3 computations/check_sum_product_input.py /path/to/statements_only.tar.gz --emit computations/lean/ErdosSzemeredi.lean

The archive is the reader's own copy. It is not redistributed in this repository.
With --emit the single file ErdosSzemeredi.lean is written to the given path, for
the Lean check in computations/lean. Nothing else is extracted.

What is checked.

I   Input. The SHA-256 of the tarball and of the extracted ErdosSzemeredi.lean,
    which pins the definitions that the note describes in ordinary notation,
    and that the file has one sorry and 65 lines. No part of the file is
    reproduced in this script.
C   Constants. The identity (1) of the note,
        10^9 * (h^2 * (n+1))^2 + d = 10^9 * h^4 * (n+1)^2 + d,
    and the exponent count h * h / (h^2 * (n+1)) = 1 / (n+1), in exact arithmetic,
    for 1 <= h <= 40, 0 <= n <= 40 and d in {0, 1, 2, 7, 40}. Both are
    polynomial identities; the finite range is a test, not a proof.
T   The four facts about the iterated exponential used in the proof of ES1
    (T1-T4), on every small case that fits in memory. The general statements are proved
    in computations/lean/SumProductReduction.lean. This is a test of their
    shape, not a proof.
G   The arithmetic of ES3(a): for sample values of the constant C of the cited
    theorem (which is not explicit; the samples are arbitrary), of d and of n, and for every admissible pair of cardinalities at
    the two ends of the allowed range, both inequalities that make the
    three-set conclusion fail. Exact integers. The general case is proved by
    hand in the note.

Standard library only. Exit status 0 iff every check passes; 2 on a usage error.
"""

import hashlib
import io
import sys
import tarfile
from fractions import Fraction

SHA256 = "8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796"
MEMBER = "ErdosSzemeredi.lean"

MEMBER_SHA256 = "2d5088decf56c641885be63a178bd882cf7690d654696a39921437ce50d12384"

results = []


def check(label, ok):
    results.append((label, bool(ok)))
    if not ok:
        print("FAILED  " + label)


def tower(k, x):
    for _ in range(k):
        x = 2 ** x
    return x


def check_input(path, emit):
    with open(path, "rb") as f:
        blob = f.read()
    check("I0 SHA-256 of the tarball", hashlib.sha256(blob).hexdigest() == SHA256)
    data = None
    with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
        for member in tar.getmembers():
            if member.isfile() and member.name.split("/")[-1] == MEMBER:
                data = tar.extractfile(member).read()
    check("I1 the archive contains " + MEMBER, data is not None)
    if data is None:
        return
    text = data.decode("utf-8")
    check("I2 SHA-256 of " + MEMBER, hashlib.sha256(data).hexdigest() == MEMBER_SHA256)
    check("I3 exactly one sorry", text.count("sorry") == 1)
    check("I4 65 lines", len(text.splitlines()) == 65)
    if emit:
        with open(emit, "wb") as out:
            out.write(data)
        print("wrote %s (%d bytes)" % (emit, len(data)))


def check_constants():
    ok_identity = ok_exponent = ok_small = True
    for h in range(1, 41):
        for n in range(0, 41):
            m = h * h * (n + 1) - 1                      # the parameter fed to ThreeSets
            ok_exponent &= Fraction(h * h, m + 1) == Fraction(1, n + 1)
            ok_small &= Fraction(h, m + 1) <= 1          # used for sets below the threshold
            for d in (0, 1, 2, 7, 40):
                ok_identity &= (10 ** 9 * (m + 1) ** 2 + d
                                == 10 ** 9 * h ** 4 * (n + 1) ** 2 + d)
                ok_small &= h <= 10 ** 9 * h ** 4 * (n + 1) ** 2 + d
    check("C1 identity (1): threshold at h^2(n+1)-1 has the argument of the many-fold constant",
          ok_identity)
    check("C2 exponent count: h steps at scale (#A)^h lose exactly (#A)^(1/(n+1))", ok_exponent)
    check("C3 side conditions h/(h^2(n+1)) <= 1 and h <= x", ok_small)


def check_towers():
    ok_le = ok_step = ok_double = ok_absorb = True
    cases = [(0, x) for x in range(0, 40)] + [(1, x) for x in range(0, 40)] \
        + [(2, x) for x in range(0, 13)] + [(3, x) for x in range(0, 4)]
    for k, x in cases:
        t0, t1 = tower(k, x), tower(k, x + 1)
        ok_le &= x <= t0
        ok_step &= t0 + 1 <= t1
        if k >= 1:
            ok_double &= 2 * t0 <= t1
        if k >= 2:
            for h in range(0, x + 1):
                ok_absorb &= 2 ** h * t0 <= t1
    check("T1 x <= tower k x", ok_le)
    check("T2 tower k x + 1 <= tower k (x+1)", ok_step)
    check("T3 2 * tower k x <= tower k (x+1) for k >= 1", ok_double)
    check("T4 2^h * tower k x <= tower k (x+1) for k >= 2 and h <= x", ok_absorb)


def check_growth():
    """ES3(a). For |A| = a and M = a or a - 1 elements after removing zero, with
    2^((d-1)(n+1)) / C^d <= a <= 2^((d-1)(n+1)), the cited bounds
        #(A+A) <= C^d * a,     #(AA) <= a^2 / 2^d
    give  #(A0+A0) <= M^(2-1/(n+1))  and  #(A0 A0) <= M^(2-1/(n+1)),
    as soon as 2^((n+1)/2) >= 2 C^3. Raise both to the power n+1 to stay in integers."""
    ok = True
    count = 0
    for C in (2, 3, 10, 1000):
        n = 1
        while 2 ** (n + 1) < 4 * C ** 6:                  # 2^((n+1)/2) >= 2 C^3
            n += 1
        for nn in (n, n + 1, n + 7):
            for d in (2, 3, 5, 12, 31):
                top = 2 ** ((d - 1) * (nn + 1))
                low = -(-top // C ** d)                    # ceiling
                for a in (low, low + 1, (low + top) // 2, top - 1, top):
                    if not low <= a <= top:
                        continue
                    for M in (a, a - 1):
                        count += 1
                        ok &= a >= 4 and M >= 3
                        # sums: C^d * a <= M^(2 - 1/(n+1))
                        ok &= (C ** d * a) ** (nn + 1) <= M ** (2 * nn + 1)
                        # products: a^2 / 2^d <= M^(2 - 1/(n+1))
                        ok &= (a * a) ** (nn + 1) <= 2 ** (d * (nn + 1)) * M ** (2 * nn + 1)
    check("G1 ES3(a): both conclusions of the three-set statement fail (%d cases)" % count, ok)


def main(argv):
    args = [a for a in argv[1:] if not a.startswith("--")]
    emit = None
    if "--emit" in argv:
        i = argv.index("--emit")
        if i + 1 >= len(argv):
            print(__doc__)
            return 2
        emit = argv[i + 1]
        args = [a for a in args if a != emit]
    if len(args) != 1:
        print(__doc__)
        return 2
    check_input(args[0], emit)
    check_constants()
    check_towers()
    check_growth()
    failed = sum(1 for _, ok in results if not ok)
    print("%d checks, %d failed" % (len(results), failed))
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
