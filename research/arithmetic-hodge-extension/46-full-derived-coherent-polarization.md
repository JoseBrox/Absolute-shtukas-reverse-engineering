# AHE63 — Full derived coherent Hodge tensors and sharp invariant polarization

CP-H15 / H-013 / F0.7b / T-005 interface. Inputs AHE45/54/60–61 and CP093-N1–3 on their actual domains; Main CP-093 9603129d23deab9d32995ed745fe58d7094222dd. We compute the full derived tensor of the actual nonflat coherent Hodge family, not just the derived specialization of its ordinary tensor. We also obtain its exact permutation-invariant polarization scalar in the graded derived **homotopy category**, a stricter arithmetic test than the ordinary tensor result. We do not claim a homotopy-coherent symmetric-group fixed-point lift at that optimal scalar. No original higher supported marks or external comparison axiom assumed.

## 1. The actual full derived tensor over the conductor-pair family

At a multiplicative place let A be its DVR, pi a uniformizer, p the residue characteristic, \(S_0=A[T]\), \(J=(\pi,T)\), and \(k_0=S_0/(\pi,T)\). Use the actual AHE45 coherent family \(\mathcal E=Jw\oplus S_0 f\), with a genuine primitive splitting f of U's quotient. Grade T by one, pi by zero, and retain the actual W,B line factors. This integer grading specializes to the chosen grade j on an order-m root chart. Homological degrees in this note are nonnegative.

The two-term free resolution P of J has generators x,y in degree zero of grades 0,1, augmenting to pi,T, and a relation generator v of grade one in degree one, with \(dv=T x-\pi y\). For \(J^a\), a>=1, use AHE45's free resolution P_a with \(E_l\), \(0\le l\le a\), augmenting to \(\pi^{a-l}T^l\), and \(F_l\), \(0\le l<a\), with \(dF_l=T E_l-\pi E_{l+1}\). Their grades are l and l+1. All tensor products in the following derived statements use the actual ring S_0, not a split generic character ring.

There is an elementary split multiplication decomposition
\[
 J^a\otimes^{\mathbf L}_{S_0} J
 \simeq J^{a+1}\oplus\bigoplus_{l=1}^a k_0(l)
 \quad\text{in homological degree zero}.                 \tag{63.1}
\]
Indeed the derived product is concentrated in degree zero: tensor P with J^a, where its differential is injective by torsion-freeness. In the ordinary tensor presentation the two generators of total T-index l (1<=l<=a) are \(E_l\otimes x,E_{l-1}\otimes y\). Their difference is killed by T and by pi, by the two actual adjacent relations. Keeping one nested representative per total index gives exactly the adjacent presentation of \(J^{a+1}\); replacing every other generator by that representative plus its difference makes all the relations precisely those of \(J^{a+1}\) and the two annihilations. Thus no extra relation or hidden extension is omitted. Multiplication is the projection onto \(J^{a+1}\). Here \(k_0(l)\) denotes the residue module with generator grade l.

Since \(k_0\otimes^{\mathbf L}J\) is represented by P reduced modulo (pi,T), it splits as \(k_0(0)\oplus k_0(1)\oplus k_0(1)[1]\); [1] shifts to homological degree one. Inductively we get a noncanonical, grading-preserving derived direct sum
\[
 D_i=J^{\otimes^{\mathbf L}i}\simeq
       J^i\oplus\bigoplus_{q,l} k_0(l)[q]^{t_{i,q,l}},\qquad i\ge1.  \tag{63.2}
\]
Define the polynomial \(T_i(x,u)=\sum t_{i,q,l}x^q u^l\). Its exact recurrence is
\[
 T_1=0,\qquad
 T_{i+1}=\sum_{l=1}^{i}u^l+(1+u+xu)T_i.                 \tag{63.3}
\]
Take \(T_0=0,D_0=S_0\). The induction uses (63.1) and the actual reduced resolution P, so (63.2) is a derived splitting, not just a list of homology lengths. At u=1 its torsion polynomial is \(\sum_{a=1}^{i-1}a(2+x)^{i-1-a}\). In particular H0 has \(2^i-i-1\) residue summands as in AHE61; positive homology starts in degree one at i=3 and occurs through i-2.

There is a canonical multiplication \(m_i:D_i\to J^i\). Under (63.2) it is the first projection: the construction lifts ordinary multiplication and every map \(k_0[q]\to J^i\) in the derived category is zero for q>0 by the ordinary t-structure, and for q=0 by torsion-freeness. Thus its derived fiber is the direct sum of the residue summands and is killed by both pi and T **as morphisms in the derived category**, not merely on homology. We shall use this stronger assertion for equivariance. The splitting itself is not equivariant and no averaging over a wild group has been used.

An explicit resolution map for \(m_i\) is useful: on a word \(w_D\) of x,y (D the y positions), send it to \(E_{|D|}\). On an edge \(v_{D,a}\) with one relation factor v at position \(a\notin D\), send it to \(F_{|D|}\); on higher relation degrees send it to zero. This is a chain map: for one relation use the two displayed differentials, for two use cancellation of the two opposite signed terms, and in higher degrees the image of the differential is already zero. It commutes with the usual Koszul permutations (the relation degree one has just one odd factor), and gives the actual augmentation map to \(J^i\). An ordered nested section of this chain map uses one word per total index and the corresponding edge of that chain. This gives another explicit (not symmetric) derived section.

## 2. Full derived root specialization and its genuine coarse comparison

Let \(R_m=A[z]/(z^m-\pi)\), \(0<j<m\), and specialize \(T=z^j\) in the actual chart. By AHE45 \(J^i\) has specialized H0 the free image of grade ij and \(i\) torsion blocks of length j, grades \(lj,\ 0\le l<i\), with no higher homology. Each \(k_0(l)[q]\) in (63.2) specializes by the Koszul complex on \((z^m,z^j)\) to length-j torsion in homological degrees q and q+1, both of grade lj. The equality of grades is the one in AHE61: the surviving relation for pi differs from its grade-j relation by multiplication with \(z^{m-j}\), of total grade zero modulo m. Thus per W-subset of i sites the torsion-count polynomial, recording grades as powers of u before multiplication by j modulo m, is
\[
 \sum_{l=0}^{i-1}u^l+(1+x)T_i(x,u).
 \tag{63.4}
\]
The entire full derived tensor of \(\mathcal E\) has the sum with multiplicities \(\binom ki\), together with its \(2^k\) free monomial images. These are counts of the genuine derived tensor followed by specialization. They differ in higher degrees from AHE61, which specialized the ordinary tensor.

There is an independent exact equality of count polynomials
\[
 \sum_{l=0}^{i-1}u^l+(1+x)T_i(x,u)=
 \sum_{t=1}^i \binom it u^{i-t}(1+xu)^{t-1}.            \tag{63.5}
\]
The right side comes from first specializing each J factor: its H0 is one free grade-j line and one torsion length-j grade-zero line, by the actual adjacent presentation. Choose t torsion factors and resolve t-1; their differentials vanish after tensoring with the remaining length-j factor. The grades of the additional relation choices are j. Derived base change commutes with the full derived tensor; (63.5) also follows directly by induction in (63.3). This is precisely CP093-N3's equal-jump derived convolution on this object, verified independently in the checker, not an ordinary-tensor/derived-tensor identification.

Grade zero of a length-j block at grade lj has A-length one iff \((-lj\bmod m)<j\). Consequently all the paired \(k_0[q]\) contributions cancel grade by grade in the alternating determinant. The remaining i blocks of AHE45 contribute precisely \(\lceil ij/m\rceil\) on invariants, the index of the actual free coarse image; their root length is ij. Thus the **full** derived specialization determinant is weight-independent in the actual generic tensor Hodge metric, but its positive Tor has not vanished. The explicit multiplicities retain it. CP093-N1's natural coarsening maps are available for this perfect graded derived tensor with their own exact general scalar bounds, not replaced by this signed cancellation.

## 3. Sharp invariant scalar in the derived homotopy category

Consider the actual symmetric multiplication
\[
 \mu_D:\mathcal E^{\otimes^{\mathbf L}k}\longrightarrow
                   \operatorname{Sym}^k(\mathcal E)
\]
to the *ordinary* symmetric coherent module. This is the actual multiplication induced by the above augmentations and by the W-subset decomposition. We do not assert that the target is the derived symmetric power in any model of that functor. Seek a degree-zero graded derived morphism \(P_\alpha\) back to the full derived tensor such that \(\mu_D P_\alpha=\alpha\,\mathrm{id}\) and \(P_\alpha\) is invariant under every permutation of the k sites **as an equality of morphisms in the derived category**, with \(\alpha\in A\setminus\{0\}\). The group action is the actual Koszul tensor symmetry. This is a specified comparison class, not an assertion of a homotopy-coherent equivariant lift. Over the generic field symmetry forces \(\alpha\) times canonical polarization. Thus the resulting rational return has true Hermitian operator norm one after dividing by alpha.

Write \(b_i=v_\pi\binom ki\). The exact local answer on the full derived tensor of the coherent family is
\[
 \boxed{
 v_\pi(\alpha)_{\min}=
     \max_{0\le i\le k}\left(b_i+\mathbf1_{i\ge p}\right).}
                                                               \tag{63.6}
\]
In particular the extra uniformizer can be genuinely forced by the relation layer, not only by the ordinary word invariants of AHE61.

**Necessity.** Restrict to the \(J^i W^i B^{k-i}\) summand of the target and project onto one of the \(\binom ki\) W-subset summands of the source. By permutation invariance its return \(L_i:J^i\to D_i\) is invariant under the internal \(S_i\); symmetry among the W-subsets forces \(m_i L_i=\lambda_i\,\mathrm{id}\), \(\lambda_i=\alpha/\binom ki\). This equality follows first generically; its actual composition is a map between ordinary modules \(J^i\), hence determined by the generic map (the module is torsion-free). Applying it to \(T^i\) shows \(\lambda_i\in A\). There is no division by a nonunit in the construction of the necessary condition.

If \(i\ge p\) and lambda_i is a unit, derive the coefficient reduction of this map to \(k_0\). The free resolutions P_i and \(P^{\otimes i}\) have zero differentials after this reduction. Thus the induced maps on their actual homology must still be permutation-invariant, and the degree-one map must compose with \(m_i\) to lambda_i times the identity on the F_l basis. The edge orbit with l y-generators, one relation generator and the other x-generators has size \(\binom il(i-l)\), and all its elements map to \(F_l\) with coefficient one. This is an ordinary permutation orbit, without signs because there is exactly one odd factor. An invariant vector on it is constant, so its image is divisible by that orbit size. With \(l=i-p\) this size is zero in characteristic p. No invariant vector in the other edge orbits contributes to \(F_l\). This contradicts the required nonzero lambda_i component. Hence \(v_\pi(\lambda_i)\ge1\). This uses the **derived** residue relation layer: the ordinary H0 word-orbit test would miss the obstruction when all binomial coefficients of row i are units.

**Sufficiency.** If \(\lambda_i\in\pi A\), take lambda_i times an ordered derived section of \(m_i\). For each permutation its difference from its translate lies in the fiber of \(m_i\), which is killed by pi as a morphism by (63.2). Hence all differences vanish in the derived category. If \(i<p\), \(i!\) is a unit, and average the ordered section over the actual permutations, multiplying by lambda_i. Both constructions are homogeneous of degree zero and compose to lambda_i id. Insert the same internal lift at all W-subsets, with the actual W,B line factors. Their sum gives the required invariant morphism with composition alpha id. This proves sharpness.

For comparison, AHE61's ordinary invariant family scalar is \(\max_i(b_i+e_i)\), with \(e_i=1\) when some \(\binom il\) is divisible by p. In the present derived theorem \(e_i\) is replaced by \(\mathbf1_{i\ge p}\). In a fixed chart with \(p=2,\ v_\pi(2)=1\) and degree six, the free canonical scalar exponent is 2 (row 6's binomial 20), the ordinary invariant exponent is 2, and the derived invariant exponent is 3: its degree-three block has internal vertex coefficients 1,3,3,1 all odd, but an even edge orbit. This is an actual multiplicative-prime test, for example on the rational deficient H09 curve. It is not a new curve-specific period computation.

**Strict chain comparison in these specified resolutions.** If one requires a strictly permutation-invariant chain map of P_i into \(P^{\otimes i}\) on each W-subset, with the composition with the explicit resolution map \(m_i\) exactly alpha times the identity as a chain map, the exact clearing is the maximum of
\[
 v_\pi\left(\binom ki\binom il\right)\quad(0\le l\le i\le k),
 \qquad
 v_\pi\left(\binom ki\binom il(i-l)\right)\quad(0\le l<i\le k). \tag{63.7}
\]
Indeed all coefficients in these free chain modules lie in the domain S_0. Invariance makes vertex/edge coefficients constant on their respective orbits, and exact composition forces the orbit sums with no division allowed unless the scalar is divisible. Conversely send E_l to the corresponding vertex average, and F_l to the edge average with these denominators cleared. The differential commutes since every lower vertex has i-l incident edges and every upper vertex l+1, and \(\binom il(i-l)=\binom i{l+1}(l+1)\). These maps have the exact composition. This is a statement about the specified strict chain resolutions, not an optimal scalar theorem in an arbitrary homotopy-coherent equivariant category. For \(p=2,v_\pi(2)=1,k=7\), the derived scalar exponent is one but (63.7) is two. Thus it is important to state the equivariance convention.

## 4. Global ideal-valued, true-metric construction with derived coarse descent

On the global actual Hodge pair with one genuine primitive splitting, put \(\mathcal J=(I,T)\subset O_K[T]\). The local projective resolutions used above have global forms using the invertible ideal powers \(I^{i-l}\) for the generators E_l and F_l, and the inclusions of successive ideal powers in the adjacent relations. Choose the ordered nested word/edge section globally in these line identifications (tensor product of the copies of I is their ideal product). Its local chain relation check proves a global ordered section. The graded perfect complexes and their mapping modules are defined over \(O_K[T]\); Hom groups in any fixed degree localize, as can be checked on the actual finite projective complexes.

Let the clearing ideal \(\mathfrak C_D\subset O_K\) have exponent (63.6) at the actual bad places, and \(v_v(B_k)\), \(B_k=\operatorname{lcm}_i\binom ki\), at the good ones. There is a genuine global ideal-valued return
\[
 \mathfrak C_D\otimes\operatorname{Sym}^k\mathcal E
       \longrightarrow \mathcal E^{\otimes^{\mathbf L}k}
\]
in the stated permutation-invariant derived homotopy category, with composition the natural inclusion on the target. To see the global compatibility, on each W-subset first apply the global ordered section using the integral map \(\alpha\mapsto\alpha/\binom ki\) from \(\mathfrak C_D\). The fiber of \(m_i\) is supported on the finite closed locus (I,T), and is killed by that ideal as a morphism: this is local by (63.2), and the global Hom groups of perfect complexes localize. At primes where this scalar map is divisible by the local uniformizer, the resulting section already has zero permutation defect. At the other bad primes i! is invertible by (63.6), and the local average differs from the ordered section by a morphism to the fiber. The Hom module of such corrections is finite, supported on (I,T) and killed by it. Its summands at distinct primes split by CRT, so these actual local corrections glue into one global correction (use the homogeneous grade-zero part of the Hom modules). Away from this support the ordered and invariant lift have the same generic multiplication component and no fiber discrepancy. This proves the claimed global morphism without assuming independently optimal local rational maps glue or that \(\mathfrak C_D\) is principal. The same argument applies after twisting by the actual W,B line factors.

At infinity the generic return is exactly canonical polarization, an isometry for the **true** positive tensor/symmetric Hodge metrics. Its ideal-valued scalar clearing has the exact normalized logarithmic budget
\[
 \log B_k+
 {1\over[K:\mathbf Q]}\sum_{\substack{v\ {\rm bad}\\
       \max_i(b_{i,v}+\mathbf1_{i\ge p_v})>v_v(B_k)}}\log Nv .
 \tag{63.8}
\]
The extra term is at most \(\bar n\), uniformly in k. If a single global scalar rather than an ideal-valued comparison is required, use a fixed integral representative of the inverse ideal class and choose a generator; the extra log norm cost is bounded at fixed K, not uniform over varying fields. No class-group shortcut is used.

Derive this actual map to every root chart \(T=z^j\) and retain all the Tor of (63.4). The composition and permutation equations remain true as derived morphisms. If the desired return is to the tensor of the coarse derived factors rather than to the coarse of the native tensor, apply CP093-N1–2's natural ideal-valued inverse with its own local budget \(k-\lceil k/m_v\rceil\) on a root chart of order \(m_v\). The resulting composition with the actual coarse-to-native map and multiplication is the product of the two ideal inclusions. This is one compatible global true-metric comparison, with generic polarization still of norm one and the extra scalar ideal fully charged. We do not assert its sharpness for every individual root specialization or every original marked derived diagram. In particular neither an ordinary specialization nor a determinant cancellation is a replacement for the full derived object.

Exact diagnostics compare (63.3–5) as bigraded integer polynomials and in their genuine invariant grades through i=24, verify the vertex and edge orbit obstructions and exact valuation formulas at 6 residue primes through k=64, and distinguish the ordinary/derived/strict costs. The all-degree proofs are the actual adjacent presentations, derived decompositions and equivariance arguments above; no finite computation is taken as proof of derived symmetry or full syntomic realization. No canonical fractional weight or uniform independent lower size follows. The original higher supported Frobenius/source maps, absolute transgression, W paths and two marks are not identified with the pure coherent Hodge comparison.
