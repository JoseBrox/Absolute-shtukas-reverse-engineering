# The quadratic norm family at level sixteen in the 96/215 fiber

Write $\lambda=96/215$, $\Delta=25585=5\cdot7\cdot17\cdot43$, $R=\sqrt\Delta$, $K=\mathbb Q(R)$ and $s=R/215$, so $s^2=1-\lambda$. Let $S_f=\{2,3,5,7,17,43\}$ and also use the real place. For a quadratic Kummer parameter $t\in K^\times$ define the three actual Brauer classes
$$
 E(t)=\operatorname{cor}_{K/\mathbb Q}\big((\lambda,t),(1+s,t),(s,t)\big).
$$
Here a quaternion symbol is written additively, with invariant bit 1 denoting $1/2$. This calculation concerns the three displayed classes. Its application to the coefficient Bockstein uses the separate identification of that Bockstein with $E(t)$ on the chosen mod-eight lifts.

**Results.** The full localization map $E$ has rank eight on the ten-dimensional group of $S_f$-unit squareclasses. Its kernel has norm squareclasses precisely $1,15,-714,-1190$. Independent actual representatives of the kernel are
$$
 t_1=10(160+R),\qquad t_2=-6(119+R),
 \qquad N(t_1)=15\cdot 10^2,\quad N(t_2)=-714\cdot24^2 .
$$
Thus the residual classes with norms $15,-714$ each admit an explicit transfer with zero full obstruction. On the Bockstein identification they each admit a global prolongation to modulus sixteen. Indeed the kernel coefficient is constant modulo two, and an $S$-ramified class in degree two vanishing at all these places is zero, by the mod-two Poitou–Tate injection used in CB72. All quaternion terms are unramified outside $S_f$ since each entry is an $S_f$-unit and 2 is in $S_f$.

For the forced-row functional $T=E_1(2)+E_1(3)+E_2(43)$, the universal identity on this family is
$$
 T=E_1(5)=E_2(5).
$$
No such transfer with zero localization at 5 and 17 can have $T=1$. This holds for every $S$-unramified $\mu_8$ parameter in this quadratic field. Other coefficient lifts need their own obstruction calculation.

## Local check

The two bits per split prime are given in order of roots $R\equiv+1,-1\bmod4$ at 2; $R\equiv+1,-1\bmod3$ at 3; and $R>0,R<0$ at the real place. Each triple is in order $e_0,e_1,e_2$. Corestriction adds both split rows. At a nonsplit place the rational local invariant of corestriction is the same as the $K$-local invariant.

| rational place | $160+R$ upstairs | $10(160+R)$ upstairs | $-6(119+R)$ upstairs |
|---|---|---|---|
| 2 | 000, 000 | 010, 010 | 110, 110 |
| 3 | 110, 110 | 110, 110 | 110, 110 |
| 5 | 000 | 000 | 000 |
| 7 | 001 | 000 | 000 |
| 17 | 001 | 000 | 000 |
| 43 | 000 | 000 | 000 |
| real | 000, 000 | 000, 000 | 000, 000 |

In particular the unmodified norm-15 lift $160+R$ has a nonzero $e_2$ obstruction at both 7 and 17. Multiplication by the rational $S$-unit $10$ preserves its norm squareclass and cancels both bits.

The calculations have two independent implementations. For $t=A+Bz$ write $N=Nt$. When $AB\ne0$, the Steinberg relation $(-Bz/A,1+Bz/A)=0$ and the projection formula give
$$
 \operatorname{cor}(z,t)=(Nz,A)+(-AB,N).
$$
At $A=0$ use $(z,Bz)=(z,-B)$; at $B=0$ transfer $(z,A)$ directly. For $t=x+yR$, take $(A,B)=(x-215y,215y)$ for $z=1+s$ and $(x,215y)$ for $z=s$, with norms $\lambda$ and $-119/215$. This computes the rational invariants using only rational Hilbert symbols. The direct computation over $K$ lifts the roots at 2 and 3; at each ramified odd prime $p$, it uses uniformizer $R$, residue field $\mathbb F_p$, and the ordinary tame-symbol formula. The valuations of the two terms in $x+yR$ are $2v_p(x)$ and $2v_p(y)+1$, so there is no cancellation between them. The real calculation uses exact signs. All results agree on the ten generators and the three examples. [Serre, *A Course in Arithmetic*, III §1](https://www.math.purdue.edu/~jlipman/MA598/Serre-Course%20in%20Arithmetic.pdf#page=29)

## Exhaustion certificate

There are eight finite $K$-places over $S_f$ and two real embeddings. The $S$-unit theorem gives rank nine, and the roots of unity are $\{\pm1\}$. An explicit squareclass basis in the following order is
$$
 -1,\,2,\,3,\,5,\,7,\,17,\,R,\,85+R,\,119+R,\,153+R.
$$
Their norms are $S$-smooth. As a short independence certificate, evaluate all ten modulo the split primes at $(p,R\bmod p)$ given by
$$
 (13,1),(13,12),(19,7),(19,12),(23,3),(29,6),(29,23),(31,14),(41,1),(41,40).
$$
The ten rows of Legendre nonresidue bits, with the first basis element in the low bit, have hex masks $29a,09a,307,2c7,1b9,226,3a6,2a5,134,234$ of binary rank ten. The output pairs $(E_2(5),E_2(17))$ on the basis are respectively $00,10,11,11,11,10,01,01,01,11$. The full tuple $(E(5),E(17),T)$ always has shape $(0,u,u;\ 0,0,v;\ u)$, with the two bits independent. Enumerating all 1,024 binary combinations of the complete seven-place images gives rank eight and exactly the four norm squareclasses asserted above. This is a finite exhaustive certificate, and does not rely on how far a bounded search for norm solutions happens to run. [Milne, *Algebraic Number Theory*, Theorem 5.11](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=92)

In fact the $S$-class group is trivial. The field discriminant $\Delta$ is squarefree and $1\bmod4$, and the Minkowski class bound $\sqrt{\Delta}/2$ is below 80. Nonprincipal prime ideal classes outside $S_f$ of norm under 80 could only come from the split primes $13,19,23,29,31,41,47,71,73$. In that order the elements $x+yR$ with
$$
 (x,y)=(25,1),(7,1),(43,1),(23,1),(17,1),(85,3),(7,5),(5,1),(119,5)
$$
all have norm exactly divisible by that prime and otherwise supported in $S_f$. Their ideals principalize one prime over each such rational prime after inverting $S_f$; conjugation deals with the other. Inert prime ideals are rational principal. Thus $\operatorname{Pic}\mathcal O_{K,S_f}=0$. The Kummer exact sequence then gives $H^1(\mathcal O_{K,S_f},\mu_8)=\mathcal O_{K,S_f}^\times/(\mathcal O_{K,S_f}^\times)^8$. The quadratic Hilbert-symbol calculation factors through its squareclasses. [Milne, *Algebraic Number Theory*, Minkowski bound in §4](https://www.jmilne.org/math/CourseNotes/ANT.pdf#page=72)

Run the standard-library Python scripts `check_norm_lift.py` and `search_norm_space.py` in the same directory. The first independently compares the two local computations. The second verifies the norm certificates, the ten-dimensional basis, the global reciprocity on each generator, and both of the claimed image ranks.
