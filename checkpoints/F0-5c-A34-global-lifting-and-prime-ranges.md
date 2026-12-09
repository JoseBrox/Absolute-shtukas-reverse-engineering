# CP-A34. Exact lifting at 32, integral detection and a calibrated prime range

F0.5c, cornerstone branch. A-019 acknowledged at main CP-062, f9d3f3bba1fc0000b550c33fa067bb01a4386497; starting A33 head 58072129cf157f502f8d6fab814867a759e169a6. During the audit main advanced to [CP-063](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/checkpoints/CP-063-global-lifting-and-supported-trace.md). A-020 is acknowledged at bcc84d5b00e160ac4867dc9da0d136fc77a06eaf. C26 is pinned at 6b7cba9a155a42a00b8c985e0654f043d2689d92. E14 advanced to E15 at 6367d0c07caa7c41949898964a4c6617deb5aca8. Main independently computes several arithmetic results and incorporates the A-branch work through A193. The notes below give the branch proofs and the additional results at A194–204.

## Arithmetic on the marked Legendre fiber

On \(E_{96/215}\) with \(L=(\operatorname{Sym}^4T_2E)^*\) and \(S=\{2,3,5,7,17,43,\infty\}\), all nine residual dimensions lift to 32. The unrestricted group is \((\mathbb Z/32)^4\oplus(\mathbb Z/8)^2\oplus(\mathbb Z/4)^4\oplus(\mathbb Z/2)^{25}\), of order \(2^{59}\). A double norm over \(\mathbb Q(\sqrt{1290})\) and \(\mathbb Q(\sqrt{25585})\) gives a strict primal generator of order sixteen. We checked its literal local coboundaries, the actual elliptic half-points at the ramified cusps, and its dyadic action. [Double norm and witnesses, A197](F0-5c-A34-exact-global-modulus-thirty-two.md) · [Groups and synchronization, A199](F0-5c-A34-global-groups-and-local-integrality.md).

The normalized marked digits, in order \(\eta,H',Z'\), are \(4(u,u,v)\) modulo eight, with \(u=v_7(d_1)+v_{17}(d_1)\) and \(v=v_2(d_1d_3)+v_3(d_1d_3)\) modulo two. All four values occur. Main CB80 gives the complete evaluation lattice at precision 32, including \((0,0,4)\), and exact minimal determinant valuations 7 normalized and 11 at the original scale. A global integral third evaluation after imposing both exact zeros remains open. The integral free rank is 2 or 3. [A184](F0-5c-A34-canonical-digits.md) · [A189](F0-5c-A34-fine-rank-bound.md) · [Hilbert reciprocity certificate A201](F0-5c-A34-fine-reciprocity.md).

The primal discrete fine group through 16 is \(C_{16}\oplus C_8\oplus C_2^2\); the only possible infinite residual line is \(m_2\chi_{714}\). On the dual side its counterpart through four is \(C_4^2\oplus C_2^2\), with at most \(e_3\chi_{714}\) indefinitely divisible. At least one of the nine global dual residual dimensions is lost at modulus 64, 128 or 256. At each of 64 and 128 at least eight survive. [A183](F0-5c-A34-fine-divisibility.md) · [A185](F0-5c-A34-simultaneous-fine-lifts.md) · [A187](F0-5c-A34-dual-fine-four.md) · [A192](F0-5c-A34-residual-bound-256.md).

All 512 residual classes have a global representative whose full mod-eight reduction lifts integrally locally everywhere. At modulus sixteen exactly 256 still do. The constituent boundary group and the one-step globally synchronized version are exact. At levels 64 and 128 a single well-defined toric inertia digit at seventeen decides the test for the surviving residuals; its values on the four norm directions remain unknown. [Integral tame solutions A190](F0-5c-A34-local-character-lifts.md) · [Simultaneous correction A195](F0-5c-A34-synchronized-mod-eight.md) · [Seventeen digit A200](F0-5c-A34-tame-digit-seventeen.md).

Four explicit prime progressions detect every primitive integral free class, and the good-prime mean of its localization order diverges. Four fixed commutators in the elliptic division kernel split-detect the free lattice at precision 32. For any basis of the rank-\(r\) integral free part, its joint restriction image \(H\subset L^r\) has index at most \(2^{30r+15}\); the corresponding simultaneous good-prime density estimates are uniform over primitive classes. Main CB83 also gives a two-prime test at 29 and 79. These are arithmetic functionals distinct from the prescribed geometric marks. [A193](F0-5c-A34-frobenius-orders.md) · [A194](F0-5c-A34-frobenius-frequency.md) · [A198](F0-5c-A34-division-commutators.md) · [A202](F0-5c-A34-explicit-joint-image.md).

## Height and the supported comparison

At the original cutoff \(z=\kappa H^{1/5}/(\log H)^2\), A186 keeps a surplus \((3-o(1))z\) in the radical deficit after charging every repeated prime factor above \(z\). A191 retains the coefficient \(4\sqrt e\) on the separate square-root-cutoff logistic family. A196 applies the discount to E15's shared quotient carrying both original cups. For every fixed \(1/5<\sigma<3/5\), A204 constructs triples on the same height and weight bands with a strictly positive discounted surplus of order \(z\), retaining either actual dyadic calibration of CB82. On that family even the *entire* logarithmic mass from primes \(z<p\le h^\sigma\) is \(o(h)\). The more general multiplicative-order bound also discards all low-order primes irrespective of size. The unrestricted distinguished mean above this range remains open. [A186](F0-5c-A34-discounted-radical.md) · [A191](F0-5c-A34-logistic-discount.md) · [E15 comparison A196](F0-5c-A34-shared-boundary-tail.md) · [A204](F0-5c-A34-intermediate-prime-tail.md).

On the first original non-strict transition \((6,5)\) the target-linear unit residue is impossible. The allowable ideals on the first Nygaard piece are \((x^{12})\) and \((x^{18})\) for ordinary and supersingular reduction. A203 determines the sharp iterated ideals, computes the finite-dualizing-module counit in arbitrary special-fiber orientations, and exhibits two orientations agreeing on the reduced point with different residue orders. Main GT37's good-base scalar comparison on both endpoints respects this distinction. The specific extraordinary orientation, marked endpoints and original-base descent are still needed. [A188](F0-5c-A34-vertical-residue-ideal.md) · [A203](F0-5c-A34-residue-adjoints.md).

## Verification and next problems

All computational certificates in [computations/A34](../computations/A34) were executed, including independent ramified residue algebra and dyadic polynomial checks. They use standard Python except for the exact Hermite and Smith matrix verifier, which uses SymPy. To rerun all checks from the branch root:

```sh
for check in computations/A34/check_*.py; do
    python3 "$check" || exit 1
done
```

All twelve E15 checkers were independently rerun at the pinned E15 head. The Galois, prismatic and asymptotic statements also use the arguments in their respective notes. The computations are exact arithmetic checks. No external acceptance or Lean kernel verification of the full arguments is recorded.

1. Evaluate the toric bit at seventeen on the four norm directions and identify the first lost residual and its two marked digits. Test whether the 714 line admits a further strict root.
2. Bound the outstanding high-order prime powers in A204's calibrated family, including their actual distinguished orders, while retaining the fixed-tolerance abundance.
3. Identify the extraordinary orientations in A203 and the resulting normalization at the generic and filtered endpoints. The exact integral prescribed scalar and the independent adelic lower bound remain open.
