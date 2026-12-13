# IR3 Artin evaluation replay

Run from the root of this checkout with Python 3.12.14 and the standard library.

```sh
python3 -B computations/CP-IR03/check_artin.py
```

The checker uses the IR1 modular elimination and Hilbert pairing, the IR2 marked eighth-root and strict-witness data, and the 31-term IR2 primitive certificate. The tame leading terms are those of A43 at `36349a876d18607f906ea2a5fc79bfbfb010cde9`. The lift of the negative tame logarithm for the chosen inverse root of $\lambda$ is kept signed before combining it with the marked root offset. The independent residue-field implementation performs the local calculations with integers and rational numbers. The proof supplies the local comparison, the marked frame coverage, and the Weil-pairing relation between the two ramified orientations. [IR1 verifier](../CP-IR01/check_a45.py) · [IR2 marked calculation](../CP-IR02/check_quadratic.py) · [IR2 tensor certificate](../CP-IR02/check_primitive.py) · [A43](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/36349a876d18607f906ea2a5fc79bfbfb010cde9/computations/CP-A43/artin.py)

Each accepted configuration has a checked local strict primitive and a modular row-span witness for independence of the total local readout from that primitive. Place rows report `(orientation, residue): number of configurations`. `None` means the output is constant over the tested orientations. The readout retains the order-32 values, including the two order-two corrections and the eighth-root alignment term for the odd `M(8)` coefficient. Both values of the coupled orientation give zero. This determines one digit of the marked scalar on the specified arithmetic fiber.

```text
Tensor: 31 terms, 81 matching coefficients modulo 8
E[16]: 2048 matrices, (lambda^-1, mu, transfer sign) on generators ((1, 0, 0), (2, 0, 0), (4, 4, 1), (0, 0, 0), (0, 1, 0))
Dropped offsets: 6 generators on 16384 matrices
p=2: {(7, 16): 64, (15, 16): 64}
p=3: {(7, 16): 64, (15, 16): 64}
p=5: {(7, 26): 32, (15, 10): 32}
p=7: {(None, 28): 64}
p=17: {(None, 16): 128}
p=43: {(7, 26): 32, (15, 10): 32}
Real contribution: 0
Independent orientation sums: [0, 16]
Weil-paired sums modulo 32: {7: 0, 15: 0}; d/2 mod 2 = 0
```
