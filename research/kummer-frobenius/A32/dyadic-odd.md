## Dyadic depth two and every odd unit exponent

For \(t=(-1)^\delta4\,5^v\), \(v\in\mathbb Z_2^\times\), and \(4\mid k\), \(k\ge4\), the A146 mixed- and plane-divisibility outcomes at \(t\) are the same as those at \(t_*=(-1)^\delta4\cdot 5\).

Use A146's certified radical group with coordinates \((\chi,c_2,c_5)\). Its cross-coordinate condition is the parity relation on \(c_2,\chi\), and its translation law multiplies each translation coordinate by the same cyclotomic character. Thus \(F_v:(\chi,c_2,c_5)\mapsto(\chi,c_2,v c_5)\) is a continuous group automorphism. The coefficient cocycle satisfies \(c_t=2c_2+v c_5+\delta(\chi-1)/2=c_{t_*}\circ F_v\) up to compatible choice of roots. For nonintegral \(v\in\mathbb Z_2\), the choice can be made at each finite precision \(h\) by choosing an ordinary nonnegative integer \(v_0\equiv v\bmod 2^h\). Then \(5^{v-v_0}\) has a \(2^h\)-th root \(5^{(v-v_0)/2^h}\) in \(\mathbb Q_2\); the finite Kummer coordinates agree with those of the corresponding integer tower, up to a change of roots. Equivalently pass to their compatible inverse limit. At \(d=2\), A136 gives \(a=s'=1\), \(b'=0\). There is only one possible positive mixed correction and the required precision for \(H'\) in A146 is \(N=3\). Since \(5^v\equiv5\bmod8\), the norm units \(1\mp t\) agree with \(1\mp t_*\) modulo 32. The coefficient of \(Z'\) inside \(H'\) has valuation four, so the residue of \(H'\) modulo 8 is \(c_5\) times the same vector at both parameters. It therefore agrees with \(v^{-1} F_v^* H'_*\). The residues \(Z'\equiv c_2 b_k\bmod2\) and \(\eta\equiv c_t b_0\bmod2\) pull back identically. These are all the class residues used by the plane test and A146.1. The underlying action matrices pull back to every precision; rescaling the relation \(H'\) by a 2-adic unit preserves membership. This proves the assertion.

In the original scales the following classification holds for both signs and *every* odd \(v\) at the named weights:
\[
\begin{array}{c|rrrr}
 k&s&b_{\rm mix}&w_2&w_3\\\hline
 4,8,16,32,64 & 4&2&4&6\\
 12,20,24,28 & 4&1&4&5 .
\end{array}
\]
The two rows use only the indicated A146 reference calculations. The unit-exponent equivalence holds for all admissible \(k\); the table does not extrapolate a weight pattern.

As an independent check at \(k=4\), the original exact A28 three-class solver and certificate verifier ran on all 64 odd residues \(v\bmod128\) and both signs. The precision \(N=3\) and invariant-denominator allowance \(C=4\) suffice. In all 128 inputs the mixed test succeeded and the plane test was obstructed, giving 256 verified congruences. The finite sweep exhausts all odd \(v\in\mathbb Z_2\) by the precision of the action and the norm residues; it agrees with the automorphism proof.

### Uniform classification in weight

In fact the table extends to **every** \(k\ge4\) divisible by four. The first row holds exactly when \(k\) is a power of two. This follows by explicit congruences in the actual Galois representation.

By the preceding equivalence take \(v=1\). Use \(b_j=e_0^{k-j}e_1^j\) with the final Tate twist implicit, and write \(c=c_t=2c_2+c_5+\delta(\chi-1)/2\). Use the four simultaneous generators in \((\chi,c_2,c)\) coordinates
\[
 S=(-1,0,0),\quad F=(5,1,0),\quad U=(1,2,0),\quad B=(1,0,1).
\]
They lift generators of the cyclotomic factor and span the full translation kernel. Their \(c_5\) values in this order are \(\delta,-2-2\delta,-4,1\). The first two act diagonally on \(b_j\), with multipliers \((-1)^{j+1}\) and \(5^{j+1}\). The action of \(U\) is trivial, and \(B\) acts by \(e_0\mapsto e_0+2e_1\). Put
\[
 h=L_+b_0-L_-(e_0+e_1)^k,\qquad 5^{L_\pm}=1\mp t\bmod 32 .
\]
Both \(L_\pm\) are odd and \(h_0=L_+-L_-\equiv2\bmod4\) for either sign of \(t=\pm20\). At the necessary precisions A146 gives \(H'=c_5 h\bmod8\), \(Z'=c_2 b_k\bmod2\), and \(\eta=c b_0\bmod2\). In A136 the orders are \(s'=1,b'=0\). To interpret the congruence in the rational-image lattice, A132 permits a rational \(x\) whose coboundary is integral, with congruences modulo the displayed integral multiple of \(T\). The following arguments allow arbitrary such rational cochains. The witnesses for existence are integral.

For the plane, positive divisibility requires \((g-1)x=2\eta(g)-\lambda H'(g)\bmod4T\) on the generators. The bottom row at \(S\) gives \(x_k\equiv\lambda\delta h_k/2\bmod2\mathbb Z_2\). Its row at \(F\) then forces \(2\lambda h_k\equiv0\bmod4\), because \(k\) is even and \((5^{k+1}-1)/4\) is odd. Since \(h_k\) is odd, \(\lambda\) must be even. In the top row at \(B\) the coboundary vanishes, and \(2-\lambda h_0\equiv0\bmod4\) forces \(\lambda\) odd. Thus the plane order after splitting off \(H'_{\rm sat}\) is zero.

By A146.1, the sole positive mixed quotient increment is equivalent to the simultaneous congruences
\[
 (g-1)x\equiv4 Z'(g)-4l\eta(g)-m H'(g)\pmod{8T},
 \qquad l,m\in\mathbb Z_2.
\]
At \(U\) the bottom row forces \(m\) even. At \(S\) the even rows force \(x_j\equiv m\delta h_j/2\bmod4\mathbb Z_2\). Substituting into \(F\) gives, for every even \(j\),
\[
 4\,\mathbf1_{j=k}+2m h_j\equiv0\bmod8 .
\]
Here the odd factor \((5^{j+1}-1)/4\) may be replaced by 1 in the term \(2m\delta h_j\), since \(m\) is even. The bottom forces \(m/2\) odd. Hence \(h_j\) is even at every other even \(j\). Modulo two,
\(h=e_0^k+(e_0+e_1)^k\). The factorization
\((1+X)^k=\prod_{b:\,k_b=1}(1+X^{2^b})\) over \(\mathbb F_2\) shows that the only nonzero term of \(h\) is its bottom precisely for powers of two. Since \(4\mid k\), all nonzero terms have even indices. This rules out the mixed increment for every other weight.

Suppose now \(k=2^m\) with \(m\ge2\). In the congruence choose the coefficient of \(H'\) equal to 2, take \(l=1\), and start with \(x=\delta h\). The generators \(S,F,U\) already satisfy their equations. Indeed \(v_2\binom{k}{j}=m-v_2(j)\) for \(0<j<k\), so the odd rows of \(h\) vanish modulo four and \(h+b_k\) vanishes modulo two. For \(B\), its action fixes \(h\bmod8\): the shift by \(2e_1\) on either pure \(k\)-th power has all nonconstant binomial terms divisible by eight. The outstanding right side is \(-4b_0-2h\bmod8\). Only rows \(k/2,k\) can be nonzero, the former a multiple of four and the latter a multiple of two. The top coefficient is zero since \(h_0\equiv2\bmod4\). Add to \(x\) suitable integer multiples of \(2b_{k/2-1}\) and \(b_{k-1}\). Their \(B\)-coboundaries are \(4(k/2+1)b_{k/2}\bmod8\) and \(2b_k\). Their \(S,F,U\)-coboundaries are zero modulo eight, since both indices are odd. This solves every generator equation.

Finally \(a=1\) bounds the mixed increment by one. A146.2 now yields \(s=w_2=4,\ b_{\rm mix}=2,\ w_3=6\) for powers of two, and \(s=w_2=4,\ b_{\rm mix}=1,\ w_3=5\) for all other multiples of four.

### Higher even depths with \(v_2(d)=1\)

The same classification holds when \(d\equiv2\bmod4\), \(2\le d\le v_2(k)\), and \(t=(-1)^\delta2^d5^v\), \(v\in\mathbb Z_2^\times\). Its original-scale orders are \(s=w_2=d+2\), with \(b_{\rm mix}=2,\ w_3=d+4\) for powers of two and \(b_{\rm mix}=1,\ w_3=d+3\) for every other admissible \(k\). Thus the depth can be arbitrarily large, with the displayed constraint on weight.

Here A136 gives \(a=1,\ s'=d-1,\ b'=0\). The A146 mixed test requires precision \(N=d+1\le v_2(k)+1\). Root-index independence applies and \(3d\ge N+2\), so only the first odd row survives. The coefficient of the \(Z'\) correction in \(H'\) has valuation \(d+2>N\). As before one can take \(v=1\) by scaling \(c_5\); the units \(1\mp t\) only enter modulo \(2^{d+3}\), and \(5^v\bmod8\) is fixed for odd \(v\). Put \(h=2^{d-2}\widehat h\). The two coefficients \(L_\pm=\log_5(1\mp t)\) have order \(d-2\). Their difference has order \(d-1\), since \((1-t)/(1+t)-1\) has order \(d+1\), while division by \(\log 5\) subtracts two. Thus \(\widehat h\) has exactly the normalized parity and top coefficient properties of the \(d=2\) proof. Dividing the mixed congruence by \(2^{d-2}\) gives
\[
 (g-1)x'\equiv4 c_2 b_k-4l c b_0-m c_5\widehat h\bmod8T .
\]
This change of unknown works in rational cochains. Every integral witness \(x'\) gives the admissible original witness \(2^{d-2}x'\). The generator values of \(c_5\) are now \(\delta,-d-2\delta,-2d,1\). Since \(v_2(d)=1\), the \(U\)-row still forces \(m\) even. The \(F\)-row obstruction becomes \(4\mathbf1_{j=k}+dm\widehat h_j=0\bmod8\), which is the same obstruction because \(d-2\) is divisible by four. In the solution with \(m=2\) the very same witnesses apply. Dividing the plane test by \(2^{d-2}\) likewise gives the earlier modulo-four system; its \(F\)-row uses \(d\equiv2\bmod4\). Thus the lower and upper conclusions both carry over. For example \(d=10,k=1024\) gives \(s=w_2=12,\ b_{\rm mix}=2,\ w_3=14\) for every odd unit exponent and either sign.
