# 19 — Explicit uniform Archimedean comparison in genus one

**Status:** explicit unconditional uniform comparison for smooth genus-one marked curves, including arbitrarily many omitted marks. No conductor inequality is asserted. Track F0.5d. Uses S4 and M3, plus classical complex elliptic uniformization. This removes the qualitative compactness constant in this genus.

Let $E/\mathbb C$ be an elliptic curve with origin $P$, and distinct omitted points $`Q_1,\ldots,Q_n`$ away from $P$ (possibly $n=0$). Let $z$ be the uniformizing parameter with $E(\mathbb C)=\mathbb C/\Lambda$. Denote the length of a shortest nonzero period by $`s>0`$. If $`z_i`$ is any lift of $`Q_i`$, write $`d_i=\mathop{\mathrm{dist}}(z_i,\Lambda)>0`$, and put

```math
d=\min(s,d_1,\ldots,d_n),
```

with the convention $d=s$ when there are no omitted marks.

**Theorem ELL.** For the pole band $2,3,4$ of genus one, a normalized marked disc exists with scale in the $z$ frame of absolute value at least $d/128$. In any reference cotangent frame $dt$,

```math
\frac{e^{-2\pi}}{512}\|dt\|_{\mathrm{W}}
\ \le R_{\mathrm{band}}(t)\le 8\|dt\|_{\mathrm{W}}.
```

The lower bound can be realized by a disc with coefficients in the number field of the pointed curve and its invariant differential, at each complex embedding of an algebraic marked curve (or over a field splitting the marks). The comparison constant $2\pi+\log512$ is independent of the complex structure, all marks, and their number. It is not claimed optimal.

**Sources.** The cusp norm and embedded-disc comparison are based on Wolpert's canonical cusp coordinate and Koebe's theorem ([stable disc metrics](../references.md#intrinsic-stable-disc-metrics)). The classical Weierstrass uniformization and cosecant-series identities are recorded in [the elliptic uniformization references](../references.md#explicit-elliptic-uniformization), including DLMF §23.8(ii). The uniform estimates below specialize this standard analytic machinery to the marked pole-band norm.

## ELL1. Local Laurent estimates with no degeneration constants

By the scaling law for elliptic functions, first normalize the shortest period to length one. For any lattice with this normalization the open discs of radius $1/2$ around its points are disjoint. The points with $`j\le|\omega|<j+1`$ for integral $j\ge1$ have their discs contained in the annulus with radii $j-1/2,j+3/2$. Comparing areas bounds their number by $16j+8\le24j$. Therefore, for every integer $m\ge4$,

```math
\sum_{\omega\in\Lambda\setminus\{0\}}|\omega|^{-m}
\le24\sum_{j\ge1}j^{-3}\le36.
```

The last inequality is the elementary integral upper bound for the tail of the decreasing function $x^{-3}$.

The absolutely convergent Laurent expansion of the Weierstrass function is

```math
\wp(z)=z^{-2}+\sum_{j\ge2}(j+1)S_{j+2}z^j,\qquad
S_m=\sum_{\omega\ne0}\omega^{-m}.
```

It follows from its defining series by expanding $(z-\omega)^{-2}$; the term linear in $z$ cancels by $\omega\leftrightarrow-\omega$. For $r=1/8$ and $|z|\le r$ this gives

```math
|z^2\wp(z)-1|
\le36r^4\frac{3-2r}{(1-r)^2}
=\frac{99}{3136}<\frac1{16}.
```

Differentiating gives the other normalized function

```math
\left|-\frac{z^3}{2}\wp'(z)-1\right|
\le36r^4\frac{3-3r+r^2}{(1-r)^3}
=\frac{1521}{43904}<\frac1{16}.
```

The function $z^4\wp(z)^2=(z^2\wp(z))^2$ has modulus at most $`(17/16)^2<3/2`$. These three holomorphic functions, with constant coefficient one, all have modulus at most $3/2$ on the radius-$1/8$ disc. Rescaling back to a general lattice replaces that radius by $s/8$. Thus after a substitution $z=\nu X$ with $|\nu|\le s/16$, Cauchy's estimate makes each positive-degree Taylor coefficient at most $`(3/2)2^{-j}<1`$.

It follows that the functions

```math
\nu^2\wp,\qquad -\nu^3\wp'/2,\qquad \nu^4\wp^2
```

satisfy all the normalized Laurent coefficient bounds. The remaining condition is their values at the marks.

## ELL2. Uniform value estimates away from the pole

We prove the following bounds in the same normalization $s=1$, with $d(z)=\min(1,\mathop{\mathrm{dist}}(z,\Lambda))$:

```math
|\wp(z)|\le40d(z)^{-2},\qquad
|\wp'(z)/2|\le160d(z)^{-3}.
```

Choose a shortest primitive period and rotate it to 1. Complete it to a lattice basis $1,\tau$ with $|\Re\tau|\le1/2$ and $`\Im\tau=v\ge\sqrt3/2>3/4`$. The inequality for $v$ follows because the second basis period has length at least one. After period translations any $z$ has a representative with $|\Im z|\le v/2$ and $|\Re z|\le1/2$.

Group the defining series for $\wp$ by rows in this basis, using the classical partial fraction identity $`\sum_{m\in\mathbb Z}(w-m)^{-2}=\pi^2\csc^2(\pi w)`$ and $`\sum_{m\ne0}m^{-2}=\pi^2/3`$:

```math
\wp(z)=\pi^2\csc^2(\pi z)-\pi^2/3+
\pi^2\sum_{j\ne0}\bigl(\csc^2(\pi(z-j\tau))-\csc^2(\pi j\tau)\bigr).
```

The grouping is justified by absolute convergence of the defining differences for fixed $z$ away from the lattice; each fixed row also converges absolutely. This is equivalent to DLMF 23.8.3 and 23.8.5.

For the first term, the identity

```math
|\sin(\pi(x+iy))|^2=\sin^2(\pi x)+\sinh^2(\pi y)
```

and $|x|\le1/2$ give a lower bound $4|z|^2$ by concavity of sine and $\sinh u\ge u$ for $u\ge0$. Since $|z|\ge d(z)$, this term contributes at most $\pi^2/(4d(z)^2)$.

For the other terms, $\mathop{\mathrm{dist}}(\Im(z-j\tau),0)\ge (|j|-1/2)v$. If $|y|\ge v/2$, then $`e^{-2\pi |y|}\le e^{-\pi v}<1/8`$, so

```math
|\csc^2(\pi(x+iy))|
\le \frac{4e^{-2\pi|y|}}{(1-e^{-2\pi|y|})^2}\le8e^{-2\pi|y|}.
```

Summing the two geometric series in the row differences bounds their sum in absolute value by

```math
16\frac{e^{-\pi v}+e^{-2\pi v}}{1-e^{-2\pi v}}
<16\frac{1/8+1/64}{1-1/64}.
```

With $`\pi^2<10`$ and $d(z)\le1$, these estimates give the claimed bound with constant 40. The disc centered at $z$ of radius $d(z)/2$ stays at distance at least $d(z)/2$ from the lattice. On it the first bound gives $|\wp|\le160d(z)^{-2}$. The Cauchy derivative estimate gives $|\wp'(z)/2|\le160d(z)^{-3}$.

For general $s$, multiply the normalization inequalities by $s^{-2}$ and $s^{-3}$ respectively. Hence at every mark, with the original $d$,

```math
|\wp(z_i)|\le40d^{-2},\quad
|\wp'(z_i)/2|\le160d^{-3},\quad
|\wp(z_i)^2|\le1600d^{-4}.
```

Taking $`0<|\nu|\le d/64`$ makes each of the three scaled functions have value of modulus at most one at every mark. It simultaneously satisfies the Laurent bound in ELL1. Choose such a scale with $|\nu|\ge d/128$.

## ELL3. Comparison with the cusp norm

In the $z$ frame, every embedded disc centered at the origin and avoiding the marks lifts to a univalent map into $\mathbb C$ under the universal covering. The lift takes its center to zero. Koebe's one-quarter theorem says its image contains the disk of radius one quarter its absolute derivative. This disk cannot have radius greater than $s/2$, because it would contain two distinct points differing by a shortest period and violate injectivity on the elliptic curve. It cannot have radius greater than any $`d_i`$ because it would then contain a lift of an omitted mark. Consequently

```math
R_{\mathrm{emb}}(z)\le4\min(s/2,d_1,\ldots,d_n)\le4d.
```

By S4, $`e^{-2\pi}\|dz\|_{\mathrm{W}}\le R_{\mathrm{emb}}(z)`$, so $`\|dz\|_{\mathrm{W}}\le4e^{2\pi}d`$. The constructed scale $|\nu|\ge d/128$ therefore gives the lower inequality in ELL. The upper inequality is M3 and S4. Both transform by the same scalar under a change of reference parameter.

If the elliptic curve is algebraic over a number field, fix a nonzero invariant algebraic differential $\omega$. Use the period lattice of $\omega$, so $dz=\omega$. In characteristic zero one may use a short Weierstrass equation, after scaling coordinates over the field to normalize $dx/(2y)=\omega$. Complex uniformization then identifies $x=\wp(z)$ and $y=\wp'(z)/2$. The formal integral $z=\int\omega$ in the reference parameter has algebraic coefficients in the field, because the coefficientwise integration only divides by positive integers. Its formal inverse has coefficients there as well. Choose $\nu$ rational positive with $`d/128<\nu<d/64`$. The scaled Laurent functions and the resulting formal disc are then defined over the field; the analytic period lattice was used to prove existence, not to adjoin transcendental coefficients.

## Consequence for F0.5d

For a marked genus-one curve over a number field, the finite-place comparison after stable reduction remains exact by S3. The global normalized pole-band cost over finite extensions thus satisfies

```math
h_\psi^{\mathrm{st}}-\log8\le h_{\mathrm{band}}
\le h_\psi^{\mathrm{st}}+2\pi+\log512.
```

This replaces the unknown genus-one $`C_{1,n}`$ in S5 by an explicit absolute constant. In genus zero, DSR3 already gives an explicit comparison. For genus at least two, the moduli-wide effective presentation and uniform pole-band constant remain open; the effective algorithm of Chapter 15 still requires supplied chart data. No actual numerical period calculation or universal atlas enumeration is claimed here.

The inequality controlling the intrinsic cotangent degree itself by the reduced conductor, even in genus zero, is still GP and has not been proved. A uniform local comparison constant is not that theorem.
