# The same two raw Smith profiles can hide different total primitive charges

An exact refinement of the six-edge actual-lattice control: on the very same marked source, two integer kernel maps can have identical **constraint-only** and **full bordered** raw Smith profiles, while a common rank-one primitive output is charged by $p$ in one and is primitive in the other. The full bordered scalar presentation has effective maximal minor one; the constraint-only row can contain a scalar $p$. This is a fixed all-high finite template in the genuine six-edge alias sheet. It does not assert equality of the constraint profiles on other Gaussian scalar statuses.

## The exact saturation sequence

Let $D,V,W$ be free lattices, $A:D\to V$, $P:D\to W$ integer, $C=(A,P)(D)$, and $C^{\mathrm{sat}}$ its saturation in $V\oplus W$. With $\pi:V\oplus W\to V$ the first projection there is an exact sequence
$$
 0\longrightarrow
     \frac{\operatorname{Sat}_W(P\ker_{\mathbb Z}A)}
          {P\ker_{\mathbb Z}A}
 \longrightarrow
     C^{\mathrm{sat}}/C
 \longrightarrow
     \pi(C^{\mathrm{sat}})/A(D)
 \longrightarrow0 .
$$
The intersection of $C$ with the second summand is the actual kernel-output image; the intersection of its rational span with that summand gives the rational span of the same image (extend the kernel over $\mathbb Q$). This proves the kernel identification, and surjectivity on the right is immediate. The right term is an **intermediate subgroup** of the constraint saturation quotient $\operatorname{Sat}(A(D))/A(D)$; its order, or even its depth profile, is not determined by the two separate Smith lists.

Writing $J$ for logarithmic charge before normalization, this gives the sharp elementary bracket
$$
             J(C)-J(A(D))\ \,\le\,\ J(P\ker A)\ \le\ J(C).
$$
If the actual constraint image is saturated then the primitive and bordered charges agree as groups. More locally at $p$, if the constraint saturation quotient is killed by $p^l$, multiplication by $p^l$ sends the bordered $p$-primary charge into the primitive charge. So the primitive depth-$h$ count is at least the bordered depth-$(h+l)$ count. These statements concern the primitive subgroup itself, not only its normalized asymptotic loss.

## Same raw profiles, opposite ends of this bracket

Choose a six-active-edge parity-only alias example whose original triangle vacancy group is $\mathbb Z/p$, and choose the old input root word line $T=\mathbb Z\tau$ at slot-zero vacancy with generator insertion. Such examples include the dyadic doubling block for $p=2$ and the short transfer block for $p=47$. Let $I$ be the full actual six-edge raw image map (its source is the direct sum of all the edge columns' actual cut lattices). In this all-high cell $I$ modulo the chosen word sees exactly that vacancy $\mathbb Z/p$, and $I$ contains $pT$ but no smaller positive multiple. All other occupancy summands are separate.

On the same source of $I$ plus two free word scalars $t,s$, take the same output $P=(t,s)$ and vary only the constraint:
$$
            A_1(u,t,s)=(Iu-t\tau,\ ps),\qquad
            A_2(u,t,s)=(Iu,\ s).
$$
These are exactly displayed integer maps. An auxiliary scalar row can be viewed as an external coordinate-word row; unused physical coordinates add only free padding. In both cases the full bordered map is equivalent by integral row operations to the same $I\oplus[1]\oplus[1]$: eliminate the occurrence of $t$ or $s$ in the constraint via its corresponding output row. Thus its entire Smith profile, not only its index, is exactly equal across the two tests. The identical effective scalar bordered coefficient height is unit after these operations.

For $A_1$, appending the generator word $\tau$ to the first component kills its one vacancy $\mathbb Z/p$ factor, and the constraint $ps$ adds one independent factor $p$ back. For $A_2$ that original vacancy factor remains and its added $s$ constraint contributes a unit. The rational ranks of the first components agree because $\tau$ already lies in the rational six-edge image at this word. All other components and free ranks agree. Thus the raw constraint-only **complete Smith profiles** also coincide. Nevertheless
$$
                            P\ker A_1=pT\oplus0,
                    \qquad P\ker A_2=T\oplus0.
$$
The first primitive output has charge $\mathbb Z/p$ and the second none, both of final rank one. On the affected vacancy subsystem this realizes both extremes of the bracket above. No reconstruction of the primitive charge from the pair of separate raw Smith lists can distinguish them.

This fixed-template example makes explicit what the richer declared control calculations must retain: not just the raw group of the constraints or the raw group of the bordered map, but the intermediate projection lattice in the exact sequence. It does not contradict methods that also evaluate appropriate actual joint higher-precision control stacks. In a Gaussian direct-sum grid the displayed all-high state can be selected as a central scalar cell class of positive limiting mass, and these exact readouts survive there. No assertion is made that the constraint profiles coincide on the other scalar statuses. The positive-price template and its zero counterpart can both be included in the already established simultaneous fixed-state comparison.

**Checks.** The exact checker compares integer Smith forms of both actual constraint matrices, both bordered matrices, and the two primitive outputs, extracting the latter by column-Hermite intersection of the actual bordered image. Prime values two and 47 are included. The exact sequence proves the general bracket independently of the examples.
