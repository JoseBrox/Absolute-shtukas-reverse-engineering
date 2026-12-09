# CP-056 / CB53--54 — Exact Coleman orders and effective common-band abundance

**Scope:** D/main, F0.5c. Use the actual raw cyclotomic moments of AP48 and CB48, the residual inverse-mass reduction CB47, and CB46's actual all-weight real metric. This is a local integral Iwasawa calculation and an effective weight-selection result. It does not use a conjectural uniform nonvanishing theorem, or AP43's ordinary-point comparison, to identify these raw orders. The classical Coleman comparison and Weierstrass preparation are theorem inputs. The larger-prime residual mass, full all-place inverse comparison and independent degree lower bound remain open. No AP4.

## CB53. Exact order of the raw odd-prime cyclotomic moment

Fix odd p and positive even k. Write s_{k+1,p} for the actual unmodified trace moment of AP48/CB48 and j_{p,k} for its order in the free integral H^1(Q_p,Z_p(k+1)); set the order to infinity for zero. Let mu be the bounded alternating measure on Z_p given on a+p^N Z_p, 0<=a<p^N, by (-1)^a/2. Compatibility follows by summing the p alternating signs on the lifts, since p is odd. Put
\[
 F_p(k)=\int_{\mathbb Z_p^\times}x^{-k-1}\,d\mu(x).
\]
Then the exact formula is
\[
 \boxed{j_{p,k}=v_p(F_p(k))+
           \mathbf1_{p-1\mid k}(1+v_p(k)).}                 \tag{53.1}
\]
The term on the trivial tame-character branch is essential. In the range p>k+2 it vanishes, agreeing with the earlier ordinary-point formula AP49. At small primes the equality is for the raw integral-image order, not a purported split coordinate norm. No extra scalar such as c_k of CB47 is included in j. At 2 retain the separate cohomological result j_{2,k}=0.

### Actual norm-coherent units and specialization

Let K_m=Q_p(zeta_{p^m}), with compatible primitive roots. Write U_infty for the inverse limit under norms of the pro-p completions of O_{K_m}^*, and M_infty for the inverse limit of the completed K_m^*, equivalently H^1(K_m,Z_p(1)). The natural Galois action is used on these inverse limits. The cyclotomic group is Delta x Gamma=Z_p^*, with Gamma generator gamma of cyclotomic character 1+p. For clarity about the twist convention, the specialization of a norm-coherent element at k is the twisted corestriction of the Kummer class tensored with zeta_{p^m}^k and passed to compatible precision. Acting on the unit by sigma and changing variables in corestriction shows that this specialization evaluates the **natural** Galois action at chi(sigma)^(-k), not chi(sigma)^k.

On the tame eigenspace delta=omega^(-k), write f=gamma-(1+p)^(-k) in the Iwasawa algebra. There is an integral isomorphism
\[
 M_{\infty,\delta}/f M_{\infty,\delta}
      \simeq H^1(\mathbb Q_p,\mathbb Z_p(k+1)).              \tag{53.2}
\]
Here is the specialization check. Inverse-limit Shapiro uses Z_p(1) tensored with the compact group-ring coefficient, with inverse regular action on that factor for the natural action convention. Evaluation at chi^(-k) gives the twist k+1. Multiplication by f and evaluation on the delta component give the short exact coefficient sequence (evaluation admits a continuous Z_p-linear section). The next Iwasawa H^2 is the inverse limit of H^2(K_m,Z_p(1)), equal to Z_p by local Tate invariants and corestriction, with trivial natural Galois action. Its f-kernel is zero because 1-(1+p)^(-k) is nonzero for positive k. The long exact sequence proves (53.2). Finite-coefficient Shapiro and the finite H^0,H^1 systems justify the continuous inverse limits; equivalently use the inverse-limit cohomology exact sequence and Mittag--Leffler at the finite levels. This is the AP82 specialization argument with the natural-action convention made explicit. The H^1 on the right is torsion-free: the invariants of Q_p/Z_p(k+1) vanish since -1 acts as -1 on this odd twist and p is odd. Its rank is one by local Euler characteristic and Tate duality.

The norm-compatible valuations give the exact sequence
\[
 0\longrightarrow U_\infty\longrightarrow M_\infty
      \longrightarrow\mathbb Z_p\longrightarrow0.
\]
Use the integer local uniformizer valuations, preserved by norm because the residue degree is one; the coherent sequence 1-zeta_{p^m} gives surjectivity. The last module has trivial action. If delta is nontrivial, M and U agree on this component. If delta is trivial, passage to f-quotients gives an injection U_infty/f -> M_infty/f and cokernel Z_p/(1-(1+p)^(-k)): the f-kernel of the last module is zero. Its length is 1+v_p(k), by the odd-prime elementary valuation formula for powers of 1+p. Thus the unit specialization sits inside the actual rank-one H^1 lattice with index p^(1+v_p(k)) on precisely this branch. This is a valuation saturation factor, not a factor arising from a choice of period basis.

Take u=(1+zeta_{p^m})_m, which is norm coherent by the root norm identity for odd p. CB48/AP82's actual finite primitive-root trace identity says
\[
 (1-p^k)s_{k+1,p}=2^k\,\operatorname{sp}_k(u).
\]
Both multipliers are units at odd p. This identifies the same raw actual class; it does not identify other filtered periods.

### Coleman map computation

Use the classical Coleman exact sequence of local cyclotomic units and measures (Sharifi, Iwasawa Theory, Definition 5.4.30 and Theorem 5.4.31 in the inspected version; in the redirected updated PDF, Definition 5.5.30 and Theorem 5.5.31, section on the Coleman map). After pro-p completion over Q_p it is
\[
 0\longrightarrow \mathbb Z_p(1)\longrightarrow U_\infty
  \xrightarrow{\mathrm{Col}} \mathbb Z_p[[\mathbb Z_p^\times]]
  \longrightarrow \mathbb Z_p(1)\longrightarrow0.
\]
The action on measures is multiplication by the natural group element. The prime-to-p root-of-unity factor of the uncompleted unit group is removed by completion. Both endpoint modules are odd under -1; hence Col is an integral isomorphism on every even tame component, including the trivial component.

For u the Coleman series is 2+T with X=1+T: its norm identity is product_(epsilon in mu_p)(1+epsilon X)=1+X^p. In the Coleman measure convention its transform is
\[
 \mathcal L(2+T)=\log_p(1+X)-p^{-1}\log_p(1+X^p).
\]
The coefficient Frobenius on Q_p is identity, and the log of the prime-to-p torsion constant is zero. The transform belongs to the unit-supported measure algebra by the Coleman theorem. Apply D=X d/dX, corresponding to multiplication by x on measures:
\[
 D\mathcal L(2+T)=\frac X{1+X}-\frac {X^p}{1+X^p}
       =-\left(\frac1{1+X}-\frac1{1+X^p}\right).
\]
The transform of mu is 1/(1+X). Indeed the level-N finite transform is (1+X^(p^N))/(2(1+X)), converging coefficientwise in T p-adically. The restriction of mu to pZ_p is its own pushforward by multiplication by p, because p is odd. Thus the difference in parentheses is the transform of mu restricted to units. Since multiplication by x is invertible on unit-supported measures, Col(u) is -x^(-1) mu restricted to units. Evaluating it at chi^(-k) yields -F_p(k). Together with the integral even-branch isomorphism, (53.2), the unit specialization index, and the primitive-root identity, this proves (53.1) exactly.

In particular this proves the order from finite alternating sums at arbitrary odd p and even positive k without AP43's identification of the ordinary-point de Rham parameter. It does not identify that parameter outside the old comparison range. Possible zero values are retained as infinite orders. For p=3 the reduction of F_p(k) modulo 3 is a unit for every even k (sum the two terms a=1,2). Hence j_{3,k}=1+v_3(k), which extends AP77's selected ternary weight cases. This use of Coleman is an application of an established local theorem, not a claim of priority for the classical reciprocity calculation.

## CB54. An explicit growing small-prime cutoff with negligible band thinning

We improve the non-effective C19/AP82 selection and the sparse C18/AP77 congruence progression. All orders below are the raw ones of (53.1). On a fixed even residue branch b mod p-1 set
\[
 F_b(z)=\int_{\mathbb Z_p^\times}
        \omega(x)^{-b-1}\langle x\rangle^{-z-1}\,d\mu(x),
       \qquad z\in\mathbb Z_p.
\]
The restricted power-series coefficient of z^n has valuation at least n-v_p(n!)>=n/2: expand exp(-z log <x>) and use log <x> in p Z_p and the bounded integral measure. For each branch choose even m in [2,p-1] congruent to -b. Then
\[
 F_b(-m)=(1-2^m)(1-p^{m-1})\, B_m/m\ne0.                   \tag{54.1}
\]
The identity follows directly by taking the coefficient of degree m-1 in the finite alternating generating function and removing the multiples of p, as in the elementary measure calculation of CB48/AP49. Even Bernoulli numbers are nonzero. We use this negative anchor **only to bound the analytic measure series**, not to infer the order of a nonexistent positive-weight cohomology specialization.

The valuation of the anchor is at most 3p. For example, from the explicit Stirling formula B_m=sum_i(-1)^i i! S(m,i)/(i+1), the denominator divides lcm(1,...,m+1)<=p^p, and the absolute value of the sum is <=p^p since i! S(m,i)<=i^m. The numerator is at most p^(2p); the additional factor |1-2^m| is <p^p and the other factors are p-units. Thus the minimum coefficient valuation mu_b is at most 3p, and the largest index attaining it is at most 6p. Restricted Weierstrass preparation over Z_p writes F_b=p^mu_b U_b P_b with U_b a unit of Gauss norm one (absolute value one on Z_p), P_b monic of degree D_b<=6p, all its roots of absolute value <=1. The degree-zero case has no large-order exceptional set.

For integer R>=4 put N_p=(6R+9)p. If v_p(F_b(k))>=N_p, some root alpha of P_b satisfies v_p(k-alpha)>=R. This is because all the root distances have nonnegative valuations and mu_b<=3p; if every distance valuation were <R, the sum would be <6pR+3p. This implication also covers zero values. Each such ball in an algebraic extension, if it meets Z_p, intersects it in a single residue class mod p^R. Hence there are at most 6p classes on each branch. On an integer interval [L,2L], each excluded residue class of even k in that branch intersects it in at most L/((p-1)p^R)+1 integers. Summing over the (p-1)/2 even branches bounds the exceptional count per p by
\[
 3pL/p^R+3p(p-1).
\]
This is uniform in the starting point of the interval and does not rely on an ineffective zero-density theorem.

Use the same single CB45 band [L,2L] selected by its depth windows. Take
\[
 B=\lfloor L^{1/4}\rfloor,\qquad
 R=\max(4,\lceil\log_2 L\rceil).
\]
For all sufficiently large L, deleting all of the above exceptional sets at odd p<=B discards at most an O(3^(1-R)+B^3/L)=O(L^(-1/4)) fraction of the even weights. Here one may sum over all integers p>=3 for the convergent first tail and use the elementary sum of squares for the second. The p=2 raw order is zero identically. On every retained weight, simultaneously,
\[
 \sum_{p\le B}j_{p,k}\log p
   \ll R B^2\log(2+B)+B\log(2+B)+\log(2L)
   =O(L^{1/2}(\log(2+L))^2)=o(L).                         \tag{54.2}
\]
The extra valuation-saturation factor in (53.1) has been paid: sum_p v_p(k) log p<=log k and the extra indicators contribute at most B log B. The residual J_{k,L,A} of CB47 at p<=B is bounded by (54.2), irrespective of the exceptional scalar normalizations. Summed even over all O(L) retained weights this part is O(L^(3/2) log^2 L)=o(h) at the AP20 cutoff. The other noncyclotomic allowances are still precisely CB47; this does not assert summability of every per-weight comparison bound across the whole original cutoff. The remaining residual mass is at p>B, and the inactive-place arithmetic comparison and independent degree remain open.

The selection is effective in finite arithmetic: at each p use the alternating inverse-power sum mod p^N_p (or AP49's compressed recurrence) to test whether its valuation is <N_p. Formula (53.1) also computes exact finite raw orders whenever the sum first becomes nonzero at some precision. No practical polynomial-time algorithm for huge inputs is claimed. C20/AP86 independently gives a finite cyclotomic-unit membership test; our cutoff proof uses the Coleman map rather than a diagonal search of these finite tests.

The common family has (1-o(1)) times the number of even weights in this band, hence rank asymptotic to L/2. Since CB45 starts at L_0 comparable to sqrt(K_*), this grows at least at that scale; it is a positive asymptotic fraction of the weights through the adaptive cutoff 2L. **It need not be a positive fraction of the weights through the original K_*.** The actual CB46 real quotient metric and shortness/degree comparison still hold on each of the retained lines; no rank factor is silently normalized by the original w. Any version of AP4 requiring original-cutoff quantitative abundance must be checked separately. For a per-rank comparison scheme one would still need an independent lower bound on precisely this selected family and the corresponding global comparison. Neither is proved here.

## Sources and exact checks

- R. Sharifi, *Iwasawa Theory*, https://www.math.ucla.edu/~sharifi/iwasawa.pdf (redirect https://www.math.ucla.edu/~sharifi/notes/iwasawa.pdf), Coleman transform and equivariance, Definition 5.4.30/Theorem 5.4.31 in the version with printed pp.143--144; updated numbering 5.5.30--31 in the redirected text. The actual exact sequence and logarithmic normalization were inspected against source text and page images. The theorem is used over Q_p after pro-p completion at odd p, not in an exceptional odd tame component. Standard restricted Weierstrass preparation: A. Morin, https://adrien.morin.perso.math.cnrs.fr/img/course_notes/bmstnotes.pdf, Corollaries 15.10, 15.12, p.59, checked page image. AP82/CB48 and local Tate duality supply the norm-compatible moment and specialization interfaces as explained above. No Iwasawa main conjecture or positive-integer nonvanishing assumption is used in CB53--54.
- Executed check_coleman_dual.py locally with exact Python integer/rational arithmetic (standard library). The compressed alternating recurrence is cross-checked against direct finite sums. The independent tame mod-p cohomological test restricts to Q_p(zeta_p), of degree p-1 prime to p, and forms the actual product prod_(a=1)^(p-1)(1+zeta_p^a)^(a^k mod p). Its pth-power test is exact in the ring Z/p^2[T]/Phi_p(1+T). Raising to p-1 preserves pth-power status and makes it principal. Removing a pth root of unity from a hypothetical root reduces it to U_2, whose pth powers are U_{p+1}, exactly by the logarithm/exponential on those deeper units. Thus the valuation test at p+1 is exact at this precision (also p=3). These 296 tests agree with the Coleman formula, including weights exceeding p-2. The higher-precision scalar calculations certify 500 raw orders **on (53.1)**, not by a general joint Galois cocycle solver. Histogram 431 order zero, 61 order one, 6 order two, 2 order three; no unresolved at precision four for odd p<=101 and positive even k<=40. Full counts and examples in CP-056. No formal verification of comparison theorems, numerical syntomic calculation or independent expert review.
