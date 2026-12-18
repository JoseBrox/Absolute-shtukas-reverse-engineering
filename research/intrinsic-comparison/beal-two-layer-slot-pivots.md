# Exact two-layer Beal pivots on a shared pair of slots

**Scope.** A localized calculation for the actual shared column in OpenAI’s pinned [*Beal’s conjecture and primes of order three*, lines 1381–1511](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1381-L1511). We retain two reads at the lower receiver and either one or two at the upper receiver, with no other slot constraints. The paper uses quantitative lower bounds for these paired tests; see [lines 1580–1642 and lines 1649–1730](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1580-L1730). Here we give exact local formulas in the prescribed coefficient tuple, allowing cancellation. They do not replace the paper’s uniform comparison, average gain argument or global proof. See the companion [order-one pair](beal-two-order-one-slots.md) and [integral gluing note](beal-integral-slots-and-jet-stability.md).

## 1. Data and normalization at the lower slot

Put $A=A_{\inf}$, $\xi_k=\varphi^{-k}(p-\langle p\rangle)$ and $H_{k,2}=A[1/p]/(\xi_k^2)$ as in the source. Write $\theta_k$ for the residue map both on $A$ (with image $\mathcal O_{\mathbf C_p}$ and kernel $\xi_k A$) and on $H_{k,2}$ (with image $\mathbf C_p$). Fix $i<j$, $q=p^{j-i}$, a bracket $T$ with rational anchored value $\tau=v(\theta T)\ge0$, and a slope $s\in\overline{\mathbf Q}_p$, integral at the given place. Write $T_k=\theta_k T$, $a_k=p^k\tau$, $c=v(s)$. The two free input parameters in $A$ give $Y_1=Tz$ and $Y_2=T^{-1}y$ on the **same column** throughout, as in the paper. A zeroth pivot is the minimum valuation of a nonzero residue output; for the next pivot impose the actual zero residue, divide by $\xi_k$ in the square-zero quotient, and read its residue.

Assume first $s\ne0$. Normalize the outputs by the indicated invertible multipliers in each $H_{k,2}$; these preserve all vanishing conditions, and add their zeroth value $b_k$ to each unnormalized pivot, including the conormal pivot after imposing the current zeroth condition. Use one of these two orientations:

| Lower regime | Normalized row (rename inputs in the second case) | $b_k$ | $\widehat R_k$ in $H_{k,2}$ | $d$ |
|---|---|---:|---|---|
| $c\ge2a_i$ | $z+\widehat R_k y$ | $a_k$ | $\widetilde s_k/T^2$ | $\partial s/T_i^2$ |
| $c\le2a_i$ | $z+\widehat R_k y$ | $c-a_k$ | $T^2/\widetilde s_k$ | $-(\partial s)T_i^2/s^2$ |

For the second orientation divide the original row by $\widetilde s_k T^{-1}$ and interchange the input names. In the first case divide by $T$. In both orientations write $R_k=\theta_k\widehat R_k$. The chosen lower ratio $R_i$ is integral.

Choose **the aligned bracket quotient** $B\in A$ for the lower ratio: $B=\varphi^{-i}\langle s\rangle/T^2$ in the first orientation and its reciprocal in the second. It is integral by the valuation inequalities and the source’s divisibility of brackets. Then $\theta_i B=R_i$ and $\theta_j B=R_i^q$. In $H_{i,2}$ the difference $\widehat R_i-B$ lies in the conormal and has coefficient $d$ from the table. Indeed, in the first case substitute $\widetilde s_i=\varphi^{-i}\langle s\rangle+\xi_i\partial s$ in conormal notation, and in the second expand its inverse modulo $\xi_i^2$. The factor $-T_i^2/s^2$ is exactly the coefficient supplied by inversion, not an assumed product identity for unrelated brackets.

The lower zeroth read forces $z=-B y+\xi_i z_1$ with $z_1\in A$, and the lower first read forces $\theta_i z_1=-d\,\theta_i y$. Therefore the lower pivots are
$$
             b_i,\qquad b_i+\min(0,v(d)).
 \tag{1}
$$
Both minima are attained, since after the first constraint $y,z_1$ still range independently over $A$ and $\theta_i$ is surjective. The convention is $v(0)=+\infty$.

## 2. Exact upper order-one pivot

In the upper quotient set
$$
 E=\xi_i\bmod\xi_j^2,\quad e=\theta_j E=p-p^q,\quad
 \widehat X=\widehat R_j-B,\quad X=\theta_j\widehat X=R_j-R_i^q .
$$
In particular $v(e)=1$. The two integral parametrizations below are of the **whole** lower kernel, not merely subsets.

* If $d$ is integral, use an aligned integral bracket $C$ lifting $d$ at $i$, with $C=0$ for $d=0$. Then $z_1=-Cy+\xi_i z_2$. The two parameters $y,z_2$ in $A$ are free. The actual upper normalized row is $M y+N z_2$ with
  $$
                     M=\widehat X-E C,\qquad N=E^2 .
  \tag{2}
  $$
  Thus its zeroth pivot, including the base $b_j$, is
  $$
                     b_j+\min\{\,v(X-e d^q),\,2\,\}.
  \tag{3}
  $$
* If $v(d)<0$, use an aligned integral bracket $C$ lifting $d^{-1}$ at $i$. The lower conditions now give $y=-Cz_1+\xi_i y_2$, with $z_1,y_2$ free in $A$. The actual upper normalized row is $M z_1+N y_2$ with
  $$
                     M=E-\widehat X C,\qquad N=E\widehat X .
  \tag{4}
  $$
  Its zeroth pivot is
  $$
                     b_j+\min\{\,v(e-Xd^{-q}),\,1+v(X)\,\}.
  \tag{5}
  $$
These are exact because the two free parameters have independent surjective residue values. Equations (3) and (5) can improve coarse valuation-only lower bounds when phases are fixed. The actual comparisons in both formulas are between values in one $\mathbf C_p$, not between independent realizations with equal exponents.

## 3. Exact upper conormal pivot

For the order-two upper receiver use $M,N$ in **$H_{j,2}$** from (2) or (4), not just their residues. A nonzero residue is always available: in (2) $\theta_j N=e^2\ne0$, and in (4) if $\theta_j N=0$ then $X=0$ and $\theta_j M=e\ne0$. Swap $M,N$ and their free parameters if necessary so that $m_0=\theta_j M$ is nonzero and $v(m_0)\le v(n_0)$ for $n_0=\theta_j N$. Choose any integral lift $J\in A$ of $n_0/m_0$ under $\theta_j$, for instance the aligned bracket. If $u,v$ denote the upper free parameters in this order, its zeroth kernel is exactly
$$
                   u=-Jv+\xi_j w,\qquad v,w\in A .
$$
Thus the normalized first-order output is
$$
       m_0\theta_j w+\kappa\,\theta_j v,
       \qquad
       \kappa=\theta_j\bigl((N-MJ)/\xi_j\bigr).
$$
The two upper pivots, including the base, are precisely
$$
                b_j+v(m_0),\qquad
                b_j+\min\{v(m_0),v(\kappa)\}.
\tag{6}
$$
The quotient notation in $\kappa$ has its usual conormal meaning: $N-MJ$ has zero residue and two representatives after division have the same residue. This expression uses actual upper thickening coefficients; the zeroth phase data alone do not determine it. A useful exact relation in that upper quotient is
$$
 E=p-p^q+q p^{q-1}\xi_j\pmod{\xi_j^2},
$$
since $\varphi^{-i}\langle p\rangle=(p-\xi_j)^q$ there.

**Independence of choices in the computation.** Replacing the integral $J$ by $J+\xi_j U$ changes $\kappa$ by $-m_0\theta_j U$, of valuation at least $v(m_0)$; the minimum in (6) is unchanged. Replacing the lower integral $C$ by $C+\xi_i U$ reparametrizes the free variables by an integral shear (change $z_2$ by $Uy$ in (2), or $y_2$ by $Uz_1$ in (4)); it does not change the upper row image or its filtered pivots. An alternative integral lift $B+\xi_i U$ of $R_i$ replaces $z_1$ by $z_1+Uy$ and $d$ by $d-\theta_iU$ in the *actual lower conormal equation*. Both describe the same kernel; the bracket choice in §1 is what allows the explicit powers $R_i^q$ and $d^{\pm q}$ in the zeroth formulas. Likewise a different bracket for $T$ of the same value differs by a unit in $A$, leaving both coordinate lattices $T A,T^{-1}A$ unchanged. We do not replace an integral lift by an arbitrary lift in $H_{j,2}$ of negative conormal value.

If $s=0$, the lower pivots are both $a_i$ and the common remaining scalar output is $T\xi_i^2 A$; at any one upper slot its two possible reads both have pivot $a_j+2$. At the tie of the two orientations the two original normalizing multipliers differ by a unit of valuation zero in the lower receiver. At the upper receiver they need not have equal value, but the explicit addition of $b_j$ corrects for the change; the exact kernel/output calculation yields the same unnormalized pivots.

## 4. A nonunit scalar control that affects all future slots

Take $s=p$, choose its bracket compatibly with the chosen $\xi$, and suppose $0\le 2a_i\le1$. For $\tau>0$ the first orientation has $B=(p-\xi_i)/T^2$ and $d=1/T_i^2$ with negative valuation. Use exactly $C=T^2$ in (4). In the actual localized shared column $\widetilde p_k=p$ at every receiver and $\widehat X=\xi_i/T^2$, so $M=0$ and $N=\xi_i^2/T^2$. Thus after both reads at $i$ the full remaining output module is **one scalar** $\xi_i^2 T^{-1} A$, before independently evaluating any higher receiver. The lower pivots are $a_i,-a_i$; at any one upper slot $j>i$ both possible reads have pivot $2-a_j$. For $\tau=0$, (2) instead uses $d=1,C=1/T^2$ and gives the identical statement after restoring the base. This exact cancellation uses the source’s $\partial p=1$ and the actual common kernel, not an ordinary derivation or independent per-slot minimization. Continuing with more slots in this special case reduces to the scalar gluing calculation of the companion integral-slot note.

**Boundary.** These formulas are local at the chosen prime, with compatible chosen roots as in the source and for a fixed shared column. They do not yield its summed estimates for arbitrary varying coefficients and many coupled slots, nor an integral construction of the untilt rings in the project’s present Witt label category.
