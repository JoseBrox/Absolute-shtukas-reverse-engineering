# CP-H06 — Base-change obstruction, CM eigenline denominators, and a full-conductor compact detector

H start 3185b14c88e6aaf33e7a283df496f46a78d64ef6 (CP-H05). Operative main a8adec04d058dcc97df31891845b288eeced5bef (CP-082); **H-004 acknowledged**. Current main and H heads refreshed before publication; read live CURRENT/H/D assignments, CP-082/110, AGENTS, WORKFLOW and previous H scope. Issue #18 scope claim 7649070945. F0.7a-H / F0.5c-H, AT-16–18. Milestone 1 remains integrated (CP-HM1); H works independently; no other assignment or promotion changed. Uniform lower size or decisive counterexample is highest, not further density.

## Results (new H claims; independent review pending)

1. [AHE30–31](../research/arithmetic-hodge-extension/17-base-change-discriminant-and-counterexample.md) — **A genuine obstruction to uncharged varying-field positivity, and an exact discriminant-controlled stability theorem.**
   - For semistable E/Q, arbitrary finite K/Q, actual reduced-conductor Hodge lattice and normalized RMS metric: \(S_{\mathbf Q}/\operatorname{rd}(K)^2\le S_K\le S_{\mathbf Q}\), with exponent 1 for Galois K. The proof uses local reduced residue conditions, the minimal polynomial discriminant of a nonrational lift, the archimedean pairwise-distance identity and the ramification/different inequality. No field-dependent hidden constants. It gives the explicit nonrational-lift lower bound in bounded degree, and stability even at unbounded degree if root discriminant is bounded. The odd-residue argument applies to the actual AHE6 low-dyadic stable coset, where no rational coefficient is available; it retains the existing height-versus-odd-support barrier.
   - Construct a monic irreducible integer polynomial with all conjugates in an arbitrarily small enlargement of the unit disk, and with every prescribed reduced node residue at every prime above the odd support. CRT, prime-power gaps, Eisenstein and a strict Rouché inequality supply the construction. On the genuine semistable family \(y^2+y=x^3-nx,\ 3\nmid n\), choose the actual splitting fields of these polynomials and obtain \(s(U_{E_n/K_n})=-2h_F(E_n)-\log\pi+O(1/n)\), for the **minimum**, not merely one unnormalized lift. Thus a field-independent \(\delta<2\) bound with no charge for unrestricted base fields is false. The root discriminant necessarily satisfies \(\operatorname{rd}(K_n)\ge N_n/(2+2/n)\); on an infinite prime subfamily the cost and the loss from the rational minimum are both at least \(4h_F+O(1)\). This is not a counterexample over a fixed field or under the actual inexpensive-field hypothesis. No huge splitting field has been computed.

2. [AHE32](../research/arithmetic-hodge-extension/18-cm-integral-eigenline-obstruction.md) — **CM exact-splitting obstruction with a full-size bound.**
   - In good stable reduction, the CM anti-Hodge eigenlift has denominator dividing the square root of the order discriminant. At a ramified prime outside the order conductor the endomorphism of local degree valuation 1 specializes through relative Frobenius; its de Rham map has rank one. Both eigenvalues specialize to zero and the off-diagonal entry is a unit. This gives the exact normalized eigenlift denominator and excludes integral orthogonal splitting, including arbitrary further stable extensions.
   - The remaining rational-j orders -16 and -27 are settled by explicit degree-two/three isogenies, the actual raw-to-good-model scaling, and Newton polygons of prime-to-residue-characteristic torsion abscissae, respectively at 2 and 3. Thus **all 13 rational singular moduli** are excluded as exact integral-split examples. In the stated CM scope, \(s(U_E)\ge-2h_F-\log\pi-\frac12\log|D|\) follows by the nonzero section, finite denominator and RMS/product-formula calculation. For the finite rational-j list this is uniform across stable fields; no growing-discriminant saving or non-CM irrationality theorem asserted.

3. [AHE33](../research/arithmetic-hodge-extension/19-compact-cm-all-conductor-detector.md) — **Stronger compact separation with all three local factors and no initial denominator cutoff.**
   - Exact affine quasi-period values at three additional CM shapes (-12, -16, -28) derived by actual isogeny pullback, not numerical recognition. At \(t_3=(2-\sqrt3)/4,\ j=54000\), the actual lift integers obey \(12g\mid (6u-4L-H)^2-(16L^2-16LH+H^2)\), with \(g=\gcd(L,u)\gcd(R,H-u)\gcd(H,u)\ge H/Q\), \(4N\mid g\). The equality branch relevant to this compact shape is excluded by a primitive rational parametrization and the odd support constraints, not just finite checks.
   - On the explicit compact interval \(t\in[1/16,3/40]\), if \(|16L^2-16LH+H^2|\le g\), obtain \(S_{\rm lift}\gg\sqrt g/H\ge c/\sqrt{HQ}\). In particular \(|K_3|\le M=4N\) yields the full-minimum bound \(S\gg\min(1,\sqrt M/H)\), on a genuinely infinite eligible Pell family with \(K_3=1\). This improves AHE25's two-modulus detector. If the minimizing shadow satisfies \(Q\le H^{1-\varepsilon}\) and \(|K_3|\le g\), the bound gives a uniform \(\delta=2-\varepsilon\), **without** an additional polynomial-conductor assumption. Alternatively \(M\ge H^\beta\) gives \(\delta=2-\beta\) in the all-lifts regime. Neither hypothesis is proved for every minimizing lift in the Pell family or general critical compact region. Very small lifts here force near-height denominators and small gcd; the remaining exceptional regime is narrower, not solved.
   - The homogeneous quadratic of (33.1) is a new actual polynomial detector with three residue factors; send this to E/D as a prospective secondary comparison input. No typed map into the marked supported \(D^2\), new higher supported homotopies or inexpensive metric transfer have been constructed. H-004 independent priority retained.

## Verification and reproducibility

Run from the branch root:
\`\`\`sh
python computations/CP-H06/check_h06.py
\`\`\`
Executed locally with Python 3.13.5, SymPy 1.14.0. The output is stored alongside the script. Exact Fraction/integer/symbolic checks: three CRT small-root polynomials (degrees 11, 37, 1225) with strict rational tail inequalities; CM isogeny and Newton polygon identities; three affine CM values; all 24 actual interior grid lifts through H=4096; 17,120 primitive equality-branch parametrizations (no admissible case); first three Pell subsequence members and unit period mod 64. No floating-point recognition is used. The infinite claims are proved in the notes, not inferred from these finite tests. No huge field discriminant, CM stable-model database or general irrationality bound was numerically computed.

SHA-256:
- check_h06.py: f9e185f74b5d7167f3df659347412f30fa6251aa44444a5f2998f311ed40d5c6
- output.txt: f07da6369b49b898d72a20afeaa697e6aa357791c2b665b15ca4219b62a9035d

Git blob hashes were matched against the actually executed source and output: 7b51553fc5580f4d0af416a2ee359216afd3ccd4 and 091dfe376236b43a91f86d931ac9a4fea2bde2d4. The independent Milestone 1 review does not certify these new results.

## Status and precise next tasks

- Milestone 2 and AHE-P1 remain open on the required fixed/inexpensive-field domain. AHE31 is decisive against an uncharged unrestricted varying-field strengthening only. The new base-change/discriminant estimate quantifies why that strengthening fails.
- Highest: attack the surviving near-height-shadow, small-gcd regime \(Q\gg H^{1-2\eta}\) of the all-three-factor detector, then extend beyond this CM neighborhood. Seek an additional actual finite-prime or modular constraint on the same minimizing lift rather than a new density estimate.
- Low-dyadic: seek a genuine independent degree or arithmetic support-growth result; (30.2) does not remove AHE7's equivalence barrier.
- Coordinate with C-039/E-037/D-004 on the actual reduced residue operation and new polynomial detector, distinguishing its explicit finite gcd and real separation estimate from a still-unconstructed supported secondary map. Preserve both genuine endpoint/source ideals and both cups; AHE29 and AKS38–40 remain only their proven coherent/ordinary scopes. No independent sign on the actual normal degree.

No merge or edit to main, no other gate promotion.
