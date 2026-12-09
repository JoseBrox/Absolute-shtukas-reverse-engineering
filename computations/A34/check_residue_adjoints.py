"""Small exact checks for the oriented thick-fiber counit in characteristic two."""
N = 24
MASK = (1 << N) - 1


def multiply(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a = (a << 1) & MASK
    return result


def powers(g):
    out = [1]
    for _ in range(N - 1):
        out.append(multiply(out[-1], g))
    return out


if __name__ == "__main__":
    count = 0
    for height in (1, 2):
        for length in range(1, 7):
            degree = 2 ** (height * length)
            m = (N + degree - 1) // degree
            for extra in range(32):
                g = (1 << degree) if degree < N else 0
                for j in range(5):
                    if extra >> j & 1 and degree + 2*j + 2 < N:
                        g |= 1 << (degree + 2*j + 2)
                rows = powers(g)
                assert all(row >> 23 == 0 for row in rows)
                orientation = 1 | (1 << (23 - degree * (m-1)))
                trace = sum((multiply(orientation, row) >> 23) << (23-j)
                            for j, row in enumerate(rows))
                assert (trace & -trace).bit_length() - 1 == N - m
                count += 1
    print(count, "exact ordinary and supersingular orientation tests passed")
