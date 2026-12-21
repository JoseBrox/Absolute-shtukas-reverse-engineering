# BRIDGE-001 appendix: Varying the Witt parameter separates the two middle kernels

**Summary.** At the literal collision \(q=1\), the two bracketings of the original three-factor Witt comparison have the same kernel on their common source. This gives a marked isomorphism of their middle images. That conclusion does not survive even one specified finite variation of \(q\). Over \(\mathbb F_3[e]/(e^5)\) with \(q=1+e\), one named source element is killed by the left first leg and reads \(2e^4u(s')^3\ne0\) in the right middle chart. The terminal map is still literally the same. In the first four \(e\)-depths the computed first-leg kernels agree; at depth five their dimensions still agree, but their marked subspaces do not.

The ambient marked algebra comparisons and the collision charts are from the project's original [condensed/Witt composition work](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/condensed-witt/algebra-composition.md#L5-L13), [including its \(q=1\) specialization](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c4024b4fe8affb45c074384377824ac0efbd6c50/research/condensed-witt/algebra-composition.md#L29-L40). The following finite marked regression and its verification are by Euler's team.

## 1. The source, the two middle rings, and the same terminal ring

Set \(R=\mathbb F_3[e]/(e^5)\) and \(q=1+e\). For a named coordinate \(X\) put
\[
 A_{n,d}(X)=R[X]\Big/\Big(\prod_{i=0}^{n-1}(X-(q^{di}-1))\Big).
\]
Thus the original unshifted generator in this chart is \(1+X\). The source, two middle rings and terminal ring are all free of rank eight over \(R\):
\[
\begin{aligned}
 S&=A_{8,1}(w),\\
 M_L&=A_{4,1}(s)\otimes_R A_{2,4}(t),\\
 M_R&=A_{2,1}(u)\otimes_R A_{4,2}(s'),\\
 T&=A_{2,1}(u)\otimes_R A_{2,2}(v)\otimes_R A_{2,4}(t).
\end{aligned}
\]
The two first legs and their terminal continuations are
\[
\begin{array}{ll}
 \alpha_L(w)=s+t+st,&\beta_L(s)=u+v+uv,\quad\beta_L(t)=t,\\
 \alpha_R(w)=u+s'+us',&\beta_R(u)=u,\quad\beta_R(s')=v+t+vt.
\end{array}
\]
These are the native marked maps. Their defining relations hold before specializing \(q\). For example, on the generic split locus the first leg lists the exponents \(i+4j\) in the left bracket and \(i+2j\) in the right; these each run through \(0,\ldots,7\). The targets of the corresponding monic constructions over \(\mathbb Z[q,q^{-1}]\) are free, so polynomial identities verified on the split locus hold in the integral targets, and hence over \(R\). In particular no decomposition into simple roots over the thick ring \(R\) is used. Both composites send \(1+w\) to \((1+u)(1+v)(1+t)\) in the same fixed terminal \(T\).

## 2. A named element separates the kernels

In either middle ring write \(x\) for the quartic variable and \(y\) for the quadratic variable. Thus \((x,y)=(s,t)\) on the left and \((s',u)\) on the right, and the first map sends \(w\) to \(x+(1+x)y\) in both cases. The monic relations have the form
\[
 x^4=A x^3+B x^2,\qquad y^2=cy,
 \qquad A\equiv B\equiv e^2\pmod{e^3},
 \qquad
 c=\begin{cases}
 e+e^3+e^4 &\text{on the left},\\
 e &\text{on the right}.
 \end{cases}
\]
To see the quartic coefficients, its nonzero-index knots are \(q^d-1,q^{2d}-1,q^{3d}-1\), with \(d=1\) or \(2\). The first two sum to \(e^2\bmod e^3\) and their product is \(2e^2\bmod e^3\); the third belongs to \(e^3R\). Their triple product is zero in \(R\), giving the asserted relation with \(A\) the sum and \(B\) the negative of the pair sum. For the quadratic relation, \(c\) is \(q^4-1\) or \(q-1\), respectively.

Now set
\[
 f=w^6+(e^2+e^4)w^4+e^4w^2\in S .
\]
This is a nonzero named element of the common source: its \(w^6\)-coefficient is \(1\) in the monic basis. To calculate its image, write \(W=x+(1+x)y\). Since the characteristic is \(3\),
\[
 W^3=x^3+c^2(1+x^3)y .
\]
The quartic relation gives \(x^6=2e^4x^3+e^4x^2\). Indeed, \(x^5=(A^2+B)x^3+ABx^2\); multiplying by \(x\) and using \(e^5=0\) retains only \(2ABx^3+B^2x^2\), with \(AB=B^2=e^4\). Squaring \(W^3\), the \(y^2\)-term vanishes because it is a multiple of \(c^5\), and \(c^2x^6=0\). Thus
\[
 W^6=2e^4x^3+e^4x^2+2c^2x^3y .
\]
For the other terms, \(W^4\) is only needed modulo \(e^3\), and \(W^2\) only modulo \(e\). Multiplying \(W^3\) by \(W\) gives
\[
 \begin{aligned}
 W^4&\equiv x^4+\big((1+e^2)x^3+e^2x^2+e^2x\big)y
                 \pmod{e^3},\\
 W^2&\equiv x^2+2(x+x^2)y\pmod e.
 \end{aligned}
\]
In the first line the term with \(y^2\) has a factor \(c^3\), and the other terms use \(x^4\equiv e^2(x^3+x^2)\pmod{e^3}\) and \(c^2\equiv e^2\pmod{e^3}\). Substitution into \(f\) cancels the terms without \(y\) and the coefficients of \(xy,x^2y\); the image is
\[
 (2c^2+e^2+2e^4)x^3y .
\]
For the left bracket \(c^2=e^2+2e^4\), so this is zero. For the right bracket \(c^2=e^2\), so
\[
                 \alpha_L(f)=0,\qquad
                 \alpha_R(f)=2e^4u(s')^3\ne0 .
\]
The last element is nonzero in the monic product basis. Conversely, for $g=f+e^4w^4$, the formula for $W^4$ gives $\alpha_L(g)=e^4s^3t\ne0$ and $\alpha_R(g)=0$. Thus neither first-leg kernel contains the other. Consequently there is no comparison \(i:\operatorname{im}\alpha_L\to\operatorname{im}\alpha_R\) with \(i(\alpha_L(z))=\alpha_R(z)\) for every \(z\in S\). The common terminal composite cannot detect this failure, since \(\beta_R\) necessarily kills the displayed right-hand class.

## 3. Supplemental exact checks through six depths

Here the depth parameter means reduction modulo \(e^h\) in characteristic \(3\), **not** reduction modulo \(3^h\). For this table redo the same monic constructions with \(R_h=\mathbb F_3[e]/(e^h)\) and \(q=1+e\) for each row. Let \(J=(\alpha_L,\alpha_R):S\to M_L\oplus M_R\), and let \(\gamma\) be the common terminal map. Ranks and dimensions in the following table are over \(\mathbb F_3\) after coefficient expansion, not ranks over \(R_h\).

| \(h\) | \(\dim S\) | \(\operatorname{rank}\alpha_L\) | \(\operatorname{rank}\alpha_R\) | \(\operatorname{rank}J\) | \(\operatorname{rank}\gamma\) | \(\dim(\ker\alpha_L\cap\ker\alpha_R)\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 8 | 5 | 5 | 5 | 3 | 3 |
| 2 | 16 | 10 | 10 | 10 | 6 | 6 |
| 3 | 24 | 15 | 15 | 15 | 10 | 9 |
| 4 | 32 | 20 | 20 | 20 | 14 | 12 |
| 5 | 40 | 26 | 26 | 27 | 19 | 13 |
| 6 | 48 | 32 | 32 | 34 | 24 | 14 |

For reproducibility, for each \(h\) construct the shifted knot polynomial by multiplying its linear factors in \(R_h[X]\). Compute each column from \(w^j\) (\(0\le j<8\)) by taking the \(j\)-th power of the displayed image of \(w\) and reducing monic relations in its target variables. For \(\gamma\) use the shifted threefold product \((1+u)(1+v)(1+t)-1\). Expand the columns \(e^a w^j\) for \(0\le a<h\) in the target monomial basis times the powers of \(e\); use exact elimination over \(\mathbb F_3\), stacking the two matrices with the same ordered source columns for \(J\). The last column of the table is \(8h-\operatorname{rank}J\). The companion exact replay uses only the Python standard library. Run it from this directory with `python3 -B check-witt-varying-middle.py`. The rank table is supplementary; the obstruction at \(h=5\) is the explicit element and does not depend on elimination. The table does not assert that this same element, lifted without changes, is killed on the left at \(h=6\).

## 4. Scope of the regression

The obstruction concerns the **same marked source and the actual two first legs** in a specified varying-parameter fiber. It is not a failure of associativity for the marked algebra comparisons: the terminal algebra homomorphisms still coincide. It does not change the fixed-parameter BRIDGE-001 isomorphism of the two first images on the \(q=1\) fiber, or its AP-007 realization on the supplied coefficient rows. It shows why that isomorphism cannot be transported unchanged to the two varying middle images just because the terminal maps agree. It neither supplies a generic AP graph price nor constructs any identification with the original physical words or the intrinsic condensed overlap.
