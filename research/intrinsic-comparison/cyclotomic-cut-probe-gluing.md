# Independent metric probes need not glue

This is a fixed-cut result on the actual placed atlas of
[CP381](discrete-all-embedding-cut-metric.md), for the same
all-embedding squared norm. It concerns a cyclotomic-coefficient
observation, not a scalar observation in \(\mathbb Z[U]\).
Use the old positive site-3 mask \(\{a,b,d\}\). The word \(b\)
in the long \(be\) pair is observed with physical value
\(6s(1-\zeta_5)\), \(s\in\mathbb Z\), on the constant monic lane;
the five other observed typed values are zero. This is the long
slot of the actual old chart \(M_{0123}\). Its genuine ordered
return moves the word and its mask to the corresponding long slot
of \(M_{0132}\); this is not a fixed comparison of the word \(b\)
between weights.

We give exact gluing criteria and excesses for this entire line
in both the old placed equalizer \(E\) and its generated \(F\).
Put \(u=6^{1/7}\) and \(C=3(1+u^2)\); divide squared scores by
\(36\cdot7u^{-10}\). A probe relaxation minimizes each of the 30
mixed cyclotomic differences independently under its own scalar
cut data, then adds the costs. This gives a lower bound but need
not give a simultaneous fill.

## Probe compatibility and the quintic retract

In the \(3\times5\) integer grid for
\(\mathbb Z[\zeta_3,\zeta_5]\), last row and column zero, a
mixed difference is the difference of a row pair followed by the
difference of a column pair. For each coordinate a system of all
30 proposed values is the image of an integral coefficient grid
if and only if it satisfies both row- and column-triangle identities
on the complete sets of pairs. Necessity is subtraction. For
sufficiency, the eight differences using the last row and column
as anchors reconstruct the nonzero-grid entries, and the two
identities recover all other probes. The same reconstruction
preserves the equal-total equations of \(E\), and the \(F\)
congruences modulo 6, because every reconstructed entry is itself
one of the prescribed probes. Thus simultaneously choosing
scalar optima is a compatibility condition, not a license to
choose unrelated chart fills.

Let \(N_5(z)=\sum_{i<j}(z_i-z_j)^2\) on
\(\mathbb Z^5/\mathbb Z\mathbf1\); it is the quintic trace
squared norm. Write a coefficient as \(x+\zeta_3 y\).
The full form is \(N_5(x)+N_5(y)+N_5(x-y)\).
When the observations are quintic, the \(x\) and \(x-y\)
row-difference systems have the same observed data and \(y\)
has zero observations. Picking a quintic optimum and \(y=0\)
simultaneously attains this bound. Conversely equality forces
\(N_5(y)=0\) in each free coordinate. All optima are therefore
quintic for these data. The same argument supplies a cubic
retract for cubic coefficients by exchanging the prime factors.
No analogous scalar retract for completely general cyclotomic
observations follows.

## Exact gap for the old equalizer

Write \(e=e_0-e_1\) for the quintic coefficient vector.
In \(E\), for common total \(6b\), the variable part is
\(C\|b-(s/C)e\|^2\) in the full cyclotomic form.
Subtracting the common completed-square constant also on the
probe relaxation reduces the excess to a squared rounding gap.
By integral translation along \(e\) and reflection it suffices to
use \(\delta=\operatorname{dist}(s/C,\mathbb Z)\in[0,1/2]\).

For \(z=(\delta,-\delta,0,0,0)\), minimizing
\(N_5(c-z)=5\min_\mu\sum_i(c_i-z_i-\mu)^2\) over
integer \(c_i\) makes the last three entries equal. In fact each
entry must round to a nearest integer for the optimal mean
\(\mu\); a tie would allow switching one entry without cost at
that mean and then strictly decreasing the cost by reoptimizing
the mean. Translate the last three entries to zero. With
\(d=c_0-c_1\) and \(q=c_0+c_1\), the error becomes
\[
  \tfrac52(d-2\delta)^2+\tfrac32 q^2,\qquad d\equiv q\pmod2.
\]
Compare the nearest even and odd \(d\), with respectively
\(q=0\) and \(q=\pm1\). The minimum quintic error \(M\)
is \(10\delta^2\) up to \(2/5\), and
\(4-10\delta+10\delta^2\) afterwards. Independent column probes
choose nearest integers for each of the six differences of
magnitude \(\delta\) and one of magnitude \(2\delta\).
Their minimum \(L\) is \(10\delta^2\) up to \(1/4\), and
\(1-4\delta+10\delta^2\) afterwards. Consequently the exact
old-equalizer excess above the independent score is
\[
2C(M-L)=
\begin{cases}
 0&0\le\delta\le1/4,\\
 2C(4\delta-1)&1/4\le\delta\le2/5,\\
 2C(3-6\delta)&2/5\le\delta\le1/2.
\end{cases}
\]
Its supremum over integers \(s\) is \(6C/5\), not attained:
\(1/C\) is irrational, so its integer multiples are dense
modulo 1 and none has distance exactly \(2/5\).
For \(s=3\), \(1/4<3/C<2/5\), the true total is uniquely
zero. Two incompatible independent probes select a nonzero
total while the anchor differences select zero. The exact
excess is \(2(12-C)\) and the true score is 360.

## The generated algebra fails at different inputs

On this constant lane \(F\) ties the six totals modulo 6.
Write \(d(r)\) for the least cyclotomic squared norm of a
representative of a residue \(r\) modulo 6. The hidden score
for our data is
\((C-1)d(r)+d(r-se)\).
Every scalar probe has unique minimizing common residue zero:
changing to \(\pm1\) charges \(C-1>7\) on the other five
observations while saving at most 5 on the active square;
a residue farther from zero charges at least \(4(C-1)>9\).
This only fixes the residue, not the sign of a nearest omitted
representative at a tie.

The true common residue is uniquely zero as well. If a
nonzero residue has shortest representative \(v\) with
\(\ell=\|v\|^2\), the nonzero cyclotomic integer norm bound
\(\ell\ge8\) follows by arithmetic-geometric mean over the
eight embeddings. Let \(d_0=d(-se)\); the reverse triangle
inequality gives hidden cost at least
\[
(C-1)\ell+\bigl(\max(0,\sqrt{d_0}-\sqrt\ell)\bigr)^2 .
\]
The quintic calculation above, applied at
\(\delta'=\operatorname{dist}(s/6,\mathbb Z)\) and scaled by
\(2\cdot6^2\), gives \(d_0\in\{0,20,80,108\}\).
The lower bound is \(>d_0\) because \(C>8\): if
\(\ell<d_0\), use \(C\sqrt\ell>2\sqrt{d_0}\); otherwise
the first term alone suffices. The exact comparison is
\[
\begin{array}{c|rrrr}
\operatorname{dist}(s,6\mathbb Z)&0&1&2&3\\
\text{true hidden score}&0&20&80&108\\
\text{independent hidden score}&0&20&56&108 .
\end{array}
\]
Thus the generated probes fail to glue exactly at \(s\equiv\pm2
\pmod6\), with excess 24. At \(s=2\), \(E\) glues while \(F\)
does not. At \(s=3\) the reverse holds: \(F\) has exactly the
two active omitted values \(\pm3(1+\zeta_5)\) in units of 6,
all other omitted values zero, giving total score 288 and hence
the ratio \(E/F=5/4\) there. The two minimizers follow also
from the rounding formula at \(\delta'=1/2\): the odd
difference wins, with its two possible sums \(q=\pm1\).

As a distinct row-side test, the cubic observation \(6\cdot
2(1-\zeta_3)\) in the same slot shows why column identities
alone do not suffice. The three scalar row differences of the
omitted coordinate want \(-2,+2,+2\); the third should be the
first minus the second. In the cubic trace form the true hidden
score per cubic copy is 24, against independent 12. This follows
by the least differences on residues \(0,2,4\): one difference
must have size at least 4, and the three possible ordered lifts
attain 24. Nonzero common residue cannot improve: the least
nonzero cubic squared norm is 2 (a signed coordinate vector)
and the next is at least 6. At norm 2, the sum of least
residue differences after subtracting \(2(e_0-e_1)\) is
at least 14, giving \(2(C-1)+14>24\); at norm at least 6
the other five observations already cost more than 24.
There are four cubic copies in the full trace form, giving
full normalized excess 48.

## Further cuts that keep the observed word

The same \(s=2,3\) contrast survives every nonempty proper literal
mask that keeps the selected long word (one may also put that
datum on another selected long word). The exact result on the
whole line can be written as four scalar rounds. If \(m\) physical
words survive, write \(W_o=m(1+u^2)\),
\(W_u=(3-m)(1+u^2)\), \(C_S=W_o+W_u/2\).
The quintic retraction still applies; in the coefficient grid the
three unused columns have the same fills at the optimum.
Indeed replacing all three by whichever of the three minimizes
the sum of its interactions with the two used columns cannot
increase those interactions, and strictly removes their mutual
cost if they differ. Every column has its own feasible equations,
and the three columns in question have identical zero observations.
Shift those three to zero.

For \(E\) let \(b=c_0+c_1\zeta_5\) be the total and set
\(d=c_0-c_1\). On each untouched pair a split into two quintic
integers adds a penalty equal to half the least trace norm in
the class of \(b\bmod2\). That least norm is 0 for both
coefficients even, 4 for one odd, and 6 for both odd: the
minimum nonzero forms of norm 4 are signed coordinate vectors.
Thus in quintic units the true increment over the zero total
is the minimum over integers \(d\) of
\[
  \tfrac52 C_S d^2-10s d+P(d),\qquad
  P(d)=\begin{cases}
 0&d=0\bmod4,\\
 3W_u&d=2\bmod4,\\
 \tfrac32 C_S+2W_u&d\text{ odd}.
 \end{cases}
\]
To see this, for odd \(d\) use the least allowed
\(c_0+c_1=\pm1\), and for even \(d\) use zero: changing it
to \(\pm2\) costs \(6C_S>3W_u\) and can save no more
than \(3W_u\) in the split penalty. This gives one nearest
round in each of four residue classes of \(d\).
If \(A_\alpha\) denotes the set of minimizing integer totals for
\(C_S b^2-2\alpha b+(W_u/2)\mathbf1_{b\ {\rm odd}}\),
the independent optima glue exactly when
\((A_s+A_s)\cap A_{2s}\ne\varnothing\).
The two active column totals come from \(A_s,A_{-s}\) and
their difference from \(A_{2s}\). Splits on unseen pairs can
then be chosen coherently: for two odd endpoint totals use
the same rounding sign so their difference splits exactly.
At \(s=2\) these scalar optimizers agree; at \(s=3\) the
optimal totals on the separate probes are still 0 for \(\pm3\)
and 1 for 6. The four-class formula gives true \(d=0\) uniquely,
so the same exact excess \(2(12-C)\) remains.

For \(F\) the scalar residue-zero choice remains strict:
for residue one step away the other observed and unseen pairs
together cost \(C-1>7\); at least two steps away they cost
at least \(2(C-1)>9\). The active observed square can save
at most 5 in the first case, or 9 in total.
In the genuine cyclotomic minimum, a nonzero common residue makes
every unseen pair pay at least 8, since some entry is a nonzero
algebraic integer. For \(m<3\) and \(\ell\le d_0\) the
combined excess above the zero-residue cost is bounded below by
\(W_o\ell+8W_u-2\sqrt{d_0\ell}\ge8W_u-d_0/W_o>0\),
as \(8W_oW_u=16(1+u^2)^2>108\).
For \(\ell\ge d_0\), already \((W_o-1)\ell+8W_u>d_0\).
Thus the zero-residue class, the true and probe scores, and
the exact excess 24 at \(s\equiv\pm2\bmod6\) are unchanged.
All claims refer to retaining the observed word; a drop that
forgets it need not retain its obstruction.

[Exact reproduction](../../computations/check_cp382.py) checks selected scalar, monic and shear identities. It does not simulate the Fontaine ring.
