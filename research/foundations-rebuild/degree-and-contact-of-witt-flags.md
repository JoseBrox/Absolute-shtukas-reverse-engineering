# Degree and contact of Witt flags

**AP-007.34x8j14, 31 December 2026.** [Paper, 35 pages](print/degree-and-contact-of-witt-flags.pdf) · [TeX](print/degree-and-contact-of-witt-flags.tex) · [Finite checks](../../computations/support/degree_and_contact_of_witt_flags.py). Author proof. [Independent review and verification](../../mailbox/AP-007-34x8j14-exact-edition-audit.md).

How can one calculate the degree of a moving system of integral linear equations? Put the equations on the parameter line. Count how many coefficients a polynomial solution of bounded degree can have. For high bounds, the loss from the expected count is constant. **That loss is the degree**, in the units below. At a given point, ask which leading coefficients admit a solution with specified Taylor conditions. This gives the local contribution against a filtered test.

The paper proves both identifications in the Gaussian residue model used in the [Taylor comparison](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/OsculatingCurve.lean#L613-L632) and [Witt translation](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/DigitExtension.lean#L160-L223). It gives an exact product formula, including a criterion for when specialization introduces a correction.

## What to count

Fix a prime $p$, its algebraic closure of residues $K=\overline{\mathbf F}_p$, and $R=W_n(K)$, the ring of length-$n$ Witt vectors. A cyclic module $R/(p^a)$ has length $a$ for $0\le a\le n$. Length adds in exact sequences. Use the variable $T=[t^{1/L}]$, with $L$ a power of $p$ and brackets denoting the Teichmüller lift. Invert all polynomials nonzero modulo $p$ to get the generic ring $F_L$.

A system of linear relations gives a submodule $A\subset F_L^m$. Take all polynomial solutions $M=A\cap R[T]^m$. If $A$ has generic length $d$, the degree of a step of normalized height one is

$$
\frac{e(A)}{L},\qquad e(A)=rd-\operatorname{length}_R\{v\in M:\deg v<r\}\quad(r\gg0).
$$

For example the line $(1,pT)$ at precision $p^2$ has generic length two. Writing a solution as $(f,pTf)$ forces the highest coefficient of $f$ to be divisible by $p$. There is one unit of loss. At infinity its polynomial sections specialize to $pR^2$, still of length two, with two cyclic summands of length one.

A flag is a decreasing family of submodules indexed by height. For such a family integrate the step formula over the positive heights. The actual heights at spectral parameter $\mu$ are measured in units $D=h\mu$. For a flag constant on a set $U\subset(1/h,p/h]$ and zero elsewhere, multiply the formula by $\int_U D^2\,d\mu/\mu$.

At zero the test at height $s$ for a flag $X$ counts the length of the initial terms $v_0$ of solutions $v(T)=\sum v_jT^j$ with $v_j\in X^{s-j/L}$. Nonpositive steps impose no condition. Integrate in $s$ and in the height of the moving flag. **The jet must lift to an actual solution** even at a singular point. At other points [Theorem 1](print/degree-and-contact-of-witt-flags.pdf#page=2) gives the change of parameter. [Corollary 16](print/degree-and-contact-of-witt-flags.pdf#page=22) allows unrelated presentations of successive steps.

## Why this computes geometric degree

1. [Theorems 3, 4 and 7](print/degree-and-contact-of-witt-flags.pdf#page=5) prove that the Harder–Narasimhan fibre respects maps given by graphs in the model. Every represented subobject splits over the same spectral measure and carries a compatible Witt action. The proof compares the same graph under changes of digit depth, set and height bound. It uses the [source action at a fixed bound](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/ModP/SpectralMeasure/Orbit/Scalars.lean#L159-L190).
2. [Sections 8–12](print/degree-and-contact-of-witt-flags.pdf#page=13) recover the curve by taking small weights on a growing grid. Rotate many copies and apply a Fourier transform to the copies. Polynomial multiplication on the coefficients modulo $T^N-1$ differs from multiplication modulo $T^N$ in only a bounded number of rows. The latter calculation is an orbit with known degree and contact. A second comparison, with the weight dropping by $1/L$ at each coefficient, gives the reverse inequality for degree.
3. [Theorem 2](print/degree-and-contact-of-witt-flags.pdf#page=3) determines when the original grading itself produces this orbit. For normalized grades $r_i\ge0$ with $Lr_i$ integral multiples of $p^{n-1}$, the exact tests on the middle flag $Y$ are

$$
\operatorname{diag}\left(\binom{Lr_i}j\right)Y^a\subseteq Y^{a-j/L}.
$$

It suffices to use powers of $p$ for $j$, including $1$. Those matrices act at the full precision. [Example 24](print/degree-and-contact-of-witt-flags.pdf#page=30) shows why the individual coordinates cannot be tested separately.

## Exact multiplication

For $A,B$ of elementary lengths $a_i,b_j$ use their tensor image $C$ in the tensor product of the ambient free modules. Its positive lengths are $a_i+b_j-n$ for the pairs with $a_i+b_j>n$. [Theorem 18](print/degree-and-contact-of-witt-flags.pdf#page=24) gives

$$
e(C)=\sum_j e(p^{n-b_j}A)+\sum_i e(p^{n-a_i}B)-\sum_z\Delta_z(A,B).
$$

The corrections are nonnegative. Put the two local systems of rows in independent coordinates $u,v$. Form the intersection after imposing each system separately, then divide by the span of products of allowed rows. The length of this quotient after imposing $u=v$ is the correction. [Proposition 20](print/degree-and-contact-of-witt-flags.pdf#page=26) gives the finite construction, including the shortened targets.

[Theorem 21](print/degree-and-contact-of-witt-flags.pdf#page=27) detects every possible correction with $n-1$ lines. If $A_z$ is the module of actual values of sections at $z$ and $u$ vanishes there, then

$$
\Delta_z(A,(u,p^j))=\operatorname{length}(p^j A)-\operatorname{length}(p^j A_z)\qquad(1\le j<n).
$$

All products are exact there precisely when the lengths of the individual cyclic summands are preserved. For two generically free modules the correction is positive precisely where both change type. At precision $p^2$ the line $(1,pT)$ has degree one for $L=1$. Its tensor square still has degree one. Pairing it instead with $(T,p)$ gives degree two, since the two exceptional points are now distinct.

## The two residue comparisons

[Theorem 25 and Corollary 26](print/degree-and-contact-of-witt-flags.pdf#page=31) give the full pencil contact for arbitrary digit weights. The interlaced Taylor profiles descend to the residue line and the degree estimate of the osculating curve becomes an equality. For Witt translation the graph on the first $d$ digits retains the slope modulo precisely $p^d$. In the actual digit model the integer grading step costs at most $p^{d-1}$ in order units, improving the $p^a$ allowance of [the homothety argument](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/WittVanishing/JetDuality/WittAction/Translation.lean#L54-L81), where $a\ge n$.

The geometric identification uses the Gaussian model. The paper does not assume that its entire subobject lattice consists of ordinary Witt submodules. The tensor theorem concerns embedded rational modules. [Section 19](print/degree-and-contact-of-witt-flags.pdf#page=35) states the remaining variational question. The global distribution pairing, the real comparison and the original marked arithmetic diagram still require separate arguments.

Run the checks from the repository root with Python 3.10 or later.

```sh
python3 -B computations/support/degree_and_contact_of_witt_flags.py
```
