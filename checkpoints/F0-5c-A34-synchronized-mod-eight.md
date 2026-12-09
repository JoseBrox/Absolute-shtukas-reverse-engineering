# A195. A global modulus-sixteen representative with an everywhere integral modulus-eight reduction

**Theorem.** Every $c\in I_4$ on the weight-four fiber $E_{96/215}$ has a **single global** representative $y\in H^1(G_{\mathbf Q,S},L/16)$ whose complete reduction $y_8\in H^1(G_{\mathbf Q,S},L/8)$ lifts to $H^1(\mathbf Q_v,L)$ at every place $v$. Its pure fourth-power triple is the canonical one selected by $v_5(C)=0$. This strengthens the separate local tests on residuals and characters: one can synchronize the remaining mod-eight coordinates using four explicit global corrections. It leaves the global mod-32 lift undetermined.

Begin with any global $y$ with residual $c$ and the canonical triple; CB79 and the tame selector give one. At five and seventeen choose an integral local cocycle with the same residual and all three pure fourth-power contractions, as in the companion exact tame calculation. The difference $w$ between their full mod-eight reductions is represented by its two Tate-generator values $(Y,X)$. The ten coordinates are even because the residual representation is trivial. On each generator the extreme coordinates vanish modulo eight, and the diagonal contraction $4w_1+6w_2+4w_3$ vanishes as well. Since all three global fourth-power characters vanish on the difference, this statement is independent of the chosen elliptic frame. Thus each five-vector has the form
$$
          (0,\,2a,\,4b,\,2c',\,0)\pmod 8 .
$$
Denote the cleared integral $5$-by-$10$ Tate relation at $p$ by $R_p$. Both local inputs come from modulus sixteen. Hence $R_p w$ is divisible by sixteen for any integer lift of $w$, as $R_p$ is even. The exact obstruction to lifting the difference integrally is
$$
             \sigma_p(w)=[R_pw/8]\in
             \mathbf Z_2^5/R_p\mathbf Z_2^{10}.
$$
Indeed the correction $w+8z$ satisfies the complete integral cocycle equation exactly when $R_pz=-R_pw/8$. Passing to cohomology leaves this criterion intact because local coboundaries modulo eight are reductions of integral coboundaries.

The elementary divisors of $R_p$ over $\mathbf Z_2$ are $(2,2,4,4,4)$ at five and $(2,2,4,8,16)$ at seventeen. For each of the $32^2$ pairs of five-vectors above, retain those satisfying $R_pw=0\bmod16$ and take $\sigma_p(w)$. The resulting groups are $(\mathbf Z/2)^2$ at five and $\mathbf Z/4\oplus\mathbf Z/2$ at seventeen. At $3,7,43$ all five elementary divisors equal two. Consequently any local mod-eight class there which comes from modulus sixteen already lifts integrally by the same criterion. At two use CB72's exponent-two local $H^2$; at infinity use the exponent of positive-degree cohomology of the order-two group. Away from the bad places unramified classes lift by their Frobenius values.

It remains to remove the two defects at five and seventeen with a global correction. Write $\lambda=1290,\mu=25585$ for the squareclasses. The following triples $(a,b,w)$ specify global mod-four cocycles
$$
    u=e_1\kappa_4(a)+e_3\kappa_4(b)+2e_2\chi_w .
$$

| $a$ | $b$ | $w$ |
|---:|---:|---:|
| 1 | 86 | 1290 |
| 1 | 119 | 1290 |
| 2 | 2 | 30 |
| 34 | 1 | 25585 |

Each $u$ lifts globally to coefficients modulo eight. By [CB72](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/50-actual-dyadic-selmer-lifting.md) and [CB73](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/52-exact-global-modulus-eight.md), the three possibly nonzero boundary components are $(\lambda,b)+(\lambda,w)$, $(\mu,a)+(\lambda,b)+(-1,w)$, and $(\mu,a)+(\mu,w)$. The checker verifies vanishing at all seven places. The global degree-two mod-two group injects into their local sum. Take any such lift and multiply it by two by the coefficient inclusion into $L/16$. Its mod-eight representative is exactly $2u$, regardless of the choice of lift. The resulting global correction has zero residual and zero triple because $2e_1,2e_3,4e_2$ all vanish modulo eight on each marked pure fourth power.

The four resulting correction columns jointly generate the entire $4\cdot8=32$ element defect group. For reproducibility, in a Tate frame prescribed by the Legendre cusp and Tate-to-marked basis change of [CB77](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/f9d3f3bba1fc0000b550c33fa067bb01a4386497/research/grh-comparison/check_strict_sixty_four.py), compute the two Kummer values of a rational $d$ as $v_p(d)$ on inertia and the quartic residue exponent of its unit part divided by the unit part of $t_p^{v_p(d)}$ on Frobenius. The latter is the discrete logarithm in $\mathbf F_p^\times$ relative to a primitive generator, reduced modulo four. Here $p=5,17$, so $\mu_4$ is unramified and all needed residue exponents are defined. The Tate square root has unit part represented by either sign of the small Legendre cusp divided by $16$ modulo $p$ (the Tate expansion has unit correction $1\bmod p$). The calculation covers *both* parameter signs at each prime, as well as independent odd changes of generators for the quartic values on Frobenius and inertia. Any change in the integral elliptic frame that is trivial modulo two multiplies both odd dual columns modulo four by its odd determinant, by the transpose symmetric derivative of CB73; this too is covered by the unit signs. The $4e_2$ term only uses the mod-two frame. The 64 simultaneous sign choices all give the same surjectivity conclusion. The [exact synchronizer](../computations/A34/check_full_mod_eight_synchronization.py) computes every defect, recomputes the elementary divisors by exact rational elimination with odd denominators, and enumerates each four-column subgroup.

Subtracting an integral combination of these four global corrections from $y$ gives the asserted global representative. This identifies the residual image of the globally mod-sixteen, everywhere locally integral-mod-eight classes exactly with $I_4$. Agreement modulo eight places no constraint on the final mod-sixteen digit needed to lift globally to thirty-two.

**Exact global fine-boundary corollary.** Let \(B_{\rm fine}=\ker(H^2(G,L)\to\bigoplus_v H^2(G_v,L))\). For the ordinary integral connecting map \(\delta_2:H^1(G,L/2)\to H^2(G,L)[2]\), one has the equality
\[
                      \delta_2(I_4)=4 B_{\rm fine}[8].
\]
Indeed the synchronized \(y_8\) satisfies \(\delta_8(y_8)\in B_{\rm fine}[8]\) and naturality gives \(\delta_2(c)=4\delta_8(y_8)\). The left hand space has dimension \(9-(5+r)=4-r\), by exactness. By Poitou–Tate \(B_{\rm fine}=K_1^\vee\) and its free rank is \(u=r-2\). [A183](F0-5c-A34-fine-divisibility.md) gives exactly two factors of \(K_1\) of length at least three, including its divisible factors. Hence the number of finite cyclic factors in \(B_{\rm fine}\) of length at least three is \(2-u=4-r\), the dimension of the right hand side. This proves equality and identifies the entire residual obstruction at this level inside the fine boundary.
