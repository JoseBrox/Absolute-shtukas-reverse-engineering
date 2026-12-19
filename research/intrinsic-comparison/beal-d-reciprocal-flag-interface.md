# Reciprocal transport of the actual Beal D flags

The pinned source uses
[short and long flag vectors](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L885-L902),
[good-prime D contact](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L2072-L2085)
and an
[actual weighted pair of Fontaine inputs](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/build/main.tex#L1483-L1510).
Here we compare their exact local rows, including successive kernels at
any **declared** width. The source itself uses only its one- and two-read
profiles. Neither an extra term in its gain nor a result about the
Beal inequality follows.

## The true reciprocal map carries the same old row

Use \(p>3\), the D short branch of
[CP378](beal-d-third-pivot.md), \(\rho=\zeta-\zeta^2\), and the
actual base operation exchanging the labelled terms \(B,C\).
The base coordinate \(r\) becomes \(1/r\); using the designated
reciprocal parameter on the long side gives the same local \(T_0\).
Thus the short \(U=V\equiv1\) becomes long \(U=-V\equiv-1\).
This is a map over a label swap, not a deck map on one fixed
ordered triple. Use the genuine short basis
\(\alpha_S=(0,1),\beta_S=(1,0)\), and the declared unimodular long basis
\(\alpha_L=(2,-1),\beta_L=(1,0)\).
For \(v=(V-1)/(V+1)\), the two normalized slopes are
\[
  s_S=-\frac{2v}{\rho+v},\qquad
  s_L=-\frac{2\rho v}{1+\rho v}
      =-\frac{3s_S}{1+2s_S}.
\]
The long basis comes from expanding the original lifted row as
\((-\,\zeta-\zeta^2 V)\alpha_L+\rho(1-V)\beta_L\); its leading
factor is an evaluation unit. Equivalently the base matrix
\(\begin{psmallmatrix}1&-2\\2&-1\end{psmallmatrix}\) has square
\(-3I\) and exchanges the rows projectively.

Put \(\mathscr A=A_{\inf}\) and \(H_N=\mathscr A[1/p]/\xi^N\).
For \(x\ge0\) rational choose the specified weight bracket \(T_w\)
of valuation \(x/2\), so the two physical inputs lie in
\(T_w\mathscr A\oplus T_w^{-1}\mathscr A\). Let \(F_j(y)=
y_1+\widetilde s_j y_2\) in the two normalized charts. The lift
of the analytic formula is the identity
\[
  (1+2\widetilde s_S)F_L(y_1,y_2)=
       F_S(y_1,2y_1-3y_2).
\]
The triangular map \(M(y_1,y_2)=(y_1,2y_1-3y_2)\)
is bijective on these actual weighted inputs: in their integral
coordinates its lower left coefficient is \(2T_w^2\) and its
second diagonal coefficient is \(-3\). The scalar on the left has
unit evaluation. It preserves successive kernels and the valuations
on their divided rows: multiplying by a unit of evaluation valuation
zero commutes with the first nonzero division on each preceding kernel.
There is no selection of a second independent input lift.

For the short complement \(\beta_S+k\alpha_S\), the transported long
complement after scalar normalization is \(\beta_L+\ell\alpha_L\),
\(\ell=-(k+2)/3\). One has
\(s^L_\ell=-3s^S_k\) and
\(2\ell+1=-(2k+1)/3\), so the exact CP378 \(p\)-local carry
test is the same. The same numerical complement in both charts is
invariant only at the half-shear \(k=-1/2\); a transported global
integer complement exists for each \(k\equiv1\pmod3\). These
are different conditions from making each chart integral at a
prescribed good-prime depth. At 3 the same *algebraic* weighted
matrix, if considered on the integral inputs, is not bijective:
its cokernel is \(\mathscr A/(3)\) by the lower shear. This is
not an assertion of the source D profile at 3.

## Matching an X row uses genuinely different marked inputs

The X reciprocal operation \(t\mapsto1/t\) also exchanges \(B,C\),
on its own weighted cover and with \(A\) fixed, but does not identify
the X positive-contact locus with D's. For a positive same-contact
control at 13, take two actual
[marked \(E_9\) inputs](openai-beal-good-prime-pivot-optima-and-marked-ramification.md):
D at depth \(2j\) measuring \(B\), so \(m_D=6j\) and
contact \(c=3j\); X at depth \(j\) with the cube term relabelled
to its measured \(A\), so \(m_X=3j\). Here \(j\ge1\).
These are separate marked sums. The two short slopes are \(p^c\)
times unramified units. Their ratio \(b=\widetilde s_X/\widetilde s_D\)
is an integral unit using the canonical unramified lifts, so
\(C_S=\mathrm{diag}(1,b)\) satisfies \(F_{DS}C_S=F_{XS}\).
Its genuinely transported long comparison is **not** generally
diagonal:
\[
  C_L=M^{-1}C_SM=
       \begin{pmatrix}1&0\\ 2(1-b)/3&b\end{pmatrix},
  \qquad
  F_{DL}C_L=\frac{1+2\widetilde s_X}{1+2\widetilde s_D}F_{XL}.
\]
Choose between the two D signs of \(T_0\). Their leading
normalized short units are opposite modulo \(p\), so at least one
has \(b\not\equiv1\pmod p\) and genuinely needs this mixing.

For the same labelled \(E_9\) input at 19 with D measuring \(B\)
of order three, D has contact \(3/2\) but X is off its measured
\(A\) locus. The X residue slopes
\(-2\pm\sqrt3,(-1\pm\sqrt3)/2,1\pm\sqrt3\) are not rational
over \(\mathbb F_{19}\), so every rational X flag has contact zero.
At common \(x=3/2\) the first minima are \(3/4\) for the D mark
and \(-3/4\) on the X unit chart. Equal labels or cover degree
therefore do not provide the previous matched-row interface.

## A linked-sign obstruction on a declared native order

To separate sign-selected transport from transport of *both*
opposite marks at once, use the actual \(2T_0\) conductor of the
[opposed sign comparison](openai-beal-shared-opposition-chart-and-native-two-jet-boundary.md)
and its declared integral lift
\(\mathscr A[Z]/(Z^2-\tau^2)\), where \(\tau=\langle T_0\rangle\).
Its evaluation on the two signs is the order of pairs congruent
modulo \(2\tau\); use its image in \(H_N\) rather than choosing
unrelated inputs on the two signs. Fix one constant reference
short symmetric slope \(\sigma\), and target the two long
symmetric slopes \(\mp3\sigma\), as supplied by reciprocal
transport and opposition. After weighting put
\(q=\widetilde\sigma/T_w^2\), and seek a common lower shear
\((u,v)\mapsto(u,a u+b v)\) with \(a,b\) in that image,
and evaluation-unit row multipliers. With signs numbered \(+,-\),
row comparison forces
\(\mu_\pm=1+q a_\pm\) and
\(b_\pm=\mp3\mu_\pm\). Hence
\(\mu_++\mu_-\in2\tau\overline{\mathscr A}\),
where \(\overline{\mathscr A}\) is the image in \(H_N\),
and \(\mu_+-\mu_-\) is an evaluation unit in that image.
Since \(a_+-a_-\in2\tau\overline{\mathscr A}\), necessity is
\((\tau q)^{-1}\in\overline{\mathscr A}\).
Conversely take \(a=(0,-2q^{-1})\) and \(b=(-3,-3)\);
when that condition holds they are linked and the two multipliers
are \(1,-1\). This is an exact criterion for this lower-shear
observer, not a general obstruction to other encodings. If the short reference also carries both opposite signs, the target slopes are obtained simply by the common diagonal factor \(-3\), and no such obstruction occurs.

It gives a finite-width valuation law. With \(c=m/2\),
\(P=\langle p\rangle,\xi=p-P\), one has
\((\tau q)^{-1}=WD(1-\xi/p)^c\), where \(W\) is an integral
unit, \(D=T_w^2/\tau^2\) is a bracket of valuation \(x-2c\).
If this valuation is negative, the zeroth term already fails.
Otherwise put \(k=\lfloor x-2c\rfloor\) and \(D=P^k D_0\) with
evaluated valuation of \(D_0\) in \([0,1)\). Substituting
\(P=p(1-\xi/p)\), the integral criterion through width \(N\) is
\[
 k-j+v_p\binom{c+k}{j}\ \ge0\qquad(0\le j<N).
\]
Sufficiency is expansion by these integral coefficients.
For necessity subtract previous integral terms at the first
failure and use the principal evaluation kernel successively;
\(D_0\) adds less than one to an integral valuation, so cannot
repair a negative one. Width one requires \(x\ge2c\) sharply.
At the genuine odd contact \(c=3/2\), the thresholds at widths
one, two and three are \(3,4,5\) at \(p\ge7\), and \(3,4,4\)
at \(5\) when the same local contact is imposed. No finite \(x\)
works at all widths: for integral \(c\) use the last nonzero
binomial coefficient, and for half-integral \(c\) take \(j=p^a\)
with \(a>k\) sufficiently large, where the \(p\)-adic digit of
\(c+k\) is \((p-1)/2\) and the binomial is a unit.
This concerns the declared linked observer and does not assign
a third reading to the source.

[Exact reproduction](../../computations/check_cp382.py) checks selected scalar, monic and shear identities. It does not simulate the Fontaine ring.
