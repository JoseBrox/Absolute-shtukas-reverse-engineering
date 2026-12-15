# A306–308. Released Frobenius weights and an effective endpoint estimate

[A-051 checkpoint](../../../checkpoints/CP-A61-marked-fields-and-frobenius-laws.md) · [A302–305, marked fields and local factors](marked-fields-and-frobenius-laws.md)

A306 is a source audit and a finite comparison. A307–308 are deductions **using the Dedekind ERH input** specified below and classical analytic number theory. No independent proof of ERH or Artin holomorphy is claimed. The density and field results A302–305 are independent of that input.

## A306. Which data are being compared

Following [Main CP096](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/c3d9cb0018d18d7d152a397ba505eadb15a26a94/checkpoints/CP-096-released-lean-proof-foundations-audit.md), source links refer to the Alpöge–Anonymous–Claude release, project-zeros, through the [pinned third-party mirror](https://github.com/Deicyde/alpoge-dec14/tree/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P). I inspected the indicated definitions and assembly steps. I did not authenticate the unpacked files against the archives, audit every import, or rerun Lean. Names and numbering here are local to this note.

### Restriction of scalars and the two uses of Frobenius

[M66326:14–53](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M66326.lean#L14) uses `w568843`, including arithmetic existence with exactness and `w347031`, degree existence, the uniform degree estimates at 2000, `w356041` and base change. Its `w991270` obtains field systems at arbitrarily large threshold. [M05540:15–38](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M05540.lean#L15) builds `v166225` through [M67163](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M67163.lean) with the same arithmetic object and identified degree. [M33057:14–28,53–71](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33057.lean#L14) adds residue cores, digits, systems at primes at least 7, a selected prime set with compatible integral reductions, and approximation requirements in the subsequent predicates. The initial construction in M66326 takes this selected set empty. It is not the set of all primes splitting in the field.

Here is the part of [M03944:11–51](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M03944.lean#L11) and [M22030:15–55](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M22030.lean#L15) realized on ordinary arithmetic coefficients. Use any of the **Galois** fields $L=D_nP_m,B_m,C_m$ from A302–303, and an integral basis $\omega$ of degree $N$. The matrix for restriction of scalars replaces each entry $t_{ij}$ by the multiplication block with columns $[t_{ij}\omega_b]_\omega$. A residue embedding $\iota$ uses the row $(\iota\omega_b)_b$ on each block. Hence, for integral $t$,

$$
 R_\iota\,\overline{\operatorname{Res} t}=(\iota t) R_\iota,\qquad
 R_\iota\,\overline{[\sigma]_\omega}= R_\iota^{(p)}
$$

when $\sigma$ is arithmetic Frobenius at $\ker\iota$ above unramified $p$. The second identity is the defining congruence $\iota(\sigma a)=\iota(a)^p$. The $N$ rows together diagonalize multiplication because the residue algebra is étale. Over a prime of residue degree $f$ there are $f$ rows forming one cycle. The weight `wt` there is $f\log p/N$ per **prime ideal**, so their sum over $p$ is $\log p$.

For an ordinary $L$-subspace $V\subset L^k$ of dimension $r$, restriction of scalars preserves joins, meets, images and preimages and multiplies dimension by $N$. Its saturated lattice $\Lambda=V\cap\mathcal O_L^k$ is locally a summand by torsion-freeness of the quotient. For $0\ne a\in\mathcal O_L$,

$$
 \operatorname{length}_{\mathbf Z_p}((\Lambda/a\Lambda)\otimes\mathbf Z_p)
 =r\sum_{\mathfrak p\mid p} f_{\mathfrak p}v_{\mathfrak p}(a)
 =r v_p(N_{L/\mathbf Q}a).
$$

This follows by splitting into the local free lattices. It matches the scalar cost in `w370318` with ordinary dimension, before division by $N$. Specializing the lattice gives the image inclusion for integral matrices since $t\Lambda_V\subset\Lambda_{tV}$. Equality can fail even for multiplication by $p$. For a rational subspace its ordinary reduction is defined over $\mathbf F_p$, hence replacing any residue matrix by its entrywise $p$th power preserves image rank by semilinearity. This is the ordinary instance of `w347031`. A marked torsion representation on its own does not produce the released subobject system, density, degree or approximation maps. A304 records the actual cost when tensoring integers fails to give the normalized product.

### Prime weights and powers

Let $G=\operatorname{Gal}(L/\mathbf Q)$ and $g$ a Frobenius above $p$. [M29208:47–58](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L47) defines `w761053`. In our notation its value is

$$
 w_L(c,p)=\begin{cases}
 1/|[g]|&p\nmid\Delta_L\text{ prime and }c\in[g],\\
 0&\text{otherwise}.
 \end{cases}
$$

Indeed $G$ is transitive on primes over $p$ and their Frobenius elements transform by conjugation. Fibres over the class have equal size. Thus a single element weight is a normalized class indicator, and `w844987` picks completely split primes. For $X=G/H$ and $p$ unramified in $L$, conjugation counting gives

$$
 \sum_{c\in G} w_L(c,p)\,1_H(c^j)
   =\frac{\#\operatorname{Fix}_X(g^j)}{|X|}.                               \tag{306.1}
$$

At $j=1$ the numerator is the number of degree-one primes of $L^H$, exactly [M48539:37](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48539.lean#L37), `w272371`. This handles nonnormal fields without putting them into a Galois-only input slot. For $L=B_m$, $L^H=F_m$ the numerator at **every** $j$ is A305. Alternatively, in (302.2) the six root coordinates transform as $z\mapsto v+\det(g)z$. At power $j$ the translation is $(1+d+\cdots+d^{j-1})v$ for $d=\det g$. In a single coordinate the number fixed is $\gcd(M,d^j-1)$ if that divisor divides the translation and zero otherwise.

The Artin branch actually uses these powers. In [M45704:23–27](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M45704.lean#L23), `w417772`, the correlation at $p,j$ pairs $f_\tau(u-j\log p)$ with $f_{c^j\tau}(u)$, summed over $\tau,c$ with weights $w_L(c,p)$ and integrated against $e^{-u}du$ with factor $\log p$. For $f_\tau=b_{\tau H}$ this is precisely $|H|$ times the coset correlation, by partitioning into right-$H$ fibres. The two linear masses each scale by $|H|$ so their product divided by $|G|$ has the same scaling with coset denominator $|X|$. In particular, if $b$ is supported at $H$ with time profile $a$, the term divided by $|H|$ equals

$$
 \log p\,\frac{N_{m,j}(p)}{[F_m:\mathbf Q]}
 \int_0^T a(u-j\log p)a(u)e^{-u}\,du
$$

for the preceding fields, $p\notin S$ and the source cutoffs $K_0<p,\ p^j\le e^T$. This is an exact evaluation of the form. It does not impose coset symmetry on the existential profiles in `w285283`.

The local polynomial in [M58662:25–45](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58662.lean#L25) is the determinant on inertia invariants for arithmetic Frobenius. For the complex permutation representation at good primes this is precisely the cycle polynomial of A305. For primes of $S$, A305.1 computes the actual inertia-invariant polynomial. The rational Tate lattice itself is not a finite-image complex Artin representation. Ramified-prime omission in `w761053` does not delete the ramified factors from the Artin definition. In particular all four odd Artin words of A301 are at primes in $S$. They ramify already in $B_3$ by the prime radicals, so those element weights are identically zero there.

### Exact dependency boundary

- [M40988:12–16](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M40988.lean#L12) and [M29208:27–39](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M29208.lean#L27) define the kernel below and two one-sided bounds. [M13249:24–37](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M13249.lean#L24) proves `w536640` for each fixed Galois field and $0<\delta<1/2$. For some $A\ge1$, for every $B$ and all sufficiently large $x$, a split prime $q$ in $[x^A,x^B]$ and element $c$ admit $qx(1-x^{-\delta})\le x'\le qx$ and truncation $Z\ge(qx)^2$. The upper bound with endpoint $x'$ is $4\log q/|G|+O(x^{-\delta})$. [M98999:12](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98999.lean#L12) gives `w238839` at $qx$ for every finite prime subset. The constants are not specified uniformly across fields by those quantifiers. [M64602:13](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M64602.lean#L13) states the prime-series continuation with pole removed, given the mass and split-prime hypotheses and that inequality. [M48857:15](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M48857.lean#L15) separates the degree-one terms of Dedekind zeta. [M58923:12](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M58923.lean#L12) is the all-fields reduction used in M13249.
- [M26845:13–18](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M26845.lean#L13) constructs `w257672` and supplies `w578280`. [M87040:11–17](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M87040.lean#L11) spells out the latter conclusion for number fields in `Type`, a nonvanishing analytic continuation of $(s-1)\zeta_L(s)$ to $\Re s>1/2$. Our finite number fields admit small models. With classical uniqueness and the completed zeta functional equation this puts all nontrivial zeros on the critical line. A307 uses this last assertion. The deduction runs **from** the zero theorem and cannot serve as its initial proof.
- [M05175:23–73](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M05175.lean#L23) passes to a Galois overfield over the rationals, compares the induced series, and uses the one-dimensional and general Brauer branches. Its `w986402`, defined at [M62342:18–28](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M62342.lean#L18), allows a denominator with critical-line zeros, with denominator one in dimension one. That alone would leave possible poles. [M86128:7–19](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M86128.lean#L7) uses the **additional** `w850815` of [M33881:28](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M33881.lean#L28), a quantitative family of bounded profiles and arithmetic comparison estimates. Via [M92361](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M92361.lean) it obtains `w285283` when [M98670:21](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M98670.lean#L21)'s analytic data exist. This is a quadratic inequality on selected separated profiles with mass and error terms [M45704:35–53](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M45704.lean#L35). See [M18124:13–29](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M18124.lean#L13) and [M20676:26–87](https://github.com/Deicyde/alpoge-dec14/blob/e4d4ff2f8631c051f6ddfc27bb8e47996bd4ff92/Arithmetic/project-zeros/src/P/M20676.lean#L26), especially the use at lines 46–49 and the invariant-space argument at 76–87. They distinguish `w934547` and the holomorphy conclusions `w165825` and `w305450`. No deduction of general Artin holomorphy from Dedekind ERH is used here.

## A307. Uniform endpoint for the exact kernel

**Conditional on Dedekind ERH for $L$**, as supplied by the attributed input in A306. Let $L/\mathbf Q$ be finite Galois of degree $N$ and $D=\log|\Delta_L|/N$. Let $\Sigma$ be a finite set of rational primes containing those ramified in $L$, and $R_\Sigma=\sum_{p\in\Sigma}\log p$. Write

$$
 H(u)=1-(1-u)_+^4,\qquad G_0(u)=\int_0^u H(v)\frac{dv}{v},\qquad
 k_X(t)=G_0(X/t)/X,\qquad E_L=4D+27+R_\Sigma.
$$

Values of the integrand at zero are immaterial. For **all** real $0<X\le Y$ and **every** $c\in\operatorname{Gal}(L/\mathbf Q)$,

$$
 \left|\sum_{p\notin\Sigma} w_L(c,p)\log p\,(k_X(p)-k_Y(p))
           -\frac4N\log(Y/X)\right|
 \le \frac{384}{35}E_L(X^{-1/2}-Y^{-1/2}).                         \tag{307.1}
$$

The sum is over rational primes. With $\Sigma$ exactly the ramified set this gives the released weights without exclusions. The upper bound also holds for any finite subset because the kernel difference is nonnegative. For $Y=qx$ and $X=x$ the estimate requires no splitting condition on $q$ and stays proportional to the scale difference down to $q=1$. The root discriminant, not the full discriminant logarithm, appears because the element weights are normalized.

### Proof of the smoothed input

We give details to control the constants and separate the classical input from the new comparison. Use Grenié and Molteni, [An explicit Chebotarev density theorem under GRH](https://arxiv.org/pdf/1709.07609), (1.1), (2.3)–(2.4), Lemmas 3.1–3.5 and (4.3), over base $\mathbf Q$. Denote their conjugacy class by $C=[c]$. At ramified primes they use the inertia average $\theta(C;p^a)$ in $[0,1]$. At unramified primes it is the indicator of $g_p^a\in C$. For $t>1$ their (4.3) is the integrated explicit formula

$$
 \frac{N}{|C|}\sum_{p^a\le t}\theta(C;p^a)\log p\,(t-p^a)
 =\frac{t^2}{2}-\sum_\rho\frac{\epsilon_\rho t^{\rho+1}}{\rho(\rho+1)}
   -t r_C+r'_C+\mathcal R_C(t).
$$

Here $a\ge1$, $|\epsilon_\rho|=1$, and the nontrivial zeros of $\zeta_L$ are counted with multiplicity. This is the cyclic-subgroup reduction to Hecke characters. It needs no nonabelian Artin holomorphy. The symbols $r_C,r'_C$ are the character sums of the constants in their (3.2), and $\mathcal R_C$ is the remainder from Lemma 3.5.

Put $d=\log|\Delta_L|$. For $\rho=1/2+i\gamma$, we have

$$
 Z:=\sum_\rho\frac1{|\rho(\rho+1)|}\le
 \sum_\rho\frac3{9/4+\gamma^2}\le d+3.
$$

The first comparison follows by squaring. The second is [Grenié–Molteni, Explicit smoothed prime ideals theorems under GRH](https://arxiv.org/pdf/1312.4465), (3.7) at 2. Indeed the Euler logarithmic derivative is nonpositive, the pole terms total 3 and the digamma terms together with $-N\log\pi$ are nonpositive ($\psi(1),\psi(3/2)<\log\pi$).

For clarity the resulting coarse bounds from the Chebotarev paper are

$$
 |r_C|\le 2d+12N,\qquad |r'_C|\le d+4N,\qquad
 |\mathcal R_C(t)|\le 2N t^{3/2}.
$$

In Lemma 3.3, $|2-\rho|=|1+\rho|$, so the zero part costs at most $2Z$. The prime term is bounded by $2N$ since $\sum_{n\ge2}\log(n)/n^2<2$ by integral comparison. The remaining terms cost at most $N+5/2$ by $0\le S_{\rm GM}\le N$. Lemma 3.4 gives the second bound using $\log(2\pi)+\gamma_{\rm Euler}-1<2$. For Lemma 3.5 use its **individual** character formula. The two positive series $f_1,f_2$ are each at most 1 by telescoping at 1. Also $|t\log t-t|\le t^{3/2}$ and $\log t+1\le t$. The nonnegative archimedean multiplicities $a_\chi,b_\chi$ sum over the cyclic characters to $N$ in total, and $a_\chi\ge\delta_\chi$. This gives the remainder bound by the triangle inequality.

After division by $N$ the error is at most $(4D+21)t^{3/2}$. To discard higher prime powers, the elementary Chebyshev bound $\psi_{\mathbf Q}(z)\le 3z$ follows by bounding the increment from $2^{k-1}$ to $2^k$ by $\log\binom{2^k}{2^{k-1}}$ and summing to the next power of two. At each prime the count of exponents at least two is at most twice the count at $\sqrt t$. Thus the total additional cost is at most $6t^{3/2}$. Remove the remaining primes in $\Sigma$ at cost $R_\Sigma t$. This proves

$$
 \left|\sum_{p\notin\Sigma}w_L(c,p)\log p\,(t-p)_+-\frac{t^2}{2N}\right|
 \le E_L\,t^{3/2}.                                                       \tag{307.2}
$$

For $0<t\le1$ it follows directly from the empty sum.

### Transfer to the released smoothing

The key sign survives **two** derivatives in the prime variable. With $u=X/t$,

$$
 k_X''(t)=\frac{H(u)+uH'(u)}{X t^2}
         =\frac{H(u)/u+H'(u)}{t^3}.
$$

Concavity of $H$ and $H(0)=0$ make both terms in the last numerator decreasing in $u$ (in the weak sense). Thus $W=k_X-k_Y$ has $W''\ge0$. Since $W=O(t^{-2})$ and $W'=O(t^{-3})$ at infinity,

$$
 W(p)=\int_p^\infty (t-p) W''(t)\,dt\ge0.
$$

By scaling and integration by parts,

$$
 \int_0^\infty t^{3/2} k_X''(t)\,dt
 = X^{-1/2}\int_0^\infty u^{-3/2}(H(u)+uH'(u))\,du
 =12\,\mathrm B(1/2,4)X^{-1/2}=\frac{384}{35\sqrt X}.
$$

The main term uses $\int_0^\infty W(t)dt=4\log(Y/X)$. Indeed integrating first up to $T$ leaves the integral of $G_0(u)/u^2$ from $X/T$ to $Y/T$, and $G_0(u)=4u+O(u^2)$ at zero. Tonelli applied to the nonnegative representation of $W$ gives both the weighted sum from the triangular sums and $\int W=\int t^2W''(t)dt/2$. Integrate (307.2) against $W''$. Its sign permits subtraction of the two error moments, giving (307.1).

## A308. Effective control of the entire sequence

Use $\Sigma=S$, $R_S=\log153510$. The only analytic assumption needed here is Dedekind ERH for $\mathbf Q,B_h,C_h$ at the depths used. For $Y>X>0$ define the positive prime measure

$$
 \nu_{X,Y}(\mathcal E)=\frac1{4\log(Y/X)}
 \sum_{\substack{p\notin S\\(Z_m(p))_{m\ge3}\in\mathcal E}}
     \log p\,(k_X(p)-k_Y(p)).
$$

Its total mass need not be exactly one. Let $\nu$ be the probability measure in A305. For every integer $H\ge3$ put

$$
 L_H=4(R_S+(7H-1)\log 2)+27+R_S,\qquad
 b_H=\frac{96}{35}L_H\frac{X^{-1/2}-Y^{-1/2}}{\log(Y/X)}.
$$

Then

$$
 \boxed{\quad\sup_{\mathcal E}|\nu_{X,Y}(\mathcal E)-\nu(\mathcal E)|
 \le 4H b_H+2^{1-7H},\qquad b_H\le \frac{48 L_H}{35\sqrt X}.\quad}        \tag{308.1}
$$

The supremum covers arbitrary unions of the countably many sequences, including events depending on arbitrarily high levels.

**Proof.** Each field used through $B_H$ is a Galois two-extension ramified only in $S$. The log root discriminant is at most $R_S+\log [L:\mathbf Q]$. Indeed the local different exponent is at most $e-1+e v_p(e)$ by the uniformizer Eisenstein polynomial after unramified base change (the nonzero derivative terms have distinct valuation classes modulo $e$). The odd primes are tame, and at 2 the extra contribution is at most $\log[L:\mathbf Q]$. Apply (307.1) at the identity to each splitting test and to $\mathbf Q$ for the total. Using (303.2), each costs at most $b_H$. Use two tests for the first row of A305 and at most four for each $3\le h<H$. The rest is contained in splitting in $B_H$ for both measures, so its absolute difference is at most $2^{1-7H}+b_H$ by positivity. This fits the displayed bound. The last inequality uses $1-e^{-u/2}\le u/2$ for $u>0$.

Taking $H=\max(3,\lceil(\log_2 X)/14\rceil)$ yields an explicit $O((1+\log X)^2/\sqrt X)$ bound for $X\ge1$ independent of $Y/X>1$. In particular this applies to the all-level event of density $1/2080768$. It is a smoothed estimate, with no passage to sharp prime cutoffs or arbitrary unbounded tests. The proof pays for just two nested splitting fields per level. It does not sum separate error estimates over their group elements.

## Scope of the transfer

Every observable above factors through the division and rational radical fields already available before A301. They form a subfield of the $K_R$ of A299. The higher central primitive cannot factor through that whole field by A298–299. Thus the missing strict714 reading is unnecessary for this transfer, and an algorithm using these observables as pointwise substitutes for the full primitive would fail. This is not a theorem that its single compact-support sum could never be found by a different argument. Retain the degree-128 field and the A301 reconstruction as a separate archived problem. A useful next test is whether the explicit integral comparison in A304 can be carried through nonaligned subobjects and multiple field operations with the same simultaneous degree budget. The exact coset correlation alone does not furnish the profiles or comparison estimates of M33881.
