# One reverse cut on the actual six-slot cyclotomic fold

**Status.** The [CP-356 active six-slot fold](frozen-m-active-cyclotomic-total-fold.md) preserves every chosen moving-hub upper cut as a supported image and the six Walsh hyperplanes as exact inverse images. Adding one reverse cut preserves its individual rank, but a specified mixed intersection need not survive. We classify its defect exactly over every coefficient ring, including nonreduced truncations. This is a result on the actual marked six-slot block, not a simultaneous rank-five realization of the full atlas or even of all the unqualified intersections on this block.

## 1. The actual grading and compared cuts

Use the [calibrated star source](frozen-m-local-star-spectral-packing.md) and its [six local Walsh flags](frozen-m-six-local-walsh-graphic-geometry.md). Work over the old \(\mathcal O=\mathbb Z[\zeta_{30}]\). On \(z_0,z_1,z_2,z_3\) the literal bits are negative exactly at the matching index and all residuals vanish. At the two actual targets \(t_\tau\) (\(\tau=\pm1\)), all bits are plus, the owning residual on \((0,i)\) is \(2\tau k_i\), and the reverse residual vanishes. The minority among \(k_1,k_2,k_3\) has value \(-1\); the others have value \(+1\).

Write the moving score as \(B_0+\tfrac12 B_i+\sigma D_{0i}\) and the reverse score as \(B_j+\tfrac12 B_0+\sigma D_{j0}\), with \(\sigma=\pm1\). These give the following exact grades in physical coordinates:

| Score | Source at index \(0\) | Source at moving/reverse index | Other two sources | Actual targets |
| --- | ---: | ---: | ---: | --- |
| Moving \(0i\) | \(-1/2\) | \(1/2\) at \(i\) | \(3/2\) | \(7/2\) at \(t_{\sigma k_i}\), \(-1/2\) at \(t_{-\sigma k_i}\) |
| Reverse \(j0\) | \(1/2\) | \(-1/2\) at \(j\) | \(3/2\) | both \(3/2\) |

Thus the moving support at threshold \(7/2\) is just \(Rt_{\sigma k_i}\); at \(3/2\) it is the middle \(M_i=Rt_{\sigma k_i}\oplus\langle z_k:1\le k\le3,\ k\ne i\rangle\); and at \(1/2\) it is \(Rt_{\sigma k_i}\oplus\langle z_1,z_2,z_3\rangle\). All lie in \(P=\{z_0^\vee=0\}\). The reverse support at threshold \(1/2\) is \(H_j=\{z_j^\vee=0\}\); at \(3/2\) it omits both \(z_0\) and \(z_j\). The theorem below concerns \(H_j\), the rank-five reverse cut. The smaller reverse cut already lies in \(P\).

Let \(R\) be any commutative \(\mathcal O\)-algebra, \(E_R=R^6\) in these same physical coordinates, \(a=2+\sqrt5\), and \(b=2-\sqrt5\). The CP-356 quotient is \(\pi:E_R\to E_R/R\ell\), \(\ell=(1,1,1,1,-a,-b)\). The units \(a,b\) satisfy \(a+b=4\), \(ab=-1\); in particular the additive sum fold factors through \(\pi\). In the formulas below a coordinate name used as a functional denotes its coefficient in a vector.

## 2. Mixed intersections and split defect for the original relation

Projection \(\pi\) identifies the quotient with \(P\) by subtracting \(z_0\ell\); also \(\pi|_{H_j}\) is an isomorphism by subtracting \(z_j\ell\). In particular each reverse cut independently projects in full rank, not as a codimension-one mark.

Take a supported coordinate submodule \(S\subset P\), as for every proper moving upper cut and any intersection of such cuts. The selected Walsh graph on the four \(z\)-vertices imposes \(z_u=z_v\) on its edges; denote the equality submodule \(W_G\). Equality holds on \(\ell\), so \(\pi^{-1}\pi(W_G)=W_G\). Hence the intersection of the three separately projected marks is \(\pi(S\cap W_G)\), and comparison with the actual threefold intersection is exactly
\[
  \frac{\pi(S)\cap\pi(H_j)\cap \pi(W_G)}
       {\pi(S\cap H_j\cap W_G)}
   \ \cong\ \frac{S\cap W_G}{(S\cap W_G)\cap\ker(z_j)}
   \ \cong\ z_j(S\cap W_G).
\]
Every connected component of \(G\) has one common coordinate, forced to zero if any of its vertices lie outside the support of \(S\), including vertex \(0\). The surviving component-indicator vectors and supported target letters are an explicit free basis of \(S\cap W_G\). If the component of \(j\) is anchored at a forced zero, the defect is zero. Otherwise its indicator maps to \(1\) under \(z_j\), giving an explicit split rank-one defect \(R\). This exact basis calculation also proves the same result after every change of coefficients, including nilpotents. No choice of a residue representative or permutation of physical slots is needed.

There is an equivalent dual certificate with no denominator. Write a zero-anchor equation as the corresponding coordinate row and each equality edge as the difference of its two coordinate rows. If \(j\) is anchored, concatenate the differences along a path to an anchor and add the anchor row; this expresses \(z_j^\vee\) in the existing row span over \(\mathbb Z\). If its component is unanchored, its indicator vector annihilates all the existing rows and pairs to \(1\) with \(z_j^\vee\). This witnesses the split new condition in every coefficient ring.

For a fixed actual moving cut and a fixed reverse index, let all \(2^6\) selected Walsh graphs range independently. The following counts are exact:

| Moving threshold | Reverse index | Graphs with zero defect | Graphs with split rank-one defect |
| --- | --- | ---: | ---: |
| \(7/2\) | any \(j\) | 64 | 0 |
| \(3/2\) | \(j=i\) | 64 | 0 |
| \(3/2\) | \(j\ne i\) | 54 | 10 |
| \(1/2\) | any \(j\) | 48 | 16 |

For each allowed unanchored component \(U\) of \(j\), choose a connected graph on \(U\), no edges from \(U\) to its complement, and arbitrary edges on its complement. For \(|U|=1,2,3\) the connected counts are \(1,1,4\). A foreign middle therefore gives \(8+2=10\) defects; the lower moving cut gives \(8+2+2+4=16\). For instance, adding \(W_{0j}\) anchors \(j\) and repairs the **specified** threefold comparison. It does not repair the unqualified pair \(M_i,H_j\); that comparison is the same theorem with the empty graph.

If a different split line has first source coordinate \(1\), reverse coordinate \(r\in R\), and still lies in \(W_G\), the same proof replaces the possible nonzero defect \(R\) by the ideal \(rR\). In fact \(H_j\) has projected equation \(z_j^\vee\in rR\) in \(P\), so the exact defect is \(rR\cap z_j^\vee(S\cap W_G)\). This ideal need not split or be free. The CP-356 classification is stronger precisely because \(r=1\) for each of its actual reverse indices.

## 3. What residues alone cannot certify

For a split line quotient with generator \(v\) whose \(z_0\) entry is a unit, let \(d_{uv}=z_u-z_v\) for an edge. Then
\[
    \pi(W_{uv})=\{\bar x\in P : d_{uv}(\bar x)\in d_{uv}(v)R\},
    \qquad
    P/\pi(W_{uv})\cong R/d_{uv}(v)R.
\]
Indeed possible preimages are \(\bar x+\lambda v\). The edge functional on \(P\) is surjective, so it admits a basis with one free coordinate in that direction; the image is then \(R^4\oplus d_{uv}(v)R\) inside \(R^4\oplus R\). In particular a rank-four image in every residue field of the *recomputed quotient* only implies that \(d_{uv}(v)\) is nilpotent. It implies \(d_{uv}(v)=0\) for reduced \(R\). If instead the actual edge image is locally free of rank four, then the displayed decomposition implies that \(d_{uv}(v)R\) is locally projective of rank zero, hence zero even over a nonreduced ring. In that case the image is in fact split in \(P\). These are different hypotheses.

For \(R=\mathcal O/4\), take the tilt \(v=\ell+2(z_0-z_1)\), with physical source entries \((3,-1,1,1)\). It still lies in the sum-fold kernel. All six entries remain units, so all proper literal coordinate-subset inclusions are split: pivot on any omitted coordinate. The tilted generator agrees with \(\ell\) modulo 2. Nevertheless its exact inverse-image Walsh edges modulo 4 are only \(01\) and \(23\); all four others have \(d_{uv}(v)R=(2)\). Their cokernels are \(R/(2)\), not free rank one, and their images contain the extra summand \(2R\). In particular taking a resulting image module and then reducing need not agree with recomputing the image after reduction.

A genuinely mixed example is the actual moving middle \(M_1=\langle z_2,z_3,t_{\rm high}\rangle\) with \(W_{02}\). In the \(P\) representative space, the tilted projected intersection is
\[
   \pi(M_1)\cap\pi(W_{02})
    \cong 2R z_2\ \oplus\ Rz_3\ \oplus\ Rt_{\rm high};
\]
the image of their actual intersection is just \(Rz_3\oplus Rt_{\rm high}\). Adding reverse \(H_2\) changes neither of these two compared modules, since its image fills the quotient and its true equation already holds on \(M_1\cap W_{02}\). The defect \(2R\) vanishes when the entire diagram is recomputed modulo 2, despite retaining the hidden arithmetic defect at depth two. This positive-depth control does not claim that the tilted quotient over the original characteristic-zero order has all the same literal primitivity.

## 4. Absolute rank-five obstruction with a foreign middle

For distinct \(i,j\in\{1,2,3\}\), the actual moving middle \(M_i\) is spanned by the two \(z\)-vertices other than \(z_0,z_i\) and the bias-selected high target. It contains \(z_j\); hence \(H_j\cap M_i\) has rank two whereas \(M_i\) has rank three. Work over any nonzero residue field in any supposed honest rank-five realization preserving the individual ranks: the five-dimensional image of \(H_j\) is the entire quotient and \(\pi(M_i)\) has rank three, so the intersection of images has rank three. That cannot be the image of the rank-two actual intersection. This argument does not depend on the CP-356 generator, the target bias, or arithmetic units. If a replacement works only by letting \(H_j\) lose rank somewhere, it is not an honest primitive-rank realization of both cuts. Adding more marks cannot repair an already required failed intersection.

## Reproduction

Run [the companion exact checker](../../computations/check_active_total_fold_reverse_cuts.py) with Python 3. It reconstructs the moving and reverse grades from their CP-356 bit and residual formulas, checks the complete marked graph counts and concrete dual certificates, tests the six-slot factorization over the actual quadratic coefficient reductions, and verifies the nonreduced hidden defect and the foreign-middle rank contradiction. These finite controls supplement the ring-independent proof.
