# 17 — Ramified finite descent and a signed global spectral test

**Status:** classical finite Galois local systems through ramification, signed explicit formula and a restricted-support positivity estimate are established below. The analytic input is the classical Brauer–Hecke meromorphy and functional equation, not Artin holomorphy or GRH. The signed positivity criterion is proved directly. This is not an absolute cohomological realization and does not prove unrestricted positivity. Tracks F0.7–8.

**Attribution and inputs.** The local Euler factors, completed functional equations and meromorphic continuation used below are the classical Artin–Brauer–Hecke theory (see Neukirch, Brauer and the references to induction and completion in [ramified spectral background](../references.md#ramified-descent-and-global-spectral-benchmark)). The signed explicit formula and positivity criterion belong to Weil's tradition; Connes–Consani's treatment is a relevant comparison. The particular signed Artin form, local-system test and explicit support-dependent estimates below are derived in the stated conventions. See [cohomological and spectral programmes](../references.md#cohomological-and-spectral-programmes) for Deninger and Connes's broader precedents; no new absolute trace is asserted.

## RS1. Ramified descent of the separate Galois local system

Let $L/K$ be a finite Galois extension of number fields, $G=\mathop{\mathrm{Gal}}(L/K)$, and $\rho:G\to\mathop{\mathrm{GL}}(V)$ a finite-dimensional complex representation. Let $`j:\mathop{\mathrm{Spec}}K\to\mathop{\mathrm{Spec}}\mathcal O_K`$ and let $\mathcal V$ be the finite-monodromy local system on the generic point associated to $\rho$.

The quotient stack

```math
\mathcal X_L=[\mathop{\mathrm{Spec}}\mathcal O_L/G]
```

has the generic point $\mathop{\mathrm{Spec}}K$ and extends the finite étale descent model from Chapter 12 without falsely treating the ramified normalization as a torsor over the base scheme. Its geometric stabilizer at a geometric point over $v$ is the inertia group $`I_w\subset G`$ of a prime $w\mid v$. The constant sheaf with fiber $V$ and its equivariant action $\rho$ gives a local system on this stack. The coefficient modification maps of Chapter 12 commute with this *separate* group action. They do not have to serve as the noncommuting Galois Frobenius operators.

**Proposition RS1.** The direct image of the equivariant local system to $`\mathop{\mathrm{Spec}}\mathcal O_K`$ is $`j_*\mathcal V`$, with geometric fiber at $v$ canonically $`V^{I_w}`$ up to choice of the geometric lift. Its residue Galois action is the action of $`D_w/I_w`$, where $`D_w`$ is the decomposition group. This constructible sheaf and its local factors are independent of the chosen finite Galois splitting extension.

**Proof.** On the strict henselization of a local base at a geometric closed point, the finite normalization decomposes as the product of strict henselian local connected components. Their geometric closed points are a transitive $G$-set whose stabilizer is $`I_w`$: the decomposition group fixes the underlying prime, and the inertia subgroup fixes its residue embedding into the separable closure of the residue field. A section of the equivariant constant sheaf is a $G$-equivariant assignment of a vector to each component. Such assignments are precisely the vectors fixed by $`I_w`$ in a chosen component. Equivalently, on the generic point of the strict henselization the image of its Galois group in $G$ is $`I_w`$, giving the same invariants for the stalk of $`j_*\mathcal V`$. These identifications are compatible with restriction and with the residue Galois action. One can form the same equivariant assignments on étale neighborhoods, or use the adjunction map to $`j_*\mathcal V`$ and test it on geometric stalks. This proves the claimed sheaf identification. Because the generic local system and its direct image are intrinsic, refining $L$ does not change it. ∎

In characteristic zero the inertia projector is

```math
P_I=\frac{1}{|I|}\sum_{h\in I}\rho(h).
```

For a lift $`F_w\in D_w`$ of arithmetic Frobenius, $`P_I`$ commutes with $`\rho(F_w)`$, since $`F_w`$ normalizes $I$. Thus

```math
\mathop{\mathrm{tr}}(F_v^m\mid V^{I_w})
=\frac1{|I_w|}\sum_{h\in I_w}\mathop{\mathrm{tr}}\rho(F_w^m h),\qquad
F_v=\rho(F_w)|_{V^{I_w}}.
```

This expression is independent of the Frobenius lift. The Artin local determinant is consequently $`\det(1-(Nv)^{-s}F_v\mid V^{I_w})^{-1}`$ even at ramified places. Lower ramification groups $`G_i(w)`$ similarly give the usual Artin conductor exponent

```math
a_v(\rho)=\sum_{i\ge0}\frac{|G_i(w)|}{|G_0(w)|}\bigl(\dim V-\dim V^{G_i(w)}\bigr).
```

Each invariant dimension is the trace of the corresponding averaging projector. At a tame prime this reduces to $`\mathop{\mathrm{codim}}V^{I_w}`$. At a wild prime no integral exactness of this projector is asserted: dividing by $`|I_w|`$ can introduce denominators. An intrinsic integral absolute-shtuka category still has to explain this, rather than formally discard wild inertia.

### RS2. A nonabelian ramified test

Take the splitting field of $x^3-2$ over $\mathbb Q$ and its standard two-dimensional $`S_3`$ representation. At 2 the cubic is Eisenstein and gives ramification index 3, while adjoining the cube roots of unity is the unramified quadratic extension of $`\mathbb Q_2`$. Hence inertia is the subgroup of order 3 and the standard representation has no invariants. At 3 the substitution $x=y-1$ gives $y^3-3y^2+3y-3$, Eisenstein at 3. The quadratic cube-root-of-unity extension is ramified there, so the local index is divisible by 3 and 2, and is 6. Inertia is all of $`S_3`$ and again there are no invariants. The local Artin factors at 2 and 3 are therefore both 1.

At any other prime $p\equiv2\pmod3$, the cube map of the residue field is bijective, so the separable cubic has one root and an irreducible quadratic factor. Frobenius is a transposition, with standard trace zero. At 7, 2 is not a cube, the cubic is irreducible, and Frobenius is a 3-cycle with standard trace $-1$. These computations supplement the unramified examples in Chapter 12. They use actual inertia and decomposition groups, not commuting coefficient operators.

## RS3. Completed Artin functions and the signed explicit formula

We work over $\mathbb Q$; induction handles the classical functions over general number fields. Let $\rho$ be a finite-image representation, $`d_+,d_-`$ the dimensions of the two eigenspaces of complex conjugation, and $`N_\rho`$ the Artin conductor. Put

```math
\Gamma_{\mathbb R}(s)=\pi^{-s/2}\Gamma(s/2),\qquad
\gamma_\rho(s)=\Gamma_{\mathbb R}(s)^{d_+}\Gamma_{\mathbb R}(s+1)^{d_-},
```

```math
\Lambda_\rho(s)=N_\rho^{s/2}\gamma_\rho(s)L(s,\rho),\qquad
G_\rho(s)=\frac{\gamma'_\rho(s)}{\gamma_\rho(s)}.
```

We use the classical theorem of Brauer, by induction of one-dimensional characters and the completed Hecke functional equation ([Brauer 1947 and the analytic references](../references.md#ramified-descent-and-global-spectral-benchmark)): $`\Lambda_\rho`$ is meromorphic, is a quotient of entire functions of order at most one (remove possible poles of the completed Hecke factors first), and satisfies

```math
\Lambda_\rho(s)=W_\rho\Lambda_{\rho^\vee}(1-s),\qquad |W_\rho|=1.
```

This does not assume Artin holomorphy. The Euler product and gamma factors are nonzero and finite on $`\Re s>1`$; the functional equation gives the same on $`\Re s<0`$. Conjugation of the character gives $`\Lambda_{\rho^\vee}(s)=\overline{\Lambda_\rho(\bar s)}`$. Thus the signed divisor of the completion is in the closed critical strip and invariant, with signed multiplicities, under $z\mapsto1-\bar z$. Its absolute counting function is bounded by the sum of those of finitely many completed Hecke factors, so it has polynomial growth, and the sum of $|z|^{-2}$ outside a bounded set converges.

For $`g\in C_c^\infty(\mathbb R)`$ define the centered transform

```math
H_g(s)=\int_{\mathbb R}g(t)e^{(s-1/2)t}\,dt.
```

Write $`m_\rho(z)=\mathop{\mathrm{ord}}_z\Lambda_\rho`$ (positive at a zero, negative at a pole). Define the signed zero-side functional by $`Z_\rho(g)=\sum_z m_\rho(z)H_g(z)`$. The sum converges absolutely by rapid vertical decay in the strip and the counting bound.

**Theorem RS3.** For $`c>1`$,

```math
\begin{aligned}
Z_\rho(g)={}&\log N_\rho\,g(0)
+\frac{1}{2\pi i}\int_{\Re s=c}
  \bigl(G_\rho(s)H_g(s)+G_{\rho^\vee}(s)H_g(1-s)\bigr)\,ds\\
&-\sum_{p}\sum_{m\ge1}\frac{\log p}{p^{m/2}}
\left(\mathop{\mathrm{tr}}(F_p^m)g(m\log p)
+\overline{\mathop{\mathrm{tr}}(F_p^m)}g(-m\log p)\right).
\end{aligned}
```

Here $`F_p`$ acts on inertia invariants as in RS1. The finite-prime sum is finite for a compactly supported $g$. No unknown Artin poles have been suppressed: they occur with negative signed multiplicities in $`Z_\rho`$.

**Proof.** Integrate $`(\Lambda_\rho'/\Lambda_\rho)(s)H_g(s)`$ upward on $\Re s=c$ and downward on $\Re s=1-c$. The residue theorem gives the sum of orders of zeros and poles weighted by $`H_g`$. The passage to infinite height is justified by rapid decay of $`H_g`$ on the bounded vertical strip: the logarithmic derivatives of the finite product/quotient of order-one factors have polynomial growth on a sequence of horizontal sides avoiding their zeros and poles. For example, the genus-one Hadamard logarithmic derivatives are sums of terms $1/(s-z)+1/z$ plus the elementary polynomial and origin terms. In each interval of large heights of length one, exclude inverse-cubic neighborhoods of the imaginary parts of the zeros and poles with modulus at most twice that height, at both signs. The counting bound $O(T^2)$ makes the excluded length tend to zero. On the remaining horizontal sides the finitely many near terms have polynomial bounds and the far terms are bounded using $`\sum|z|^{-2}<\infty`$. This supplies such a sequence and makes the horizontal integrals tend to zero.

On the left boundary use the differentiated functional equation and substitute $s\mapsto1-s$. The difference of vertical integrals becomes the sum of the right-hand integrals with $`(\rho,H_g(s))`$ and $`(\rho^\vee,H_g(1-s))`$. On the right boundary,

```math
\frac{\Lambda_\rho'}{\Lambda_\rho}(s)
=\tfrac12\log N_\rho+G_\rho(s)
-\sum_{p,m\ge1}(\log p)\mathop{\mathrm{tr}}(F_p^m)p^{-ms}.
```

The series is absolutely convergent there, since all the eigenvalues on the invariant spaces have absolute value one. Fourier inversion gives

```math
\frac1{2\pi i}\int_{\Re s=c} H_g(s)x^{-s}\,ds=x^{-1/2}g(\log x),
```

and replacing $`H_g(s)`$ with $`H_g(1-s)`$ replaces $g(t)$ with $g(-t)$. The constant terms give $`\log N_\rho\,g(0)`$ and the dual character gives conjugate prime traces. This proves the formula. ∎

The formula is a classical spectral identity, here calibrated to the exact ramified local-system realization. It is not yet a cohomological trace formula from the proposed absolute geometry. At infinity it uses the usual completed gamma factors, not a newly constructed absolute local fiber.

## RS4. A signed positivity criterion, with a direct proof

For $`f\in C_c^\infty(\mathbb R)`$ let $\tilde f(t)=\overline{f(-t)}$, $`g=f*\tilde f`$, and $`F(s)=H_f(s)`$. Then

```math
H_g(s)=F(s)\overline{F(1-\bar s)},\qquad g(0)=\|f\|_2^2.
```

Let $`b_\rho=\dim V^G`$. Remove only the two expected simple pole contributions per trivial summand by defining the corrected signed divisor

```math
\mathscr D_\rho=\sum_z m_\rho(z)[z]+b_\rho([0]+[1]).
```

The positive form under investigation is

```math
Q_\rho(f)=Z_\rho(f*\tilde f)+b_\rho\bigl(H_{f*\tilde f}(0)+H_{f*\tilde f}(1)\bigr).
```

It is real by the reflection symmetry of the signed divisor.

**Theorem RS4.** For every finite-image $\rho$, the condition $`Q_\rho(f)\ge0`$ for every $`f\in C_c^\infty(\mathbb R)`$ is equivalent to $`\mathscr D_\rho`$ having only nonnegative multiplicities and being supported on $\Re s=1/2$.

**Proof.** The latter condition gives a sum of nonnegative terms $`m_z|F(z)|^2`$. We prove the converse in a slightly more general setting: let a discrete signed divisor in the closed strip have real integer multiplicities, polynomial absolute counting bound, and invariance under $\tau z=1-\bar z$. Remove points of zero net multiplicity.

If some point $`z_0=1/2+b+i\beta`$ with $b\ne0$ has nonzero multiplicity $m$, its distinct reflected point has the same multiplicity. Choose a polynomial $P(s)$ assigning value 1 at $`z_0`$, value $-\mathop{\mathrm{sign}}(m)$ at $`\tau z_0`$, and zero at every other divisor point with $|\Im z-\beta|\le1$. This is finite Lagrange interpolation. For $`T>0`$ consider

```math
F_T(s)=P(s)\exp\bigl(T((s-1/2-i\beta)^2-b^2)\bigr).
```

The exponential is 1 at both target points. Their combined quadratic contribution is $-2|m|$. All other points in the indicated band vanish. Outside the band, if $z=\sigma+it$, the exponential has modulus at most $\exp(T(1/4-(t-\beta)^2-b^2))$. For $T\ge1$ this makes the absolute tail tend to zero as $T\to\infty$, using polynomial growth of the polynomial and divisor count and summing a Gaussian majorant. The reflected point has the same imaginary part, so the same estimate bounds the product of the two transformed values. The quadratic sum for $`F_T`$ is therefore negative for large $T$.

If there is instead a negative multiplicity at a point on the critical line, set $b=0$, take $P$ equal to 1 at that point and zero at every other divisor point in the band, and use the same Gaussian. The target contribution is its negative multiplicity and the tail tends to zero.

To obtain actual compactly supported smooth tests, observe that $`F_T`$ is the centered transform of the smooth rapidly decaying function

```math
P(1/2-\partial_t)
\left((4\pi T)^{-1/2}\exp(-Tb^2-t^2/(4T)-i\beta t)\right).
```

This follows by the Gaussian integral and integration by parts. For fixed $T$, multiply that function by smooth cutoffs equal to 1 on $`[-R,R]`$, supported on $`[-2R,2R]`$, with the usual scaled derivative bounds. As $R\to\infty$, the transforms converge to $`F_T`$ uniformly on the closed strip with every fixed polynomial decay weight in the imaginary direction. Indeed each derivative of the omitted tail tends to zero in $L^1$ even after multiplication by $e^{|t|/2}$; integration by parts supplies the vertical decay. Polynomial counting then implies convergence in the weighted space of squared values summed against the absolute multiplicities of the divisor. By Cauchy–Schwarz and reflection invariance the quadratic sums converge as well. A sufficiently large cutoff consequently gives a compactly supported smooth test with strictly negative quadratic sum, contradicting positivity. ∎

For a nontrivial irreducible Artin representation $`b_\rho=0`$. Unrestricted positivity would imply that its completion has no poles anywhere, hence the finite $L$-function is entire (the reciprocal gamma factors are entire), and that its zeros in the critical strip lie on the critical line. For permutation representations, Artin formalism identifies the functions with Dedekind zeta functions; their trivial summand accounts for the two completion poles. Thus the same criterion would imply the extended Riemann hypothesis. This is a version of the classical Weil positivity principle, including signed pole multiplicities. The proof does not establish its inequality.

## RS5. An unconditional, restricted-support positivity estimate

There is nevertheless a useful finite-range benchmark that can be proved without assuming any target conjecture. Let $\rho$ be an actual finite-image representation of $`G_{\mathbb Q}`$ with no trivial summand. Set

```math
A_\rho=d_+\bigl(\log\pi-\Psi(1/4)\bigr)
+d_-\bigl(\log\pi-\Psi(3/4)\bigr),
```

where $\Psi=\Gamma'/\Gamma$ is the digamma function. If $f$ is supported in an interval of length $L$, define

```math
P_\rho(L)=2\sum_{p^m\le e^L}\frac{\log p}{p^{m/2}}
|\mathop{\mathrm{tr}}(F_p^m)|.
```

**Proposition RS5.** For every such $f$,

```math
Q_\rho(f)\ge \bigl(\log N_\rho-A_\rho-P_\rho(L)\bigr)\|f\|_2^2.
```

In particular the form is nonnegative on this entire support range if $`\log N_\rho\ge A_\rho+P_\rho(L)`$.

**Proof.** Here $`b_\rho=0`$. Shift the two gamma integrals of RS3 to $\Re s=1/2$ (there are no gamma logarithmic derivative poles in that region, and rapid decay justifies the shift). On the critical line $`H_g(1/2+iy)=|F(1/2+iy)|^2`$. Changing $y$ to $-y$ in the second integral gives

```math
\frac1{2\pi}\int_{\mathbb R}|F(1/2+iy)|^2\,
2\Re G_\rho(1/2+iy)\,dy.
```

For $`a>0`$, the digamma series implies $\Re\Psi(a+iy)\ge\Psi(a)$: each negative term has real part at least its value at $y=0$. Thus $`2\Re G_\rho(1/2+iy)\ge -A_\rho`$. Plancherel bounds the gamma integral below by $`-A_\rho\|f\|_2^2`$. The autocorrelation $g(t)$ vanishes for $`|t|>L`$ and satisfies $`|g(t)|\le\|f\|_2^2`$ by Cauchy–Schwarz. This bounds the absolute prime contribution by $`P_\rho(L)\|f\|_2^2`$, proving the result. ∎

This bound is deliberately elementary. It can be evaluated from finite Galois data and explicit gamma constants. It proves positivity for a specified class of tests, not for unbounded support. The conductor contribution may dominate finitely many prime terms but cannot justify dropping the remaining terms as $L$ grows.

### Example: an actual ramified nonabelian representation

Twist the standard $`S_3`$ representation of RS2 by the quadratic Dirichlet character modulo the prime 1009. The twist is irreducible, still nonabelian, and has $`d_+=d_-=1`$, since the character is even and complex conjugation acts on the original cubic roots by a transposition. It has no trivial summand. At 1009 the original representation is unramified, while the quadratic twist is tame with inertia acting by $-1$ on the two-dimensional space. Therefore its conductor is divisible by $1009^2$.

At 2 and 3 the twist is unramified and the invariant spaces remain zero. For $`L<\log13`$ the only other primes to test are 5, 7 and 11, with no higher powers in range. The standard traces at 5 and 11 are zero and that at 7 has absolute value one, unaffected in absolute value by the twist. Hence $`P_\rho(L)\le 2\log7/\sqrt7`$. The two gamma constants add to

```math
A_\rho=2\log\pi+2\gamma_{\mathrm{Euler}}+6\log2
```

by the digamma reflection and duplication identities. In particular

```math
2\log1009>A_\rho+2\log7/\sqrt7.
```

For an elementary verification, use $`\gamma_{\mathrm{Euler}}<1`$, $`\log\pi<1.4`$, $`\log2<0.7`$, and $`2\log7/\sqrt7<2`$, giving a right side below 11, whereas $`1009>3^6>e^6`$. RS5 proves strict positivity for every nonzero test supported in any interval of length less than $\log13$ for this specific representation. This is not a claim about all tests or its GRH.

## Remaining spectral problem

We now have a finite ramified realization with correct inertia invariants, a signed identity for completed Artin functions, a proof of the exact positivity criterion and a provable finite support range. These use established analytic continuation *as meromorphic functions*. They do not construct cohomology on absolute shtukas whose geometric trace is RS3. The remaining step is an independent structural argument forcing the form in RS4 to be positive for arbitrary support and all relevant representations, with the correction terms exactly identified. No conclusion to that effect follows from the regularized Euler determinant or from positivity on the finite test range.

[CP-142](../checkpoints/CP-142-artin-quotient-graphs.md) treats the actual quotient of the finite ramification graph. The quotient lattice is the integral intersection, while modular invariants can have extra wild classes. The correction is tame-exact, has a different-controlled bound in general, and has exact elementary divisors in a wild cyclotomic family. Norm and labelled quotient distances descend without replacing the graph by a split nerve; these are finite-local statements only.
