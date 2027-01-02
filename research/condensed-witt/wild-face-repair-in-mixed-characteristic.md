# Integral prime annihilation and complete wild ambient face-repair lengths

**F0.7b; BOL-COND-001 / D-019. By [@artuskg](https://github.com/artuskg) (AI-assisted), submitted as [PR #104](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/104) under CC BY 4.0. Independently reviewed paper proof; editorial clarifications do not change the theorem.** Proof base `05d3e44b35dfb42a681aeedb5f06de04926a131a`. The earlier [all-face interpolation](all-face-interpolation-and-universal-witt-depths.md), [sharp face composition](sharp-face-composition-and-the-mixed-characteristic-repair.md), [tame composite repair](tame-composite-face-repair-and-algebra-closure.md), [wild support](wild-face-repair-support-and-first-detection.md) and [equal-characteristic wild lengths](wild-face-repair-in-equal-characteristic.md) have been independently checked and adopted on main (the latter in d1fc7a6d1051747fa092cb85dba895742c547c92). The last theorem identifies M/pM but does not exclude higher p-torsion in M or compute the actual mixed-characteristic ambient lengths. Here both gaps are closed for the supplied m-by-2 pairwise evaluation chart. The proof does not lift the characteristic-p polynomial division by assumption: it uses a characteristic-zero cyclotomic filtration and sharp integral rank bounds, with the independently obtained characteristic-p dimension as a matching lower bound.

## 1. Statements

For $m\ge 2$, retain exactly the two pairwise orders P (source of width 2m) and C (tensor target of widths m and 2), their actual additive joint order S=P+C, its codimension-one repair H, and M=H/S over R=Z[q,q^(-1)]. The row labels are x+my with 0<=x<m, y=0,1. Write B=q^m-1, b_i=prod_{d<=i} Phi_d(q), g_i=prod_{d|m,d<=i} Phi_d(q), and h_i=b_i B/g_i, with empty products one. The mixed directions (i,1), 1<=i<m, of H/C are exactly R/(g_i); the zero-second-index directions belong to C.

At any integer prime p write m=Lw, L=p^a (a>=0), p not dividing w. For e|w put r=eL, W=w/e and

    J_e={j>=1:p^j<W}.

**Theorem 1 (integral universal defect).** The p-primary summand M_(p) of the finite additive group M is killed by p, even at wild p. As an R-module it is

    M_(p) ≅ direct sum over e|w of
              (R/(p,Phi_e(q)^L))^(r |J_e|).                   (1)

In particular the integer annihilator of M is square-free, and the exact cardinality of its p-primary summand is

    p^(sum_{e|w} phi(e) e L^2 |J_e|).

The annihilator in R is the intersection of (p,Phi_e(q)^L) over all p,e with J_e nonempty; the empty intersection denotes R. This is an abstract module decomposition, not a simultaneous diagonalization in the named mixed row coordinates. The tame case L=1 was already proved in the tame composite paper.

**Theorem 2 (all actual ambient caps).** Let D be any DVR, of either mixed or equal characteristic, with residue characteristic p, uniformizer pi and normalized valuation v; use v(0)=infinity. Specialize q to any unit u. For t>=1 let H_t and S_t denote the actual D-linear ambient images in (D/pi^t)^(2m). If the residue of u has exact order e|w, put

    s=v(u^e-1),   h=v(p),
    beta_j=v(u^(e p^(a+j-1))-1),    j in J_e.

In equal characteristic h=infinity. Then H_t/S_t has exactly r copies of the cyclic factor of length

    min(h, L s, max(0,t-beta_j))                              (2)

for each j in J_e, omitting factors of length zero. As usual infinity in beta_j makes the last term zero. If the residue order does not divide w the quotient is zero. No finiteness of the residue field is required. This determines the entire length, not only the number of independent cyclic factors. It includes exact collision parameters: later blocks may become invisible even when earlier ones remain finite.

Example: for m=20 (40 labelled rows) at p=2, over Z_2[pi] with pi^2=2 and u=1+pi, h=2, s=1, L=4. The two charged blocks begin at beta_1=5, beta_2=7. Lengths at depths 5,6,8 are respectively 0,4,12, and the stable length is 16. This reproduces the independently reported ramified control in the contributor audit and determines all other depths. At m=12 with the same prime and ramification degree 5, u=1+pi, each of the four eventual factors has length 4, not the full ramification degree 5. At m=10 with u=i in Z_2[i], uniformizer i-1, the first block has beta_1=2 and two eventual factors of length 2, while the second block is invisible at every cap because u^4=1 exactly. The formula also recovers the earlier exact equal-characteristic result.

Neither theorem asserts that the additive S is an algebra at wild points with nonzero defect, or constructs the intrinsic overlap. The statements concern the actual additive joint order on the original labelled evaluation chart.

## 2. The separate characteristic-zero branch calculation

Recall the normalized integral projection from the source column k into the (i,1) quotient coordinate of H/C, as proved in the earlier papers. For l=k-i>0 it is

    F_ik=q^(im+l(l-1)/2) (b_k/b_i)(g_i/B) {m choose l}_q
             mod g_i,                                         (3)

for 0<l<=m only. The coordinates with k<=i or l>m are zero; for k=i use the separate zero term from the original difference in the predecessor proof, not the displayed fraction. The displayed entry for 0<l<=m is a Laurent polynomial after exact cancellation of factors. We work with this presentation, not with division of specialized cap values.

Fix e|w, and within this prime-to-p component fix d=e p^c, 0<=c<=a. Write f_c=Phi_d, O_c=Z_(p)[q,q^(-1)]/(f_c), and write z for the image of q. Every row i>=d contains f_c in g_i. We first compute the image of the full matrix (3) in the branch quotient sum of copies of O_c on i>=d. Work locally at each maximal ideal of O_c over p. Such maximal ideals exhaust its maximal spectrum because O_c is finite integral over Z_(p). We use units modulo that maximal ideal; valuations of the factors p below mean exact multiples of p times units, not a choice of a ramified uniformizer.

Only factors Phi_{e p^h} can have nonunit values there: reduce the cyclotomic polynomials modulo p using Phi_{s p^h} mod p = (Phi_s mod p)^(phi(p^h)) for s prime to p. The residue of z has order e. For h>c,

    Phi_{e p^h}(z) = p * unit in the local ring.                (4)

Indeed use the cyclotomic identity Phi_{e p^h}(X) = Phi_e(X^(p^h))/Phi_e(X^(p^(h-1))) for h>=1. At the primitive d-th root z, both numerator and denominator have simple zeros in characteristic zero (since h-1>=c); evaluate their polynomial quotient by differentiating. The ratio is p times a power of the unit z times Phi_e'(z^(p^h))/Phi_e'(z^(p^(h-1))). Both derivatives are units locally at p, by separability of X^e-1 modulo p. This verifies (4) without any unramifiedness claim for O_c itself.

Since i>=d, all f_h with h<=c are already included in b_i and g_i; the only nonunit factors in (b_k/b_i)(g_i/B) are therefore the higher h>c with counts given by their integer thresholds. On the primitive d-th root z, the q-binomial generating product is

    prod_{j=0}^{m-1}(1+z^j T)=(1-(-T)^d)^(m/d).

Thus (3) is zero unless d divides k-i. When d divides it, the Gaussian coefficient times its displayed q-power is an ordinary binomial coefficient times a unit. In particular partition the rows into residues u0=0,...,d-1, write i=d I+u0 and k=d K+u0, put P0=p^(a-c), N=m/d=P0 W, b=a-c, and A_I=floor(log_p I) for I>=1. All branches have the same row interval I=1,...,N-1, and columns K=0,...,2N-1. In this residue submatrix, for K>I, (3) is

    unit * p^(A_K-max(A_I,b)) binom(N,K-I),                    (5)

interpreted as an element of the local fraction field, with binomial zero if K-I>N. This count follows by subtracting the missing factors with c<h<=a from the factors d p^j in (i,k]. The formula has no extra lower factors because i>=d. Unit factors may depend on the entry, which will not affect the rank argument. Exact cancellations justify (5) even at a negative exponent; we will only use columns K>=P0 in the rank proof.

Define the charged row set

    I_ch = union over j in J_e of [P0(p^j-1), P0 p^j)          (6)

of integer indices I. Each original charged row has i in [r(p^j-1),r p^j), as in the earlier wild-support theorem. We claim the branch image is exactly the direct product of the row ideals (p) on the charged rows and the whole local ring on the other rows.

If I is charged, let C0=P0 p^j be its next threshold. For K<I+1 the entry is zero. If I<K<C0 then K-I<P0 and binom(N,K-I) is divisible by p: (1+T)^N reduces to a polynomial in T^P0 in characteristic p. In this case A_K=A_I>=b so the exponent in (5) is zero. If K>=C0 the exponent is at least one, which again yields divisibility. This proves containment of the entire source image in the claimed row ideal, with no cancellation assumption between rows.

To prove exactness choose one source column K=I+P0 for each row I. This is within the available columns. The binomial coefficient binom(N,P0) is a unit modulo p, since it is W modulo p. On the diagonal A_K-max(A_I,b) equals one for charged I and zero otherwise. Indeed threshold crossing above P0 occurs exactly for the intervals (6); there cannot be a crossing above N because N=P0 W and the next larger threshold differs from N by at least P0. No selected interval of length P0 crosses two higher thresholds. Divide the charged rows by p and reduce the selected matrix modulo the maximal ideal. We verify invertibility, not just the diagonal valuations.

* Uncharged rows versus uncharged pivot columns: below the diagonal (I'>I) the gap K-I' is either nonpositive or strictly less than P0. The original entry is zero or divisible by p. In the latter case K>=P0 ensures A_K-max(A_I',b)>=0. This submatrix is upper triangular with unit diagonal.
* Every charged pivot column is zero on every uncharged row after reduction: for an earlier uncharged row I'<I, its exponent in (5) is positive, since K>=C0 and I'<C0; for a later uncharged row use the same short-gap argument. Thus this entire off-diagonal rectangle is zero.
* Within a charged block, a lower row I'>I still below C0 has K>=C0 and short positive gap <P0 (or zero). The factor p from threshold crossing and the factor p from the short binomial gap leave a factor p even after division of that row by p. This charged-block submatrix is upper triangular with unit diagonal.
* For an earlier charged block, its threshold is at most C0/p; the exponent for K>=C0 is at least two, leaving a factor p after row division. For a later charged block, its first index is at least p C0-P0 >= C0+P0 because C0>=pP0 and p>=2. But K<=C0+P0-1, so the entry is zero. These statements concern the actual charged row after division.

Ordering uncharged rows and their pivots first, and charged blocks in order afterward, the divided matrix is therefore block triangular with invertible diagonal blocks. Its determinant is a unit in the local ring. Undo the row divisions: the source image contains the full stated product of row ideals. Combined with containment, this gives equality. Since the argument holds at every maximal ideal, equality holds over O_c itself.

There are P0 |J_e| charged rows in each of the d residue submatrices, so the branch cokernel is (O_c/(p))^(d P0 |J_e|) = (O_c/(p))^(r |J_e|). Its additive Z_(p)-length is exactly

    phi(e p^c) r |J_e|.                                       (7)

This argument includes c=a (P0=1) and the uncharged case J_e empty. It uses a block triangular rank computation after division by p, not the generally false assertion that the entire divided matrix remains triangular in the original row order.

## 3. Filtering the integral defect rather than splitting a wild collision

Let R_p=Z_(p)[q,q^(-1)] and let T be H/C localized at the integer prime p. Here M_(p) denotes the finite p-primary defect. Both T and M_(p) are finitely generated as Z_(p)-modules: B annihilates T, and B is monic with unit constant coefficient. The module M is additively finite, since the codimension-one repair coincides with S over Q[q,q^(-1)] and it is finitely generated over Z. We now bound its full p-length.

The factors F_e=prod_{c=0}^a Phi_{e p^c} for e|w have pairwise coprime reductions modulo p, since F_e mod p = Phi_e^L mod p. They are comaximal over Z_(p)[q] (the resultant of two monic polynomials with coprime reductions is a p-unit; equivalently lift the Bézout identity using its finite Sylvester matrix). Thus CRT of these *prime-to-p* components splits T and the R_p-linear source image. Inside one component e, retain the product f_0,...,f_a rather than separating them by CRT. Its target row i is

    R_p/(product of f_c with e p^c<=i).

Let T_e^c=(f_0 ... f_(c-1)) T_e, c=0,...,a+1. This is a decreasing finite filtration ending in zero. Multiplication by the prefix product identifies

    T_e^c / T_e^(c+1) ≅ sum_{i>=e p^c} R_p/(f_c).

For example a row whose factor product ends earlier is zero in T_e^c; in a surviving row exact polynomial cancellation of the prefix proves the displayed identification. This is valid over the integral base without comaximality of the f_c.

Let I_e denote the projection of the actual source image into T_e. The induced filtration on T_e/I_e has c-th quotient a quotient of T_e^c/T_e^(c+1). It kills the image of (f_0 ... f_(c-1)) I_e. Under the displayed identification those prefix-multiplied source columns give exactly the characteristic-zero branch matrix calculated in section 2. In particular there is a surjection from the branch cokernel to that filtration quotient. No assertion of the reverse direction or of independent lifts is required.

Add the upper bounds (7) on the lengths of the filtration subquotients:

    length_Z_(p) M_(p)
        <= sum_{e|w} sum_{c=0}^a phi(e p^c) r |J_e|
         = sum_{e|w} phi(e) L r |J_e|.                         (8)

By the now independently accepted equal-characteristic theorem, the dimension of M_(p)/p M_(p) over F_p equals the right hand side of (8) for wild p; it also does for tame p by the earlier tame theorem. For any finite Z_(p)-module its full length is at least that dimension, and their difference is exactly the length of p M_(p). Thus both bounds are equal and p M_(p)=0. This is the integral prime-annihilation conclusion, obtained by a sharp upper bound before invoking the reduced theorem. It is not an inference from a list of mod-p generators alone.

Now M_(p)=M_(p)/p M_(p) as R_p-modules, so its full structure is (1), exactly as previously proved after reduction. The direct sum over integer primes gives the stated finite cardinalities and annihilator.

## 4. Exact mixed-characteristic ambient cap lengths

The preceding proof gives the unreduced universal module. To compute actual caps we must also retain how the normalized H-frame maps into it; an abstract decomposition by itself would not suffice. Since p M_(p)=0, the quotient map from the formal H frame factors modulo p and can use the independently accepted block description in the equal-characteristic paper. For tame p the named-row ideals of the tame theorem give the same assertion directly.

Let D be a DVR with residue characteristic p, specialize q=u. Because all integer primes other than p are units in D, only M_(p) contributes; right exactness gives the ordinary formal base-changed quotient. As p annihilates it, it factors through D/pD (in characteristic p use D itself), so the entire block presentation in characteristic p can be transported by tensor product, even if that map is not flat. In the local prime-to-p residue component of order e|w, the equal-characteristic paper decomposes the reduced quotient by *groups of the original mixed H coordinates*: the first block i<rp, then r p^b<=i<r p^(b+1), b>=1, and a final incomplete block of zero quotient. Its proof gives precisely r copies of the localized O/(f^L) for each complete block. Here f is the unique irreducible residue factor at the chosen root; all other residue factors are units. The isomorphisms and block decomposition hold already over the local polynomial ring in characteristic p, hence after arbitrary base change of this finite presentation to D/pD. The quotient for block j becomes (D/(p,F(u)^L))^r, where F is any integral lift of f. The ideal is independent of the lift because p is also a generator. Since f is the single surviving factor of q^e-1 modulo p, all other factors of q^e-1 are units at the residue root. It follows that

    (p,F(u)^L)=(p,(u^e-1)^L)

in D (reduce modulo p and use the unit factor). Each formal cyclic length is min(v(p),L s), allowing infinity. This remains correct when F(u)=0 or u^e=1.

For each complete block, the *actual ambient* H scalar h_i in its original mixed rows has a common valuation beta_j, not merely a common reduction modulo p. Indeed the only cyclotomic factors that can specialize to nonunits are Phi_{e p^c}. In the first block all such factors of b_i with index <=r that occur also occur in g_i; the B/g_i factors supply all the others through r, and none above r occurs since i<rp. Thus v(h_i(u))=v(u^r-1) throughout the first block, including its early rows where g_i had smaller degree. In a later complete block r p^b<=i<r p^(b+1), the relevant factors of B/g_i are absent, and b_i contains exactly Phi_{e p^c} with c<=a+b. Their product has the same valuation as u^(e p^(a+b))-1. This holds also at exact zeros, since all other factors specialize to units.

The target Newton frame in the ambient D^2m is unimodular after every unit specialization, including collisions, as proved in the earlier papers. Its formal H-coordinate map to H_t has on a row of H scalar valuation beta the kernel ideal pi^max(0,t-beta) (for infinity use exponent zero). The zero-second-index rows lie in C. Consequently in a complete block the ambient cap kernel is the *same* ideal on all its normalized mixed coordinates. Its image in the formal quotient is exactly pi^max(0,t-beta_j) times the whole block quotient, because those row coordinates generate the block quotient. This remains true after the above reduction modulo p and arbitrary base change; no independent diagonal transformation on unequal cap kernels has been used. The quotient of each cyclic component by that ideal has length exactly (2). If a scalar vanishes, its whole normalized block is killed; if the residue order does not divide w the formal quotient is already zero. This proves all the stated actual mixed- and equal-characteristic lengths.

## Verification and limits

The new proof of integral annihilation uses valuations on characteristic-zero primitive roots, a full divided-block pivot selection, and a filtration bound with equality. The companion checker uses three independent numerical controls: integer binomial branch rank tests after the row divisions, actual integral Laurent normalized projection matrices testing their additive p-power quotient lengths, and direct ambient elimination over finite ramified DVR caps testing the entire sequence of relative p-uniformizer power quotient lengths. The Lean companion verifies elementary pivot and length arithmetic, not the polynomial or module theorem. The independent checks below do not change the scope: the supplied chart is not the intrinsic Witt overlap.

Actual replay: CPython 3.15.3, 22,993 exact controls: 395 divided branch pivot ranks, 1,113 charged-row containments and 15,800 selected pivot valuations (N=2,...,80, p=2,3,5,7,11); 4,940 literal integral Laurent projections (m=2,...,20); 273 actual integral quotient lengths modulo p,p^2,p^3 for primes p<=m; 444 actual ramified ambient cyclic-filtration comparisons (19 selected parameter sets m=3,...,24 including ramification degrees 1 through 5, nonidentity residue order two, ordinary and exact roots, caps t=2,4,5,6,8,10,12; the exact parameter list is in the checker); and 28 direct Gaussian-DVR partial collision comparisons at width 10, q=i, depths 1,...,7. The last test computes actual ambient index with its cap ideal in the integral [1,i] basis. Five scoped Lean 4.33.0 lemmas (commit d8b18978322de05a8f3dba51ef03cf5461676c17, Std only) were kernel checked: shortGap, sameBlockCross and lengthSqueeze use [propext, Classical.choice, Quot.sound]; laterBlockZero and capTruncation use [propext, Quot.sound]. No sorry axiom. These are the contributor’s finite exact tests and elementary arithmetic facts, not a kernel verification of the full polynomial and module theorem.


## Independent review and an immediate consequence

Independent review of the exact [submitted head](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/tree/c45b944b5baba0971c606c45ef9c636531819142): the branch proof uses the actual Laurent entries, not a simultaneous splitting of wild integral factors. The divided pivot is only block triangular; its allowed lower-left block can be nonzero. The prefix filtration gives an upper length bound by surjections, and the independently proved reduced length from #102 is the matching lower bound. On specialization the contributing block's actual ambient kernel is uniform on the original normalized rows. This uniformity, not the abstract module decomposition alone, justifies applying the cap cutoff at exact as well as approximate collisions.

Fresh independent branch checks used the actual cyclotomic-root reductions of the Newton evaluation entries in 164 branches, with 1,508 selected unit pivots after row division; the allowed lower-left rectangle was not set to zero. A separate direct ambient replay over the ramified DVR with residue field \(\mathbf F_4\), \(\pi^3=2\), checked 48 quotient-filtration dimensions across 16 caps of residue order three, including an exact root. At an exact collision the formal specialized quotient can remain nonzero although every actual ambient cap vanishes. The five Lean lemmas were inspected; this review did not recompile Lean or formalize the paper theorem.

For a fixed specialization, each contributing finite \(\beta_j\) first appears at \(t=\beta_j+1\) and its factor stabilizes at \(t=\beta_j+\min(h,Ls)\), with infinite \(\beta_j\) invisible at every cap. In particular a finite stabilization bound is the maximum of these thresholds over visible blocks (no threshold is needed when none are visible). The cap-stable length is \(r\min(h,Ls)\) times the number of visible blocks; it can be strictly smaller than the formal specialized length. This is a consequence for the actual additive labelled chart, not algebra closure or the intrinsic overlap.
