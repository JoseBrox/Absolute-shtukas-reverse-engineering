# Exact receiver clocks for the original raw carry graph

**AP-007.25u.3.** On the chart of [the marked carry quotient](the-marked-carry-quotient-and-its-cost.md), the relative receiver-0 half-port residue controls one raw digit at \(7\). The observed precision of a carry-only report is different from the precision needed for its full marked graph. There is also a mixed-depth example at the digit prime in which the true integer graph is unchanged but a fresh finite graph is larger. Its extra value cannot descend from the upper profile.

## 1. Retaining or releasing the original relative half-port

Keep the original repaired OR3/K carrier, zero probes, physical maps, and observed primitive quotient \(W\) of the installed marked carry quotient (AP-007.25t). In particular use the original marks
\[
  \lambda_1=f_1-18a_0,\quad\lambda_4=f_4+14a_0,\quad
  \eta=f_0-4a_0,\quad\theta=a_0\bmod7 .
\]
On \(A\) keep \(\lambda_4=\eta=\theta=0\). On \(B\) keep \(\lambda_1=0\) and either retain \(\theta_B=0\) or release just that congruence. Both choices have the same real spans and induced observed metric: the removed condition is a finite-index congruence on the original integral return lattice, not a real equation. This does not say the two full integral input lattices are the same. Put \(x=\lambda_1(A)\), \(y=\lambda_4(B)\), and let \(m=q^N\) be the fixed digit modulus. Keep the original sharing of receivers 0 and 1 of \(A\) with zero modulo \(m\), on the same representatives. It prescribes \(x=m C\), with \(C\) the integer carry.

Normalize the \(A\)-witness to have \(a_0=b_0=0\). Its receiver-1 row can be \(xD_4\), and its rows at 0 and 4 can be zero, by the supported radical adjustments of [the actual overlap proof](gluing-overlapping-marked-receivers.md), §§1–3. The possible values of the adjusted \(B\)-half-port \(z=a_0(B)\) are exactly its original residue class modulo \(7\). Raw sharing between \(A,B\) at receivers 1 and 4 with respective depths \(\ell_1,\ell_4\) at a test prime \(p\) now asks exactly
\[
           m C\equiv18z\bmod p^{\ell_1},
      \qquad y\equiv14z\bmod p^{\ell_4}.                  \tag{1}
\]
Indeed the \(B\)-marks in those two slots are \(18z,y-14z\). After matching these marks, the original supported radicals adjust \(B\) to the literal \(A\)-rows at the respective clocks without changing \(A\). Thus (1) is compatible with the same \(A\)-zero witness, not a comparison of independent witnesses. A zero clock imposes no condition.

Over the integers, exact \(A,B\) sharing requires \((x,y)=2z(9,7)\). Before imposing the digit test on $x$, the retained half-port condition gives the raw slope lattice \(14\mathbf{Z}(9,7)\), whereas releasing it gives \(2\mathbf{Z}(9,7)\). Both have the same primitive slope line, primitive observed quotient and real carry map. The \(7\)-adic digit in this comparison is fixed by **one relative marked residue**, \(a_0(B)-a_0(A)\bmod7\), not by two separate absolute residues. Here \(A\) is anchored, so it is exactly \(\theta_B\). If its value \(\delta\) is retained, (1) at \(7\) uses \(z\equiv\delta\bmod7\); a fixed nonzero \(\delta\) gives the corresponding affine coset when compatible, and otherwise no solution. In particular at the digit prime $7$, a first sharing clock of at least one forces the residue to be zero. For \(7\ne q\), a retained receiver-1 clock of at least one tests this residue through \(x\bmod7\); the receiver-4 test first sees it through \(y/7\bmod7\) at literal clock two. A clock-one receiver-4 observation by itself cannot see it. These are anchored return readings \(x,y\), not the raw reads \(f_1,f_4\) with the half-ports forgotten.

## 2. Exact observed images and their minimum clocks

For this finite-clock classification take \(p=2\) or \(7\). Write \(R_r=\mathbf{Z}/p^r\mathbf{Z}\), with \(R_0=0\). The output precisions \(C\bmod p^r\), \(y\bmod p^s\) are independent. They need not equal each other, and neither is in general the clock of the raw sharing equation. The following are images of the upper congruences (1) in \(R_r\oplus R_s\); a lower fresh calculation instead uses its own lower sharing clocks.

For \(p=2\), one may always put \(z=7t\) in the \(p\)-local calculation because \(7\) is a unit. The same parametrization is required at \(p=7\) when the relative residue is retained at zero. Thus put \((g_1,g_4)=(126,98)\) for these cases. At \(7\) with the relative residue released put \((g_1,g_4)=(18,14)\). In each case set
\[
              u=v_p(g_1),\qquad b=v_p(g_4),
\]
and (1) is the comparison with \(g_1t,g_4t\).

**Test prime not the digit prime.** If \(p\ne q\), set \(g=(g_1/m,g_4)\in\mathbf Z_p^2\). The image of the system solved at sharing clocks \(\ell_1,\ell_4\), projected to the requested output precisions, is
\[
 \operatorname{im}\bigl(\mathbf Z_p g+
          p^{\ell_1}\mathbf Z_p(1,0)+p^{\ell_4}\mathbf Z_p(0,1)
                             \longrightarrow R_r\oplus R_s\bigr).       \tag{2}
\]
Thus it is the reduction of the exact integer graph for the given half-port choice if and only if
\[
      \ell_1\ge \min\{r,u+(s-b)_+\},
        \qquad
      \ell_4\ge \min\{s,b+(r-u)_+\}.                                    \tag{3}
\]
In fact the first coordinate direction belongs to the reduced exact graph at precisely the scalar ideal shown in (3): a multiple of \(g\) with zero second coordinate needs multiplier divisible by \(p^{(s-b)_+}\). The second test is the same argument with the roles reversed. This proves sharpness, since a coordinate generator falling outside the ideal is itself a spurious fresh value. With the original retained mark and \(r=s=h\ge1\), both clocks \(h\) are needed at \(2\); at \(7\) the two minima are \(\max(1,h-1)\) and \(h\), respectively. For the carry alone (\(s=0\)), only the first test survives: one digit at receiver 1 already gives the original carry image at either non-digit prime, with the original relative residue retained at \(7\).

**Test prime equal to the digit prime.** Let \(p=q\in\{2,7\}\). Now \(p^u\mid m\), and the ratio
\[
                  \kappa=m g_4/g_1=7m/9
\]
is integral at \(p\). The first congruence determines \(t\) up to \(p^{(\ell_1-u)_+}\), after dividing both known divisible sides and lowering the congruence depth. Substitution gives
\[
     y-\kappa C\equiv0
        \pmod{p^{\min(s,\ r+v_p(\kappa),\ \ell_4,\ b+(\ell_1-u)_+)}}       \tag{4}
\]
on the projected image. To see the observation clipping, changing an unobserved higher digit of \(C\) changes the closing expression by the ideal \(p^{r+v_p(\kappa)}\); changing a high digit of \(y\) gives \(p^s\). These are actual independent lifts of the native observed coordinates. Before this projection the congruence exponent is \(\min(\ell_4,b+(\ell_1-u)_+)\); after both sharing conditions become exact, it is \(\min(s,r+v_p(\kappa))\). Thus the least clock conditions for equality with the observed exact graph are
\[
         \ell_4\ge D,\qquad b+(\ell_1-u)_+\ge D,\qquad
                         D=\min(s,r+v_p(\kappa)).
\]
Again one missing digit gives a spurious value, by taking a residual exactly at the shorter exponent. For \(r=s=h\) the original retained-mark conditions reduce to \(\ell_4\ge h\) and \(b+(\ell_1-1)_+\ge h\). The carry alone is already unrestricted at this prime, although its companion graph need not be correct.

These statements are about available receiver clocks at the source, each within its actual witness horizon. A smaller requested output precision can make a clock sufficient through (3) or (4). It does not turn a computation with deliberately dropped upper clocks into a reduction of the original array.

## 3. Literal sharp perturbations and direct descent

For an explicit protected real comparison, let \(T_0=D_2-D_6+4(D_4-D_2)\) at receiver 0; its marked values \((f_0,a_0,b_0)\) are \((4,1,0)\), from [the original integral unit readers](gluing-overlapping-marked-receivers.md), §1. The row \(D_4\) at any indicated nonzero receiver is the original unit \(f\)-reading, with both probes zero, by [the original supported test rows](different-receiver-overlaps-and-the-cycle-obstruction.md), §3. Take \(q\ne7\), \(x=18m\), \(y=14m\), and \(C=18\). Use \(xD_4\) at receiver 1 of \(A\). In \(B\) use the actual stable input
\[
 yD_4^{(4)}+
                 m\bigl(T_0^{(0)}+18D_4^{(1)}-14D_4^{(4)}\bigr).
\]
Its receiver-1 row is literally \(xD_4\), its receiver-4 row is literally zero, and the zero-copy test on \(A\) holds modulo \(m\). Its \(\theta_B=m\bmod7\) is nonzero. This is a true integral lift on the released chart and not on the original one, despite the same real primitive line and metric. No increase in the \(1,4\) clocks recovers the missing residue if the half-port remains forgotten. One relative digit is sufficient and necessary to restrict its residue to the original zero class. For example \(q=5,N=1\) gives \((x,y,C)=(90,70,18)\); \(y\bmod 7\) misses the perturbation, but \(y\bmod49\) sees it. The compared quantity \(y=\lambda_4(B)\) includes the original half-port, whereas the shared raw receiver-4 row in this witness is zero.

There is a different sharp obstruction when \(p=q=7\). For any \(N\ge1\) the two half-port choices give the **same exact integer carry graph**: \(7^N\mid x\) forces the matching \(z\) to be divisible by \(7\) as soon as both raw equalities are exact. Nevertheless they can give different fresh mixed graphs. Retain \(y\bmod49\), take \((\ell_1,\ell_4)=(0,2)\), and use \(x=C=0\). With the half-port released, the same \(B\)-row construction with coefficient \(4\) on its parenthesized part and \(y=56\) gives \(y=7\bmod49\). The raw receiver 4 agrees and receiver 1 is untested. With the original half-port this value is impossible: in (4) the second coefficient has valuation \(2\), not \(1\). It also cannot descend from **any** upper profile with first clock at least one and fourth clock at least two, even if the upper half-port is released. The upper first clock forces \(18z\equiv mC\equiv0\bmod7\), so the retained value of \(y\) would vanish modulo \(49\). Restoring the original zero half-port residue, or raising the first sharing clock from zero to one, repairs this precise lower failure, and zero additional information does not. This is a fresh-versus-reduced distinction, not a change of the final primitive metric or of the exact conductor at the digit prime.

We checked the projected groups and equality thresholds by direct finite enumeration of the weighted gauge congruences at \(2,7\), with retained/released marks and independently clipped output horizons. One replay covered \(1{,}458\) profiles and \(353{,}538\) candidate pairs; the independent projection check covered \(5{,}184\) profiles and \(1{,}180{,}224\) candidate pairs. The exact proofs here concern this fixed restricted marked chart and carry stage, not unrestricted returns or any \(H,J\) estimate.
