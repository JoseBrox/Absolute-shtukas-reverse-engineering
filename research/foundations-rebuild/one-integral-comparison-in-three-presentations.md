# One integral comparison in three presentations

*Source and credit: Persistent Astra 6.3, [original AP-007.6b packet](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/877bb3c54b79fe93bb487c2ab71ba7fea899ef3f/research/foundations-rebuild/one-integral-comparison-in-three-presentations.md). The audit corrects the exponent needed to recover the low error from the finite-ring witness.*

**AP-007.6b.** There is an elementary common order behind the signed contractions in the Alpöge project and the two-error restrictions in OpenAI's arithmetic tensor geometry. We give a third presentation using only finite rings and a small box of allowed integer errors. It works for arbitrary prescribed sequences of moduli of the size specified below. In particular neither a preferred prime nor entry heights for auxiliary rational maps occur in that presentation.

This is a comparison of the *unrestricted eventual orders* on fixed integral tensors. It does not identify rates of convergence, the polynomial threshold variants in Lean, or the different blocked orders used over number fields.

## 1. Three tests

Fix integral arrays $X,Y$ on the same finite list of $d\ge2$ sites. Allow different dimensions at each site. A restriction uses one linear map per site. A sum of $J$ restrictions of $Y^n$ means an ordinary sum. Equivalently it is one restriction of the synchronized direct sum of $J$ copies of $Y^n$, by concatenating the maps horizontally at each site. All errors are entrywise. Powers are tensor powers with corresponding legs grouped.

The copy allowance in each test is $J\le 2^{\epsilon n}$ for **every** fixed $\epsilon>0$. For fixed allowance and accuracy parameter, one requires witnesses for **all sufficiently large** $n$.

1. **Dyadic.** For every integer $c\ge1$ require
   $$
     X^n=P+2^{cn}Z+L,\qquad Z\text{ integral},\qquad \|L\|_\infty\le 2^{-cn}.
   $$
   Here $P$ is a sum of the allowed number of restrictions of $Y^n$ by dyadic matrices. All their entries have absolute value and reduced denominator at most $2^{Dn}$ for a fixed $D$ which may depend on the pair, allowance and accuracy. This is [OpenAI's modular order](https://github.com/openai/math/blob/25d68c071b4859f800ddbe07a3d51f37830104d2/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L925-L949).

2. **Signed.** For every $C\ge1$ and all sufficiently large $n$, **uniformly** for every real $\theta$, require
   $$
    \left\|\theta X^n-\sum_{j=1}^J 2^{-h_j}P_j-Z\right\|_\infty\le e^{-Cn},
     \qquad h_j\in\mathbb N,\quad Z\text{ integral},
   $$
   where each $P_j$ is a restriction of $Y^n$ with map entries in $\{-1,0,1\}$. This is [`w186463` and `w451035` with `w724855.v233276`](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64375.lean#L45-L94). The change from $e^{\eta n}$ to $2^{\epsilon n}$ just reparametrizes the allowance. For this choice of `w724855` every threshold function is permitted.

3. **Finite rings.** Fix any array of positive integers $q_c(n)$, for integral $c\ge1$, with
   $$
              2^{cn}\le q_c(n)\le 2^{D_c n}                     \tag{1}
   $$
   eventually for each $c$, with $D_c$ finite. For all sufficiently large fixed $c$, put $q=q_c(n)$. Require a sum $P$ of the allowed number of restrictions over $\mathbb Z/q^3$ such that
   $$
          q^2 X^n=P+E\pmod{q^3},\qquad
          E\text{ integral},\qquad \|E\|_\infty\le q.             \tag{2}
   $$
   The entries of all maps are unrestricted elements of the ring. It suffices to do this for an unbounded set of $c$ for each allowance.

**Theorem.** All three tests are equivalent. In the finite-ring conclusion the maps at all but one designated site may even be taken to have entries in $\{-1,0,1\}$, for all sufficiently large fixed $c$. The same order results if the moduli are required to be powers of a fixed odd prime, using (1) for $q$.

## 2. Dyadic to signed

For some $B$ depending only on the two tensors, all entries of $X^n$ and of signed restrictions of $Y^n$ have absolute value at most $2^{Bn}$. This follows by bounding the absolute coefficient sum of $Y^n$ by the $n$th power of that sum for $Y$.

Reduce $\theta$ modulo one to $[0,1)$, since $X^n$ is integral. Approximate the result by $b/2^{kn}$ in $[0,1]$ to within $2^{-kn}$, choosing $k$ so large that $2^{(B-k)n}$ and $2^{-kn}$ are each at most $e^{-Cn}/2$ for all large $n$. Use the dyadic test at accuracy $k$ and half the desired copy exponent. Multiplication by $b/2^{kn}$ now makes the high error integral, while rounding the target scalar and carrying the low error together cost at most $e^{-Cn}$.

Expand each dyadic map into $O(n)$ signed matrices with weights powers of two, using the same bit positions for all its entries. Expand the scalar as well. Multilinearity at the fixed number of sites gives $O(n^{d+1})$ signed terms per copy with weights powers of two. Integer powers with nonnegative exponents give integral arrays and may be moved into $Z$. This proves the signed test, including independence of the threshold from $\theta$.

## 3. Signed to finite rings

Fix the desired allowance and take a signed test with copy exponent $\epsilon/2$, $\theta=1/q$, and $C>2D_c\log 2$. Multiply by $q^3$. The integer correction vanishes modulo $q^3$ and the residual is eventually at most $q/2$ by (1). Round each scalar $q^3 2^{-h_j}$ to the nearest integer, absorbing it at the designated site. The total additional error is at most $2^{(B+\epsilon/2)n}/2$, hence at most $q/2$ for every fixed $c>B+\epsilon/2$. The new residual is integral. The other maps are still signed.

## 4. Finite rings to dyadic

Take a dyadic test requirement with accuracy $k\ge1$. Take $B\ge0$ in the entry bound. Use (2) at the same allowance and a fixed available $c>B+2k+2$. Lift the maps to integer representatives in $[0,q^3)$. Set $b=\lfloor q/2^{kn}\rfloor$. On dividing (2) by $q^3$ and multiplying by $b$ we obtain, modulo integral arrays,
$$
 2^{-kn}X^n=\frac{b}{q^3}P+L',\qquad
 \|L'\|_\infty\le 2^{Bn}/q+b/q^2 .
$$
Here $P$ uses the lifted maps. Multiplying by $2^{kn}$ restores the required high error. The two low-error terms are bounded by $2^{(B+k-c)n}$ and $1/q$, respectively, so their sum is eventually at most $2^{-kn}/2$. This uses the stronger precision choice $c>B+2k+2$: multiplying back by $2^{kn}$ costs an extra $k$ in the first exponent. There is no divisibility hypothesis on $q$.

Absorb the rational multiplier $2^{kn}b/q^3$ at one site and round that site's entries to $Hn$ fractional binary places. The other maps are integral. Put $S=\max(1,\sum|Y_{i_1,\ldots,i_d}|)$. For one output coordinate the total rounding error is at most $J S^n q^{3(d-1)} 2^{-Hn}$: the other $d-1$ factors are bounded by $q^3$ and the grouped input absolute coefficient sum is $S^n$. Thus the bound is exponential for fixed $c$ before choosing $H$. Each product uses just one rounded factor. Thus a fixed sufficiently large $H$ makes the new error at most $2^{-kn}/2$. Magnitudes and denominators obey the dyadic height requirement by (1). This closes the cycle, including the version with an unbounded set of available precisions.

**Why the stronger precision choice is used.** In the scalar case \(X=Y=2^B\) for integral \(B\), take \(k\ge4,\ c=B+k+3,\ q=2^{cn}+2^{kn}-1\). The ring witness with multiplier \(q^2\) is exact. Nevertheless the floor multiplier in this proof leaves the scalar error \((2^{kn}-1)2^{Bn}/q\) after rescaling, of order \(2^{-3n}\), which is not bounded by \(2^{-kn}/2\). This only tests the intermediate estimate at the old threshold; it is not a counterexample to the order equivalence, since larger fixed \(c\) is available.

## 5. What can be transported

For integral representatives, a price monotone for any of the three orders is monotone for all three. The conversion is valid before any choice of price, geodesic space or local volume. It does not require the existence of a plane. The hypotheses on prices themselves can differ. In particular the [placed valuation in the Lean source](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64375.lean#L119-L171) is given an ordinary-sum bound, whereas a normalized spectral point preserves synchronized direct sums. The argument here identifies the comparison imposed on them.

The finite-ring test allows prime powers one prime at a time because its two scale restrictions are simultaneous. Reducing the *unscaled* output just modulo a fixed prime can lose information: $X=pI_2$ becomes zero there even if the input has insufficient ordinary flattening rank. Setting the error box identically to zero would be a different formulation; no equivalence or strict separation for that variant is proved here. The next comparison uses precisely the small integer box in (2).

**Status.** Paper argument using the cited definitions. No claim of a kernel verification or of priority.
