# The merged-quarter product forces a change to the four-letter chart

**Claim.** No common rank-filtered model can simultaneously retain (i) the CP121-X single-frame readings and disjoint-factor product convolution, (ii) the required comparable-path reading on the two coordinate frames below, and (iii) physical invariance for the two specified two-name restrictions. This is a finite obstruction on positive indicators. It assumes neither jointly Gaussian residual coordinates nor a simultaneous basis for three flags, and never compares different primes. It does **not** preclude an arithmetic foundation with different single-frame data, or the three-frame atlas restricted to coordinate-matching changes. In particular it separates the nested-chain gate from the full arbitrary-physical-relabeling gate.

Write $h=\log 2$ and $s=H_{\rm bin}(1/4)>0$. For a partition $A$ write $F_A$ for its positive score flag and pair two flags by the expectation of the product in their two-flag rank law, as in CP112-X §1. The comparable-path requirement is $\langle F_A,F_B\rangle=H(A)$ when $B$ refines $A$. On disjoint supported factors the positive flag on the product observation is the score convolution.

## Three observations, two involutions

On the sixteen physical bits $(i,j,k,l)$ let $P=C(1,2)$ report $i$, and also $j$ if $i=0$; let $Q=C(3,4)$ report $k$, and also $l$ if $k=0$. In frame $12|34$ these are independent factors. Put $X=(P,Q)$. In frame $13|24$ take the singleton-against-triple observation $U$ on bits $1,3$ with marked event $E=\{i=k=1\}$. This event is exactly the product of the merged class of $P$ with the merged class of $Q$. Hence $X$ refines $U$. In fact $U$ is coarser than the intermediate bit mask revealing $i,k$, which itself is coarser than $X$.

For $P$ and also for $Q$ the contingency table, with classes ordered as merged, singleton 0, singleton 1, has rows corresponding to $E,E^c$:
$$
 \begin{pmatrix}4&0&0\\4&4&4\end{pmatrix}.
$$
Each two-name list is separately the image of a single four-letter-factor pair, with a second four-letter factor unused. Explicitly, exchange $j,k$ if $i=1$, and do nothing otherwise. This is an involution fixing $P$, sending $E$ to $\{i=j=1\}$: a singleton inside $P$'s merged side on the first factor. Likewise exchanging $i,l$ if $k=1$ fixes $Q$ and sends $E$ to $\{k=l=1\}$. These two maps are conjugate by a coordinate permutation. In particular ordinary coordinate permutations and just **one** controlled swap suffice; they preserve Hamming weight. This does not impose either of those nonlinear recodings in the decorated coordinate atlas itself. The argument does not assert one relabeling placing the entire list in a single chart.

Let $m$ denote the same-factor covariance of a singleton with a three-class split whose merged side contains that singleton. Any model satisfying the three requirements must obey
$$
                        2m\le s.
$$
Indeed, the two relabelings give $\langle F_U,F_P\rangle=\langle F_U,F_Q\rangle=m$. The disjoint-factor product has $F_X=F_P*F_Q$. Rank convolution is superadditive in the pairing:
$$
 \langle F_U,F_P*F_Q\rangle
    \ \ge\ \langle F_U,F_P\rangle+\langle F_U,F_Q\rangle .
$$
For finite flags this follows by intersecting the convolution steps with each upper step of $F_U$: they contain the convolution of the restrictions, whose restricted first moments add in their two-flag splitting. Summing with the nonnegative score jumps of $F_U$ gives the inequality; the constant bottom level uses equality of total first moments. Clipping and quantizing, then passing by $L^2$ approximation, gives the inequality here (CP112-X §1; the disjoint-factor convolution has the prescribed independent sum). The mixed nested reading on $U,X$ must be $s$. This proves the bound.

## A smaller test with one nonlinear recoding

Three bits suffice. Keep $P=C(1,2)$ and $U$ marking $E=\{x_1=x_3=1\}$, but take $Q$ to be just bit 3. The same controlled swap of bits 2 and 3 when bit 1 is 1 fixes $P$ and turns $E$ into a merged-side singleton in its four-letter square. On the eight letters it swaps only the triples $(1,0,1)$ and $(1,1,0)$. Thus the one rechart forces $\langle F_U,F_P\rangle=3s/4$ with the frozen local data.

The other covariance now needs **no** nonlinear rechart: on square $13$ the bit-3 score shares only the discrete-coordinate contribution with the singleton $U$, giving $\langle F_U,F_Q\rangle=s/2$. In chart $12|3$ the product $X=(P,Q)$ refines $U$ and is a disjoint-factor convolution. The mixed comparable law and superadditivity give
$
 s\ge 3s/4+s/2,
$
again impossible. With the singleton/bit pairing held at $s/2$, the necessary merged-side entry remains $m\le s/2$. An unused fourth bit embeds the same obstruction in the original sixteen-letter atlas.

## Consequences for concrete charts

In CP121-X §2 (CP112-X §4 residuals), the singleton has zero packet amplitude and the split has private overlap only with its two *singleton* classes. Thus a singleton on the merged side pairs only through the discrete scalar:
$$
 m=\frac{s\,H(C)}{2h}=\frac{s(3h/2)}{2h}=\frac{3s}{4}.
$$
The inequality would require $s\ge3s/2$. This contradicts $s>0$. No alternate relative packet or extra mixed rank operation can fix the defect while all three specified requirements are held unchanged. The minimum drop required in this symmetric single-frame entry is $s/4$ if both path/product and invariance requirements are retained exactly. The same issue applies to the CP113-Q §2 alternative scalar correction: its normalized merged pairing is $3p/2+r/(2p)=7p/2-1$ where $p=s/(2h)$ and $r=2p(2p-1)$. This exceeds $s/(2h)=p$ because $p>2/5$. This second comparison concerns that alternative only.

If the primary path law is exact but one allows two different positive relabeling errors instead, their total reduction from the two required values $3s/4$ must be at least $s/2$. More generally, if the two transported readings and the nested reading each have absolute error at most $\epsilon$, convolution forces $s+\epsilon\ge3s/2-2\epsilon$, so $\epsilon\ge s/6$. These are necessary bounds; no claim that all affected comparisons can be realized at equality.

## Why changing only residual correlations is not enough

This further obstruction concerns the old scalar recipe, not arbitrary rank flags. In units of $\sqrt h$ put $p=s/(2h)>2/5$. Keep the CP112-X coefficient and line terms, and allow arbitrary real scalar residuals. The four singleton residuals $z_i$ have common squared norm $R=2p(1-p)$ and, after symmetry, common off-diagonal inner product $r$. Their sum-zero Gram eigenvalue $B=R-r$ is at most $4R/3$ by the constant eigenvalue $R+3r\ge0$. For a split with singleton classes 1 and 2, its residual $w$ has norm $1/2$. Comparable pairs require $\langle z_i,w\rangle=p/2$ for $i=1,2$; the necessary merged-side bound $m\le s/2$ requires $\langle z_i,w\rangle\le -p/2$ for $i=3,4$. Thus
$
 2p\le \langle z_1+z_2-z_3-z_4,w\rangle\le\sqrt B
 \le\sqrt{8p(1-p)/3}.
$
This forces $p\le2/5$, contrary to the actual parameter. Hence retaining the old coefficient/line terms and merely retuning a symmetric residual Gram matrix cannot supply the needed repair. The local signatures, arithmetic, and naturality of a replacement remain to be constructed.

**Status and provenance.** The inputs are the native single-frame covariance from CP121-X §2 and CP112-X §4; the unrestricted convolution inequality in CP112-X §1; and the mixed comparable-path and physical restriction requirements from the operative master plan. CP113-Q §§1–4 gave earlier obstructions for specific coefficient/scalar recipes, including the merged-singleton calibration and a crossed-product example. This test instead applies the convolution inequality directly to the merged-by-merged product class and therefore does not assume those recipes. The two sixteen-letter tables and both relabelings have been checked by [exhaustive enumeration](../../computations/check_quarter_product_obstruction.py); the proof itself is analytic and combinatorial, not a Lean certificate.

## Comparison on all powers

The [information bound](information-and-the-quarter-pairing.md) rules out both frozen values separately when the domain contains all independent powers and physical recodings. The finite obstruction here requires fewer hypotheses; it still applies to its stated smaller diagram.
