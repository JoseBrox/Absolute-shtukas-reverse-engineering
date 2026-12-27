# A ramified log chart keeps the marked Witt cap before, not after, the tilting quotient

**Absolute Shtukas · Original marked Witt route.** Proof and replay by the Astra 6.2 Ultra real-polar worker, independently verified by the depth-rate worker.

On the original sixteen-word bracketings, a strict log chart with ramification index five passes the numerical radius test that the unramified base fails in the [frozen comparison audit][audit]. The actual untilt quotient carries both marked first-image incidences at the original 9-cap. Reducing the tilt chart first and then adding a second Witt digit is not an equivalent operation. There is no map of coefficient rings preserving the ramified parameter; there is even a specific obstruction for additive lift maps that keep the first chart comparison coordinate.

## 1. The radius chart and its two finite targets

Keep the original base \(D=\mathbb Z_3\) as Cohen base. Use the strict chart
\[
 S=D[[X]],\qquad f=3-X^5,\qquad A=S/(f),\qquad \pi=X\bmod f .
\]
This is an Eisenstein DVR, \(\pi^5=3\), with residue \(\mathbf F_3\). The ring \(S\) is complete for \((3,X^5)\), and \(X\) is the lifted \(3\)-basis coordinate of \(S/3\). At the closed centre \(\delta=\dim A+\log_3[\mathbf F_3:\mathbf F_3^3]=1\), in the \(\texttt{DimAddPDegreeEq}\) convention. Use pulled-back boundary \((3)=(\pi^5)\) and proposed radius ideal \((\pi)\); \(r_0=5=4\delta+1\). With \(|3|=\exp(-1)\), its radius is \(\exp(-1/5)\). This verifies that local numerical hypothesis, not every hypothesis of W3.

For the comparison take a perfect complete rank-one characteristic-3 valuation ring \(O\) with an element \(u\) of norm \(\exp(-1/5)\) (for example normalize the completion of the valuation ring in the perfection of \(\mathbf F_3((u))\)). Use \(\tau(X)=u\) and its Teichmüller lift \(j_\tau(X)=[u]\). The source strict-chart correspondence uses the defining equation, so here
\[
 \xi=j_\tau(f)=3-[u]^5,\qquad V=W(O)/(\xi),
 \qquad W(O)/([u]^5,\xi)=O/(u^5)=:R .
\]
The coefficient reduction of \(j_\tau\) is \(\tau\), so the chart congruence follows from \(([u]^5,\xi)=([u]^5,3)\), and the relative log-coordinate error is zero. This uses the double-chart construction located in the [frozen source audit][source] (especially \(\texttt{TeichmullerCorrespondence.lean}\), lines 24–29), with the anonymous project's [December 8 exposition, Definition 4.3 and Proposition 4.4][exposition] as locator. It makes no claim to a new Lean build, arbitrary W3 premises, or W3's ideal-norm conclusion for these modules.

The map \(A\to V\) sends \(\pi\) to the class of \([u]\). The reduction modulo \(3\) is the map displayed below. Also \(V\) is \(3\)-torsion-free: if \(3f=(3-[u]^5)g\) in \(W(O)\), reduction modulo \(3\) forces \(g\in 3W(O)\), since \(O\) is a domain and \(u\ne0\). Cancelling \(3\) in \(W(O)\) then forces \(f\in(3-[u]^5)W(O)\). The injective reduction and this torsion-freeness give cap preservation \(A\cap3^hV=3^hA\) by induction on \(h\), and injectivity by separatedness of \(A\). Explicitly the reduction is
\[
        A/3A=\mathbf F_3[\pi]/(\pi^5)\hookrightarrow R,\qquad \bar\pi\mapsto\bar u ,
\]
since the low powers of \(u\) have distinct values and do not vanish mod \(u^5\). The correct finite mixed cap on the Witt presentation is
\[
                 V/9V=W_2(O)/(3-[u]^5) ,
\]
using perfection of \(O\). It is **not** \(W_2(R)\).

## 2. The actual marked modules on this chart

Keep \(x,y,z,r\), \(\chi=1-2r\), the original terminal \(E_r=(R_0+R_1)/2\), and the actual level-one crossed suffix route \(e_1(1-2x_1)(1-2r_1)\) of the [sixteen-word comparison][raw]. This suffix is a split free line, so the calculations on the head are unchanged by holding it. We never replace the own inner pair or either named point probe. The two actual first images \(I_J\) have the split basis \(d_{J,0},\dots,d_{J,4}\), \(J=L,R\), with the first three columns and \(d_4\) shared, and
\[
 d_{L,3}=6xyz+8\chi xy+24\chi xyz,\qquad
 d_{R,3}=6xyz+8\chi yz+24\chi xyz,\qquad
 d_4=32\chi xyz .
\]
Use the original linear point rows \(P_L(v)=(v(110,0)-v(110,1))/2\) and \(P_R(v)=(v(011,0)-v(011,1))/2\). They pair with \((d_{L,3},d_{R,3})\) by \((8,0),(0,8)\) respectively and kill \(d_4\). The original \(\rho\) extracts the \(d_4\) coefficient on the true first image; \(\ell E_r(d_{J,3})=3\), while it annihilates the other four. These are existing rows on the actual marked diagrams, not coordinates prescribed to a putative tilt object.

On the base change to \(A\), a true first-image lift with terminal in \(9A^8\) is in
\[
             9A\{d_0,d_1,d_2\}\ \oplus\ 3A\,d_{J,3}\ \oplus\ A\,d_4 .
\]
Indeed, the three old terminal columns together with \(xyz\) have a unit minor, and \(E_r(d_{J,3})=6xyz\). The exact freshly solved incidence modulo 9 is therefore
\[
          (3A/9A)d_{J,3}\ \oplus\ (A/9A)d_4 .
\]
Its fresh read is \(\lambda_2=\ell E_r/9\bmod3\) on such lifts, and its ordinary read is \(\rho\bmod9\). Changing the lift by \(9I_J\) changes the divided value by \(\ell E_r(I_J)\subset3A\), so the first read is well-defined. Flat coefficient extension to the actual mixed chart cap \(V/9\) keeps the original matrices, primitivity, point probes, and both fresh and ordinary reads. Here \(A\to V\) is flat because \(A\) is a DVR and \(V\) is torsion-free; the cap contraction above keeps the original classes faithful. This does not identify the left and right first images inside the full raw middle.

The two original arrays \(Y_J=3d_{J,3}\) have the same complete terminal and the same divided value \(1\), and the fixed point readings on them are \(24,0\) on \(P_L\) and \(0,24\) on \(P_R\), still distinct mod 9. They are both zero in the common chart reduction \(R^{16}\). One can recover their relative **grade**, without inserting either point answer: take the actual subquotient \(3I_J/9I_J\), normalize by its common boundary generator \(3\), and extend the entire normalized matrix to \(R\). This carries \(P_L/3,P_R/3\) on that grade. The divided fresh row there is the reduction of the integral map \((\ell E_r)/3:I_J\to A\); it is integral because of the actual first-image columns. It is not division of an arbitrary reduced terminal. On \(3I_J/9I_J\), the ordinary coefficient can likewise be read as \(\rho/3\bmod3\); this grade does not carry the full order-nine ordinary incidence.

## 3. Why adding the second digit after reduction fails

For an arbitrary characteristic-3 ring \(R\), the two Witt-coordinate formulas give
\[
 (a,b)^5=(a^5,5a^{12}b),\qquad 3=(0,1),\qquad 3(a,b)=(0,a^3).
\]
In particular a fifth power with first coordinate zero is zero: \(a^5=0\) implies \(a^{12}=0\). There is no element of \(W_2(R)\) whose fifth power equals 3. Thus there is no unital scalar map \(A/9A\to W_2(R)\) preserving \(\pi^5=3\). In fact the natural map \(W_2(O)\to W_2(R)\) sends the actual equation \(\xi\) to the **nonzero** element 3, not to zero.

There is an obstruction on the actual marks even if one drops scalar multiplicativity. Suppose an additive map of the full actual \(9\)-cap first image to \(W_2(R)^{16}\) is required to induce the literal chart coefficient comparison \(I_J/3I_J\to R^{16}\) on first Witt coordinates. At every physical point, the first coordinate of the image of \(\pi^2d_{J,3}\) is \(\bar u^2\overline{d_{J,3}}\). The displayed formula for multiplication by 3 then forces the image of \(3\pi^2d_{J,3}\) to vanish, since \(\bar u^6=0\). But the appropriate original point probe is \(24\pi^2\ne0\bmod9\) and the original divided fresh reading is \(\pi^2\ne0\bmod3\). The analogous ordinary witness is \(3\pi^2d_4\), with \(\rho=3\pi^2\ne0\bmod9\). This ordinary witness already obstructs such a comparison on only the incidence module, since \(\pi^2d_4\) belongs to it. On each \(3A\)-line with primitive named generator, the forced normalized additive kernel is exactly \(\pi^2(A/3A)\): Frobenius cubes in \(R\), and among the polynomials of degree below 5 only those of initial degree at least 2 cube to zero. This refers to the ramified coefficient system. The raw enriched target still contains \(W_2(\mathbf F_3)\simeq\mathbb Z/9\); in particular the original constant point value \(24\) is \((0,2)\) there. The obstruction is retaining the added marked ramified action and its varying marked coefficients, not recovering that isolated constant using a second Witt digit.

For a separate cap check on the same pair, allow independently chosen first-image lifts with equal complete terminals in \(9A^8\) and the same fixed ordinary read. Requiring equality of the complete raw heads modulo \(\pi^n\) gives the common possible normalized fresh values
\[
              \pi^{\max(0,n-5)}A .
\]
The point probes force both cubic coefficients into \(\pi^n A\), while \(9\)-divisibility first requires \(3A\). Equality is attained by choosing that same cubic coefficient in each bracket and adding the same ordinary term. Thus for \(n=5,\ldots,10\), the possible residues mod 3 have sizes \(243,81,27,9,3,1\); a nonzero ramified intermediate value need not be an original constant digit. This is a calculation of the absolute raw cap, not of chart distance or of a measured prime charge.

The [exact replay][replay] uses the actual signed zero-extension operators on all sixteen words, the separately held suffix labels, and arithmetic at the original 3- and 9-caps and the intermediate \(\pi^n\)-caps in the Eisenstein chart. The [receipt][receipt] also tests the Witt formulas on the finite subring \(\mathbf F_3[u]/u^5\) of \(R\). We distinguish an enriched mixed presentation that truly keeps the marks, its characteristic-three grade, and the specific failed attempt to obtain the whole marked \(9\)-cap by taking the second Witt digit after chart reduction. Nothing here rules out other enriched constructions with different presentation data.

[audit]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7595e28f29ea08a2b10a477b066bf323c8574ca6/mailbox/replies/AP-007-RESOLUTION-001.md
[source]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e3b5fd3de36d28c0b6d04912d7e09fd593bdde7e/mailbox/replies/AP-007-RESOLUTION-001-source.md
[exposition]: https://www.math.ias.edu/~bhatt/resolutions/res-mixed-characteristic-2026-12-08.pdf#page=13
[raw]: https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/7d202a34fd8ede946f0977bfe3759842e2869074/research/foundations-bridges/two-independent-witt-sources-do-not-share-the-fresh-raw-cubic-digit.md
[replay]: ../../computations/support/check-ramified-marked-witt.py
[receipt]: ../../computations/support/check-ramified-marked-witt-output.txt
