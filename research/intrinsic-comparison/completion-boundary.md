# CP121-C. The existence obstruction and a corrected abelian category on the actual packets

Main/D · F0.7a / F0.7b · [Checkpoint](../../checkpoints/CP-121-interacting-packets-and-completion.md) · Ulam.ai, [Arithmetic shtukas over Spec Z](https://www.ulam.ai/archive/arithmetic-shtukas.pdf), Definitions 4.1 and 7.3 · [Support CP-S19-N](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/research/intrinsic-comparison/ulam-bounded-torsion.md) · [Audit](ulam-second-audit.md)

## 1. Negative answer to the existence part of Problem 12.2 as printed

**Attribution.** The two-row obstruction is due to Support/S. The definitions and the question are Ulam.ai's. We give an independent derivation using only first residues, followed by the primary refinement and an alternative category. The scope is the 36-page draft, in particular pp. 9, 17 and 34–35. This is not a negative answer about Ulam's earlier numerical object.

In Definition 4.1 torsion means killed by one nonzero integer. Z2 asks this of the quotient by **every** subobject in its saturation, including the image of a projection restricted to a saturated subobject. The generic ranked category in Definition 7.3 is complete. These two quantifiers are incompatible.

Use two independent flags $Y,Z$ of continuous law on the generic generator $V$ of rank one. Ulam Theorem 3.1 supplies them already on two bits. In detail the half-discrete flag $M$ is the midpoint by G4. Writing $h=\log2$, the two individual squared norms are $h$, the squared norm of $M$ and both pairings with $M$ are $h/2$ by G2. Testing the midpoint inequality at zero and at one endpoint gives respectively $d(Y,Z)^2\le2h$ and $\ge2h$. Thus the covariance is zero, giving independence by G3. One can instead just use the corresponding two indicator cuts at arbitrary thresholds on disjoint supports under S2.

Take decreasing $A_i$ on $Y$ of rank $2^{-i}$ and increasing $C_i$ on $Z$ of rank $1-2^{-i}$ for $i\ge1$, with $C_0=0$. Set $B_i=A_i\cap C_i$, $U=\bigvee_i B_i$ and $T_i=U\cap(A_{i+1}+C_{i-1})$. All other $B_j$ lie in $T_i$, whereas
$$
      r(U)-r(T_i)\ge r(B_i)-r(B_i\cap T_i)=2^{-2i-1}.
$$
Indeed intersect the sum first with $A_i$ then with $C_i$. Modularity gives $(A_{i+1}\cap C_i)+(A_i\cap C_{i-1})$ in the intersection with $B_i$. The rank difference is the product of the two marginal increments.

For distinct primes $p_i$ form the **single generic subobject** $S=\bigvee_i(1,p_i)B_i$ of $V^2$. The joins exist by completeness. For the two projections $x,y$,
$$
                     yS=U,\qquad (y-p_i x)S\subset T_i .
$$
Use inverse images for both containments and invertibility of $p_i$ generically. Write a tilde for the saturated model. The same inclusion holds on $\widetilde S$ with target $\widetilde T_i$: the inverse image of a saturated subobject is saturated, and containment is tested generically by Theorem 4.2(a). Equivalently a subobject generically zero in a torsion-free quotient is zero. Such a target embeds after reduction because its quotient is torsion-free. Thus $y\widetilde S$ in $\widetilde U$ misses positive rank modulo every $p_i$ by Z3–Z4. Its saturated quotient would be killed by a fixed integer by Z2, giving surjectivity modulo every prime outside its divisors. Contradiction.

Replacing $p_i$ by $m_i\ne0$ gives, for $p^l\mid m_i$,
$$
   \ell_p\big((\widetilde U/y\widetilde S)/p^l\big)\ge l\,2^{-2i-1}.
$$
Here and below quotient by $p^l$ denotes quotient by its image. Use the same inclusion and the filtration of a saturated reduction into $l$ equal layers. Taking $m_i=((i+1)!)^{8^i}$ forces infinite local length at every prime for the **same map** if one retains the reductions without the common annihilator. The proof never lifts a generic infinite join to an integral sum. No degree, positivity, lift to the full tensor theory or formal-source assertion enters.

## 2. A replacement with a complete generic fibre

The following construction is for the packet labels themselves. Fix free stage lattices $L_n$ of ranks $b_n$, a nonprincipal ultrafilter and componentwise maps. Finite weighted samples can first be realized by repeated direct sums with rational weights to vanishing total error on the named tests. Use an essentially small skeleton. Let $\mathcal B$ be the category of sequences of finitely generated abelian groups with generator counts $O(b_n)$ and all componentwise homomorphisms. Kernels and cokernels stay in it by the subgroup and quotient bounds over $\mathbf Z$. Put
$$
    r(X)=\lim_{\mathcal U}\operatorname{rk}X_n/b_n,\qquad
    e_p(X)=\lim_{\mathcal U}\dim_{\mathbf F_p}(X_n/pX_n)/b_n .
$$
Let $\mathcal N$ consist of objects with every $e_p=0$ and $\mathcal T$ of those with $r=0$. Both are Serre subcategories. For $e_p$ the subgroup and quotient bounds follow from minimum generator numbers over $\mathbf Z_{(p)}$, and extension uses subadditivity. Also $r\le e_p$. Form
$$
         \mathcal A=\mathcal B/\mathcal N,\qquad
         \mathcal A_\eta=\mathcal B/\mathcal T .
$$
Use [Stacks, Lemma 12.10.6](https://stacks.math.columbia.edu/tag/02MS) for Serre localization. The exact functor to the second category kills precisely $\mathcal T/\mathcal N$. In particular the generic functor is specified as part of this replacement. It cannot be recovered by killing only objects of bounded exponent.

Here are details on the realized axioms.

1. With $W=(L_n)$ every object is a subquotient of a fixed finite power, $W$ is torsion-free and $pX=X$ for every prime implies $X=0$, since $X/pX$ reads $e_p$. The subcategory killed by $p$ has faithful additive length $e_p$ and $\ell_p(W/pW)=1$. Indeed such an object is isomorphic to its componentwise quotient by $p$. More generally on objects killed by $p^l$ take the limit of ordinary $\log_p$ cardinality divided by $b_n$ after quotienting by $p^l$. To justify exactness, subobjects in a Serre quotient lift to subobjects of the chosen representative: represent the inclusion by a roof with denominator invertible in the quotient and take the actual image. Thus exact sequences with a bounded-exponent middle term are computed on actual subquotients, with negligible errors of length at most $l$ times their normalized generator counts at $p$.
2. The generic category is the category of rational vector space sequences of dimension $O(b_n)$ modulo negligible rank. Every such object lifts by free lattices, and every rational matrix sequence lifts by its integral graph with first projection invertible in the quotient. A map with zero generic image factors through a rank-zero object. These statements also prove fullness and faithfulness of the induced equivalence using roofs. In this fibre the subobjects of a row power are exactly the rank classes of rational subspace sequences. Distance is the normalized dimension of sum modulo intersection. This space is complete: for a Cauchy subsequence with successive distances below $2^{-j}$ choose nested ultrafilter-large sets verifying the first $k$ inequalities with bounds $2^{1-j}$ and $n\ge k$. At $n$ take the last verified term. Telescoping proves convergence. Monotone bounds have the required ranks. The same proof works in subquotients.
3. For an actual subgroup sequence $X\subset W^a$ take the componentwise primitive closure. The quotient belongs to $\mathcal T$ and the new ambient quotient is torsion-free. Conversely if $W^a/X$ is torsion-free in $\mathcal A$, its stage torsion subgroups have vanishing $p$-generator fractions for every fixed $p$, by considering the kernels of multiplication by $p$. They are zero in $\mathcal A$. Thus the primitive closure is the least saturated enlargement. For two lifts of comparable subobjects the comparison follows by taking their sum: a negligible extra subgroup modulo one changes its primitive closure by negligible rational rank, and the difference of nested primitive lattices is free. This proves independence of representatives, the saturated/generic correspondence, Z4 and compatibility with integer inverse images.
4. Every primitive object reduces at every fixed precision to the actual primitive stage reductions. For $g$ integral the quotient of its image in its saturation is represented by the actual finite cokernel defects. Consequently the entire family of normalized lengths in CP111-D and CP121-U is realized inside $\mathcal A$. This also realizes the separate positive-weight linear quotients of [CP108-W](witt-placed-loss.md) using the stated normalizations before reduction. It does not impose a new action on all Witt coefficients.

The changed Z2 uses **generic rank zero** in place of one annihilator. For example $(\mathbf Z/p^n)^{b_n}$ has rank zero and has no common annihilator even in $\mathcal A$. Torsion supported on primes escaping every fixed finite list is invisible in $\mathcal A$, exactly as for fixed-modulus readings. There is no internal same-size tensor on this quotient. The [external packet tensor and Tor](packet-product-size-tensor.md) descend when two separately supplied sizes $b,c$ use $bc$ at the output; this does not supply a fixed-size multiplication. No degree is asserted on all saturated objects. Use the generated domain of CP121-T for that purpose. This distinction avoids the contradiction in §1 while retaining an abelian category, all local models and a complete generic fibre.

## 3. The topology of the arithmetic domain

We adopt Support's [D](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/research/intrinsic-comparison/ulam-depth-completion.md), [M](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/research/intrinsic-comparison/ulam-repair-distance.md) and [L](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/research/intrinsic-comparison/ulam-two-flag-completion.md) at the following scopes. For an integral map write $D_{p,h}$ for normalized cokernel defect length mod $p^h$, $d_{p,h}$ for its increment from $h-1$, and $D_M$ for the log price at modulus $M$. Inclusion of inputs with rank change $t$ increases both $h$ times the generic image rank and the reduced image length by numbers in $[0,ht]$. Subtracting and passing through intersections gives
$$
 |D_M(S)-D_M(S')|\le\log M\,\Delta(S,S').
$$
This remains sharp on the completion. For the individual layer counts the sharper uniform inequality
$$
                    |d_{p,h}(S)-d_{p,h}(S')|\le\Delta(S,S')                \tag{1}
$$
also holds. For nested primitive inputs differing by $k$ vectors at a stage, the target image gains $j\le k$ rational dimensions. Embed both old and new images in the new primitive target of rank $r+j$, where $r$ was the old image rank. In the old cokernel the dimension of $p^{h-1}Q/p^hQ$ is the old layer count plus $j$. Quotienting by $k$ new generators decreases it by at most $k$: the kernel on layers is an image of a subgroup of the generated module over $\mathbf Z_p$. The new value thus differs from the old by an amount in $[j-k,j]$. This proves (1), including after taking limits.

For a split ambient surjection, enlarging by lifts of the last $k$ directions of an integral Smith basis of the saturated target clips **all** the layer counts by $k$ down to zero. This follows by the subquotient upper bound and (1) for the reverse. It works for a designated input supplying a section. Thus at rank budget $\epsilon$ the optimal price is $\sum_{p,h}\log p\,(d_{p,h}-\epsilon)_+$ in the unrestricted deterministic packet problem. No fixed alphabet constraints are implicit. Support M §3 explains the different averaging rule for random labels. Vanishing outside finite sets in the sense $d_{p,h}\to0$ is precisely distance zero to finite-support prices here. By (1) this property is closed even when edits are forbidden. CP121-U proves it on **all finite products** of the new flags, hence on their rank closure. Neither this nor equality at infinite depth gives summability.

Indeed two opposite colors already give a complete description of arbitrary tails. In the upper mass coordinates $A,C$ use a finite partition $0=t_0<\cdots<t_k=1$ and the primitive blocks $A(t_j)\cap C(1-t_{j-1})$. They have limiting dimension fractions the interval lengths. Their bases are independent up to negligible dimension both rationally and modulo each fixed prime: earlier blocks are inside $A(t_{j-1})$, and the next is inside the complementary $C$ step, with negligible overlap by the opposite rank formula. Delete negligible columns separately at each prime, then complete to a local basis. The resulting rational changes are negligible by (1). This proves the integral pointwise formula on interval step diagrams and hence on the completion of their generated spaces, which consists of measurable rational subspaces with the integrated rank distance. Density uses interval approximation and countability of the rational Grassmannians. A Cauchy subsequence of summable distances stabilizes almost everywhere.

Every array $0\le d_{p,h}\le1$ decreasing in $h$ and tending to zero off finite sets occurs for a single projection there. Use the graph of the integer $m(t)=\prod_p p^{\#\{h:t\le d_{p,h}\}}$ on $0<t\le1$ and project to the second row. Only finitely many factors occur at each positive $t$. Its price is $\int\log m(t)\,dt$. Thus $d_{2,h}=1/h$ alone gives infinite cost. For **arbitrary** measurable integer slopes, a rank budget $\epsilon$ within nonzero integer graphs buys deletion of the largest $\epsilon/2$ fraction of $\log|m|$, splitting a tie set if needed, by replacing the slope by $1$. Two distinct slopes cost distance two. This yields the exact integrated remaining price without requiring nested divisibility sets. The corresponding simultaneous layerwise clipping need not hold for that optimum.

For the bounded torsion class in $\mathcal A$ there is an exact refinement. A stage torsion object is killed in $\mathcal A$ by $N$ if and only if $d_{p,v_p(N)+1}=0$ at every prime, by applying the definition of $\mathcal N$ to $NQ$. Thus on one packet CP120-U gives a bounded-exponent defect for each fixed expression, uniformly over thresholds for that presentation. On two packets CP121-T gives finite length weighted over the primes for each finite generated expression. A common exponent there remains a separate question.

## 4. Arithmetic on stable subobjects, including ramification

Support [E §1](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f4a7239fb8427e764ac1b05fd375b87f148c0e9a/research/intrinsic-comparison/ulam-scalar-extension.md) extracts regularity from Ulam's P2 without completeness. In the category above we can compute **every layer without a polarisation**. Let $O$ be the integers in any number field of degree $d$ and $S\subset(W\otimes O)^m$ a saturated $O$-stable object of underlying rank $r$. Stability may initially hold just in the generic rank quotient. Take rational representatives and replace them by the sum of their images under an integral basis of $O$ containing one. This changes rank by a negligible fraction and gives actual stable spaces. Take primitive lattices. Locally at $P$ these are torsion-free finite modules over a DVR, hence free of rank the rational dimension divided by $d$.

For an injective square matrix $g$ over $O$ acting on $a$ copies of this **same** object, let $c_{P,j}$ be its elementary-divisor orders at $P$. Then the ordinary normalized length mod $p^h$ is exactly
$$
       \frac rd\sum_{P\mid p} f_P\sum_{j=1}^a\min(c_{P,j},e_P h).          \tag{2}
$$
This follows by local diagonalization, since $p^h$ has order $e_Ph$ and one $P$-layer has residue dimension $f_P$. In particular the full cost is $(r/d)\log|N(\det g)|$. This holds on the complete stable rank domain, including the primes of ramification. The restriction to a matrix on copies of the same stable object is important.

Extension of base marks to $O$ and then to the field uses $d$ copies in an integral basis. With ranks divided by $d$ all Gaussian pair laws and finite sums are preserved, since the finite convolution uses intersections and sums and commutes with the copies. Approximate real sums by rounding the two scores as in Support E §2. Density descends by applying the action counit to approximants of the underlying object. Independent products of actual field subspaces on disjoint packet supports have the product dimensions over the field at each stage, so the generic independence calculation in this setting needs no assumption of uniform good reduction over all primes.
