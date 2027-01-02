# Lifting digit filtrations on arbitrary finite samples

**AP-007.34x8j37a, 2 January 2027.** [Paper, 19 pages](print/lifting-digit-filtrations-on-arbitrary-finite-samples.pdf) · [TeX](print/lifting-digit-filtrations-on-arbitrary-finite-samples.tex) · [Exact finite checks](../../computations/support/conditional_lifting_and_common_translations.py). Independently reviewed; see the [scope and reproduction note](../../mailbox/AP-007-34x8j37a-independent-audit.md). The submitted TeX and PDF are unchanged.

## A point on every sample

Let $V$ be any finite vector of algebraic integer letters on a finite uniform sample. Give its linear forms the [fields of filtrations of j37](flags-of-linear-forms-at-every-digit.md). At each positive threshold the subspace must decrease as the digit index increases. Use a fixed finite number of digits with frequency in a compact interval of $(0,\infty)$.

Choose an independent integer box $A$ large enough for joint full norm on these positions. Write $X$ for the full realization of j37 and $\pi_V$ for projection onto the centered flags depending only on $V$. [Theorem 1](print/lifting-digit-filtrations-on-arbitrary-finite-samples.pdf#page=3) constructs

$$
       Z_V(F)=\pi_V\big(X_A(F)\mathbin{\dot+}X_{A+V}(F)\big).
$$

It is independent of the auxiliary. For ordinary bounded profiles its generic image is the actual generic restriction, **even when that restriction loses norm**. To pass through the projection, take recursive geodesic means over $N$ independent auxiliaries with the same $V$. Their distance error is at most $2\|F\|/\sqrt N$, uniformly in the residue alphabets. The point absorbs translation by $V$ at every field whose positive steps are contained in those of $F$.

## Which linear forms does it see?

Let $R$ be the span over the number field of the differences of values of $V$. Let $\bar F$ be the image of the step subspaces in the dual of $R$. [Theorem 2](print/lifting-digit-filtrations-on-arbitrary-finite-samples.pdf#page=3) gives an explicit positive constant for each nonconstant law and fixed support with

$$
        \eta\,\|\bar F\|^2\le\|Z_V(F)\|^2\le\|\bar F\|^2 .
$$

Thus the point vanishes exactly when almost every positive step consists of forms constant on the sample. The lower bound uses [simultaneous linear combinations of independent samples](print/lifting-digit-filtrations-on-arbitrary-finite-samples.pdf#page=13). The minimum of the ratios of entropy to log cardinality over nontrivial quotients of the residue group gives the exact rate threshold. Uncorrected convergence holds strictly below the threshold at fixed rates; the endpoint can be attained with an exact correction of sublinear entropy. Entropy is that of the normalized residue law, not of the entire original letter unless the reduction is injective. The norm estimate holds on arbitrarily narrow subintervals of the fixed support.

For $V=b+CU$ with $U$ full, take the image of every positive step under composition with $C$ and read the resulting field on $U$. This gives the point itself even for a singular matrix. Reading the same full letter twice with weights $3,2$ therefore gives weight $3$. Addition may fail on an incomplete sample.

## An arithmetic consequence

[Theorem 10](print/lifting-digit-filtrations-on-arbitrary-finite-samples.pdf#page=18) takes a fixed uniform integer box $A$ of depth $h$ at a prime $Q$ and a nonconstant independent letter $V$, with no residue condition on $V$. The price of the first $h$ digits of $A+Q^n V$ on $(b/Q,b]$ grows at least linearly in $n$ at an explicit penalty of order $n$. For a rational bit $V$ over $\mathbf Q$ the lower coefficient is at least $b(1-Q^{-2})\operatorname{Ent}(V)/4$. The proof uses a paid test on digit zero, the length-one Rees comparison of [j36](arithmetic-height-from-a-single-gaussian-family.md) and one chosen opposite on a uniform presentation.

The proof imports the simultaneous arithmetic model and exact lifting on full inputs. It does not assert that physical reduction commutes with conditioning, or remove the obstruction for the old signed pair. The multi-digit Gaussian upper estimate in Section 10 remains conditional. No new Lean certification.
