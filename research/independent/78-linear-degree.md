# IR76 — A linear lower bound for degrees on Fermat curves and division points in tori

**Conditional on the December tensor and Witt-section inputs.** We prove that a nontorsion solution of $x^n+y^n=1$ in the two-dimensional torus has degree at least a constant times $n$. The order of growth is best possible. We also treat unequal exponents and arbitrary fixed subvarieties of tori under the common power map. There is no exceptional set of exponents or fields.

The new field estimate in §2 pays for the logarithm of the degree **additively** for a bounded number of generators. The proof uses the [IR60](62-fourier-towers.md) and [IR67](69-mean-height.md) constructions with a different schedule for adjoining roots of unity. The applications use the same height argument for logarithmic cotangent determinants as [IR59 §2](61-recurrences.md#2-a-determinant-bound-on-subvarieties-of-tori) and the [elementary estimates](78a-weak-pair-height.md) proved separately. The arguments for multiplicative rank one are unconditional.

## 1. Statements

Use $\overline{\mathbf Q}$-points throughout. Write $T=\mathbf G_m^a$ and $[N]x=(x_1^N,\ldots,x_a^N)$. A torsion coset is a translate of a connected subtorus by a torsion point. Include dimension zero. For $V\subset T$ closed, let $V_{\rm tor}$ denote the union of the torsion cosets contained in $V$.

**Theorem A (two powers).** There is an absolute constant $C$ such that for any positive integers $m,n$ and any $x,y\ne0$ with

$$
                    x^m+y^n=1
$$

one has either $x,y$ both roots of unity or

$$
                 \min(m,n)\le C[\mathbf Q(x,y):\mathbf Q].         \tag{1}
$$

If $x,y$ are multiplicatively dependent modulo roots of unity and are not both torsion, the sharp unconditional bound is

$$
                   \min(m,n)\le [\mathbf Q(x,y):\mathbf Q].
$$

The excluded case is exactly where $x^m,y^n$ are the two primitive sixth roots in either order. When $m=n$, the choice $x=y=2^{-1/n}$ gives degree exactly $n$ by Eisenstein after inversion. Thus the least degree of a nontorsion point with nonzero coordinates on the Fermat curve of exponent $n$ is of order $n$.

**Theorem B (division points).** For every fixed closed $V\subset T$ there is $C_V$ such that for every $N\ge1$,

$$
 [N]x\in V\setminus V_{\rm tor}
       \quad\Longrightarrow\quad
 N\le C_V[\mathbf Q(x_1,\ldots,x_a):\mathbf Q].                    \tag{2}
$$

There is no exclusion for a translate by a nontorsion point other than any torsion cosets it contains. The torsion exception is necessary. For example $V=\{1\}\times\mathbf G_m$ contains $[N]\big((1,2)\big)$ for every $N$.

**Dependence.** The inputs in both theorems are those of [IR53 §§1, 7 and 9](55-uniform-obstruction.md), [IR60](62-fourier-towers.md) and [IR67](69-mean-height.md), as pinned in the [checkpoint](../../checkpoints/CP-IR76-linear-degree.md). In particular we use the adelic comparison for tensors, the packet and interpolation results of the abc manuscript, and the geometric witnesses and comparison estimates of the Vojta manuscript. We do not assume any final abc or Vojta inequality. [OpenAI's Theorem A](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L252-L265) allows its exceptional set and constant to depend on a degree ceiling. Neither a uniform exceptional locus nor the dependence on heights of field generators used here is specified by that statement. Independent review of the inequalities and their inputs is pending. No effective value for $C$ or $C_V$ is claimed.

## 2. Paying for the generator heights only once

Let $F$ have degree $d$ and be presented by
$\mathbf Q=F_0\subsetneq \cdots\subsetneq F_l=F$,
$F_i=F_{i-1}(\theta_i)$ with $\theta_i\ne0$. Let $r_i$ be the relative degrees. Put

$$
 W=1+\log(2d),\qquad \delta_F=d^{-1}\log|\operatorname{disc} F|,\qquad
 Z=W+\delta_F+\max_i r_i h(\theta_i),\qquad G=(1+l)^2 Z,            \tag{3}
$$

where $h$ denotes absolute logarithmic Weil height and the empty maximum is zero.

**Proposition.** One can take $G$ in the [IR60 Theorem 1](62-fourier-towers.md#1-statement) estimate, including the marked determinant and tensor-plane conclusions. As there, a presentation of any overfield is admissible, evaluating (3) on that overfield. In particular with $X/k$ smooth proper integral, $D$ a reduced normal crossings divisor and $A$ big, for each $\epsilon>0$ there is a proper closed subset independent of the field and the tower outside which

$$
    h_{K_X+D}(P)
       \le N^{(1)}_S(D,P;F)+\epsilon h_A(P)+O_\epsilon(G),
          \qquad P\in X(F),\quad F\supset k .                     \tag{4}
$$

The fixed geometric data, metrics and omission dependencies are as in IR60. For $l$ bounded the cost is $O_l(Z)$, even for one nonintegral primitive element of arbitrarily large degree.

**Proof.** The change is in the common paths of [IR60 §6](62-fourier-towers.md#6-scheduling-and-the-two-rank-estimates). We give the estimates as they occur in that construction. In this section $q$ is its packet parameter. Constants subscripted $s$ may use all the fixed packet data. Fix $B$ as in that proof and write $c=c_B>0$ for a sufficiently small fixed constant. Set $R=\max(\{2\}\cup\{r_i\})$. Use aperture parameter $\sigma_*=c/(1+l)$ for the original adjunctions and let $2^b$ be the smallest power of two at least

$$
                   \max(4,8s R L_0/\sigma_*^2).
$$

Thus $b\ll_B W$, and $\widetilde F=F(\mu_{2^b})$ has log degree and log root discriminant $O_B(W+\delta_F)$ by IR60 (15). A step of degree $r$ using Fourier nodes needs the least power of two at least $8sr L_0/\sigma^2$, hence order at most $C_s r/\sigma^2$ for a fixed $C_s\ge1$. This bound concerns the number of nodes, not their jet multiplicity.

We recall the precise estimates used for a field change in IR60 §§3–5 and IR67 §§2–4. At a grid scale $L'$ sufficiently large compared with the log degree, log root discriminant, $r h(\theta)$ and $\log(1/\sigma)$, the step and one reverse ordinary expansion return to scale $L'$ in the new integer ring. They have leakage $O_s(\sigma)$ and joint row height $O_B(q L'/\sigma)$. Either direction has these bounds. For nonintegral generators this uses the common clearing of [IR67 (7)–(8)](69-mean-height.md#4-clearing-the-fourier-transfer-simultaneously). The same estimates hold for one ordinary expansion by the fixed scale ratio $\rho_0=1+1/(8s)$ in the current integer ring. Take the scale constant large enough to absorb the boundary terms in (4) of IR60. The leakage constants are independent of this enlargement. All scales below lie on that same geometric grid after the common integer expansion $P_0$.

**Initial cyclotomic levels.** Put

$$
              a_0=\min\{b,\lceil 2\log_2(C_s b/c^2)\rceil+6\}.
$$

Reach the first grid point $\mathcal L(a_0)$ at least $C_B a_0$ by the integer expansion, as in IR60 §6. The constant $C_B$ can be enlarged so that this point is after the fixed integer exterior scales. Adjoin the successive powers of two through $\mu_{2^{a_0}}$ by the additive quadratic steps, each at this same scale and with $\sigma=c/a_0$. The log degrees and log root discriminants are $O(a_0)$, and the generator heights vanish. Total leakage for these steps is $O_s(c)$ and their height is

$$
                      O_B(q a_0^3)=O_B(qb).
$$

Indeed $a_0\ll_B1+\log b$. This estimate includes bounded $b$.

**Larger cyclotomic levels.** From $a=a_0<b$ go successively to $a'=\min(b,\lfloor3a/2\rfloor)$. At each step take

$$
         \sigma_a=c\sqrt{a/b},\qquad r=2^{a'-a}\le 2^{a/2}.
$$

The critical inequality is

$$
          C_s r/\sigma_a^2
             \le 2^{a/2} C_s b/(a c^2)\le 2^a.                   \tag{5}
$$

Thus **all** the multiplicative nodes already belong to the old field. The generator is a primitive $2^{a'}$-th root and has height zero. Both field sizes in logarithmic units and $\log(1/\sigma_a)$ are $O_B(a)$. Perform the change at $\mathcal L(a)$, the first grid point at least $C_B a$, and expand in the new ring to $\mathcal L(a')$ in $O_s(1)$ ordinary steps with the same $\sigma_a$. The leakage is $O_s(c\sqrt{a/b})$ and the joint height $O_B(q\sqrt{ab})$. The indices increase geometrically except possibly on the final step. Hence these contributions sum to $O_s(c)$ and $O_B(qb)$, respectively. If $a_0=b$ this part is empty.

**Original field steps.** Grow once in the cyclotomic integer ring from $\mathcal L(b)$ to the first grid point $L_A\ge C'_B Z$, choosing $C'_B$ after $C_B$ so that $L_A\ge\mathcal L(b)$. Use the ordinary path of IR60 §6, with

$$
             \sigma_{L'}=e^{-L'/32}+c\sqrt{L'/L_A}.
$$

As there, $\log(1/\sigma_{L'})\le L'/32$, the node counts are $\ll_s e^{L'/16}$, and the ring parameters cost $O(b)$ at every scale. The boundary sum is exponentially small in $\mathcal L(b)$ after increasing $C_B$. The sum of the aperture parameters is $O_s(c)$, and the sum of the joint heights is $O_B(q L_A)$ by the geometric series of square roots. The original adjunctions over the cyclotomic field now use $\sigma_*$ at $L_A$, discarding trivial steps. Their relative degrees can only decrease, and their heights are unchanged. The node orders divide $2^b$ by its choice. They cost in total

$$
     O_s(c)\quad\text{in leakage},\qquad
     O_B\big(q(1+l)^2 Z\big)\quad\text{in joint height}.           \tag{6}
$$

The same estimates include the reversed paths after changing the absolute constants. Choose $c$ small enough for the fixed IR60 leakage allowance including these constants. Then choose the scale constants. No parameter of the exterior alphabet depends on $F$.

**Final comparison.** On a putative violating sequence $H/G\to\infty$ in IR53, (6) replaces IR60 (16). All ordinary and initial additive node counts on these common paths are at most polynomial in $1+H$ with constants depending on the fixed data. The multiplicative blocks only have powers of two in their denominators. Thus the common maps are integral at all simulation primes, whose logarithms are at least a fixed positive multiple of $H$. For each field and $H$ we can increase the prescribed lower bound on $T$ so all $q\sigma$ are large and the log list sizes are $o(TH)$ as in IR60. The final unscaled ring, simulated paths, split certificate primes, two rank estimates and order of limits are unchanged. In particular $L_A=O_B(Z)$ lies below the first simulation scale eventually. This proves the compact estimate at (3).

As in IR60 §7, adjoining a fixed number field or the degree-eight extension of [IR48](50-one-coordinate.md) increases $l$ by at most one per adjunction. A bounded-degree step of this type has a primitive integer with $r h(\theta)\ll Z$ by IR60 §2, since its log root discriminant increases by at most a constant. This justifies the same passage to (4), also after a fixed extension, and the transfer of [IR58](60-residue-tensors.md). For an overfield the reduced count can only decrease. $\square$

## 3. From the marked line to small generators

For $z\in T$ write $h_T(z)=\sum_i h(z_i)$ and $d(z)=[\mathbf Q(z):\mathbf Q]$. If $z_1,\ldots,z_a$ generate $F$, adjoining them successively and using [IR76a (1)](78a-weak-pair-height.md#1-discriminants-and-integral-places) gives

$$
       \delta_F\le\log d(z)+2d(z)h_T(z).
$$

The length is at most $a$, and each generator term in (3) is at most $d(z)h_T(z)$. Thus, even after a fixed base extension, the cost is

$$
                 O_a\big(1+\log(2d(z))+d(z)h_T(z)\big),           \tag{7}
$$

with the constant allowed also to depend on the fixed base. The point to which (4) is applied can be **any** point defined over that field.

Suppose a positive-dimensional irreducible closed $Y\subset T$ has finite translation stabilizer. There is a proper closed subset $Z_Y\subsetneq Y$ such that for all $z$ with $w=(z_i^{n_i})_i\in Y\setminus Z_Y$, $n_i\ge1$,

$$
         h_T(w)\ll_Y 1+\log(2d(z))+d(z)h_T(z).                    \tag{8}
$$

Indeed the logarithmic Gauss map is generically finite by [IR59, Lemma 2.1](61-recurrences.md). Its Plücker coordinates are wedges of the $d\log w_i$ on a smooth compactification with reduced normal crossings boundary $B$ above the toric boundary. The height comparison in that lemma gives $h_T(w)\ll1+h_A(w)$ and $h_A(w)\ll1+h_{K+B}(w)$ off a proper closed set. Apply (4) with sufficiently small $\epsilon$ to absorb the ample term. Away from the fixed bad places the reduced count is at most the normalized weight of primes at which some $z_i$ is a nonunit. In fact the support is unchanged by raising each coordinate to a positive power. Its weight is at most $2h_T(z)$ by the product formula. This proves (8) with (7). No effective bound on $Z_Y$ is needed here.

Equivalently, on the line of [IR47](49-logarithmic-lines.md) the two finite deductions are the arithmetic different and the reduced boundary. The small generators bound the first by (7). The second sees only the support of the input coordinates. The tensor comparison in §2 supplies the upper bound on the resulting arithmetic degree. An independent positivity theorem for that line remains open.

If two coordinates of $z$ are multiplicatively independent modulo torsion, [IR76a (5)](78a-weak-pair-height.md#3-a-pair-of-independent-numbers) gives

$$
                 1+\log(2d(z))\ll d(z)h_T(z).
$$

Here the degree of the pair may be smaller, since $(1+\log(2t))/t$ decreases for $t\ge1$. On comparing (8) with $h_T(w)\ge(\min_i n_i)h_T(z)$ we obtain

$$
                   \min_i n_i\ll_Y d(z).                         \tag{9}
$$

For a fixed finite set of possible $w$, (8) is automatic with a larger constant. In particular (9) holds on the entire curve $w_1+w_2=1$ for independent coordinates. The stabilizer is trivial and the excluded subset of the curve is finite.

## 4. A common power in multiplicative rank one

Assume the coordinates of $x$ generate a group of rank one modulo torsion. In $F=\mathbf Q(x)$ write

$$
              x_i=\zeta_i t^{b_i},\qquad b_i\in\mathbf Z,
$$

where $t$ is a representative in the group of a generator of its torsion-free quotient. The $\zeta_i$ are roots of unity in $F$. Put $K=\mathbf Q(\zeta_i:\ 1\le i\le a)$, a cyclotomic field of degree $m$. Let $u=t^N$, $r=[K(u):K]$, $j=[F:K(u)]$.

If $[N]x\in V\setminus V_{\rm tor}$ then the one-dimensional torsion coset $(\zeta_i^N U^{b_i})_i$ is not contained in $V$. Some member of a fixed finite list of Laurent equations of $V$ therefore gives a nonzero polynomial in $U$ after substitution and clearing a monomial. It has root $u$. Its sum of logarithmic root heights with multiplicities is bounded by a constant depending only on the list. Indeed at finite places take the maximum coefficient norm and at infinity the sum of absolute coefficients before collecting terms. The product formula and the local Gauss and Mahler identities of [IR67 §8](69-mean-height.md#8-presentations-by-equations-and-linear-operators) give this bound even when the exponents are arbitrarily large. The roots of unity have absolute value one everywhere.

The coefficient field is contained in $Kk$ for a fixed number field $k$, so there are at least $r/[k:\mathbf Q]$ conjugates of $u$ among those roots. Consequently $r h(u)\ll_V1$. Take $v=N_{F/K(u)}(t)$. Then $v^N=u^j$, so $v$ is nontorsion and

$$
       \frac{1}{mr^2}\ll h(v)=\frac{j}{N}h(u)\ll_V\frac{j}{Nr}
$$

by [IR76a (4)](78a-weak-pair-height.md#2-a-relative-one-variable-bound). This gives $N\ll_V mrj=d(x)$. This entire rank-one argument is unconditional.

## 5. Removing all other exceptions in Theorem B

Induct on the dimension of $V$, passing to its finitely many geometric irreducible components. A torsion $x$ cannot occur. For a finite-stabilizer component use §4 in rank one. In higher rank use (9) off the exceptional locus in (8) and apply induction on that locus. A zero-dimensional component has bounded height, as required for the initial case. A torsion coset in any subset considered here is also one in $V$.

If the component has a positive-dimensional connected stabilizer $H$, take the quotient map $\pi:T\to T/H$ in monomial coordinates. The component is the full inverse image of a closed subvariety of smaller dimension. This follows by splitting the saturated character lattice of the quotient. A torsion coset in its image pulls back to a torsion coset in the component by the same splitting. Hence $\pi([N]x)=[N]\pi(x)$ avoids the torsion cosets of the image. Induction applies to the quotient and $d(\pi(x))\le d(x)$. This proves (2).

## 6. A sharp unconditional bound in multiplicative rank one

For Theorem A the independent case is already proved by (9). Here we prove (1) with $C=1$ in rank one. Write $x=\zeta t^a$, $y=\xi t^b$ over $F=\mathbf Q(x,y)$ as in §4, with $K=\mathbf Q(\zeta,\xi)$. Put $A=ma$ and $B=nb$. If two of $0,A,B$ coincide, the equation gives $t^j=u\in K^\times$ with $|j|\ge\min(m,n)$ and $h(u)\le\log2$. Indeed after collecting terms the two coefficients are a root of unity and a sum or difference of two roots of unity up to sign. Take $v=N_{F/K}(t)$. This is nontorsion since $v^j=u^{[F:K]}$. We have

$$
            \log2\le [K:\mathbf Q]h(v)
                   \le [F:\mathbf Q]\log2/|j|.                    \tag{10}
$$

To see the first inequality note that in a cyclotomic field it is immediate for a nonunit by a finite place and the product formula. If $v$ is a unit the field has degree at least four, since the units in $\mathbf Q$ and imaginary quadratic fields are torsion. Then $w=v\bar v$ is totally positive and a unit, and is different from one by Kronecker. At each real value $a>0$ of $w$ use

$$
              a(a-1)^2\le (4/27)\max(1,a)^4 .
$$

This follows by maximizing $a(1-a)^2$ on the unit interval and using inversion. Multiply over all embeddings, using that $w-1$ is a nonzero algebraic integer. We get $8h(v)\ge4h(w)\ge\log(27/4)>2\log2$, proving (10).

In the remaining case multiplication by a monomial and a root of unity gives a relation

$$
                  P(t)=0,\qquad P=X^L+b_1 X^j+c_1,\qquad
                  0<j<L,\quad b_1,c_1\in\mu(K),
$$

where $L=\max(0,A,B)-\min(0,A,B)\ge\min(m,n)$. We finish by proving the following elementary factor estimate.

**Lemma (trinomial).** Over a cyclotomic field $K$, every irreducible factor of $P$ having a nontorsion root has degree at least $L/2$.

**Proof.** For a polynomial $F$ of nonzero constant term write $F^*=X^{\deg F}\overline F(1/X)$, with coefficient conjugation. Any common root of $P,P^*$ is torsion. In fact $u=-X^L/c_1$ and $v=-b_1 X^j/c_1$ then satisfy $u+v=u^{-1}+v^{-1}=1$, giving $uv=1$. Conversely a torsion root is common. All roots on the unit circle are simple by differentiating $P$.

Take a monic irreducible factor $A_0$ with a nontorsion root and write $P=A_0 B_0$. Both monic factors are integral over the integers and have unit constant terms. Put $Q=A_0^* B_0$. We have $QQ^*=PP^*$. At every embedding of $K$, conjugation commutes with the embedding. The sum of the squared absolute values of the coefficients of $Q$ is therefore three, by the coefficient of $X^L$ in the product. Each nonzero coefficient contributes at least one on average over embeddings, by the arithmetic-geometric mean and integrality. Thus $Q$ has two or three terms.

If it has two, the common roots of $P,Q$ have prescribed values of both $X^L$ and $X^j$. There are at most $g=\gcd(L,j)$ of them, simple in $Q$. Hence $\deg B_0\le g\le L/2$.

If it has three, equality in the mean bound makes all three coefficients of modulus one at every embedding. Normalize $Q$ to be monic. This preserves $QQ^*$ and forces the constant term to be $c_1$. The positive lags of the autocorrelation below $L$ are $j,L-j$ if $j\ne L/2$. Thus the middle exponent is $j$ or $L-j$, and the corresponding coefficient is fixed by the lag at that exponent. If $j=L/2$ the middle exponent must again be $j$ even when the lag cancels, since any other exponent gives two nonzero lags. The coefficient $b'$ then satisfies

$$
                 b'+c_1/b'=b_1+c_1/b_1.
$$

In every case $Q$ is proportional to $P$ or $P^*$. The first possibility would make $A_0$ proportional to $A_0^*$, impossible by the common-root observation. The second makes $B_0$ a divisor of both $P$ and $P^*$.

There are at most $2g$ torsion roots. For each of the two ordered primitive sixth-root pairs $(u,v)$ there are at most $g$ preimages. If $L/g\ge4$, then $\deg A_0\ge L-2g\ge L/2$. For $L/g=3$ only one of the two orders can occur. Indeed the ratio $\eta$ of roots realizing the two orders would satisfy $\eta^L=\omega$ and $\eta^j=\omega^{-1}$ for a primitive cube root $\omega$. Raising these equations to $j/g$ and $L/g$ respectively would force $3\mid (L+j)/g$, impossible. Finally when $L/g=2$ we have $j=L/2$ and $P$ is a quadratic in $X^g$ with torsion constant term. One torsion root would force all its roots to be torsion. Thus $B_0$ is constant in this last case. $\square$

It follows that $[F:K]\ge L/2$. This gives the desired bound if $K\ne\mathbf Q$ or $L\ge 2\min(m,n)$. In the remaining case $A,B$ must have the same sign and $|a|=|b|=1$. After possibly inverting $t$ we have $x=\pm t$, $y=\pm t$. Now $L=\max(m,n)$ and $j=\min(m,n)$.

In the two-term case of the proof we already have $\deg A_0\ge L-g\ge j$. In the three-term case we have $\deg A_0\ge L-2g$, sufficient unless $L-j=g$. In this last case put $r=L/g$. The equation is

$$
                X^{r-1}(1+X)=1\qquad\text{for }X=\pm t^g .
$$

If $g$ is even both coefficients were positive. If $g$ is odd, one exponent of $t$ is even and the sign of the other is absorbed in $X$. This equation has no torsion root. Indeed $|1+X|=|X|=1$ would give a primitive cube root and $1+X=-X^2$, making $X^{r+1}=-1$ impossible. Thus $B_0$ is constant. This proves $\deg A_0\ge j$ in every remaining case.

We conclude that $[F:\mathbf Q]\ge\min(m,n)$ in rank one, with equality attainable for every equal exponent. This completes Theorem A. As in §4, the rank-one argument uses no external tensor input.

## 7. What the bounded-degree theorem gives directly

Here is the distinction on the fixed pair $(\mathbf P^1,\{0,1,\infty\})$. This paragraph is a comparison and is **not** a premise of the proofs above. Write $F=\mathbf Q(x,y)$, $d=[F:\mathbf Q]$, $M=\min(m,n)$, $H=h(x)+h(y)$ and $w=x^m=1-y^n$. We have

$$
             M H\le 2h(w)+\log2,\qquad
             N^{(1)}(w;F)\le 2H,\qquad
             \delta_F\le\log d+2dH .
$$

Indeed the only primes counted are among the nonunits of $x$ or $y$, regardless of the exponents. The final inequality is [IR76a (2)](78a-weak-pair-height.md#1-discriminants-and-integral-places).

Take the posted bounded-degree theorem with tolerance $1/2$. For a given ceiling $d$ absorb the heights of the finitely many exceptional values of $w$ into $C_d$. Its count and discriminant are initially calculated over $\mathbf Q(w)$. Passing to $F$ can only increase their **sum**, since at a marked place the relative different exponent is at least the ramification index minus one, as in [IR47 (2)](49-logarithmic-lines.md). Thus that result gives directly

$$
                   M\ll d+\frac{1+\log(2d)+C_d}{H}.               \tag{11}
$$

For bounded $d$ this gives a bound for $M$ by any effective one-variable height lower bound, for instance (4) of IR76a. Also, for $H$ large compared with $(1+\log(2d)+C_d)/d$ it gives a linear bound with an absolute constant. The remaining difficulty in this deduction is the potentially large $C_d/H$ when $d$ varies and $H$ is small.

By contrast (4) of this note on the same pair with the **two generators** $x,y$ gives $h(w)\ll1+\log(2d)+dH$, absorbing just one finite exceptional set. For independent $x,y$ the numerator $1+\log(2d)$ is $O(dH)$ by IR76a. Hence (1) follows directly in this case, even without the general Gauss-map argument. For dependent $x,y$ the sharper unconditional argument of §6 applies. This identifies the precise additional estimate needed by this application.

[Proof dependencies and checks](../../checkpoints/CP-IR76-linear-degree.md) · [Elementary height estimates](78a-weak-pair-height.md)
