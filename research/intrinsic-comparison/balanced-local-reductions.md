# Balanced fixed-depth reductions, without finite total primary length

F0.7a / F0.7b · D-019 · [CP121-C](completion-boundary.md) · Ulam.ai, [*Shtukas over Spec Z: Definition, Calculus and Use*](https://www.ulam.ai/archive/shtukas-over-spec-z.pdf), §16, Proposition 16.2 and Definition 16.4 (60-page version).

**A partial bridge, not an identification of the two categories.** Ulam's Proposition 16.2 uses a primary-power annihilator for saturation defects; its proof of part (c) uses a finite total length to equate kernel and cokernel lengths of multiplication by the uniformizer on these defects. On the packet category of CP121-C the latter equality can be proved directly for every fixed depth, also for defects with infinite total primary length. This gives the dimension and reduction identities without asserting the hypotheses in Ulam's definition.

## The exact fixed-depth defect

Use the notation of CP121-C §2, normalizer $b_n$, fixed prime $p$, and fixed $h\ge1$. On subquotients killed by $p^h$, $\ell_{p,h}$ means the ultralimit of $\log_p|\cdot|/b_n$; this is in units of single residue-field layers, **not divided by $h$**. For every object $X$ of the integral quotient,
$$
 \ell_{p,h}(X/p^hX)-\ell_{p,h}(X[p^h])=h\,r(X).
$$
Indeed, on a stage group $\mathbf Z^a\oplus T$ each free generator contributes $h$ on the left. On a finite cyclic summand with positive $p$-order $c$ the kernel and cokernel of $p^h$ both have length $\min(c,h)$. Other primary summands contribute zero. Exact localization identifies the measured kernels and cokernels with stagewise ones, and the bounded-depth lengths descend as in CP121-C §2. Both terms separately are finite even if the primary length of $X$ diverges.

Let $E\subset F$ be two actual subobjects of $W^q$ that agree generically after rational saturation. In the quotient they are $p$-torsion-free subobjects and $Q=F/E$ has generic rank zero. Applying the snake lemma to $p^h$ gives the actual exact sequence
$$
0\to Q[p^h]\to E/p^hE\to F/p^hF\to Q/p^hQ\to0.
$$
It follows that the two end terms have equal length, and $\ell_{p,h}(E/p^hE)=\ell_{p,h}(F/p^hF)$. More generally this common quantity, for a torsion-free object represented by a stage free sequence, is $h$ times its normalized generic rank. This directly gives invariance under saturation and additivity of reduction rank on torsion-free exact sequences. On a short exact sequence with $p$-torsion-free quotient, exactness modulo $p^h$ also follows from the same snake sequence.

For a primitive input $S\subset W^q$ and an integral matrix $u$ on rows, let $E=uS$ and $F$ be its primitive closure in the target. The cokernel of the actual reduced map $S/p^hS\to F/p^hF$ is canonically $Q/p^hQ$. Since $F$ is saturated, its reduction injects into the reduced ambient rows. This gives the exact fixed-depth reduction defect, not merely an upper bound by a limiting length. The dimension on nested generic subobjects defined by these reductions agrees with the normalized generic rank in CP121-C §2; the relative-dimension identities follow from additivity and the usual coimage-image isomorphism in that generic category.

## The boundary is real

Take $b_n\to\infty$, $E_n=p^n\mathbf Z^{b_n}$ and $F_n=\mathbf Z^{b_n}$. Then $Q_n=(\mathbf Z/p^n)^{b_n}$ has rank zero. In the category both its kernel and its cokernel at $p^h$ have length exactly $h$ for every fixed $h$, whereas its total primary length is infinite, and no fixed $p$-power kills it. Thus the modified argument proves the dimension and defect readings, **not** Definition 16.4 as printed. The full Gaussian filtrations, local models with real value groups and a global arithmetic degree are independent conditions, not consequences of the balance identity. CP121-C §1 addresses a different formulation in Ulam's 36-page draft; the references should not be interchanged.

**Proof status.** Stagewise Smith calculations plus an exact-category argument. The geometric inputs for the full Ulam proposal are not assumed and no numerical-conjecture implication is asserted.
