# SI-F. Formal Laurent series and two finite interpolation certificates

We give an elementary proof of the stronger rectangular bound
$A_1=N-e-g$. It also proves $A_0=N-e-2g$ when positive by projecting
the first and third outputs onto matching subsets. Only the two numerical
specializations in §3 use a computation. This argument uses formal series,
sign characters and partial fractions throughout.

## 1. Interpolation matrices

Keep $1\le m\le n$, $b=2^m$, $r=2^{n-m}$, $N=br$,
$e=mb/2$, $g=1+(m-3)b/4$, and assume $A_1>0$. Write

$$
 k=2r-m>0,\qquad q=N-e+g-1=A_1+2g-1.
$$

This $k$ measures decay at infinity. The number of fibre bits is $n-m$.
If $q=0$ then $A_1=1$. In that case keep only $x=0$ and any $b$ values
of $y$, which gives the block directly. Otherwise work over
$F=\mathbb Q((s))$, set $c=s$ for now and use the base coordinate $z=t-c$.
Put

$$
 w_i^2=i^2+c+z,\quad h_S=\prod_{i\in S}w_i,\quad
 W_S(z)=\prod_{i\in S}\sqrt{i^2+c+z}.
$$

Here $h_S$ is a basis symbol in the multiquadratic algebra and $W_S$
its expansion at the sheet with roots of constant term $+i$ at $s=z=0$.
On sheet $u$ the expansion is $\chi_S(u)W_S(z)$.

For $a=k$ or $0$ take rows $(S,j)$ with $j\ge1$ and $2j<a+|S|$.
The main matrix has columns $\mu=1,\ldots,q$ and the gap matrix
has columns $\mu=1,\ldots,g$. In each case the entry is

$$
 M(a)_{(S,j),\mu}=[z^{\mu-j}]\,W_S(z)^{-1},
$$

with negative indices giving zero. The row count for $a=k$ is
$\sum_S\lfloor(k+|S|-1)/2\rfloor=q$, using the equal numbers of
even and odd subsets. For $a=0$ replace the summand $-1$ of the empty
set by zero, giving $g$. The empty gap matrix is invertible by convention.

**Why the generic matrices are invertible.** In the variable $t$ let
$U_S(t)=\prod_{i\in S}\sqrt{i^2+t}$. The row functions
$t^{j-1}/U_S(t)$ are linearly independent over $\mathbb Q$. Indeed the
independent sign changes isolate each $S$, and within it the powers are
independent. The distinct simple zeros of $t+i^2$ ensure all sign changes
are available. The same argument works over algebraically closed constants.
Expand in $\mathbb Q((t))$ at zero, where a series of derivative zero
is constant. The Wronskian is nonzero by the elementary differentiation
argument in [the proof, §3](proof.md#3-si-c-rectangles-from-a-multiquadratic-curve). Evaluate at $t=c=s$ and divide the derivative
columns of orders $0,\ldots,d-1$ by their factorials, with $d$ the matrix
size. Replacing each numerator $t^{j-1}$ by $(t-c)^{j-1}$ is a unit
triangular row operation with $c$ held fixed. This Taylor matrix is
precisely $M(a)$. Specializing instead to $c=0$ needs a separate check.

## 2. Building the maps without the curve

Let $\operatorname{pp}$ keep strictly negative powers of $z$. Set $F_0=1$.
For $g<\mu\le q$ prescribe

$$
 X_\mu=z^{-\mu}+\sum_{d=1}^g x_dz^{-d},\qquad
 F_\mu=b^{-1}\sum_S h_S\operatorname{pp}(X_\mu/W_S).
$$

Choose the $x_d$ so every coefficient $[z^{-j}]\,(X_\mu/W_S)$ with
$2j<|S|$ and $j>0$ vanishes. These are the invertible gap equations.
On sheet $u$, the principal part of $F_\mu$ is
$b^{-1}\sum_S\chi_S(u)X_\mu$, equal to $X_\mu$ on the chosen sheet and
zero elsewhere. The surviving monomials $h_S z^{-j}$ have
$|S|-2j\le0$. Give $h_S$ weight $|S|$ and $z$ weight two. Weight bounds
add under multiplication because $w_i^2=z+c+i^2$ has weight at most two.

Keep the indices $\mu\in[0,q]$ for which neither $\mu$ nor $q-\mu$
is in $[1,g]$. There are at least $q+1-2g=A_1$ of them. Select $A_1$
indices $\mu_i$ in increasing order. For $i\le h$ all products

$$
 f=h_T F_{\mu_i}F_{q-\mu_h}
$$

have weight at most $m$, are regular on every other sheet at zero
and have at most a pole of order $q$ on the chosen sheet.

Take $r$ distinct nonzero base nodes $z_\gamma=\gamma s$,
$1\le\gamma\le r$, with all $b$ signs at each. The roots exist in $F$.
Put $P(z)=\prod_\gamma(z-z_\gamma)$. Write
$f/P=\sum_S h_S R_S(z)$ and
$X=\operatorname{pp}((f/P)_{\text{chosen}})=\sum_{\mu=1}^q x_\mu z^{-\mu}$.
By construction the $R_S$ are rational functions with possible finite
poles only at zero and the nodes. Their zero parts are
$b^{-1}\operatorname{pp}(X/W_S)$ by sign inversion. At a node the
coefficient of $(z-z_\gamma)^{-1}$ in $R_S$ is

$$
 \frac{\sum_u\chi_S(u)f(u,z_\gamma)}
      {b\,W_S(z_\gamma)P'(z_\gamma)}.
$$

The weight bound gives $R_S=O(z^{-(k+|S|)/2})$ at infinity, interpreted
by integral degrees. Thus there is no polynomial part. In the partial
fractions the coefficients of $z^{-j}$ vanish for $0<2j<k+|S|$, giving

$$
 (M(k)x)_{S,j}=
 -\sum_{\gamma,u}
 \frac{\chi_S(u) f(u,z_\gamma)z_\gamma^{j-1}}
      {W_S(z_\gamma)P'(z_\gamma)}. \tag{2}
$$

In particular the extraction $[z^{-q}]f=P(0)x_q$ is a fixed linear
combination of the evaluations, with weights $\lambda$ given by the last
row of $P(0)M(k)^{-1}$ applied to the right side. The minus sign comes
from moving the node terms to the other side. Equation (2) uses the
full sum after multiplying through by $b$.

**Residue convention (E962).** If $c_{\rm res}$ denotes the sum of
the node residues and there are no further contributions, the residue
at the distinguished point is $-c_{\rm res}$. In a convention with
unaveraged endpoints and a $1/2^m$ interior average, the corresponding
weights are $-c_{\rm res}$ at the ends and $-2^m c_{\rm res}$ in
the interior. Formula (2) fixes its normalization directly.

For $i<h$ extraction gives zero, and for $i=h$ it gives $W_T(0)$.
Apply the [four explicit maps and finite truncation](proof.md#from-evaluation-to-a-block)
with $h_T(O)=W_T(0)$. The verification uses only the identities just
proved, so the construction is independent of the curve theorems.
This gives the rational rectangles at the stated copy counts and hence
the rate by the same limiting argument.

## 3. Two fixed interpolation tests

Take $c=0$, $r=8$. The base nodes $z_\gamma=\gamma$ give split
evaluations over $\mathbb Q(\sqrt{i^2+\gamma}:1\le i\le m,\ 1\le\gamma\le8)$.
Over $\mathbb Q((s))$ one may instead use $z_\gamma=\gamma s$. Neither
matrix depends on the node positions. In particular the following tests
also allow the same centre at zero for those moving fibres.

Set $L=\operatorname{lcm}(1^2,\ldots,m^2)$. Enumerate subsets by
increasing bit mask with bit $i-1$ for $i$, then increasing positive
$j$, and columns by increasing $\mu$ starting at one. Compute

$$
 [Z^{\mu-j}]\prod_{i\in S}(1+4LZ/i^2)^{-1/2}.
$$

This scales row $(S,j)$ of $M$ by $W_S(0)(4L)^{-j}$ and column $\mu$
by $(4L)^\mu$. Each factor has integer coefficient
$\binom{2d}{d}(-L/i^2)^d$ in degree $d$. Here are the determinant
residues modulo $1\,000\,003$.

| $n$ | $m$ | $e$ | $g$ | $k$ | $q$ | Main | Gap | $A_1\times b$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 5 | 80 | 17 | 11 | 192 | 404902 | 281911 | $159\times32$ |
| 9 | 6 | 192 | 49 | 10 | 368 | 856042 | 91046 | $271\times64$ |

The checker forms $Q=\prod_{i\in S}(1+4LZ/i^2)$ and obtains the
same coefficients from $2Qf'+Q'f=0$, $f(0)=1$. All divisors $2d$
needed in the recurrence are units at this prime. Replacing the last
row by the first gives determinant zero in all four systems. The [checker](check_sharp_jets.py) and [output](sharp_jets_receipt.txt)
record the ordering, dimensions, counts and controls. The nonzero residues
certify nonzero integer determinants, hence invertibility in characteristic
zero. This calculation neither lifts maps from a finite field nor replays
expanded rational arrays entry by entry. No optimality at fixed $n$ is
asserted.

### Explicit bounds for the moving nodes in these two cases

For $c=0$ the matrix in (2) is constant. The orders of $P(0)$ and
$P'(z_\gamma)$ in $s$ are $r$ and $r-1$, so every $\lambda_x$ has
order at least one. The $F_\mu(x)$ have order at least $-\mu$.
The two Walsh legs have no poles. With $v_0=s^H$, each summand for
$i>h$ has order at least $1-q+(H-1)(\mu_i-\mu_h)$. Thus $H=q+1$
suffices. The four maps have pole orders at most $D_0=qH-1$.
The triples $(H,D_0,3D_0)$ are $(193,37055,111165)$ and
$(369,135791,407373)$. These bounds follow from the displayed formulas
on paper. The checker also verifies the exponent inequalities and the
scalar interpolation sign at zero. The public [finite certificates](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/finite.md)
and [`wires/check_minors.py`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/check_minors.py)
give a second check of the four determinants. The Lean 4.34.1 proof in
[`RateJets.lean`](https://github.com/artuskg/serious-integers-public/blob/511ee1c09827dca99addd73bcae0400e07c731c7/attacks/wave-24/repro/wires/RateJets.lean#L711-L787)
covers SI-J and the rate supremum. It makes no assertion
about these rectangular bounds.
