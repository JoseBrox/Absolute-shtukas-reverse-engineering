# 41 — Ramified first-stage Frobenius graphs and derived specialization

**Status:** actual integral first-stage model with noninvertible residue Frobenius, its exact fibers and periodic Tor corrections, and nontrivial wild inertia action on those corrections. This is a new test ring, not an identification with an established full ramified relative Habiro construction. Track F0.7. Independent review pending. No arithmetic or analytic conjecture is used.

Chapter 35 constructs the twisted finite étale stages by using completed coefficient Frobenius automorphisms. At a ramified prime the coefficient algebra modulo $p$ has nilpotents. Its absolute Frobenius need not be invertible, and a coefficient Frobenius automorphism cannot lift that noninvertible map. We retain the actual noninvertible graph at the first cyclotomic overlap, rather than choosing an artificial automorphism.

## RG1. A finite integral graph order

Let $p$ be any rational prime, $C$ the product of the integer rings of finite extensions of $\mathbb Q_p$ (rank $r>0$ over $\mathbb Z_p$), and $E=C/pC$. Write $F:E\to E$ for absolute Frobenius. Let
$$R=\mathbb Z_p[q]/(q^p-1),\quad O=\mathbb Z_p[\zeta_p],\quad \pi=\zeta_p-1,\quad D=C\otimes_{\mathbb Z_p}O.$$
For $p=2$ these definitions mean $O=\mathbb Z_2$, $\pi=-2$. The ordinary two-layer CRT embedding identifies $R$ with the pairs of $\mathbb Z_p\times O$ having equal residue in $\mathbb F_p$. Under it $q-1=(0,\pi)$ and $\Phi_p(q)=(p,0)$. There is an identification $D/\pi D=E$. Set
$$
W=\{(a,b)\in C\times D:\bar a=F(\bar b)\}.
$$

**Theorem RG1.** The ring $W$ is a finite $R$-algebra and a free $\mathbb Z_p$-lattice of rank $rp$ in $C\times D$. Its index in the latter lattice is $p^r$. Its projection onto $D$ is onto; its projection onto $C$ is exactly
$$C_0=\{a\in C:\bar a\in F(E)\}.$$
The respective projection kernels are $pC\times0$ and $0\times\{b\in D:\bar b\in\ker F\}$.

**Proof.** The graph condition is a ring condition because $F$ is a ring endomorphism. It contains the base CRT image since $F$ fixes $\mathbb F_p$. The additive map $(a,b)\mapsto\bar a-F(\bar b)$ onto $E$ has kernel $W$, so gives the lattice index, full rank and finiteness. Projection and kernel assertions follow by lifting residues. ∎

If $C$ is unramified, $F$ is invertible and this is exactly the first-stage graph of TH4, hence finite étale. In general the generic algebra after inverting $p$ is the expected product, but flatness can fail at the overlap.

## RG2. Exact specialization and the derived correction

Put $K_F=\ker F$ and $Q_F=E/F(E)$, considered as $\mathbb F_p$-vector spaces (the latter is an additive cokernel, not in general a quotient ring).

**Theorem RG2.** There are exact sequences
$$0\to K_F\to W/(q-1)W\longrightarrow C_0\to0,$$
$$0\to Q_F\to W/\Phi_pW\longrightarrow D\to0.$$
The left terms are exactly the $\mathbb Z_p$-torsion of these fibers. Moreover, for $i\ge1$,
$$
\operatorname{Tor}_i^R(W,R/(q-1))\simeq
\begin{cases}Q_F,&i\text{ odd},\\K_F,&i\text{ even},\end{cases}
$$
and for $R/(\Phi_p)$ the two parities are interchanged. The isomorphisms are natural under coefficient-ring automorphisms.

**Proof.** Multiplication by $q-1$ has image $0\times\pi D$, since the projection onto $D$ is onto. Its kernel is $pC\times0$, since $\pi$ is regular on the free $O$-module $D$. Multiplication by $\Phi_p$ has image $pC_0\times0$, with kernel $0\times\{b:\bar b\in K_F\}$. Taking the first fiber and projecting onto $C$ gives the first sequence; taking the second and projecting onto $D$ gives kernel $pC/pC_0\simeq C/C_0=Q_F$ as an additive group. The targets are torsion-free; the kernels are killed by $p$.

Over $R$, the annihilator of $q-1$ is the ideal $(\Phi_p)$, and the annihilator of $\Phi_p$ is $(q-1)$. Indeed lift to $\mathbb Z_p[q]$ and cancel the appropriate nonzero polynomial factor of $q^p-1$. Therefore the quotient $R/(q-1)$ has the exact periodic free resolution with first differential $q-1$, second $\Phi_p$, and alternating thereafter. Tensor with $W$; the kernels and images just calculated give the displayed Tor groups. Switching the first differential proves the other formula. All constructions are functorial; coefficient automorphisms commute with absolute Frobenius on $E$. ∎

In particular if $C$ has any ramified factor then $K_F\ne0$, so $W$ is not flat over $R$. This is not a contradiction to TH1, which assumed the coefficient ring finite étale. Nor is the nonflat order an absolute shtuka in the finite-projective category C1. The periodic groups are an explicit noncontractible derived specialization correction.

## RG3. Exact size of the correction, including wild primes

For a field factor of $C$ with ramification index $e$ and residue degree $f$ over $\mathbb Q_p$, reduction modulo $p$ is an equal-characteristic Artinian ring
$$E\simeq\mathbb F_{p^f}[t]/(t^e).$$
Indeed $p$ generates the $e$-th power of the maximal ideal; the finite perfect residue field lifts inside $E$ as the roots of $x^{p^f}-x$ by the simple-root lifting lemma, and the powers of a uniformizer form the corresponding basis. Frobenius raises the coefficients to their $p$-th powers and sends $t^j$ to $t^{pj}$. Its image has dimension $f\lceil e/p\rceil$ over $\mathbb F_p$, and its kernel and additive cokernel both have dimension
$$f(e-\lceil e/p\rceil).$$
Sum these expressions over the factors for a product algebra. Thus flatness occurs exactly in the unramified case, and the periodic correction is finite with a specified length at every ramified factor. This is a measure of the failure of residue Frobenius to be invertible; it is not the full Artin or Swan conductor and does not replace the ordinary different formula.

## RG4. The correction carries genuinely nontrivial wild action

Let $p\ge3$, take $C=\mathbb Z_p[\zeta_{p^2}]$, and let $t=\zeta_{p^2}-1$ in the reduction modulo $p$. This is the totally ramified local cyclotomic extension of index $e=p(p-1)$; the reduced coefficient algebra is $\mathbb F_p[t]/t^e$. The wild inertia element $\sigma:\zeta_{p^2}\mapsto\zeta_{p^2}^{1+p}$ has order $p$ and acts by
$$\sigma(t)=t+t^p+t^{p+1}.$$
It commutes with $F$. Here $K_F=(t^{p-1})$, and $F(E)$ is spanned by the $t^{pj}$ with $0\le j<p-1$.

On $K_F$, the vector $t^{p-1}$ has image differing from itself with first nonzero correction $(p-1)t^{2p-2}$; this exponent is less than $e$, even for $p=3$. Hence the action on the even positive Tor groups of RG2 is nontrivial. On $Q_F$ the class of $t$ changes by the nonzero class of $t^{p+1}$, since $p+1<e$ and its exponent is not divisible by $p$. Thus the action on the odd groups is nontrivial as well. Both corrections vanish after rationalizing the coefficient lattices, but they cannot be replaced by trivial invariant vector spaces in integral comparisons.

The companion [check_ramified_gluing.py](../computations/check_ramified_gluing.py) was executed using exact finite-field arithmetic: 150 Frobenius matrix ranks for $p=2,3,5,7,11$ and $1\le e\le30$; the four cyclotomic cases $p=3,5,7,11$ verify the order-$p$ action, commutation with Frobenius on every basis vector, and the two nontrivial correction actions. The predicted common dimensions in the four cases are 4,16,36,100.

## Scope and next obligations

This construction extends the *first overlap graph* of TH4 to arbitrary ramified coefficient integer rings as an explicit nonflat test order. It retains nilpotents and an integral derived correction that detects wild inertia, rather than reducing the coefficient ring to its residue field. It does not construct compatible ramified relative stages for all $m$, prove an appropriate modification category or geometric trace, or identify these periodic Tor modules with the full continuous inertia cohomology of Chapter 21. Such an identification would require a new comparison and must respect refinement. We have not proved it. Neither global positivity problem follows from RG1–4.
