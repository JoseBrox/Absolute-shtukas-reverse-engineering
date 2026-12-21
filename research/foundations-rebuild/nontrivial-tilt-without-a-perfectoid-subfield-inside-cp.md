# Nontrivial tilt without a perfectoid subfield inside $\mathbf C_p$

**AP-007.19i.** For every prime $p$ there is a closed subfield $K\subset\mathbf C_p$ of residue field $\mathbf F_p$ and value group $\mathbf Z[1/p]$ with the following properties.

* The tilt $K^\flat$ contains an isometric copy of the completed perfection of $\mathbf F_p((t))$, with $v(t)=1$. The tilt's value group and residue field equal those of $K$. We do not assert that the embedded completed perfection is the whole tilt.
* $K$ has no perfectoid subfield. In particular the Fontaine homomorphism
  $\theta:W(\mathcal O_{K^\flat})\to\mathcal O_K$ is injective by [AP-007.19e](one-witt-relation-and-the-largest-perfectoid-subfield.md).

We use a tower of Eisenstein equations from Cais–Davis–Lubin, credited in §4. The first assertion and the absence of a perfectoid subfield are proved independently of 19e. The example separates nontriviality of the tilt from the existence of even one nonzero Witt relation **inside the completed algebraic closure of $\mathbf Q_p$**, where the irrational-value example of 19e §6 cannot occur. Here and below $v(p)=1$.

## 1. Two tests for a totally ramified tower

Let $K_0/\mathbf Q_p$ be finite, $K_{n+1}/K_n$ totally ramified of degree $p$, $K=\widehat{\bigcup K_n}\subset\mathbf C_p$, $e_n=e_0p^n$ the absolute ramification indices, $k$ the common residue field. For $n\ge1$ put
$$
          B_n=\mathcal O_{K_n}/p=k[T_n]/(T_n^{e_n}),
          \qquad T_n=\pi_n\bmod p
$$
for a uniformizer $\pi_n$. Indeed the residue coefficients have canonical lifts in the reduction of the maximal unramified subfield, and successive division by $\pi_n$ gives this description. The inclusions are injective modulo $p$ and $\mathcal O_K/p=\bigcup B_n$ by density.

Write $T_n=f_n(T_{n+1})$ in $B_{n+1}$, with $\deg f_n<e_{n+1}$. Its leading term at zero has degree $p$. Set
$$
    d_n=v(f_n'(T_{n+1})),\qquad c_n=e_{n+1}d_n,                      \tag{1}
$$
assigning value $1$ to zero in each truncated ring. Equivalently $c_n$ is one less than the first exponent not divisible by $p$ with nonzero coefficient, and is $e_{n+1}$ if there is none. These numbers are independent of the uniformizers. Derivatives are well defined since $p\mid e_n$ for $n\ge1$, and a change of uniformizer has unit derivative. In this tower the truncated derivative valuation is also the relative different valuation truncated at one: base change of relative differentials modulo $p$ gives $\Omega_{B_{n+1}/B_n}=B_{n+1}/(f'_n)\,dT_{n+1}$. This places the criterion alongside the classical different/deep-ramification criterion (see [Fesenko, §1.5](https://ivanfesenko.org/wp-content/uploads/2021/10/drm.pdf#page=6)); the proof below instead uses the explicit chain rule.

**Tests.**

1. $K$ is perfectoid if and only if $\sum_{n\ge1}d_n=\infty$. If the sum is finite, $K$ contains no perfectoid subfield.
2. If $c_n\to\infty$, the tilt contains an isometric copy of $\widehat{k((t))^{\rm perf}}$ with $v(t)=1/e_0$. In particular $K^\flat$ and $K$ have the same value group and residue field.

Use $\mathcal O_{K^\flat}=\varprojlim_{\mathrm{Frob}}\mathcal O_K/p$ and $K^\flat=\operatorname{Frac}\mathcal O_{K^\flat}$, including for fields which are not perfectoid. See [19e §1](one-witt-relation-and-the-largest-perfectoid-subfield.md#1-preliminaries) for the corresponding valuation and exact compatible powers.

## 2. Frobenius on the full reduction

In $B_m$, the kernel of $d/dT_m$ consists exactly of the $p$th powers since $k$ is perfect. For $m>n\ge1$ the chain rule gives
$$
   v\left(\frac{dT_n}{dT_m}\right)
                  =\min\left(1,\sum_{i=n}^{m-1}d_i\right).          \tag{2}
$$
Therefore $T_n$ has a $p$th root in $B_m$ exactly when the displayed sum reaches one. Divergence supplies roots for every generator, hence for every element of the union. Convergence leaves every sufficiently late generator without a root anywhere in the union. The value group is nondiscrete, so this proves the perfectoid criterion.

If $L\subseteq K$ is perfectoid, each compositum $LK_n\subseteq K$ is a finite extension of $L$, hence perfectoid by the finite extension theorem for perfectoid fields ([Scholze, *Perfectoid Spaces*, §3](https://doi.org/10.1007/s10240-012-0042-x)). Their union is dense in $K$. Every integral residue modulo $p$ then comes from one such field and has a $p$th root. This proves the last assertion of test 1. This density argument applies to every closed subfield of $\mathbf C_p$ with a dense algebraic subextension of $\mathbf Q_p$.

## 3. Compatible powers

Choose the uniformizers recursively from $\pi_1$ onwards. Given $\pi_n$, first use any uniformizer at level $n+1$ and split $f_n$ into the terms of degree divisible by $p$ and the remaining terms. The former part is the $p$th power of a polynomial in that uniformizer whose linear term is nonzero. Lift the polynomial's value to obtain the new $\pi_{n+1}$. Then
$$
                       v(\pi_n-\pi_{n+1}^p)\ge d_n .                 \tag{3}
$$
If the second part is nonzero the value is exactly $(c_n+1)/e_{n+1}$.

For $r\ge0$ form
$$
                   x_r=\lim_{n\to\infty}\pi_n^{p^{n-r}}
                      \qquad(n\ge\max(1,r)).
$$
The valuation of the difference of consecutive terms is at least
$$
        q^{\circ(n-r)}(d_n)
        =\min_{0\le j\le n-r}
           \left(j+\frac{c_n}{e_0p^{r+1+j}}\right),\qquad
                  q(s)=\min(ps,1+s).                               \tag{4}
$$
This follows by the binomial theorem and iteration, since for a fixed number of additions the smallest composite puts them last. The minimum tends to infinity if $c_n\to\infty$. Indeed terms with large $j$ are already large and each remaining term tends to infinity. Thus the limits exist, with $v(x_r)=1/(e_0p^r)$ and $x_{r+1}^p=x_r$.

The compatible residues give an element of tilt value $1/e_0$. Sending $t$ to it and using the copy of the perfect residue field $k$ gives the asserted isometric embedding by perfection and completeness. The tilt value group lies in that of $K$ by taking sharps and now contains $e_0^{-1}\mathbf Z[1/p]$, the entire group of the union, unchanged by completion. The residue field embeds into $k$ by the initial residue projection and contains $k$.

## 4. Explicit equations from Cais–Davis–Lubin

This recurrence is that of [Cais–Davis–Lubin, *A characterization of strictly APF extensions*, Example 4.2, p. 428](https://www.numdam.org/article/JTNB_2016__28_2_417_0.pdf#page=13), with indices shifted by one. The choice below $a_n=n+1$ is exactly their example (1), with $s_j=j$ and $j=n+1$. They prove bounded upper breaks and failure of the APF property. We use the derivative criterion and the compatible-power argument above, not an implication from non-APF alone.

Take $K_0=\mathbf Q_p$, $\pi_0=p$, choose positive integers $a_n$, and recursively take any root $\pi_{n+1}$ of
$$
                     X^p+\pi_n^{a_n} X-\pi_n=0                      \tag{5}
$$
in $\overline{\mathbf Q}_p$, with $K_{n+1}=K_n(\pi_{n+1})$. The equation is Eisenstein at each stage. Differentiating modulo $p$ for $n\ge1$ gives
$$
      (1-a_n T_n^{a_n-1}T_{n+1})\frac{dT_n}{dT_{n+1}}=T_n^{a_n}.
$$
The parenthesis is a unit. Thus
$$
                d_n=\min(1,a_n/p^n),\qquad
                c_n=\min(p^{n+1},p a_n).
$$
In this family the uniformizers in (5) already satisfy (3). We obtain a nontrivial tilt and no perfectoid subfield whenever
$$
                       a_n\longrightarrow\infty,\qquad
                       \sum_n a_n p^{-n}<\infty .
$$
In particular **$a_n=n+1$ works at every prime**, including $2$. For an explicit root obstruction uniform in the prime, $\sum_{n\ge4}d_n\le\sum_{n\ge4}(n+1)/2^n=3/4$, so the literal $T_4$ never gets a root modulo $p$ in any later stage or in the completion. This proves the assertions at the start. In contrast $a_n=p^n$ gives perfectoid fields by test 1, corresponding to their example (3).

## 5. Scope

For the distinction between the two hypotheses compare the [withdrawn preprint of Shahoseini and Kedlaya](https://arxiv.org/abs/2210.08567) and [Theorems 1.6 and 2.7 in its first version](https://arxiv.org/pdf/2210.08567v1#page=4), which specifically assert perfectoidness for a complete subfield of $\mathbf C_p$ when the tilt is not algebraic over $\mathbf F_p$. The tilt element of positive value here is necessarily transcendental over $\mathbf F_p$, so this is a direct counterexample to that earlier statement. The argument here uses neither its maximal-subfield claim nor any inference from its withdrawal. We make no priority claim. In the coefficient geometry, the example explains why even a whole family of compatible powers with the expected values and residue field need not supply the Witt relation of [19e](one-witt-relation-and-the-largest-perfectoid-subfield.md). It is a field example. No realization by the original signed marks is asserted.
