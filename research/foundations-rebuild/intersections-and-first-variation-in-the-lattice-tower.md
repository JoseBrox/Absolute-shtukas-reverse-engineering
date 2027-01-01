# Intersections and first variation in the lattice tower

**AP-007.34x8j24b, 1 January 2027.** [Paper, 25 pages](print/intersections-and-first-variation-in-the-lattice-tower.pdf) · [TeX](print/intersections-and-first-variation-in-the-lattice-tower.tex) · [Finite checks](../../computations/support/tangent_intersections_and_lattice_gains.py). The full edition passed independent mathematical review on its stated hypotheses; it was not formalized or replayed in Lean. See the [exact edition audit](../../mailbox/AP-007-34x8j24b-exact-edition-audit.md).

## From intersections to the finite change

In $\mathbf Q_p^2$ take $a=(1,0)$ and $c=(1,p^e)$. Adjoining $p^{-k}c$ to the standard lattice changes the length on the line of $a$ by $\min(k,e)$. To find the change at the **next** step, intersect the primitive lines in the current lattice. The intersection modulo $p$ has length one until $k=e$ and zero afterwards.

[Theorem 1](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=2) gives the corresponding rule for arbitrary real filtrations. A horizontal filtration $x$ specifies a ray $\gamma_x^E(t)$ from a lattice $E$. Each step of a second filtration $y$ measures how much its primitive lattice has grown. Write $G_y$ for the resulting change of degree integrated over the steps. Then
$$
 \beta_v(y,x)=G_y(\gamma_x^o(1))=
         \int_0^1 b^{\gamma_x^o(t)}_v(y,x)\,dt .
$$
Here $o$ is the reference lattice and $b^E_v$ is symmetric. The finite change can be asymmetric because the two paths differ.

To compute $b^E_v$ on two subspaces, use the actual primitive terms relative to $E$ at depth $\lfloor\epsilon h\rfloor$. Divide the length of their intersection by the depth. First take the limit at scale $h=m!$, then let $\epsilon$ decrease to zero. The passage to lattices uses the physical depth limit **first** at every fixed stage. [Theorem 11](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=15) extends the intersection rule to flags as soon as one is approximable by bounded heights. [Theorem 12 and Proposition 13](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=16) treat arbitrary flags by varying the depth with the heights. A vanishing rank can carry a nonvanishing second moment.

## One lattice for all the tests

[Theorem 8](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=13) replaces any modification by one sequence of actual lattices that weakly increases every gain. Even on different numbers of repeated inputs one can use the same replacement. The proof uses nearest point projection and the invariance of a repeated input under elementary matrices. No division by two is needed.

[Theorem 14](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=21) proves that all points of arithmetic height zero keep their distances at every prime and their ordered pairings are exactly the generic products. Thus replacement by two such records cannot explain the positive gain on generically orthogonal operands in the rough prime sum.

[Theorem 15](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=22) computes the exact supremum of $G_y+G_z$ when $y,z$ are tight opposites. At corresponding levels the two generic subspaces are complementary. Integrate their addition indices, truncating first at depth $\lfloor Rh\rfloor$, dividing by $h$, then taking the factorial limit before $R\to\infty$. One ray approaches the resulting price. Summing these local prices with the ordinary arithmetic weights gives a lower bound for $\Phi(y)+\Phi(z)$.

[Section 13](print/intersections-and-first-variation-in-the-lattice-tower.pdf#page=24) keeps several gains separate on one modification. In the example of two lines, adding the two positive tests first loses one unit even with the opposite and the right operand fixed. The paper does not give a new upper bound on the defining height of the positive operands.
