# Exact shared cyclotomic row counts over quadratic bases

The rational-base [shared Kummer minimum](elliptic-kummer-filtered-aliases.md) does not transfer unchanged to a nonrational base. The obstruction can occur before any translation coordinates, so does not depend on Picard torsion or root choices.

## 1. Exact finite criterion for odd Legendre base constraints

Let \(S\) be a finite set of odd primes, \(p^*=(-1)^{(p-1)/2}p\), and let \(E\) be a subfield of the multiquadratic field with generators \(\sqrt{p^*}\) for \(p\in S\). In the pure cyclotomic observation over \(E\), the cyclotomic sign rows at \(S\) form a prescribed binary linear space \(K\subset\mathbf F_2^S\): a component is 1 for a nonsquare unit, and the equations are that the characters of \(E\) be fixed. Local residue components with sign zero on all of \(K\) have only the square classes allowed. Every other component has all unit residues separately allowed. Outside \(S\) there are no restrictions. These facts follow from the quadratic Gauss character, Chinese remainders and the fact that the character group of the subfield is the annihilator of \(K\).

For degree \(D\) put \(q=D+1\), the local rational evaluation rank. At an active prime \(p\) (one with both possible signs) write \(q=a(p-1)+r\), \(0\le r<p-1\). An optimal \(q\)-row local basis has a number of nonsquares in the exact interval
\[
 I_p(q)=\left[\tfrac{a(p-1)}2+\max(0,r-\tfrac{p-1}2),
                  \tfrac{a(p-1)}2+\min(r,\tfrac{p-1}2)\right]\cap\mathbf Z.
\tag{1}
\]
To prove necessity, the valuation of the ordinary monomial Vandermonde determinant of distinct nodes is
\[
 \sum_{n\ge1}\ \sum_{u\ {\rm unit}\bmod p^n}\binom{\#\{\text{nodes}\equiv u\bmod p^n\}}2 .
\]
Each summand in \(n\) is minimized by balancing the populations of the \(\varphi(p^n)\) classes (otherwise a transfer from a larger to a smaller class decreases it). All levels are simultaneously balanced by the sequence which cycles through the \(p-1\) unit representatives and then adds \(p\) to all values at each cycle. Hence a minimum determinant must in particular be balanced at level 1, giving (1). Conversely reorder the representatives in the final cycle (or use that permutation for every cycle); each level remains balanced and any prescribed number in (1) results. The same valuation argument applies to a fixed subset of allowed residues at an inactive prime, with its smaller number of residue classes.

The exact minimum number \(m\) of *shared* rows is the least size of a multiset of patterns in \(K\) whose two sign populations at each active \(p\) can contain some \(q\)-element submultiset in which the number of 1s lies in \(I_p(q)\). Necessity follows because a generating \(m\)-row set has \(q\) rows giving a basis at each prime, selected modulo \(p\) times the full local lattice. For sufficiency, independently choose the allowed \(q\) labels at each prime; use a local optimal ordering with the prescribed counts on those labels, and assign any unit of the right sign to the other rows. At inactive primes an arbitrary local basis can be assigned to any \(q\) labels. Every resulting complete primewise tuple is an actual cyclotomic element over \(E\) since its sign row belongs to \(K\). Thus this is a finite integer feasibility problem, not a bound that tests primes independently.

If there are \(s\) active prime coordinates, this minimum is always at most \(q+s\). The uniform mean of \(K\) on those coordinates is \((1/2,\ldots,1/2)\); by eliminating affine dependencies express it using at most \(s+1\) convex weights \(\lambda_g\). Take \(\lceil q\lambda_g\rceil\) copies of each pattern. Their number is at most \(q+s\) and each active sign has population at least \(\lceil q/2\rceil\). The interval (1) always contains both \(\lfloor q/2\rfloor\) and \(\lceil q/2\rceil\), so these populations suffice. If \(s=0\), \(q\) freely chosen shared rows suffice.

## 2. Complete one-equation classification

Now take \(E=\mathbf Q(\sqrt{\prod_{p\in S}p^*})\) with \(|S|\ge2\). All projections to individual signs are then free and \(K\) is the single even-parity equation across \(S\). The minimum equals \(q+1\) **exactly when**
\[
   |S|\ \text{is odd},\qquad q\equiv2\pmod4,\qquad
              (p-1)\mid q\quad(p\in S).
\tag{2}
\]
Otherwise it equals \(q\).

For a proof let \(h=\lfloor q/2\rfloor\). Every interval (1) contains \(h\). If \(|S|\) is even, pair the columns and use \(h\) identical 1-positions in each paired column. This gives only valid even rows. For odd \(|S|\), work with three columns and pair the rest. If \(h\) is even, counts \(h,h,h\) on the first three are realized by taking \(h/2\) copies each of \(110,101,011\), and filling with \(000\). If \(h\) is odd and some column admits \(h+1\), take that column as the first of the three and prescribe \(h+1,h,h\). This is realized by \((h+1)/2,(h+1)/2,(h-1)/2\) copies of \(110,101,011\), respectively, and \(000\) for the remainder. When \(q\) is odd, \(h+1\) is always admitted. When \(q\) is even, it is admitted exactly at the primes with nonzero remainder \(r\) in (1). The only obstruction is thus (2): all columns are forced to have an odd count \(h\), and the sum of an odd number of odd counts cannot arise from even rows. In that case use \(q+1\) rows, with counts \(h+1,h,h\) on three columns and the other columns paired as before. Each prime can select \(q=2h\) labels with \(h\) of each sign by deleting a label of the surplus sign. This proves both directions.

For example \(S=\{3,7,11\}\), \(E=\mathbf Q(\sqrt{-231})\) and \(D=29\) meet (2). A size-30 basis at any of those primes in isolation has exactly 15 nonsquare cyclotomic values, but the 45 resulting signs cannot be contributed by even rows. A size-31 common family is obtained from the triples \(000,110,101,011\) with multiplicities \(8,8,8,7\) and the per-prime deletion just described. At all other primes use an arbitrary degree-29 local basis. The exact minimum is therefore 31, despite every separate-prime minimum being 30. This boundary is distinct from the all-prime diagonal-integer obstruction: it holds even for actual unrestricted profinite automorphisms.


The independent [checker](../../computations/check_quadratic_base_cyclotomic_rows.py) compares exact Vandermonde valuations with balanced lower bounds and exhausts the sign populations by a row-by-row integer dynamic program, including the 31-row witness.
