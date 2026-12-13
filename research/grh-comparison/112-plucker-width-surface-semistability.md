# CP084-S — Exact Plücker-width criterion and full-spark improvement for arithmetic-surface modifications

BN-01/F0.5c, D-005. This is new generic-fiber semistability mathematics refining the separated-character theorem of IR42 and Support S03.1, not a proof of independent uniform arithmetic positivity. Sources: [IR42](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/44-two-modifications.md), [IR44](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/328e472550620b4750ca10b53ce7845e4556503f/research/independent/46-number-fields.md), [CP-S03](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/8967e6f0b6a98127edb47d05a755b91979e27466/checkpoints/CP-S03-independent-IR76-audit-and-strengthening.md). Retain the actual integral image and Hermitian metric hypotheses of those arithmetic results.

## 1. Setup and exact criterion in a narrow character interval

Let k be algebraically closed of characteristic zero, C a smooth projective curve with a finite Galois map to P^1_T containing the intermediate cover P^1_t, T=t^N. In the trivial rank-d bundle E0 on C use rational frame X_i=t^(N theta_i)e_i, theta_i rational, N theta_i integral. The diagonal semilinear Galois action fixing X_i is regular on E0. Let J_j be Galois-invariant effective Cartier divisors over points away from 0 and infinity, pairwise disjoint on the generic curve. Their normalized degrees are a_j=deg(J_j)/deg(C/P^1_T)>0. Make elementary transformations by constant matrices A_j of rank r_j in the X_i frame to rank-r_j quotients on J_j. Let E be the resulting bundle and tau=sum_j a_j r_j. All degrees in this note are divided by deg(C/P^1_T).

For a rank-r subspace U of k^d let

$$
w_\theta(U)=
\max_{I:\ p_I(U)\ne0}\ \sum_{i\in I}\theta_i
-\min_{I:\ p_I(U)\ne0}\ \sum_{i\in I}\theta_i,
$$

where I runs over r-element coordinate subsets and p_I are the Plücker coordinates. Let

$$
W_r=\max_{|I|=r}\sum_{i\in I}\theta_i
-\min_{|I|=r}\sum_{i\in I}\theta_i.
$$

**Theorem.** Suppose for every 1<=r<d that

$$
1-W_r\ \ge\ r\tau/d. \tag{S1}
$$

Then E is geometrically semistable if and only if for every nonzero proper constant subspace U of k^d,

$$
\boxed{w_\theta(U)+\sum_j a_j\operatorname{rank}(A_j|_U)
\ \ge\ \tau\dim U/d.} \tag{S2}
$$

In particular, (S1) holds if tau<=1 and all theta_i lie in an interval of length <=1/d: W_r is at most min(r,d-r) times the interval length. The interval is for the actual rational representatives in the displayed frame, not arbitrary independently reduced residues modulo Z. Changing these representatives individually requires changing the actual quotient rows. A common shift of all theta_i has no effect.

### Proof of the exact degree formula

Let V be any Galois-invariant saturated rank-r subbundle of E0. Its rational subspace in the X_i frame descends to k(T)^d by linear Galois descent. Choose its Plücker coordinates p_I(T) in k[T], not all zero, with collective gcd one. Shift all theta_i together if necessary to make them nonnegative. On P^1_t the saturated subbundle V_t has Plücker vector

$$
(t^{N\theta_I}p_I(t^N))_I,\qquad \theta_I=\sum_{i\in I}\theta_i.
$$

Its only possible common finite root is t=0, since the p_I have gcd one. Removing the common t-power and homogenizing, the degree of the resulting morphism to the Plücker projective space is

$$
N\left[
\max_{p_I\ne0}(\theta_I+\deg p_I)
-\min_{p_I\ne0}(\theta_I+\operatorname{ord}_0 p_I)
\right].
$$

Indeed the two indicated extrema determine exactly the maximum polynomial degree after the common factor is removed, with no common zero at infinity. The determinant of the saturated subbundle is the pullback of the tautological line under this morphism: over each local DVR a saturated subbundle of a free bundle is a direct summand, so its exterior line is primitive. The pullback of V_t to C remains saturated by flatness and local freeness of its quotient, and is V. Its normalized degree is consequently the negative of the bracket above.

If some p_I is nonconstant, the bracket is >=1-W_r, since some p_I has degree at least one and some has order zero. The degree of E intersect V cannot exceed that of V. By (S1) this intersection cannot destabilize E. If all p_I are constant, they determine a constant subspace U (the Plücker embedding is defined over k), and the bracket equals w_theta(U). Near every J_j the X_i form an invertible frame. V in that frame is the constant subbundle U, so the restriction of A_j has exact constant rank on the whole indicated Cartier thickening. The quotient V/(E intersect V) thus has normalized degree sum_j a_j rank(A_j|_U), with no omitted generic ramification or thickening multiplicities. This gives exactly (S2) for the normalized degree of E intersect V, whose rank is dim U.

If E is unstable, its maximal destabilizing Harder–Narasimhan subbundle is Galois invariant by uniqueness; its saturation in E0 is a V as above. Its intersection back with E is the original saturated subbundle. The preceding calculation excludes such a subbundle when (S2) holds. Conversely a constant U violating (S2) gives an actual destabilizing saturated subbundle of E by intersection with E0 as above. This proves both directions.

The constant-subspace test is finite in principle for algebraic rows: specify the nonzero Plücker coordinate pattern and the ranks of the restrictions A_j, of which there are finitely many possibilities. Each realized pattern defines a constructible locus in the Grassmannian (rank conditions on its ordinary affine charts). Its nonemptiness over the algebraic closure can be tested by polynomial elimination, with inverses added for the required nonvanishing minors. Within each pattern (S2) is a single explicit inequality. This is a geometric test, not an arithmetic complexity or field-height estimate.

## 2. A deletion lemma for Plücker widths

Order the characters theta_1<=...<=theta_d and let Delta=min_i(theta_{i+1}-theta_i). Suppose no nonzero vector of an r-dimensional U is supported on q or fewer coordinates, with 1<=q<=d-r. Equivalently deletion of any q coordinates leaves a projection of rank r. Then

$$
w_\theta(U)\ \ge\ q r\Delta. \tag{S3}
$$

More precisely, let i_1<...<i_r and j_1<...<j_r be the greedy earliest and latest coordinate bases of U (the selected coordinate linear forms are a basis of U^vee). Then j_k>=i_k+q. To prove this, the prefix before i_k has rank k-1. Delete the q consecutive coordinates beginning at i_k; the remaining projection still has rank r, so the suffix starting at i_k+q has rank >=r-k+1. If this suffix did not exist, deletion of all the remaining <=q coordinates would contradict full rank. The reverse greedy basis therefore satisfies the claimed inequality. Earliest and latest greedy bases minimize and maximize the sum of the ordered weights: the number of selected coordinates in every prefix is respectively its full rank or r minus the rank of the complementary suffix. Subtracting the sums proves (S3).

For arbitrary nonuniform ordered weights the same proof gives the exact identity

$$
w_\theta(U)=\sum_{i=1}^{d-1}(\theta_{i+1}-\theta_i)
\left(\operatorname{rk}(\pi_{\le i}U)
+\operatorname{rk}(\pi_{>i}U)-r\right). \tag{S4}
$$

It retains the local gaps rather than their minimum. These elementary statements hold over any field. They do not require a general-position assumption on U.

## 3. Full-spark rank-one modifications

Suppose now that all A_j are rank-one rows, with m rows in total, such that every square submatrix of their m-by-d matrix, up to size min(m,d), is nonsingular (the relevant total-nonsingularity hypothesis). Thus tau=sum_j a_j. For a constant U let S be the set of rows vanishing identically on U, and q=|S|. If q>=d, U=0. Otherwise r<=d-q, and if q>=1, U contains no vector supported on q or fewer coordinates: the q rows have independent columns on any support of size <=q. Therefore (S3) applies and (S2)'s left side is at least

$$
q r\Delta+\tau-\sum_{j\in S}a_j.
$$

For q=0 the quotient cost tau suffices. For q>=1 it suffices to impose, for every nonempty subset S with q<d,

$$
\Delta\ \ge\
\frac1q\left(\frac{\tau}{d}
-\frac{\tau-\sum_{j\in S}a_j}{d-q}\right)_+. \tag{S5}
$$

Together with (S1) this proves semistability. The use of d-q in (S5) is justified because r<=d-q and the remaining quotient cost is nonnegative.

**Equal weights.** If all a_j=a and m<d, (S5) follows from the simpler condition

$$
\boxed{\Delta\ge a/d=\tau/(md).} \tag{S6}
$$

Indeed q r Delta+(m-q)a >= m a r/d because r/d<=1. This improves the generic spacing requirement tau/d of the preceding S03.1 model by the factor m. For equally spaced characters this threshold is sharp in this model: the m rows restricted to any m+1 consecutive coordinates have a common kernel line, all of whose m+1 coordinates are nonzero by the minor hypothesis. Its width is exactly m Delta, and its quotient cost is zero. It destabilizes if m Delta<m a/d. Sufficiency still requires (S1); necessity of this example does not.

If m>=d and the weights are equal, no positive gap condition is necessary, subject to (S1): q<=d-r gives quotient cost >=(m-d+r)a>=m a r/d. This includes coincident characters. The latter case is not a proof that arbitrary actual marked rows are totally nonsingular. Nor does it grant free additional modifications on an arithmetic surface.

**Two actual rows of IR42.** For rows (1,...,1) and (lambda_1,...,lambda_d), the required minor condition is exactly all lambda_i nonzero and pairwise distinct. With their actual weights alpha,beta, d>=3, the sufficient gap becomes

$$
\Delta\ge
\max\left(\frac{\alpha+\beta}{2d},
\frac{\alpha+\beta}{d}-\frac{\min(\alpha,\beta)}{d-1},0\right). \tag{S7}
$$

With alpha=beta it is half the previous bound. For d=2, with actual representatives at distance q0<=1/2 and alpha+beta<=1, (S1) holds and the criterion is exact. If lambda_1!=lambda_2, semistability holds iff q0>=|alpha-beta|/2. If they coincide, it holds iff q0>=(alpha+beta)/2. To see exactness, the coordinate lines pay both rows, and every other constant line has width q0; the smallest possible quotient cost is min(alpha,beta) for distinct kernels and zero for coincident kernels. No generic choice of lambda is made.

## 4. Arithmetic application and limitations

For the **same actual** IR42 two modifications, with distinct nonzero lambda_i and (S1),(S7) (or the exact rank-two condition), the generic semistability step of IR42 can be replaced by this theorem, while its integral images, smooth pair-bundle metric construction, Bott–Chern cancellation, and intersection computations remain exactly as stated there. Hence the numerical inequality IR42.1 has the same right side on this expanded geometric domain, conditional only on the remaining original arithmetic-surface proof and its hypotheses. The analogous statement holds for IR44's actual metric hypotheses and number-field coefficients. This is not a new unconditional proof of either entire arithmetic argument.

For more modifications satisfying the new criterion, S03.2 applies only if the successive integral quotient maps are genuinely surjective and its smooth metric/secondary-term hypotheses are verified. Vertical intersections and normal/self-intersection terms cannot be ignored. In the counting construction of IR43/44, distinct rational labels do NOT imply distinct lambda_i: repeated rounded exponents/corrections can yield the same coefficient. Thus one cannot insert (S7) in that counting argument without proving actual distinctness (or verifying the exact rank-pattern condition (S2)). Nor can one add independent full-spark rows without paying their actual norm and intersection costs. The new result improves the generic semistability criterion and isolates these concrete arithmetic tasks; no improved universal height exponent, original CB100 cup or uniform positivity gate is claimed.

Reproducibility: computations/CP-084/check_plucker_width.js independently tests finite-field linear algebra, not the characteristic-zero surface proof. It enumerates 2,902 subspaces over F3 (dimensions up to five), 2,628 deletion cases, 77,438 subspace/row-family cases over F11 with totally nonsingular Cauchy rows, and six sharpness witness families. Exact modular arithmetic and exhaustive RREF enumeration. Recorded output in the same directory.
