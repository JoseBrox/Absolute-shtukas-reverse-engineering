# Near-CM size and the actual conductor lattice

AHE3, a scoped extract from [the H-team contribution #19](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/19), pinned at [its source note](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/5a6782f1bb6a7ad990a58e5fae8afdfd4ecbb262/research/arithmetic-hodge-extension/02-full-size-obstructions-and-frey-bridge.md). This depends only on the already integrated [AHE1–2](01-integral-weierstrass-lift-and-certified-size.md) and standard analytic variation of periods in a smooth family. The sign convention and lattice notation are those of AHE1–2, with L the dualizing extension and U the ordinary one. The assembly does not adopt the rest of the draft or assert a general lower bound for U.

Consider the genuine infinite semistable family
\[
 E_n:y^2+y=x^3-nx,\qquad n\ge1,\quad 3\nmid n.
\]
Here b_2=0,c_4=48n,c_6=-216,Delta=64n^3-27=(4n-3)(16n^2+12n+9). Delta is odd and prime to 3, and gcd(c4,Delta)=1. Thus this displayed model is everywhere minimal and semistable, not just a formal family of Hodge lattices. It includes 37a1. With the actual class v of the [reviewed AHE1–2 note](01-integral-weierstrass-lift-and-certified-size.md), put t=n^(-3/2)/4 and rescale x=n^(1/2)X, y+1/2=n^(3/4)Y. The complex curve becomes Y^2=X^3-X+t. Its Hodge projection alpha_0(t) of X dX/(2Y) onto dX/(2Y) depends real-analytically on t near 0: a smooth proper analytic family has locally constant homology and holomorphic period integrals of these classes, and the Hodge projection is the quotient of their real-analytic period determinant by a nonzero area. At t=0 the automorphism (X,Y)->(-X,iY) acts by i on the holomorphic differential and -i on the second-kind class, so alpha_0(0)=0. Thus alpha_0(t)=O(t) and the area A_0(t) is bounded above and below by positive constants. Scaling gives
\[
 A_n\asymp n^{-1/2},\quad h_F(E_n)=\tfrac14\log n+O(1),\quad
 \alpha_n=n^{1/2}\alpha_0(t)=O(n^{-1}).
\]
For the **actual dualizing** extension L (conductor ignored), take the integral lift v itself:
\[
 e^{s(L)}\le (A_n/\pi)|\alpha_n|=O(n^{-3/2}),\qquad
 s(L)\le -6h_F(E_n)+O(1).
\]
This excludes any uniform lower bound s(L)>=-delta h_F-C for delta<6, even on genuine semistable curves over Q. In particular, proving one for the larger dualizing lattice and transferring merely by polarization or dropping the finite conductor condition cannot establish the target. It also refutes archimedean-only claims controlling the defect of every integral primitive second-kind lift. It is **not** a counterexample to the full U.

Indeed for p|N_n, node equations are 3x_p^2=n, 2y_p=-1, 8x_p^3=1 mod p. Thus an admissible m satisfies
\[
 3m^2\equiv n,\quad 8m^3+1\equiv0\pmod{N_n}.
\]
N_n>1 and m cannot be zero. For large n, |alpha_n|<1/2, so e^{s(U)}>=A_n/(2pi) and exact splitting is excluded on this tail. This lower estimate only reaches delta=2. A stronger actual bound on an explicit infinite subfamily: if p=4n-3 is prime (infinitely many such n, by infinitude of primes 1 mod 4; \(p\ne3\), so 3 does not divide n), the unique node at p has x_p=1/2. Then every admissible m has |m|>=(p-1)/2=2n-2, and e^{s(U)} is at least c sqrt(n). The same proof holds when 4n-3 is squarefree; more generally the bound uses rad(4n-3), as all of its prime factors impose the same 2m+1 congruence. This is independent full-size positivity on a thin/explicit favorable family, not a general breakthrough; for such n the conductor is already large. On the full family a lower estimate for least |m| of order n^{epsilon} (epsilon>0) would give some delta<2, and n^{1/2-o(1)} would give the sharp target. The two displayed simultaneous congruences are exact; they do not prove this magnitude. They also show that a large conductor is not interchangeable with an independently lower-bounded real defect.

## Exact finite controls

[The standalone check](../../computations/CP-H01/check-near-cm-nodes.py) tests the two nodal congruences, simultaneous CRT class and the squarefree factor bound in the original integer family. It does not numerically certify the analytic asymptotic. The asymptotic uses the involution at the smooth limiting curve, not a fit to these controls.

The replay covers 171 models, 578 bad-node checks and 151 squarefree-factor cases for the recorded finite range.
