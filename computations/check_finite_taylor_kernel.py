"""Exact one-row instances of the valuation-ring Taylor pivot buffer."""
from itertools import product


def order(value, prime):
    if not value:
        return float("inf")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def reward(value, prime, depth):
    return max(0, depth - order(value, prime))


checks = 0
for p, a, gap, c, nu in product((2, 3, 5), (0, 1, 2), (1, 2, 3), (0, 1, 2), (1, 2, 3)):
    for e, f, u, v, w, z in product((-1, 0, 1), repeat=6):
        # Original kernel generator is (0, 1). The second component of
        # the perturbed generator is a p-adic unit.
        kernel = (-p**gap * f, 1 + p**gap * e)
        old = p**c * v
        new = (p**c * u + p**nu * w) * kernel[0] + (p**c * v + p**nu * z) * kernel[1]
        cutoff = min(nu, c + gap)
        assert all(reward(old, p, h) == reward(new, p, h) for h in range(cutoff + 1))
        checks += 1
    assert reward(p**(gap + 1), p, gap + 1) != reward(p**(gap + 1) - p**gap, p, gap + 1)
print(f"{checks} exact finite kernel controls, with sharp examples above the pivot buffer.")
