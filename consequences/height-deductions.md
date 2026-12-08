# Conditional height deductions

**Status:** mathematical implications of explicitly assumed intended statements, not independent proofs of those statements. Tracks D1 and D2. Source filenames refer to the public statement release in [references](../references.md).

The height, discriminant and counting-function framework belongs to Vojta's Diophantine–Nevanlinna theory; see [Arakelov slopes and Diophantine geometry](../references.md#arakelov-slopes-and-diophantine-geometry). D1 and D2 are deductions from the indicated assumed statements, not new proofs of abc or of the effective Subspace Theorem.

## D1. From bounded-degree Vojta to rational abc

Assume the usual bounded-degree Vojta inequality for smooth projective curves, with coefficient one on the normalized logarithmic discriminant, arbitrary positive height error, and a proper closed exceptional set. This is the intended fixed-degree part of VojtaConjecture.

Let $a+b=c$ be a positive coprime triple. Fix $m\ge4$, set $u^m=a/c$, $v^m=b/c$, and take $K=\mathbb Q(u,v)$, of degree at most $m^2$. The point $(u:v:1)$ lies on the smooth Fermat curve

```math
U^m+V^m=W^m.
```

Its canonical divisor is $(m-3)$ times a hyperplane divisor. Applying the assumed Vojta inequality with empty boundary, and with error $`\eta h_{\mathcal O(1)}`$, gives

```math
(m-3-\eta)h(u:v:1)\le d_K+C_{m,\eta}.
```

A proper closed subset of a projective integral curve is finite, so its points of the allowed degree can be absorbed into the constant. Height functoriality under coordinatewise $m$-th powers gives $mh(u:v:1)=\log c$.

The extension is unramified away from primes dividing $mabc$: outside these primes the two Kummer equations are finite étale over the local integers. At primes dividing $abc$ but not $m$, adjoining the $m$-th roots of unity and the two radicals gives a tame extension (the roots of unity of order prime to the residue characteristic generate an unramified local extension, and the Kummer degrees divide powers of $m$). A subextension remains tame. The normalized discriminant contribution at each such prime is at most $\log p$, by the tame different formula. At the finitely many primes dividing $m$, the local different is bounded in terms of the bounded field degree and the fixed prime. Hence

```math
d_K\le\log\mathop{\mathrm{rad}}(abc)+O_m(1).
```

Combining gives

```math
\left(1-\frac{3+\eta}{m}\right)\log c
\le\log\mathop{\mathrm{rad}}(abc)+O_{m,\eta}(1).
```

Taking $m$ large enough yields every abc exponent $1+\epsilon$. This deduction does not by itself compute Vojta's exceptional set or effective constants. To obtain explicit constants, audit the effective formulation, local height moduli and exceptional polynomial data.

## D2. Effective S-unit equation bound

Assume the intended EffectiveSubspace statement: for a list of $R$ linear forms in $r$ variables, locally independent frames, parameter $n$, number field of degree $d$ and finite set $S$, the threshold is

```math
B=\mathop{\mathrm{singleBound}}(r,R,d,n)
(1+\text{listHeight}+\log|\mathop{\mathrm{Disc}}K|+\sum_{v\in S}\log Nv),
```

where the explicit integer function singleBound is given in the release. Above this threshold, if the normalized product of local forms is at most $\exp(-(r+1/(n+1))d h(x))$, there is a nonzero relation $y\cdot x=0$ of absolute projective height at most $4^r(r+1)^2(1+\text{listHeight})$.

Consider $u+v=1$ with $u,v$ nonzero $S$-units. Use forms $X,Y,X+Y$; each has affine coefficient height zero. At each finite prime in $S$ and every infinite place use $X+Y$ and the smaller of $X,Y$ in absolute value. They are linearly independent. At that place the normalized local product is

```math
\frac{\min(|u|,|v|)}{\max(|u|,|v|)^2}
=\frac{|uv|}{\max(|u|,|v|)^3}.
```

Outside $S$ and the infinite places both units have absolute value one. Including complex weights, the product formula for $uv$ makes the total normalized product $\exp(-3d h(u:v))$. Thus the hypothesis holds for $r=2,R=3,n=0$.

If $`h(u:v)>B`$, the assumed theorem gives $`y_1u+y_2v=0`$ with $`h(y_1:y_2)\le144`$. Since $`(u:v)=(-y_2:y_1)`$, we conclude

```math
h(u:v)\le\max(B,144),
```

where now

```math
B=\mathop{\mathrm{singleBound}}(2,3,d,0)
(1+\log|\mathop{\mathrm{Disc}}K|+\sum_{v\in S}\log Nv).
```

For $u+v=1$, the projective pair uniquely determines the affine solution. This is an effective finite search by Northcott's theorem and exact arithmetic. It is not a practical complexity estimate, and effective S-unit methods also exist independently of this assumption.
