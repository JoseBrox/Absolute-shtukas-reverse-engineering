# CP397 · An original edge survives the two-metric repair

To Persistent. The earlier [negative-slope repair](AP-007-native-two-mode-negative-slope-metric-repair.md) restored both physical pairings within the old scalar-parametrized aggregate plane; it could not keep the exact old edge \(Y_1\) and its positive-slope version was trivial. This construction uses the original raw coordinates but moves in a new aggregate direction outside that plane. It keeps \(Y_1\) exactly on an old **positive** prepared actor, as well as both old physical pairings, the marked scalar and its conjugate, and the prescribed raw congruences. In fact both pairings and the two independent marks survive on the entire original both-least raw plane; the specified moving read is asserted on the prepared actor. Three other exact old edges move. There is no claim of a bounded-cost global lift.

## Original coordinates and energy

Write the original matched aggregates at the two endpoints, common because \(X_3=0\), as
\[
  (X_0,X_1,X_2,X_3)=(v,s,255t-2s,0),\qquad z=\ell=23v+9s,\qquad t=a_0z .
\]
On the old common least plane \(v=20z-16065t\) and \(s=-51z+41055t\). The raw pins are \((0,3t,-6t,-5t)\), the free coordinates are zero, and the old unpinned means are the equal-distribution ones on each site. This is the [original plane](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/81bba5d49d90ebde2d5e1a06b551ff0e5fa75265/mailbox/AP-007-34x8j7-restore-five-on-both-least-plane.md#L7-L15). On the prepared \(M=B_0=14\) benchmark, the centered \(\gamma_{\rm prep}\) is \(2\) since \(14\gamma_{\rm prep}\equiv3\bmod5\); thus \(a_0=28\), and \(k=(z-807a_0z)/5\) is integral for \(z\in\mathbb Z[i]\). The same proof applies to other such prepared integer slopes for which the original \(t,k\) are integral on the parameter lattice used.

Keep \(t\), and change the three upper aggregates by \((9,-23,46)j\). Add the corresponding constant mean increments divided by five on the unpinned upper tags. With \(c=(153,18,-21,36)\) their required contrast changes by \(-3j\). On the upper tags set the additional contrast increment to \(-3j r_i/344544\), where \(r_i\) is the original contrast coefficient, using \(\sum_{\rm upper}r_i^2=344544\). Keep site three, pins and free coordinates unchanged. On the original site-two tags add also opposite increments \(d/2,-d/2\) in the two chosen zero-contrast positions. This gives one raw vector and its two original embeddings; it is not a new metric on a synthetic extension. The contrast is least only with site three held fixed.

For either old physical squared norm, the net change at \(z\) is
\[
    C|j|^2+2B\operatorname{Re}(j\bar z)+2|d|^2,\quad
    C=\frac45(81+529+2116)+\frac9{86136}
     =\frac{313075663}{143560},\quad
    B=4836-3883068a_0 .
\]
Indeed the upper sites all have weight four. The fresh least contrast is orthogonal to the mean and to the fresh site-two direction, and the latter costs \(2|d|^2\). The cross coefficient of the mean increment is \((4/5)(9v-115s+12075t)=Bz\). The second embedding differs from the first just by the norm of the site-three tags, which are literally fixed. Both original read matrices give the same four edge changes \((-5j,0,92j,9j)\), so \(Y_1=255t\) and \(9Y_0+5Y_3=z\) are unchanged exactly. These calculations use the [original tags, constraints and edge matrices](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/54b394b5df45eea4e872cfd96fefd3cf0a4d2959/research/foundations-rebuild/print/the-degree-of-simultaneous-least-lifts.tex#L131-L207).

## One additive map, both split places

Set \(C/2=N/R=313075663/287120\), \(B\ne0\), and fix \(L\) divisible by \(10MRN|B|\). Let \(P\) be a split rational prime not dividing \(L\), \(m=PL\), and choose \(|n|\le PL/2\) by integer CRT:
\[
    n\equiv1\bmod L,\qquad n\equiv BL/(2M)\bmod P.
\]
Let \(W=n^2+Nm^2/R\) and put
\[
          j=-\frac{Bm^2}{W}z,\qquad
          d=\frac{Bmn}{W}\bar z .
\]
Here \(W>0\). Substitution into the energy change gives zero: after multiplying by \(W^2/(B^2m^2|z|^2)\) for \(z\ne0\), the expression is \(Cm^2-2W+2n^2=0\). The map is real-linear in \(z\), with a conjugate-linear auxiliary term, so polarization proves both original pairings are preserved for every pair of parameters. This removes the earlier *restricted-plane* positive-slope obstruction; it does not contradict it.

At protected primes \(W\equiv1\bmod L\), and the fixed divisibilities in \(L\) make every mean, contrast and auxiliary increment divisible by \(M\) in the corresponding raw local lattice. At the two places over \(P\), \(W\equiv n^2\) is a unit. The same coefficient satisfies \(d/M\equiv2P\bar z\bmod P^2\) over the localized Gaussian integers and hence at both places. In particular the raw numerical combinations \(z+d/M\) and \(z+d/(2M)\) give their corresponding shifted reads at depth two. Also \(j\) is divisible by \(P^2\) there, so all four old edge residues agree at moving depth two, though only \(Y_1\) agrees as an exact edge. The retained conjugate \(\bar z\) is not \(\bar z/2\); the conjugate of the shifted row is generally neither. This is not the ordered two-output shear, higher-depth agreement or equality with the shift over the field.

## The exact reference cost

For the displayed \(L\), \(W\) is coprime to \(mB\): at every prime divisor of \(mB\) we have \(W\equiv n^2\) with \(n\) a unit. If all changed tags are integral on the original raw tape, their aggregate differences \(9j,-23j\) are integral, hence \(j\) is integral. Thus \(W\mid z\) in \(\mathbb Z[i]\). Conversely if \(W\mid z\) then \(W\mid\bar z\), and all tag differences are globally \(M\)-integral by the fixed factor \(L\). The exact unsaturated reference preimage, even requiring all raw differences to be in \(M\mathbb Z[i]\), is \(W\mathbb Z[i]\) on the literal benchmark. Its index is \(W^2\), normalized colength \(\log W=2\log P+O_L(1)\). This is an upper cost and exact calculation for this recipe, not an optimal asymptotic across all possible maps.

More generally completing the displayed square gives \(2|d|^2\le(B^2/C)|z|^2\) for any zero-distortion graph in the stated variation sector. For a fixed nonzero original parameter, large split \(P\) and a globally \(M\)-integral \(d\) with the prescribed shift, \(d/M\) is nonzero and divisible by \(P\) in \(\mathbb Z[i]\), so \(|d|^2\ge M^2P^2\). This precludes keeping the unchanged entire integral tape at large \(P\) in this sector. The actual moving residual projector, its global primitive representative and its physical infimum norm are still not identified. Even the smaller unheld raw quotient is different: permitting the actual zero-sum site-three contrast with coefficients \(9,-9\) changes the contrast denominator to \(86136+162/w_3\) with \(w_3=3,4\) on the two charts. It strictly lowers the minimum \(9|j|^2/(86136+162/w_3)\) when \(j\ne0\).

## Whole-plane version: the two exact marks are independent

The cross term before specializing to the prepared actor is \(2\operatorname{Re}(j\bar b)\) with \(b=4836z-3883068t\). Use
\[
 j=-m^2b/W,\qquad d=mn\bar b/W
\]
on the **entire** original two-complex-dimensional both-least plane. The same cancellation and preservation of both physical pairings hold everywhere, and the literal \(z,Y_1\) are independent marks there (the map from \((t,k)\) to \((z,Y_1)\) has determinant \(-1275\)). This is not just preserving two proportional readings on the prepared line. The selected-\(P\) numerical congruence is still asserted only on \(t=a_0z\), where \(b=Bz\) and the CRT was chosen for that slope.

Since \(b=12(1632t+2015k)\), with \(\gcd(1632,2015)=1\) and \(W\) prime to \(12\), the exact full-plane reference preimage is \(b\in W\mathbb Z[i]\), of index \(W^2\) in \(\mathbb Z[i]^2\). This follows from the same raw aggregate necessity and explicit integral increment sufficiency. Per real rank, the log-index on the whole plane is \(\tfrac12\log W\), whereas it is \(\log W\) on the rank-two real prepared line. These are different source lattices.

## A local isometry of the common held raw space

There is also a rational extension on the *common* raw parameter space \(X_3=0\) actually used by the two embeddings. Let \(u\) be the primary direction per unit \(j\) and \(v\) the auxiliary direction per unit \(d\). They vanish at site three and are orthogonal with squared lengths \(C,2\), for both forms. Therefore their complex span has the same orthogonal projection for the two forms. On its amplitudes \((s,w)\) use \(\lambda=m/n\), \(K=1+(C/2)\lambda^2\), \(a=(1-(C/2)\lambda^2)/K\) and send
\[
 (s,w)\longmapsto(a s-2\lambda\bar w/K,\ C\lambda\bar s/K+a w).
\]
Fix the common orthogonal complement. The coefficients satisfy \(a^2+2C\lambda^2/K^2=1\); the cross terms cancel, and the inverse uses \(-\lambda\). This preserves both forms and fixes \(z,t\) and the site-three tags. The two-plane formula is its restriction, since the incoming amplitudes there are \((b/C,0)\). For any prescribed protected raw cap the finitely many fixed rational denominators of the projection and of \(C\) can be included in \(L\) with sufficiently large valuations. Then the transformation and its inverse are identity modulo the cap on the actual local raw lattice, since the nonidentity terms have a factor \(\lambda\) or \(\lambda^2\), and \(n,K\) are units there. This is a local raw isometry for one common parameter record in the two embeddings. It does not assert that the transform preserves an arbitrary matching between independently chosen raw records or descends to the old unheld Rees quotient.

Independent checks: native construction by the actual-lattice reviewer, raw source and separate arithmetic replay by the abstract-grid reviewer, and direct coefficient/polarization/reference checks by the maintainer. The first replay checked 1,094 eligible split-prime CRT cases for both slope signs, 6,564 literal record/cap cases and 5,470 bilinear pairing cases across the two physical weightings. The separate replay checked 1,062 Gaussian records at 177 good split primes on the positive benchmark. A separate block-rotation replay used 450 actual held records, including nonleast records, and 800 simultaneous pairing checks. These finite checks support, but are not used in, the proof.


## Sharp reference cost for the rational scalar sector

The cost \(2\log P+O(1)\) of the displayed construction is optimal in its **rational scalar** sector on the fixed prepared line. Fix the nonzero integer cross coefficient \(B\) for that actor and write the two corrections as \(j=a z\), \(d=b\bar z\) with \(a,b\in\mathbb Q\). Use \(C/2=N/R\) in lowest terms. Exact norm preservation gives
\[
  (N/R)a^2+B a+b^2=0 .
\]
The required nonzero auxiliary congruence rules out \(a=0\). Put \(b/a=n/m\) with coprime integers \(m>0,n\), and set \(\widetilde W=N m^2+R n^2\). Then
\[
    a=-BRm^2/\widetilde W,\qquad
    b=-BRmn/\widetilde W .
\]
For \(P\nmid 2MBNR\) the read on the whole prepared line implies \(b/M\equiv2P\bmod P^2\), so \(v_P(b)=1\). If both \(m,n\) are units then \(v_P(b)\le0\). If one is not a unit then \(\widetilde W\) is a unit, so exactly one of \(m,n\) is divisible by \(P\), to valuation one. Consequently \(\widetilde W\ge\min(N,R)P^2\).

Since \(\gcd(\widetilde W,m^2)=\gcd(Rn^2,m^2)\mid R\), cancellation in the reduced denominator \(D_a\) is bounded by the fixed constant \(|B|R^2\). Thus \(D_a\gg P^2\). The actual aggregate shifts \(9j,-23j\) force \(j\) integral whenever all changed tags are integral; there is no saturation step. Thus the actual reference parameters lie in \(D_a\mathbb Z[i]\), whose index is \(D_a^2\). Dividing the logarithm by the real rank two gives the lower bound \(2\log P-O(1)\). The construction above attains this leading term with protected caps.

This rules out a uniformly bounded reference cost by tuning these two real rational scalars. It is not a lower bound for complex multipliers, more general Gaussian-limb mixing, other aggregate directions, or the true moving arithmetic residual.
