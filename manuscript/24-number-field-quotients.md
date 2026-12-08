# 24 — Number-field quotient degrees and higher-rank comparison budgets

**Status:** exact unconditional adelic lattice identities for relaxed logarithmic evaluations, including nonprincipal common factors, all number fields and higher-rank relations. The lower slope theorem is still open. Track F0.5c and F0.6. These objects relax the Leibniz restrictions of Chapter 18; they are not a construction of a universal arithmetic derivation on a number field.

**Attribution.** This is an ideal-theoretic extension of the test lattice in Chapter 18, whose relation-specific derivative background is due to Pasten. The determinant/degree/Plücker and quotient-metric formalism belongs to standard Arakelov theory; see [Arakelov slopes](../references.md#arakelov-slopes-and-diophantine-geometry). The different formulas are classical (Serre, *Local Fields*, Ch. III §6). For the established conditional fixed-curve abc-to-Vojta route, see Belyi and Van Frankenhuysen ([references](../references.md#formal-coefficient-covers-and-window-certificates)); the relaxed lattice constructed here is not a new unconditional proof of either conjecture.

## NF1. An intrinsic ideal-theoretic quotient

Let $K$ be a number field of degree $d$ and $a,b,c\in K^\times$ with $a+b=c$. No integrality or principality assumption is imposed on the common fractional ideal

```math
\mathfrak g=(a,b,c).
```

Write $\mathfrak a=(a)\mathfrak g^{-1},\ \mathfrak b=(b)\mathfrak g^{-1},\ \mathfrak c=(c)\mathfrak g^{-1}$. These are pairwise coprime integral ideals: at every finite prime the minimum valuation of the three entries is attained at least twice, by the additive relation. Let $`D_a,D_b,D_c`$ be their reduced radical ideals and $`D=D_aD_bD_c`$. Put $`J_a=D_a^{-1}`$ and similarly $`J_b,J_c`$. Define

```math
L=\ker\left(J_a\oplus J_b\oplus J_c
 \xrightarrow{(a,b,-c)}\mathfrak g\right),\qquad
\Delta=\mathcal O_K(1,1,1)\subset L.
```

The row map is onto $\mathfrak g$, as can be checked at each DVR: $`aJ_a,bJ_b,cJ_c`$ are contained in $\mathfrak g$, and at least two of these ideals attain its valuation. The diagonal lattice is saturated, since the intersection of $`J_a,J_b,J_c`$ is $`\mathcal O_K`$. Let $`T_K=L/\Delta`$, a projective rank-one module.

Equip each embedding with the standard Euclidean or Hermitian norm on the three coordinates, the induced subspace metric on the kernel, and the orthogonal quotient metric on $`T_K`$. Finite lattices are the actual modules above. This metric is invariant under common scaling of $a,b,c$ (the relation and the ideals $`J_i`$ do not change). Absolute degrees use the conventions of Chapter 0, with finite ideal norms and the usual Archimedean multiplicities.

**Theorem NF1.** The map $`w(x)=x_b-x_a`$ identifies $`T_K`$ with the fractional ideal

```math
\mathfrak c D^{-1}\subset K.
```

At every infinite embedding its operator norm on $`L\otimes K_v`$ is

```math
\|w\|_v=\frac{\sqrt3\,|c|_v}
{\sqrt{|a|_v^2+|b|_v^2+|c|_v^2}}.
```

In particular the identification is compatible with the quotient metric in which $z\in\mathfrak cD^{-1}$ has norm $`|z|_v/\|w\|_v`$.

**Proof.** The kernel of $w$ in the rational relation plane is the diagonal line; its intersection with $L$ is $\Delta$. Over a finite DVR scale the relation row locally to make the minimum valuation zero. At a prime not dividing $D$, the coordinates and allowed values are units and integral respectively, and arbitrary integral differences are obtained (solve for the third coordinate). If the prime divides $\mathfrak a$, respectively $\mathfrak b$, the other two row entries are units. Set $`x_b=0`$, respectively $`x_a=0`$, and choose $`x_a=-w`$, respectively $`x_b=w`$, with $w$ in the inverse maximal ideal. The relation gives an integral $`x_c`$ because the offending row entry has positive valuation. This proves image equal to the inverse maximal ideal in these cases. If the prime divides $\mathfrak c$ to exponent $`e>0`$, then $a,b$ are units and $`x_a,x_b`$ integral. The relation is equivalent to $`a(x_b-x_a)=c(x_b-x_c)`$, forcing $w$ to have valuation at least $e-1$. Conversely set $`x_b=0,x_a=-w,x_c=-aw/c`$ to obtain every such difference. These four valuations prove the ideal identity without choosing a global generator of $\mathfrak g$.

At an infinite embedding the squared norm of the row $(-1,1,0)$ restricted to the orthogonal complement of the row $(a,b,-c)$ equals

```math
2-\frac{|b-a|^2}{|a|^2+|b|^2+|c|^2}
=\frac{3|c|^2}{|a|^2+|b|^2+|c|^2}.
```

This uses $c=a+b$ and is valid for complex entries. The kernel is exactly the diagonal, so the induced linear functional on the quotient has that norm. ∎

## NF2. Exact degree including the different

Let

```math
h_2(a:b:c)=d^{-1}\left(-\log N\mathfrak g+
\sum_{v\mid\infty} n_v\log\sqrt{|a|_v^2+|b|_v^2+|c|_v^2}\right).
```

This is the Euclidean projective height and lies between the usual maximum-norm height $h$ and $h+\frac12\log3$. Let $`r_K=d^{-1}\log N D`$. By the product formula and NF1,

```math
\boxed{\widehat{\deg}_{\mathrm{norm}}T_K=r_K-h_2(a:b:c)+\tfrac12\log3.}
```

Indeed the degree of the ideal $\mathfrak cD^{-1}$ with ordinary infinite norms is $`d^{-1}(-\log|N_{K/\mathbb Q}c|+\log N\mathfrak g+\log N D)`$. The quotient metric adds $`d^{-1}\sum_{v\mid\infty}n_v\log\|w\|_v`$. The $c$-norm terms cancel. No choice of generators or unit representatives is needed.

Now tensor by the inverse different with its ordinary infinite absolute-value metric, and write $`\mathcal T_K=T_K\otimes\mathfrak D_{K/\mathbb Q}^{-1}`$. Its degree is exactly

```math
\boxed{\widehat{\deg}_{\mathrm{norm}}\mathcal T_K=r_K+d_K-h_2(a:b:c)+\tfrac12\log3.}
```

The inverse different here is a projective rank-one ideal, not the generic rank-zero Kähler differential module. The identity is a normalization of the *relaxed* comparison; it does not turn it into the missing absolute differential.

For every fixed degree bound, the lower slope statement

```math
\widehat{\deg}_{\mathrm{norm}}\mathcal T_K\ge-\epsilon h(a:b:c)-C_\epsilon
```

for every $`\epsilon>0`$ is equivalent, by the displayed identity and the bounded comparison of heights, to the bounded-degree number-field abc inequality with reduced conductor plus normalized discriminant. Constants are uniform in the same field-degree range in both formulations. This is not a deduction from the rational abc conjecture. The identity extends the rational test object; the uniform slope estimate remains open over both the rationals and general fields.

### NF3. Exact extension defect

Under a finite field extension $E/K$, each primitive coordinate ideal pulls back and its positive support pulls back set-theoretically. Thus $`D_E`$ is the reduced inverse image of $D$. The projective heights $`h_2`$ and $h$ are unchanged after degree normalization. Chapter 2 gives the conductor-plus-different identity; consequently

```math
\widehat{\deg}_{\mathrm{norm}}\mathcal T_E-\widehat{\deg}_{\mathrm{norm}}\mathcal T_K
=[E:\mathbb Q]^{-1}\sum_{w}E_w\log Nw\ \ge0,
```

where $`E_w`$ is the wild/outside-boundary different excess of L3. Equality holds for tame extensions unramified outside the support of $D$. This is an equality of normalized degrees, not an unqualified base-change isomorphism of the relaxed integral lattices: at ramified primes the inverse radical is reduced anew.

The standard stable genus-zero metric comparison of Chapters 13–14 identifies the four-pointed cotangent height with $h(a:b:c)+O(1)$ over number fields as well, by applying the local radius comparison to $a/c$ and the bounded difference between its height and the projective triple height. Thus a genuine lower slope theorem for $`\mathcal T_K`$ would give GP in this four-pointed case. Chapter 16 then gives the appropriate fixed-curve Vojta implication from the more general GP. An extension from the four-pointed case to fixed hyperbolic curves is also known by Belyi-map methods (Van Frankenhuysen, *The ABC Conjecture Implies Vojta's Height Inequality for Curves*, JNT 95 (2002), 289–302). This known reduction requires the corresponding abc input over number fields and does not provide the uniform moving-moduli GP bound.

## NF4. Higher rank: exact Plücker budget

The preceding construction also exposes the determinant cost of coupling multiple linear relations. The following proposition applies to arbitrary number fields and does not use a conjectural height inequality.

Let $m\ge3$, let $A\in K^{s\times m}$ have full row rank $1\le s\le m-2$ with $A\mathbf1=0$, and give the source $K^m$ its standard Archimedean Euclidean metrics. Choose squarefree integral ideals $`D_1,\dots,D_m`$ with no common prime divisor. Put $`E=\oplus_i D_i^{-1}`$, $`I_A=A(E)\subset K^s`$, $`L_A=\ker(A|_E)`$, and $`T_A=L_A/\mathcal O_K\mathbf1`$. These are projective modules, and the diagonal is saturated because $`\bigcap_i D_i^{-1}=\mathcal O_K`$. Give the image and the final quotient their orthogonal quotient metrics.

For column sets $J$ of cardinality $s$, write $`a_J=\det A_J`$. Define fractional ideals

```math
I_0=\sum_J a_J\mathcal O_K,\qquad I_1=\sum_J a_J\prod_{j\in J}D_j^{-1}.
```

They are nonzero and $`I_1\supset I_0`$. Let $`h_{2,\mathrm{Pl}}(A)`$ be the absolute Euclidean projective height of the Plücker vector $`(a_J)_J`$.

**Theorem NF4.**

```math
\widehat{\deg}_{\mathrm{norm}}T_A
= \frac1d\sum_i\log ND_i-h_{2,\mathrm{Pl}}(A)
-\frac1d\log(NI_0/NI_1)+\tfrac12\log m.
```

At each finite prime $v$, put $`B_v=\{i:v\mid D_i\}`$. The local gain in the image determinant is exactly

```math
e_v=\min_{J:a_J\ne0}\mathop{\mathrm{ord}}_v(a_J)
-\min_{J:a_J\ne0}\bigl(\mathop{\mathrm{ord}}_v(a_J)-|J\cap B_v|\bigr).
```

It lies between zero and $`\min(s,|B_v|)`$. In the displayed degree formula the net reduced budget at $v$ is $`|B_v|-e_v`$.

**Proof.** The determinant ideal of $`I_A`$ is $`I_1`$ in the standard determinant frame of $K^s$: exterior products of columns multiplied by generators of their respective fractional ideals generate exactly that ideal. This can be seen locally over a DVR by choosing generators and using the maximal-minor description of the determinant of an image lattice; gluing gives the formula. Its valuation is the second minimum above. The stated bounds follow by subtracting an integer between zero and $`\min(s,|B_v|)`$ from every term in the first minimum.

At infinity, the quotient metric on $K^s$ via $A$ has determinant norm $`\det(AA^*)^{-1/2}`$ in the standard frame, by singular-value decomposition. By Cauchy–Binet the factor $`\sqrt{\det(AA^*)}`$ is the Euclidean norm of the Plücker vector. Hence the image degree is $`h_{2,\mathrm{Pl}}(A)+d^{-1}\log(NI_0/NI_1)`$. The source degree is $`d^{-1}\sum_i\log ND_i`$. Exact sequences of metrized projective lattices with induced subspace and quotient metrics have additive degrees (choose local integral bases and orthogonal real splittings on determinant lines). Subtracting the image degree gives the kernel degree. The diagonal has degree $-\frac12\log m$, since its primitive generator has infinite length $\sqrt m$ at every embedding. Subtracting it proves the formula. ∎

For a single relation with nonzero coefficients summing to zero, choosing $`D_i`$ from the primitive coordinate ideals gives $`e_v=0`$ at every prime: every scaled column with positive valuation loses at most one, and a unit column remains. NF4 then specializes to NF2 for the triple, and in higher dimension counts each nonunit coordinate once. For simultaneous relations, the Plücker correction $`e_v`$ is an exact test of any proposed local determinant gain.

**Important slope distinction.** NF4 computes total degree, not the least quotient slope. Appending $q$ trivial orthogonal summands to a negatively graded line makes the average degree approach zero but leaves the same negative rank-one quotient. Thus growing dimension and control of the average degree alone cannot prove the required lower bound for $`T_K`$. To use a genuinely higher-rank interpolation object one needs a lower bound for the slopes of its relevant nonzero quotients, or an explicitly constructed map with independently bounded metric distortion.

These formulas provide the exact finite and Archimedean accounting for such a proposal. They do not prove a global semistability or positivity statement for these modules. In particular the higher-rank construction does not close F0.5c.
