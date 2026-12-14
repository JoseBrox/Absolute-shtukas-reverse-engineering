# AHE49 — Exact dyadic ramification index four and rational symmetric tensors

CP-H11 / H-009. On AHE6/34's actual low-dyadic stable coordinate charts, AHE45–48, and the standard local Newton polygon theorem. Write \(\kappa=v_2(b)\in\{1,2,3\}\) for the dyadic Frey depth and k for symmetric degree. New structural obstruction and coefficient-dispersion estimate; no conditional height inequality.

## 1. The disk of every actual stable primitive coefficient has index four

Work in \(\overline{\mathbf Q}_2\) with \(v_2(2)=1\). In the actual reference class of AHE34 write a,b for its reference odd/even parameters (the actual curve has the same good-coordinate change), A=b-a, and
\[
 P_3(X)=3X^4+4A X^3-6ab X^2-a^2b^2.
\]
Let r be a root. Its valuation is \(\kappa/2\); the stable coset for a raw primitive coefficient m is
\[
 v_2(m+r)\ge \lambda=(\kappa+2)/3.
\]
This disk is independent of the chosen reference root: after the reference good-model change the four prime-to-2 torsion abscissae are integral, so their raw differences have valuation at least lambda, as in AHE34. This is a local verification in an algebraic closure; no arithmetic field is enlarged without charge. Any stable field's primitive coefficient must satisfy the disk condition, by comparing its good model with the reference good model in a common local extension.

For \(\kappa=1,3\), the quartic equation gives
\[
 3(r^2-ab)^2=4a^2b^2-4A r^3 .
\]
The second term on the right has strictly lower valuation, \(2+3\kappa/2\). Hence \(v_2(r^2-ab)=1+3\kappa/4\). Also
\[
 v_2(m^2-r^2)=v_2(m+r)+v_2(m-r)\ge 2\lambda
 >1+3\kappa/4 .
\]
The first inequality uses \(v_2(2r)>\lambda\), and the last follows from \((4-\kappa)/12>0\). Thus \(v_2(m^2-ab)=1+3\kappa/4\), which has exact denominator four in lowest terms.

For \(\kappa=2\), set \(b=4B_0\). The monic-up-to-unit quartic
\[
 P_3(2(Z+1))/16
\]
has constant term of valuation exactly one: the value at Z=0 is \(3+2A-6aB_0-a^2B_0^2=2\bmod4\). Every other nonleading coefficient is even and the leading coefficient is 3. Its Newton segment has slope -1/4. Thus \(v_2(r/2-1)=1/4\), and the disk condition gives \(v_2(m/2+1)=1/4\), since \(\lambda-1=1/3>1/4\).

In all three cases an explicit element of \(\mathbf Q_2(m)\) has normalized valuation of exact denominator four. Therefore
\[
 \boxed{4\mid e(\mathbf Q_2(m)/\mathbf Q_2).}\tag{49.1}
\]
This strengthens the old no-rational-coefficient test: the full stable primitive disk cannot be entered by a local field of ramification index not divisible by four. It applies to any primitive coefficient extracted by AHE47 over its actual stable root field. It does not assert that degree four suffices for good reduction of the entire elliptic curve; the AHE34 auxiliary scaling field retains its separate charge.

## 2. Sharp rational-coefficient degree criterion

By a rational-coefficient primitive symmetric section we mean that in the rational *raw generic* Hodge frame, after its quotient-line twist, all coefficients of its associated monic polynomial of total primitive coefficients belong to Q. This is not a new integral rational model at two. For a general actual section over a stable K, those coefficients are in K; they are integral at every prime in raw coordinates, since all its roots are integral there. At dyadic good places every root is in the preceding disk: relative to s_0 and its good-model hom-line frame the monic polynomial has integral coefficients, so its root shifts are in \(u^2\) times the integral valuation ring. This also follows directly from AHE47.

If the raw polynomial is rational, over Q_2 every irreducible local factor has degree divisible by four by (49.1), with multiplicity counted. Hence \(4\mid k\). Moreover a rational-coefficient primitive section in degree four has irreducible polynomial over Q_2 (and over Q), totally ramified local degree four, since the total degree is four.

Conversely, construct such a section in degree four for each actual curve and each choice of finite jumps. At two use the reference monic polynomial \(F_0(X)=P_3(-X)/3\), whose roots are the negatives of the reference abscissae. Its coefficients are rational and 2-integral, and after translation by any disk center its degree-i elementary coefficient has valuation at least \(i\lambda\). Choose a monic integer quartic F coefficientwise congruent to F_0 modulo \(2^C\), \(C\ge\lceil4\lambda\rceil\) (invert the odd coefficient denominators). After translation this retains all the dyadic good-model coefficient conditions. At each odd bad p prescribe
\[
 F(X)\equiv (X-r_p)^4\bmod p^4
\]
coefficientwise with \(r_p\) the actual rational raw node residue. CRT solves these finitely many conditions simultaneously. After translating to the actual primitive section at a place above p, the pure polynomial contributes coefficients of local valuation at least i, and the difference has valuation at least \(4e_v\); thus the i-th coefficient meets \(\lceil i\theta_v\rceil\le i\) for every jump. At other odd places integrality is automatic. This is an actual integral primitive symmetric section on the stable curve, with the original dyadic scaling, not a bare polynomial whose local compatibility is assumed. The construction also works by local checking after a common extension at a good dyadic place; the good-model integrality descends. Taking pure powers gives every positive multiple of four. We have proved
\[
 \boxed{\text{rational raw coefficients possible in native degree }k
              \quad\Longleftrightarrow\quad 4\mid k.}\tag{49.2}
\]
There is no assertion that the constructed rational quartic is a minimizing tensor or that its whole global splitting field has small discriminant. In particular (49.2) is not a guarantee of linear factors over K, which may contain a degree-four field.

## 3. The first nonrational coefficient gives a direct independent lower bound

For an actual primitive degree-k section, let \(a_i\) be the elementary coefficients of its monic polynomial of total raw splitting coefficients, \(a_0=1\). Suppose i is the first nonrational coefficient. There is such an i if \(4\nmid k\), and i=1 when k is odd by the contraction argument AHE48. For each odd bad p unramified in K, set \(b_{i,p}=\min_{v\mid p}\lceil i\theta_v\rceil\) and
\[
 J_i=\prod_{p\mid R_{\rm odd},\,p\ {\rm unramified\ in}\ K}p^{b_{i,p}}.
\]
At p translate the polynomial to the rational node residue \(r_p\). Its degree-i coefficient has valuation at least \(b_{i,p}\) at every place above p. Indeed the actual local coefficient divisibility at the primitive lift is preserved under such a translation: the shift is in the local prime, and the inequalities \(c_l+(i-l)\ge c_i\), with \(c_i=\lceil i\theta_v\rceil\), account for each lower coefficient. Since the earlier \(a_l\) are rational algebraic integers, this translated coefficient is \((-1)^i a_i\) plus a rational integer. Thus a_i satisfies a common rational congruence modulo \(p^{b_{i,p}}\mathcal O_K\). CRT subtracts one rational integer r so \((a_i-r)/J_i\) is an algebraic integer, nonrational.

The elementary discriminant/mean-square argument of AHE30 with empty prime support says that a nonrational algebraic integer has normalized RMS distance at least \(1/2\) from any real scalar. Apply this to \((a_i-r)/J_i\). When translating the actual tensor to the orthogonal Hodge frame, its i-th coefficient is \(a_i\) plus a fixed real combination of the earlier rational coefficients and \(\alpha_{\rm raw}\). Its physical contribution uses the exact symmetric monomial metric \(\tau^i/\sqrt{\binom{k}{i}}\), where \(\tau=A_{\rm raw}/\pi\). Therefore the full error E of this actual tensor obeys
\[
 \boxed{E\ge \frac{\tau^i J_i}{2\sqrt{\binom{k}{i}}}.}\tag{49.3}
\]
This needs no extracted root field. At fixed K the omitted odd ramified primes carry a bounded cost for fixed k. If the jump is constant theta at all bad places, \(J_i\gg_{K,k}R_{\rm odd}^{\lceil i\theta\rceil}\). For varying jumps the actual minimum over the primes above p is retained. In particular (49.3) bounds the full minimum in degrees not divisible by four by the minimum of these displayed estimates over i; in odd degrees its first coefficient yields the stronger explicit field-cost theorem AHE48.4. The estimate does not bound the all-rational quartic case by nonrational dispersion and must not be used there.

Exact checks: the companion checker verifies the quartic identity, Newton-segment valuation comparison in 250 signed residue cases, and constructs explicit CRT rational quartics for the three test curves a=-1,b=-2^kappa. Their polynomial irreducibility over Q is checked independently. The general local and coefficient-lattice statements are proved above. No computation of an entire stable field or of a full Hodge minimum is inferred from these tests.
