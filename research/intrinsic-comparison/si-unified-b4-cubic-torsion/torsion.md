# From ordinary ideal classes to one rational grid

We use the [source and licence](README.md#source-and-licence) of this
D6 checkpoint. Write $\Delta$ for the absolute **field** discriminant
and $h_\ell$ for the order of the subgroup killed by $\ell$ in the
ordinary ideal class group. Use natural logarithms. All bounds in
terms of a possibly infinite supremum have their extended-real meaning.

## The grid

Write $z=A/H$ in lowest terms with $0<A<H$ and put $B=H-A$.
For three indexed entries form the six integers

$$
 (A_iH_k-A_kH_i)A_l,\qquad (A_iH_k-A_kH_i)H_l
 \quad (i<k,\ \{i,k,l\}=\{1,2,3\}).
$$

Call this list $U$. Adjoin the six $A_i B_k H_l$ for distinct indices
to get $P$. For a nonzero integral list $V$ put
$h(V)=\log(\max |V_i|/\gcd_i |V_i|)$ and $g=h(P)-h(U)$.

For an integer $j\ge1$ take $t=j+1$ consecutive triples of ordered slots,
$\epsilon=1/(18jt)$. Repetition within and across triples is allowed.
Exactly the constant triples are forbidden. A finite subset of
$\mathbb Q\cap(0,1)$ is **bad** if every legal row satisfies

$$
 S_j=(1-\epsilon)\sum_{i=1}^{3t}\log H_i+
          \sum_{\rm triples}g-
          \log\operatorname{rad}\!\left(\prod_{i=1}^{3t} A_i B_i H_i\right)
       >-64t .
$$

Here $\operatorname{rad}$ counts each prime once. Let $b_j$ be the
supremum of all bad cardinalities. For $j=4$ the test has fifteen slots,
coefficient $359/360$ and strict threshold $-320$. This is the same
[quadratic test](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_and_support.md#L299-L331)
and [cubic test](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/cubic_characters.md#L5-L17).

**Relative bins · Proved here.** In a bin with extremes $m,M$ satisfying
$M-m\le m(1-M)/K$ for real $K\ge1$, every legal triple gains at least
$\log K$. After dividing by the three denominators the maximum of $U$
is the triple's spread. The maximum of $P$ is at least $m(1-M)$ and
$\gcd P$ divides $\gcd U$. This includes triples with a repeated letter.
A singleton has no legal rows and is bad vacuously.

For points of denominator at most $H_0\ge2$, start at $1/H_0$ and
multiply successive endpoints by $1+1/(2K)$ to cover the lower half.
Clip at $1/2$ and reflect, assigning the midpoint once. The lower
intervals have width at most $m/(2K)$. By
$\log(1+1/(2K))\ge1/(2K+1)$ at most

$$
 B(K,H_0)=2+2(2K+1)\log(H_0/2)
$$

bins suffice. Let $R_i$ be the radical of $A_iB_iH_i$ outside $6\Delta$.
Charging the common support once gives in each bin

$$
 S_j\ge t\log K-\log(6\Delta)-
        \sum_i\log(R_i/H_i)-\epsilon\sum_i\log H_i . \tag{1}
$$

## Quadratic fields

**V and Y · Inputs.** Use [V](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_and_support.md#L111-L145)
for negative discriminant and [Y](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_and_support.md#L333-L367)
for positive discriminant. For odd $\ell\ge3$ put $u=\lceil\ell/6\rceil$
and $K=\lfloor\Delta^{u/j}\rfloor$. The respective bounds are

$$
 h_\ell\le 1+2b_jK,\qquad
 h_\ell\le 1+2b_j[2+2(2K+1)(16+3u\log\Delta)] .
$$

The imaginary case includes the trivial class groups at $\Delta\le4$.
For [SI-W](slots_and_windows.md#si-w-short-windows) retain the
[simultaneous selection](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/grid_price.md#L164-L225) as
its own input. For $\ell=5$ it gives **one** set $Z_5$ of distinct
rationals per field with

$$
 h_5=1+2|Z_5|,\qquad H\le4\Delta^{5/2},\qquad R/H\le4. \tag{2}
$$

The construction takes one primitive ideal and generator per nontrivial
inverse pair and conjugates them for its inverse. In the real case a
single lattice box bounds both embeddings. Coincident projections give
equal or inverse classes. There are no nontrivial self-inverse classes
of order five. This explains the factor two and the need to use one set
for all subsequent partitions.

**Y3(b,c) · Conditional on V and Y.** For integer $g\ge0$ use
$j=u(g+1)+1$, $\delta=1/((g+1)j)$. Then $u/j+\delta=1/(g+1)$.
Use $2K+1\le3\Delta^{u/j}$ and
$\log\Delta\le\Delta^\delta/(e\delta)$ in Y. The coefficient of
$b_j\Delta^{1/(g+1)}$ is at most $196+(36/e)u(g+1)j$.
V gives the smaller coefficient $2$. Thus
[the comparison](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_and_support.md#L369-L385) gives

$$
 h_\ell\le(1+b_j)(196+14u(g+1)j)\Delta^{1/(g+1)}.
$$

At $\ell=5,g=2$ one has $u=1,j=4$. The sufficient inequality
$364(1+b_4)\le c(15,2)=T_5(729\cdot2^{912247})$ is **unproved**.
Finiteness alone cannot supply that numerical estimate.

## Cubic fields

**Q1–Q8 · Selection input.** We use the [fixed-twist construction](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/cubic_characters.md#L19-L61)
with its ordinary class field and Kummer correspondences, Hilbert
reciprocity, Hecke's square-class theorem for the different, the
classification of indefinite unimodular integral lattices and the planar
Hermite bound. Here are the specific dependencies of the count.

1. Ordinary quadratic characters, including the trivial character, number
   $h_2$. Their square classes $a_\chi$ are unramified at the finite
   places and split at the real ones. Fix one $\delta$ for which
   $(\delta)\mathfrak d$ is a square ideal, where $\mathfrak d$ is the
   different. With three real places Q8 supplies mixed signs for this
   **same** twist. For $\beta=\delta a_\chi$ write
   $(\beta)\mathfrak d=J^2$. The trace pairing $\operatorname{Tr}(\beta xy)$
   on $J^{-1}$ is integral, unimodular and indefinite.
2. Q4 gives a nonzero null vector $\alpha\in J^{-1}$ with
   $\sum_i|\beta_i||\alpha_i|^2\le8/3$ over all embeddings.
   In diagonal coordinates the null vector from $(u,v)$ is
   $(u^2-v^2,2uv,u^2+v^2)$. Its majorant has value $2|h(u,v)|^4$
   for a real linear map $h$ of absolute determinant one, so the
   planar squared-length bound $2/\sqrt3$ suffices.
3. Put $\beta'=\beta\alpha^2$, $n=N(\alpha J)$ and
   $\varepsilon=\operatorname{sgn}(\operatorname{disc} K)$.
   The trace-zero generator has polynomial $X^3+pX+q$ with
   $p=t'/\Delta$, $q=\pm n^2/\Delta$. The integral index identity of
   Q5–Q6 gives
   $\varepsilon f^2+4(t')^3+27\Delta n^4=0$ with $f>0$ and $t'$ integral.
   For $t'\ne0$ the largest of $27\Delta n^4,4|t'|^3,f^2$ is the sum
   of the other two. Divide by the common gcd to get $A+B=H$, taking
   the first term for $A$ unless it is largest, then the second.
   Q6 bounds the maximum before division by $36\Delta^3$ and the product
   of $R$ with the common gcd by $6n|t'|f$.
4. In Q7 equal $\rho=-27q^2/(4p^3)$ determines a generator up to
   rational scaling and a field automorphism. Within any fixed automorphism fibre relative to a reference generator,
   the ratio between two candidates is a positive rational scalar
   generating a square ideal. At every rational prime some ramification
   index is odd in degree three. Thus the scalar is a rational square.
   The totally real case has $z=\rho$ and at most three automorphisms.
   With one real place $z=1/\rho$ or $\rho/(\rho-1)$, with trivial
   automorphism group. The case $t'=0$ is confined to pure cubic fields
   and adds at most two characters from the two radical lines.

Consequently, for one set $Z_2$ of distinct selected values in each field,

$$
 h_2\le2+3|Z_2|,\qquad H\le36\Delta^3,\qquad R/H\le9/4. \tag{3}
$$

For one real place the bound is $2+2|Z_2|$. For totally real fields the
bounds are $|Z_2|$ in the noncyclic case and $3|Z_2|$ in the cyclic case.

**Theorem Q · Conditional on the selection input.** For
$K=\lfloor\Delta^{1/j}\rfloor$ enlarge (3) to $H_0=2^{24}\Delta^3$,
$R/H\le2^{16}$. Since $K\ge\Delta^{1/j}/2$, (1) gives

$$
 S_j\ge\frac{\log\Delta}{2j}-(49+72\epsilon)t\log2-\log6>-64t .
$$

Each bin is bad. Using $\log(H_0/2)\le16+3\log\Delta$ gives
[Theorem Q](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/cubic_characters.md#L65-L75)

$$
 h_2\le 2+3 b_j[2+2(2K+1)(16+3\log\Delta)] .
$$

**Q12(b,c) · Conditional.** Use only the
[finer count and coefficient](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/cubic_characters.md#L85-L95)
for the fixed selection (3). **Q12(a) is held and excluded** throughout.
We make no assertion about arbitrary admissible choices or the stronger
score in that part. Put $x=j(j+1)$, $\kappa=(2j+1)/(2x)$.
For (3) take $K=\Delta^\kappa$ in (1). The $\log\Delta$ terms cancel
because $t\kappa=1+1/(2j)$. The remaining lower bound
$-\log6-3t\log(9/4)-(\log36)/(6j)$ exceeds $-64t$. Hence

$$
 h_2\le2+3 b_j[2+2(2\Delta^\kappa+1)(\log18+3\log\Delta)].
$$

Now $1/j-\kappa=1/(2x)$ and
$\log\Delta\le(2x/e)\Delta^{1/(2x)}$.
Using $x\ge2$, $\log18\le1.4452x$ and $3+18(1.4452+6/e)<69$ gives

$$
 h_2\le(2+69x b_j)\Delta^{1/j}.
$$

At $j=g+1=4$ the sufficient inequality
$2+1380 b_4\le c(8,3)=T_5(2^{145164})$ is **unproved**.
The two target coefficients use the [same tower convention](README.md#consequences-of-a-grid-bound).
The [weighted cubic estimate](weighted-cubic.md) strengthens the fixed-selection count without changing its dependencies.

## Q11 and the extra hypotheses for support

**Q11 · Conditional.** Assume all $b_j$ finite and retain the quadratic
input that, for every fixed odd prime $\ell$ and every $\theta>0$,
$h_\ell(F)\ll_{\ell,\theta}|\operatorname{disc}F|^\theta$ for quadratic
$F$. This input uses V and Y with $j$ large compared with $u/\theta$.
Q gives the corresponding cubic estimate for $\ell=2$ by choosing
$j>1/\theta$ and absorbing the logarithm (Q10).

For a fixed finite solvable group $G$, require each noncentral chief
factor $V$ to have type $(\ell,2)$ for odd $\ell$ or $(2,3)$, where
the second entry $o$ is the smallest orbit size on nonzero dual vectors
and $\ell$ is the characteristic. For a finite set $S$ of rational
primes put $s=|S|$ and $m_S=\prod_{p\in S}p$. The number of embedded
Galois $G$-fields unramified at all finite primes outside $S$ is
$\ll_{G,\eta}m_S^\eta$ for every $\eta>0$.

Here is the [chief-series argument](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/cubic_characters.md#L77-L83).
Over a fixed marked quotient field, count kernels of equivariant maps
from the maximal elementary abelian extension group of exponent $\ell$
with that support to $V$. Composing with a functional in a smallest
orbit is injective on these maps, since its translates span the dual.
The composite is invariant under the stabilizer, whose fixed field $F$
has degree $o$. Central factors have $o=1$. Inflation-restriction costs
at most the order of the stabilizer's second cohomology with trivial
$\mathbb F_\ell$ coefficients, bounded in terms of $G$. At primes
outside $S$ the inertia already lies in the subgroup over the quotient
field, so a lifting character remains unramified there.

Use [B1, B2](https://github.com/artuskg/serious-integers-public/blob/ae02e046331905e8a36c846843d247297fe6af96/attacks/wave-24/repro/fields/quadratic_and_support.md#L21-L29) for the
character bound $h_\ell(F)\ell^{2o(s+1)}$ including real signs and the
discriminant bound $|\operatorname{disc}F|\le o^{o^2}m_S^{o-1}$.
Use $\theta=\min(1,\eta/(1+\sum(o-1)))$ across the chief factors.
All remaining factors of the form $A^s$ combine into one such factor
and cost $O_{G,\eta}(m_S^\theta)$ by separating the finitely many
primes below $A^{1/\theta}$. This gives the claimed exponent.

The quartic closure groups are cyclic of order four, the Klein four
group, dihedral of order eight, $A_4$ and $S_4$. The first three are
nilpotent. The last two have the factor of type $(2,3)$, and $S_4$
also has one of type $(3,2)$. Normal closure preserves the support
condition and each closure has a bounded number of subfields. This gives
the same free-exponent bound for embedded quartics, hence
$O_\eta(\Delta^\eta)$ at fixed absolute discriminant by taking its prime
support. Q11 gives no uniform tower coefficient or general support theorem.
