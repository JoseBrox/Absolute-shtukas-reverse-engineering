"""AP-007.34x8j. Integer checks of the plane and four-bit examples.

Run with Python 3 and assertions enabled. Uses only the standard library.
No files or external data are required.
"""
from itertools import permutations, product


def plane():
    rows = [[34752], [25632], [9855, 13640], [1690, 3570],
            [96, 390, 610], [6, 26, 90], [1, 6, 15, 20]]
    weights = {}
    for i, row in enumerate(rows):
        for j, count in enumerate(row):
            orbit = {tuple(sign*u for u in t) for sign in (-1, 1)
                     for t in permutations((i, -j, j-i))}
            assert orbit.isdisjoint(weights)
            weights.update(dict.fromkeys(orbit, count))
    assert len(weights) == 127 and sum(weights.values()) == 393216
    assert all(x+y+z == 0 for x, y, z in weights)
    row_counts = [54656, 43264, 20960, 5760, 832, 128, 32]
    fibers = 0
    for i, j, k in permutations(range(3)):
        for t in range(-6, 7):
            for parity in (0, 1):
                group = [(x[j]-x[k], w) for x, w in weights.items()
                         if x[i] == t and x[j] % 2 == parity]
                observed = [sum(u**n*w for u, w in group) for n in range(3)]
                mass = row_counts[abs(t)]
                assert observed == [mass, 0, 6*mass]
                fibers += 1
    for p, q in product(range(2), repeat=2):
        group = [(x, y, w) for (x, y, z), w in weights.items()
                 if (x % 2, y % 2) == (p, q)]
        observed = [sum(w*x**j*y**(i-j) for x, y, w in group)
                    for i in range(3) for j in range(i+1)]
        assert observed == [98304*t for t in (1, 0, 0, 2, -1, 2)]
    print("Plane:", len(weights), "points,", sum(weights.values()), "records,",
          fibers, "ordered fiber tests, 4 residue tests.")


def canonical(values):
    names = {}
    return tuple(names.setdefault(x, len(names)) for x in values)


def four_bits():
    omega = list(product(range(2), repeat=4))
    cells = {canonical(x) for x in product(range(4), repeat=4)}
    assert len(cells) == 15
    groups = []
    for a, b, c, d in [(0, 1, 2, 3), (0, 2, 1, 3), (0, 3, 1, 2)]:
        groups.append({canonical((p[2*x[a]+x[b]], q[2*x[c]+x[d]]) for x in omega)
                       for p, q in product(cells, repeat=2)})
    assert all(len(group) == 225 for group in groups)
    common = set.intersection(*groups)
    assert len(common) == 16 and len(set.union(*groups)) == 643
    assert all(left & right == common for left, right in permutations(groups, 2))
    columns = [(1, i ^ j, i ^ k, j ^ k) for i, j, k, _ in omega]
    assert len(set(columns)) == 4 and all(columns.count(x) == 4 for x in columns)
    for m in (2, 3, 4, 7, 8, 14):
        # Generate the image from the four distinct columns, by integer addition.
        image = {(0,)*4}
        for column in set(columns):
            image = {tuple((x[i]+a*column[i]) % m for i in range(4))
                     for x in image for a in range(m)}
        assert len(image) == m**4 // (2 if m % 2 == 0 else 1)
        if m % 2 == 0:
            assert all((x+y+z) % 2 == 0 for _, x, y, z in image)
        assert all(len({x[:p]+x[p+1:] for x in image}) == m**3 for p in (1, 2, 3))
    print("Four bits: 643 partitions, 16 shared. Joint images at 2, 3, 4, 7, 8, 14.")


if __name__ == "__main__":
    plane()
    four_bits()
