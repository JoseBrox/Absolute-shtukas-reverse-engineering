# AHE61 — Coherent tensor torsion, derived root specialization and exact equivariant polarization

CP-H14 / H-012 / F0.7b / T-004 interface. On AHE41/45/54 and CP086-G, actual pure Hodge metric, CP092-R at its fixed evaluated free-diagram scope. We extend AHE45's canonical coherent conductor-pair deformation to its **ordinary full tensor powers and their derived root specializations**, including their positive Tor, and compute the exact scalar cost of a permutation-invariant polarization through the whole coherent family. This is a genuine comparison with the full coherent specialization correction, not an identification with the original marked higher gauge or an arbitrary strong derived symmetric monoidal functor.

## 1. Tensor presentation and its actual torsion

Use the actual semistable pair U subset L, W,B,I and actual primitive splitting \(s_0:B\to U\). At a bad-place DVR A with uniformizer pi, write \(S_0=A[T]\), \(J=(\pi,T)\). The actual canonical family \(\mathcal E=U[T]+TL[T]\) is \(Jw\oplus S_0 f\) with f the actual primitive lift. Its ordinary symmetric powers are the AHE45 free presentations of \(J^i\) in each Hodge degree. The ordinary tensor power of J is different.

For i factors let \(w_D\) be the word with T-generator y at positions in \(D\subset[1,i]\) and pi-generator x elsewhere, with \(T x=\pi y\). These are formal generators of \(J^{\otimes i}\); the full relations are
\[
 T w_D=\pi w_{D\cup\{a\}},\qquad a\notin D .
\]
If D,D' have equal size l and differ by one swap, their union and intersection show respectively \(T w_D=T w_{D'}\) and \(\pi w_D=\pi w_{D'}\). Such swaps connect all subsets of that size. Choose nested representatives \(D_l\) of each size l. Changing the word basis to these representatives and the differences \(w_D-w_{D_l}\), the original relations are equivalent to the adjacent relations \(T w_{D_l}=\pi w_{D_{l+1}}\) and annihilation of all difference generators by pi and T. The equivalence follows from the preceding derivation in one direction, and substitution in each original adjacent relation in the other. The representative module is the actual \(J^i\) presentation of AHE45, with its multiplication to the ideal. Thus
\[
 \boxed{J^{\otimes i}\simeq J^i\oplus
 \bigoplus_{l=1}^{i-1}(S_0/(\pi,T))^{\binom il-1}.}       \tag{61.1}
\]
The splitting depends on the nested representatives, but the torsion kernel of multiplication is canonical. It is killed by (pi,T); its l-th part has grade \(l j\) under T of grade j (pi of grade zero). This proof includes i=0,1 with no torsion. For a global primitive splitting, the local data come from the actual global ideal \((I,T)\) and W,B lines. The ordered representative splitting also exists globally: map \(T^l I^{i-l}\) into the first l copies of T and the remaining i-l copies of the invertible ideal I, whose tensor power identifies with its ideal power. The adjacent relation check local on O_K proves this is well-defined, hence defines an actual global map of the coherent modules. There is no assertion of a canonical invariant splitting at all primes.

## 2. Derived specialization retains a positive Tor layer

At a genuine root chart \(R_m=A[z]/(z^m-\pi)\), specialize \(T=z^j,\ 0<j<m\), with its native grade. AHE45's length-one presentation of \(J^i\) specializes in degree zero to a free image of root exponent ij and i torsion factors \(R_m/(z^j)\) of grades l j for 0<=l<i. The torsion factors in (61.1) use the actual two-term Koszul relation pair (pi,T) on S_0. After derived specialization it is the Koszul complex on \((z^m,z^j)\), which by replacing the first generator by its difference with \(z^{m-j}\) times the second becomes the Koszul complex on (0,z^j). Its only homology is
\[
 H_0=R_m/(z^j),\qquad H_1=R_m/(z^j).
\]
The surviving degree-one Koszul direction has group grade zero relative to the original torsion block: the pi-generator has grade zero and \(z^{m-j}\) times the T-generator has that same grade modulo m. Thus H0 and H1 of each such block have the **same** grade l j.

Now take the ordinary tensor \(\mathcal E^{\otimes k}\) over S_0, with its actual decomposition by W subsets of the k sites. In \((\mathcal E^{\otimes k})\otimes^{\mathbf L}_{S_0}R_m\), the free image in H0 has rank \(2^k\), with root exponents ij of multiplicity \(\binom ki\). The H0 torsion and H1 consist of the following numbers of blocks of length j (before taking invariants):
\[
 H_0^{\rm tor}:3^k-2^k,\qquad
 H_1:3^k-2^k-k2^{k-1}.                               \tag{61.2}
\]
Indeed for each W subset of size i the counts are \(i+(2^i-i-1)=2^i-1\) and \(2^i-i-1\), respectively. Sum over the subsets. In particular H1 is nonzero for k>=2; it is not an ignorable flat base-change error. The difference of their total lengths is \(j k2^{k-1}\), exactly the free root image index in \(L^{\otimes k}\). After normalizing root valuations by m, the alternating determinant contribution cancels this index. At degree zero the H0/H1 blocks originating in (61.1)'s torsion have identical grades and hence cancel **degreewise**; the remaining i torsion blocks of AHE45 have invariant lengths summing to \(\lceil ij/m\rceil\), again precisely the coarse free index. This proves weight-independent full determinant for this derived specialization of the ordinary tensor, with the actual \(L^{\otimes k}\) Hermitian tensor metric at infinity. It extends AHE45's symmetric-degree cancellation and requires the positive Tor term; keeping only H0 would give an incorrect determinant.

These statements concern the derived specialization of the **ordinary** coherent tensor power. We do not identify it with the derived tensor power of \(\mathcal E\) before or after specialization. The latter can have additional higher Tor. All the displayed modules are locally perfect over S_0 by the adjacent presentations and Koszul resolutions, so the derived determinant calculation here is defined. Genuine grading invariants are exact; no split geometric character evaluation or division by m is used.

## 3. Exact scalar for a permutation-invariant return through the coherent family

Let \(\mu:\mathcal E^{\otimes k}\to\operatorname{Sym}^k\mathcal E\) be actual ordinary symmetric multiplication. Seek an S_0-linear map \(P_\alpha\) back to the tensor power, invariant under all permutations of the k factors, with \(\mu P_\alpha=\alpha\,\operatorname{id}\) for a nonzero original-base scalar \(\alpha\in A\). This is an actual admissible specified class; no claim about unrestricted nonsymmetric factor maps. Over the generic field permutation invariance forces \(\alpha J_{\rm pol}\), whose true metric norm is \(|\sigma\alpha|\) when interpreted on the actual free generic Hodge spaces.

Let p be the residue characteristic and write
\[
 b_i=v_\pi\binom ki,\qquad
 e_i=\begin{cases}1&\text{if some }\binom il\text{ is divisible by }p,\\0&\text{otherwise.}\end{cases}
\]
Then the exact least local original-base scalar exponent through the whole coherent family is
\[
 \boxed{v_\pi(\alpha)_{\min}=\max_{0\le i\le k}(b_i+e_i).}       \tag{61.3}
\]

Proof of necessity: for the degree-i target summand \(J^i w^i f^{k-i}\), project the proposed return onto any fixed W subset of i factors. Internal permutations of those factors preserve the projected map, and symmetry among the \(\binom ki\) subsets forces its composite with \(J^{\otimes i}\to J^i\) to be multiplication by \(\lambda_i=\alpha/\binom ki\). Other Hodge degrees cannot contribute to this target. This scalar must belong to A, since \(T^i\in J^i\). If it is a unit, reduce the map modulo (pi,T). The target monomials of \(J^i/(\pi,T)J^i\) have indices l=0,...,i, and the invariant internal tensor vectors are constant on the \(\binom il\)-word orbits. Multiplication on each orbit is therefore divisible by \(\binom il\). If some is zero in the residue field, the required unit multiple of its monomial cannot be in the image. Thus \(v_\pi(\lambda_i)\ge e_i\), proving necessity.

For sufficiency if \(\lambda_i\) is divisible by pi, use \(\lambda_i\) times the ordered representative splitting of (61.1). Its invariance defect is in the actual torsion kernel killed by pi, so vanishes. If \(\lambda_i\) is a unit and all internal binomials are units, lift the l-th monomial by \(\lambda_i\) times the sum over its words divided by \(\binom il\). The adjacent relations hold: T times each word of size l and pi times each word of size l+1 are the same element, by the relation graph; the averages therefore satisfy the adjacent relation without any illegitimate division. These maps preserve the actual grades. Insert the same internal lift at every W subset of size i. It is invariant under all k permutations and its sum multiplies the target by alpha. This proves exact sufficiency. At a good place the family is free and the cost is the usual \(v_\pi(B_k)\) with \(B_k=\operatorname{lcm}_i\binom ki\). At bad places (61.3) lies between \(v_\pi(B_k)\) and \(v_\pi(B_k)+1\). The extra single uniformizer can be genuinely necessary; it is a torsion condition rather than another factorial denominator in the generic field.

## 4. Individual coherent root specialization and global finite-real budget

In an individual specialization the actual module splits homogeneously as two free generators and one torsion generator of length j: in the J part use E_1 and \(E_0-z^{m-j}E_1\) from AHE45. The ordinary symmetric and tensor powers now decompose by monomials and word orbits in these three generators; a monomial using the torsion generator has coefficient ring \(R_m/(z^j)\). Thus for an invariant homogeneous return on the **underived** specialized modules with root scalar \(z^a\) (map of that homogeneous degree), the exact free requirement is \(a\ge m v_\pi(B_k)\); the torsion orbit of counts (a_1,a_2,a_3), a_3>0, requires
\[
 a\ge \min(j,m v_\pi(k!/(a_1!a_2!a_3!))).
\]
This is simply solvability of the actual orbit-sum scalar equation in \(R_m/(z^j)\); if the scalar kills the torsion the zero map works, otherwise divide only by a unit or an actually divisible power of z in the specified homogeneous degree. Set \(\epsilon_3=1\) if some trinomial coefficient of total k using the torsion generator is divisible by p, else zero. As \(0<j<m\), the exact normalized root scalar exponent and exact original-base scalar exponent for this underived specialization are respectively
\[
 \max(v_\pi(B_k),\theta\epsilon_3),\qquad
 \max(v_\pi(B_k),\epsilon_3).
\]
For degree-preserving original-base scalar clearing, the required root exponent is rounded up to a multiple of m. These are not asserted optimal for a derived lift including H1. The actual family map of (61.3) derives to a map of full specializations by functorial derived base change; its composition with multiplication is still alpha times the identity, with the Tor layer (61.2) retained.

For example at an actual multiplicative prime of residue characteristic 2 with v_pi(2)=1, k=3 has free binomial cost zero but needs one uniformizer through the coherent family and on any positive-j underived specialization. For k=5 the free cost is one, the full coherent family needs two (the i=2 block), and an individual positive-j underived specialization needs only one. Hence optimizing separately on specializations does not in general produce a compatible return through the coherent family. The reference-preserving rigidity of AHE60 is consistent with, but alone cannot detect, this integral torsion obstruction.

These local coherent bounds admit a genuine global scalar construction on the actual Hodge family with a global primitive splitting. At each bad v prescribe exponent (61.3), at good v prescribe \(v_v(B_k)\), and form their actual clearing ideal \(\mathfrak C\). For any integral nonzero \(\alpha\in\mathfrak C\), all \(\lambda_i=\alpha/\binom ki\) are integral. Start with \(\lambda_i\) times the global ordered representative splitting of \((I,T)^i\) described in §1. At bad places where \(\lambda_i\) is divisible by the local prime, its permutation defect vanishes. At the remaining bad places all the required internal binomials are units by (61.3). The local invariant orbit-average lift differs from the initial map by a map into the actual torsion kernel, supported on \((\mathfrak p,T)\). That kernel is killed by (I,T), and the finite supports split by CRT. Thus these differences glue as actual global torsion-valued maps: on each residue support they are maps out of the reduction of the finitely presented source, with zero component at every other support. They preserve the monomial grades. Add them to the initial splitting, and insert the same lift in all W subsets using the actual W,B line multiplication identifications. This constructs a single global invariant \(P_\alpha\) of the coherent modules with the desired composition. No independent local inverses are glued without their actual common scalar and torsion maps.

For fixed K choose a bounded integral ideal representative of the inverse class of \(\mathfrak C\); the product is principal, with generator alpha and normalized log norm differing from \(\log N\mathfrak C/d\) by \(O_K(1)\), by class-group finiteness. The true generic Hodge norm of \(P_\alpha/\alpha\) is one, since it is the actual canonical polarization. The simultaneous scalar budget is therefore
\[
 \log B_k+\frac1d\sum_{\substack{v\ {\rm bad}\\
          \max_i(b_{i,v}+e_{i,v})>v_v(B_k)}}\log Nv+O_K(1).
\]
The additional coherent correction is between zero and \(\bar n\), **uniformly in k**, not a discarded torsion or an uncharged arbitrary field. The sum without the \(O_K(1)\) term is the exact sum of local least scalar exponents; the bounded term is only the global principal scalar cost. At K=Q the clearing ideal is principal and the overhead can be zero. All finite indices refer to the full coherent admissible class of invariant family returns, not to the unrelated coarse free evaluated tensor product of AHE54/57/CP092-R.

The exact checker verifies the relation graphs and torsion annihilations for the tensor ideal presentation, the total Tor counts and determinant cancellation, and the valuation formulas for coherent and individual root clearing. The general identities are proved here; the tests are not a computation of the full derived tensor power of the nonflat module or of original syntomic mapping spectra. This supplies a true-metric canonical comparison on the actual pure Hodge family with explicit torsion and derived-specialization costs. It does not select a canonical interior fractional jump, identify the original supported coefficient or prove an independent uniform lower size. No higher original Frobenius/source maps, absolute transgression or marked cup homotopies inferred.
