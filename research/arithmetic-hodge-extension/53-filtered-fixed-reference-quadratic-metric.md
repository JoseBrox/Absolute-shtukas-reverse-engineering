# AHE70 — Exact filtered fixed-reference quadratic return and true joint CM metric

CP-H17 / H-014 / F0.7b. Main CP-094 5424fb5f2cf12c26c53321631d9df8d22c049423. Inputs AHE32's actual CM orthogonal eigenlift denominator, AHE41/54 actual Hodge tensor and quotient metrics, AHE60/64 fixed-reference and filtered distinction. We compute the exact finite cost of a **filtered** reference-preserving quadratic return and its sharp global finite-real optimum on a genuine CM example. No general norm substitution or target inequality.

## 1. The exact local filtered criterion

Let E/K be semistable on the actual Hodge-lattice hypotheses, U=IW plus the image of an actual primitive splitting \(s_0:B\to U\). W is the Hodge line, B its quotient; P=Hom(B,W), I the reduced conductor ideal. Assume at this fixed curve the orthogonal section is algebraic over K and matches the actual orthogonal section at every embedding, as in AHE64. Write \(s_\perp=s_0+c,\ c\in P_K\). This is not a hypothesis on a general non-CM curve or an open shape family.

Use the actual evaluated coarse quadratic multiplication
\[
 \mu:U\otimes U\longrightarrow M_2
\]
with its true positive tensor and symmetric quotient metrics. At each finite place let I_v=1 if multiplicative and zero otherwise, let c_{2,v}=ceil(2 theta_v) at a bad place and zero at good, and set D_v=2I_v-c_{2,v}, the exact top-degree carry (all other carries are zero). Use the actual total Hodge filtration (decreasing number-of-W filtration); in particular a filtered return cannot map its top line into the one-W kernel. After twisting by B^-2 the source and target have the actual monomial line decompositions \(I^2P^2\oplus IP\oplus IP\oplus O\) and \(I_2P^2\oplus IP\oplus O\).

Every generic filtered right inverse has the following form in actual line frames. Write f=s_0(b_0) for a quotient generator b_0 and w for a Hodge generator, and \(D=w\otimes f-f\otimes w\). Then
\[
 \begin{split}
 J(w^2)&=w\otimes w,\\
 J(wf)&=(w\otimes f+f\otimes w)/2+bD,\\
 J(f^2)&=f\otimes f+aD .
 \end{split}
\]
Here b is a scalar in K and a represents a rational section of P (after the line twist). Indeed the generic kernel is the one-dimensional wedge line, and filtration excludes a difference on the top W^2. The reference condition \(J(s_\perp^{[2]})=s_\perp\otimes s_\perp\) is exactly \(a=-2bc\) in the indicated line identifications. Put \(\beta=2b\). This yields an actual global one-scalar parameter for this comparison class.

Let \(t_v=v_v(2)\), \(z_v=v_v(c)\) in integral local Hom line frames (infinity for c=0), and \(d_v\ge0\) a candidate integral scalar clearing exponent. The exact integral conditions on the cleared map are
\[
 \begin{split}
 d_v&\ge D_v,\\
 v_v(1+\beta),\ v_v(1-\beta)&\ge t_v-d_v,\\
 d_v+z_v+v_v(\beta)&\ge I_v .
 \end{split}                                                   \tag{70.1}
\]
For the last condition interpret the product as zero when c or beta is zero. These conditions follow directly on the three actual monomial lattices; the middle line has two independent matching routes, and the bottom reference-preserving difference must lie in the actual conductor wedge line. They are necessary and sufficient; the conditions on line sections are not conditions in artificially unit orthogonal coordinates.

If d_v<t_v, the middle condition forces beta to be a unit congruent to 1 modulo pi^{t_v-d_v}; the last condition is then exactly d_v+z_v>=I_v. If d_v>=t_v, the canonical choice beta=0 meets the two non-top conditions. Hence the exact least local exponent for this **filtered, fixed-reference-preserving** return is
\[
 \boxed{d_v^{\rm fref}=
    \max\{D_v,\min(t_v,(I_v-z_v)_+)\}.}                        \tag{70.2}
\]
This differs from AHE64's unrestricted fixed-reference return, whose least exponent is D_v: in the filtered class a nonintegral orthogonal section can genuinely force extra finite clearing. If c=0 the extra term vanishes. At good places D_v=I_v=0. The conditions are local affine congruences in one scalar beta, not coupled choices of independently optimized matrices. For any integral ideal with exponents meeting (70.2), pick the local solutions as above. At each v the full allowed beta set in (70.1) is a nonempty affine fractional-ideal coset (at d_v<t_v use the unit congruence; otherwise intersect the two homogeneous fractional-ideal conditions). Only finitely many primes require nontrivial conditions. Fractional ideal CRT, by choosing a common denominator and then solving the finite ordinary congruences, gives a single beta in K meeting them and integral at the other places. The formulas for J then give the actual global ideal-valued return, without assuming the clearing ideal principal. Thus (70.2) is the exact global least ideal-exponent profile in this class. A chosen scalar rather than an ideal pays its actual principalization cost.

## 2. True norm, not the norm of the primitive frame

At an embedding use the actual orthonormal Hodge and orthogonal quotient vectors W_0,V_0. Replacing f by the orthogonal section changes the bottom coefficient by exactly the above reference equation; the wedge is unchanged by the shear. The difference \(J-J_{\rm pol}\) annihilates both W_0^2 and V_0^2 and sends the middle monomial W_0 V_0 to b times the unit-frame wedge \(W_0\otimes V_0-V_0\otimes W_0\). The latter has norm sqrt(2); the middle target monomial has norm 1/sqrt(2) in the actual symmetric quotient metric. Therefore \(\|J-J_{\rm pol}\|_\sigma=2|\sigma(b)|=|\sigma(\beta)|\). AHE64's true coisometry identity gives
\[
 \boxed{\|J\|_\sigma^2=1+|\sigma(\beta)|^2 .}                 \tag{70.3}
\]
In particular the real cost of this one-parameter family is independent of the shear after imposing the actual reference condition, but its finite constraints depend on the algebraic shift. This is not a norm comparison on a freely re-metrized frame.

## 3. A genuine CM example with exact joint optimum log 2

Take the actual rational CM elliptic curve \(y^2=x^3-6x^2+x\), with j=287496 and CM order of discriminant -16, as in AHE32 §2. Choose any fixed finite stable field K where it has everywhere good reduction and its CM endomorphisms are defined. Such a field exists by the potential good reduction of CM curves and the fixed torsion-field construction; we do not claim its maximal-order discriminant or a cost-free descent to Q. All costs below are normalized over this actual field. The Hodge quotient has a global primitive integral section by projectivity. Its orthogonal reference is the algebraic eigenlift; AHE32's actual 2-isogeny calculation from y^2=x^3-x gives raw coefficient -1. At every dyadic place the minimal-coordinate scaling has v_2(u^2)=3/2, and the shifted prime-to-two torsion abscissa r-1 has v_2=1, by the Newton polygon of \(3Z^4-12Z^3-48Z^2-48Z-16\). Thus the orthogonal primitive coefficient in the true integral minimal frame has valuation -1/2 in units v_2(2)=1, and its difference from *any* integral splitting has that same valuation. At odd places the endomorphism eigenvalue difference \(4\sqrt{-1}\) is a unit; the integral de Rham endomorphism matrix thus gives an integral orthogonal coefficient. Hence in our notation I_v=D_v=0 everywhere, \(z_v=-t_v/2\) at v|2 (t_v is even), and z_v>=0 elsewhere. We retain the actual stable Hodge metrics and no new reference field enlargement is needed after defining the endomorphisms.

By (70.2) the least finite clearing ideal has d_v=t_v/2 at v|2 and zero elsewhere. Its normalized log norm is (log 2)/2. This is strictly larger than the unit ideal of the unrestricted fixed-reference return in AHE64, but strictly smaller than the canonical polarization's dyadic exponent t_v. The parameter beta=1 realizes the least ideal globally, and by (70.3) its true norm at every embedding is sqrt(2). The canonical beta=0 has exact norm one and clearing ideal (2).

In fact **both achieve the exact optimum of the joint finite-real cost among all filtered, reference-preserving rational quadratic returns on this curve**, allowing arbitrary fractional denominators. Write d=[K:Q], and let \(D_f=d^{-1}\sum_v d_v\log Nv\) for the actual nonnegative scalar clearing exponents of J. The total cost is \(D_f+d^{-1}\sum_\sigma\log\|J\|_\sigma\). For beta=0 its finite cost is at least log2. Otherwise put \(B=d^{-1}\log|N_{K/\mathbf Q}\beta|\), and let \(A=d^{-1}\sum_{v|2,\ d_v<t_v}t_v\log Nv\), so 0<=A<=log2. The necessary exponents from (70.1) give \(D_f\ge\log2-A/2\). By product formula, v(beta)=0 at the low-clearing dyadic places, v(beta)>=t_v-d_v at the other dyadic places, and v(beta)>=-d_v at odd places. Therefore
\[
 D_f+B\ge\log2-A/2
\]
as well. The actual real norm (70.3) and convexity of \(x\mapsto\tfrac12\log(1+e^{2x})\) give the lower
\[
 D_f+\frac1d\sum_\sigma\log\|J\|_\sigma
 \ge \tfrac12\log(e^{2D_f}+e^{2(D_f+B)})
 \ge\log2-A/2+\tfrac12\log2\ge\log2 .
\]
Counting all embeddings with their usual complex multiplicities gives exactly the normalized norm in this proof. Consequently
\[
 \boxed{\inf_{J\ {\rm filtered,\ fixed\ reference}}
         \operatorname{cost}_{\rm true}(J)=\log 2.}             \tag{70.4}
\]
The infimum is attained by both specified global rational maps; for the smaller finite ideal the true real cost is indispensable. No assumption of an integral scalar realizing that ideal as principal is used (the cost is measured by the actual clearing ideal of a rational map). If a single principal scalar is demanded, the canonical map still realizes the displayed total cost, and the lower remains valid. This is an exact global comparison on a fixed genuine Hodge object with nonintegral algebraic orthogonal reference. It makes the distinction between unfiltered finite compatibility, filtered preservation and universal family rigidity explicit. It does not classify the infimum in the unrestricted nonfiltered class, nor the case of transcendental fixed-point reference, nor a genuinely equivariant full coherent derived return. All original higher support/marks remain distinct.

The checker verifies (70.2) for 357 finite valuation patterns and the weighted cost inequalities for 5524 rational-weight patterns; the metric identity and exact optimum are the above mathematical proof, not a numerical optimization of CM periods. No new field discriminant or AGM computation was needed, since the actual CM eigenlift denominator is the earlier AHE32 calculation. Independent review pending.
