# The arithmetic height of first variation at a marked point

**AP-007.34x8j33, 2 January 2027.** [Paper, 17 pages](print/the-arithmetic-height-of-first-variation-at-a-marked-point.pdf) · [TeX](print/the-arithmetic-height-of-first-variation-at-a-marked-point.tex) · [Exact checks](../../computations/support/first_variation_at_a_marked_point.py). Submitted for review.

## Which Taylor coefficients control a change at an existing point?

Give two coordinates heights three and one at zero. With required order $c$, the first permitted coefficients are those of orders $c-3$ and $c-1$. Across sections satisfying the other conditions, they might be linked by a single equation. Take their joint image, impose zero on the second coordinate, then read the surviving first coordinate. This counts a line projecting onto both coordinates just once.

Let $z$ be filtrations at finitely many distinct integral points or infinity over a number field in the [simultaneous arithmetic model](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/418f9e32ff9ea5fdae8194c7bc3456c372d5db6e/research/foundations-rebuild/print/arithmetic-degree-and-the-witt-action-on-marked-filtrations.tex#L251-L371). Write $H(z)$ for the Harder–Narasimhan filtration at an unmarked point, $V(z)=\|H(z)\|^2/2$ and $\Phi$ for the integrated arithmetic height. At the varied point $v$ change $x=z_v$ to $x\mathbin{\dot+}y$ by adding the two heights on their joint flag. Write $z[y]$ for the new list.

[Theorem 1](print/the-arithmetic-height-of-first-variation-at-a-marked-point.pdf#page=3) constructs one flag $S$ on the original row with the law of $H(z)$. It applies to a separable set of directions admitting simultaneous approximation on blocks of vanishing normalized cost, with $x$ scalar on the blocks. This includes the stated splitting by opposite coefficient flags at a uniform site. For every tested direction the positive-part integrals of the changed slopes are bounded by those of $S+y$ under the actual two-flag law. In particular
$$
 V(z[y])\le V(z)+\langle S,y\rangle+\tfrac12\|y\|^2,\qquad
 \Phi(S)+J_*\le
   \sum_{i\ne v}\left(\Phi(z_i)+\tfrac12 L_i\|z_i\|^2\right)
                    +\tfrac12 L_v d(S,x)^2 .
$$
Here $L_i$ are average negative logarithms of the specified radii, and $J_*$ retains a sum of the actual finite-place indices. If a direction $D$ of norm $\|H(z)\|$ attains upper derivative $\|H(z)\|^2$, then $D=S$ and inherits the bound. A deficit $\delta$ gives distance at most $\sqrt{2\delta}$.

## Why the determinant sees the derivative

Increasing $c$ at the varied point gives a descending filtration of joint images. Filtering the changed section problem by those same orders proves the slope comparison. For the height bound, record the coefficients once on the direct blocks. Each successive image then enters with its own negative cost in the [integral row estimate](print/the-arithmetic-height-of-first-variation-at-a-marked-point.pdf#page=8). Summing the log radii cancels the quadratic cost of the basis. Off the marks this gives an evaluation bound at every fixed penalty, including the case of identical data at conjugate roots.

[Proposition 11](print/the-arithmetic-height-of-first-variation-at-a-marked-point.pdf#page=15) is an equality with retained indices. For the indicated two-point presentation with scalar $28$ the losses on the positive rows at depth $d$ are $\min(d,2(j+1))$ at two and $\min(d,j+1)$ at seven per unit rank. The indices belong to the integral presentation. They can change while the field filtration stays fixed. The example is independent of the original sixteen-letter comparison.

The result uses the supplied rank and determinant model. Applying it to a particular arithmetic direction still requires a lower bound for its variation. No new Lean certification.
