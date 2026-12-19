# Real quadratic all-frame proximity and a genuine deletion loss

The [Gaussian fibre](gaussian-all-frame-proximity.md) has a single
complex place and the measured three-coordinate tail reaches the
same maximum as the full four-term vector. On the same formal
four-term simplex we now give a real quadratic fibre where this
property genuinely fails. We compute the precise correction in
the pinned [condition 260](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/11-abc-roth-subspace-class-groups/src/P/EffectiveHeightBounds/FormHeights/ComputableComputableCondition.lean#L55-L69),
and prove its scoped inequality without the general source theorem.

Let \(K=\mathbb Q(\sqrt2)\), \(O=\mathbb Z[\sqrt2]\),
\(u\in O\) with real embeddings \(v\ge2,\ \tau\in(1/4,2/3)\).
Put \(b=u+1,\ c=2u+1,\ D=ubc\) and use
\(x=(c,-2ub,uc,-b)\) with measured tail \(y=(-2ub,uc,-b)\).
These are primitive at every finite place since the three factors
\(u,b,c\) are pairwise coprime (in particular \(uc\equiv1\bmod b\)),
and the two products still have the fixed ratio \(2:1\).
The same elementary pair sums as in the
[original Gaussian identity](gaussian-same-fibre-capped-height.md)
give nondegeneracy, since \(u^2=1/2\) cannot hold for an algebraic
integer. The two embeddings are different, so this is not
base change of a rational point.

At \(v\) the full and tail maxima are \(H_+=2v(v+1)\).
At \(\tau\) the full maximum is \(C_-=1+2\tau\), uniquely the
deleted first coordinate; the tail maximum is
\(B_-=(1+\tau)\max(1,2\tau)\).
Thus, in the actual field-degree normalization,
\[
 h_y=\tfrac12\log(H_+B_-),\quad
 h=\tfrac12\log(H_+C_-),\quad
 \Delta=h-h_y=\tfrac12\log(C_-/B_-)>0 .
\]
The largest possible deletion loss in this family (over all admissible
nonrational integral inputs) is the unattained supremum
\(\frac12\log(4/3)\). Indeed for any real argument the deleted
coordinate can win only on \((0,1/\sqrt2)\) or
\((-1,-1/\sqrt2)\). On the positive interval the tail maximum changes
from \(b\) to \(2|ub|\) at \(1/2\); on the negative one it changes
from \(|uc|\) to \(2|ub|\) at \(-3/4\). Comparing the ratios gives
maximum \(4/3\) at the two rational transition points. Both
embeddings cannot be in winning intervals because their absolute
product would be less than the nonzero integer \(|Nu|\).
No irrational quadratic parameter has an embedding equal to a rational
peak. The strips below supply points arbitrarily close to it.

## Optimize the actual frames

Use \(\omega_{\mathfrak p}=\tfrac12\log N\mathfrak p\),
\(s_{\mathfrak p}=v_{\mathfrak p}(2)+2v_{\mathfrak p}(D)\), and
\(R_{\rm clip}=\sum\min(3,s_{\mathfrak p})\omega_{\mathfrak p}\).
Every frame chooses three of the four simplex forms independently
at each real place and each included finite place. Their nonzero
determinants are units. At a real place, with full maximum \(H_x\)
and tail maximum \(H_y\), the best omission gives
\(3\log H_y+\log H_x-\sum_i\log|x_i|\), before division
by the field degree. Unlike in the Gaussian case, the optimal
omission does not change the numerator \(H_y\).
At included finite places the maximum contributes
\(s_{\mathfrak p}\omega_{\mathfrak p}\) by primitivity.
The product formula and the same independent optimization of
\(s_{\mathfrak p}-3\) as in CP380 now give
\[
  \max_{T,F}\left(\Lambda(T,F)-3\sum_{\mathfrak p\in T}\omega_{\mathfrak p}\right)
   =4h_y+\Delta-R_{\rm clip}.
\]
Thus for \(\epsilon=1/(t_{\rm source}+1)\) the true worst signed
slack on the right of condition 260 is
\(R_{\rm clip}-h+\epsilon h_y\), or equivalently its inequality
requires \(R_{\rm clip}\ge(1-\epsilon)h_y+\Delta\).
The source gate is \(h_y>A(3,2,t_{\rm source})(1+\log8)\):
the list height is zero and the discriminant is 8.
No short-annihilator condition from 255 is being imported. More generally, for a nondegenerate \((n+1)\)-term zero-sum
simplex over a number field and a fixed global \(n\)-term tail,
ultrametricity makes the finite maxima of full and tail equal.
The same frame maximization and product formula give exactly
\(n h_y+h-R_{\rm clip}\) after optimizing the finite set cost,
where the clipping level is \(\binom n2\) and local degrees
are normalized as in the source. This is an identity of observables,
not an unconditional height inequality.

## Exact guards on actual squarefree strips

Prescribe \(u\equiv\sqrt2\bmod2\) at \(w=(\sqrt2)\), so
\(v_w(D)=1\). Fix the two primes \(\pi,\bar\pi\) over 7,
with \(\pi=(3+\sqrt2)\). For \(k=0\) impose \(u\equiv1\)
modulo \(\pi\); for \(k=1,2\) impose
\(u\equiv\pi^k\bmod\pi^{k+1}\) in terms of its chosen generator.
Impose \(u\equiv1\bmod\bar\pi\) and require \(D\) squarefree
away from \(\pi\). Then the overflow is \(w\pi^{d_k}\), with
\(d_k=(2k-3)_+\), so the exact worst proximity less \(h_y\) and
the set cost is
\[
 \max_{T,F}(\Lambda-3\textstyle\sum_T\omega)-h_y
   = \tfrac12\log\frac{7^{d_k}\max(1,2\tau)^2}
       {A_+(v)\,\tau^2(1+2\tau)}, \qquad
 A_+(v)=1+\frac1{4v(v+1)} .
\]
Indeed \(e^{2R_{\rm clip}}\) is \(2|ND|^2/7^{d_k}\), by the
product of the four coordinates and the overflow factor.
For \(1/4<\tau<1/2\) the sharp common additive bound in the
display is \(\frac12\log(224/3)\).
On the upper strip \(1/2<\tau<2/3\) it improves to
\(\frac12\log14\), since the ratio simplifies to
\(4\cdot7^{d_k}/[A_+(v)(1+2\tau)]\).
These constants are sharp as suprema when \(k=2\), \(v\to\infty\)
and \(\tau\) approaches the lower endpoint of the strip.
On the lower strip \(e^{2h_y}\ge15\), so the proximity is
strictly below \(3h_y+3\sum_T\omega\). On the upper strip
\(e^{2h_y}>18>14\), giving the stronger strict bound
\(2h_y+3\sum_T\omega\). These inequalities are independent
of a source cutoff and imply its restricted conclusion.
Actual lower-strip admitted inputs of \(k=0,1,2\) are
\(624+441\sqrt2,\ 494+349\sqrt2,\ 23342+16505\sqrt2\);
upper examples are \(50+35\sqrt2,\ 12730+9001\sqrt2,\
50348+35601\sqrt2\).

The refinements used here have positive thin-strip density.
For a real subinterval \(I\) compactly inside either strip and
any fixed ideal class modulo \(J\), the count up to \(v=X\) is
\(|I|X/(2\sqrt2\,NJ)+o(X)\). To prove this, first fix both
integer coordinates modulo an integer \(m\) lying in \(J\);
irrational rotation of the \(\sqrt2\) coordinate gives
density \(|I|/(2\sqrt2 m^2)\). Summing those classes in the
given ideal coset proves the formula. At a prime \(\mathfrak p\)
away from the fixed marks, exactly three distinct square
classes are forbidden (the three linear roots are distinct
away from 2); the Chinese remainder theorem gives the finite
products. To control the tail, if two points of a single class
modulo \(\mathfrak p^2\) have their second embedding in \(I\),
their difference norm is a nonzero multiple of \((N\mathfrak p)^2\),
so their first embeddings are separated by at least
\((N\mathfrak p)^2/|I|\). A squared prime dividing one of the
three nonzero factors has \(N\mathfrak p=O(\sqrt X)\), because
each factor norm is \(O(X)\) in the strip. Summing
\(O(X/(N\mathfrak p)^2+1)\) beyond \(Y\) gives
\(O(X(1+\log Y)/Y+\sqrt X\log X)\).
Here it suffices to bound the number of quadratic ideals of
norm \(n\) by the divisor count, which follows from prime
splitting. Taking \(X\to\infty\) and then \(Y\to\infty\)
proves the positive Euler product: none of the local factors
vanishes, and their deficits are summable. The same proof works
in any fixed shorter relative interval of large first embeddings.

## A weaker hypothesis and an information boundary

On \(v\ge6,\ 1/3<\tau<1/2\), keep the \(w\) parity and
assume only one of \(u,b,c\) is squarefree off \(w\).
Each leg has an off-\(w\) prime of norm at least 7 (3 and 5
are inert). The controlled leg contributes its full \(\log|Nf|\)
apart from its own part of the \(w\) cap, and the other two
distinct prime ideals contribute at least \(2\log7\).
Since \(|Nf|\ge Nu\) and
\(\log Nu-h=\log\tau-\tfrac12\log[2(1+1/v)(1+2\tau)]
\ge-\tfrac12\log35\), the worst slack is at least
\(\epsilon h_y+\log(49\sqrt{2/35})>0\).
The same argument permits controlled overflow by subtracting
the smallest off-\(w\) leg overflow. The single-factor version
of the strip sieve and CRT allow arbitrarily large prescribed
orders at two distinct new prime ideals on the other legs while
leaving the controlled leg squarefree. The proof makes no
uniform density assertion as those prescribed orders vary.

Even knowing a highly accurate **full** height is not a stable
substitute for the measured height. In a finite cylinder through
an admitted point choose two disjoint small-embedding strips around
different \(\tau_1,\tau_2\in(1/3,1/2)\). Refine the first embeddings
to short relative intervals around \(X/\sqrt{1+2\tau_i}\).
The preceding density argument still works in each such fixed
strip and relative interval. Diagonalizing over shrinking widths
gives pairs retaining all specified finite marks and with full
height difference tending to zero, but whose measured tail heights
differ in the limit by \(\Delta(\tau_2)-\Delta(\tau_1)\ne0\).
This does not claim literal equality of full heights or failure
of the source inequality. It is the geometric information loss
from deleting one marked real coordinate.

[The exact controls](../../computations/check_cp383.py) check finite instances of the relevant formulas; the full identity and density claims are proved above.
