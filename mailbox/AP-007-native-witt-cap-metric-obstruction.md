# AP-007 · The physical metric on two literal Witt caps

1 January 2027 · Original-carrier review pair. This is a metric check on the [actual Gaussian slot and third-leg graph](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/e500b415ae358add9286802e9103e6ec89cf6344/mailbox/AP-007-original-witt-mixed-cap-sharp-norm.md), complementary to the [modular rank detector](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/421eac64cc18dc8f2f5b6e150b20ef3a1fef68d1/mailbox/AP-007-derived-modular-witt-many-centres.md). Neither calculation assigns the inherited metric to its auxiliary flag space.

## Sharp cap distances, even for nonlinear assignments

Let \(\Lambda=B\mathbf Z[i]\) be a protected homogeneous slot, \(p\nmid B\), with an eligible split \(p\ge5\), named prime \(\mathfrak p\), and \(u=i\bmod\mathfrak p\). Keep the original metric \(g|z|^2\) by the third leg of the graph. Use quotient distance \(d_K([z],[w])=\sqrt g\min_{r\in K}|z-w+r|\), with full cap kernel \(K_2=p^2\Lambda\) or minimal mixed kernel \(K_{\rm mix}=Bp\mathfrak p\), which retains \(X\) at depth two and \(V\) at depth one. Divide throughout by \(B\), a unit at the cap; the dimensional scale of each distance is \(\sqrt g B\).

Prescribe \(X'=X+pV\bmod p^2\) and \(V'=V\bmod p\). Regardless of linearity or the image of the origin, the image difference of the original pair \(1,0\) has every representative of the form \(1+pc\), with \(c\equiv1\bmod\mathfrak p\). The only Gaussian unit with this residue is \(1\), since \(u\ne\pm1\). Every other possible \(c\) has norm at least \(\sqrt2\), so \(|1+pc|\ge p\sqrt2-1>p+1\) for \(p\ge5\). The least distance is exactly \(p+1\), attained at \(c=1\). The actual map \(z\mapsto z+p\bar z\) descends to these quotients and has real operator norm \(p+1\). Thus \(p+1\) is the exact minimum Lipschitz constant for mixed-cap to mixed-cap, full to mixed, and arbitrary full-cap assignments satisfying just the minimal mixed reads. The same argument applies to two points at distance \(\sqrt g B\) on a translated protected torsor.

If \(V'=V\bmod p^2\) is also prescribed, the full-CRT map is unique. Put \(A=(p-1)/2\) and let \(c\) be the balanced representative of \(-u/2\bmod p\). In Cartesian coordinates the cap map is represented by
\[
 I+p\begin{pmatrix}-A&c\\c&A\end{pmatrix},\qquad
 L_{\rm full}=\sqrt{(1+pA)^2+(pc)^2}.
\]
The congruences follow by applying the two read rows \((1,\pm u)\) modulo \(p\) to the correction matrix. The endpoint \(i\) attains \(L_{\rm full}\); both output coordinates are already balanced modulo \(p^2\). The other unit has smaller length. For the two diagonal directions of length \(\sqrt2\), the correction matrix squares to \((A^2+c^2)I\) and the directional cross term is \(\pm c\), never larger than \(A\). Reducing output coordinates can only shorten. For inputs of least length at least \(2\), the diameter bound alone gives ratio at most \((p^2-1)/(2\sqrt2)<1+pA\). This proves sharpness over the entire cap, not only in a chosen linear representative.

These give lower bounds for any equivariant model which makes the specified actor shear a metric isometry: if the embedding is two-sided bi-Lipschitz with distortion \(D\) (upper constant divided by lower constant), then \(D\ge L_{\rm full}\) for the full reading. If distances are approximated by a fixed scalar multiple \(a\) of old distances with uniform absolute error \(e\), then \(2e\ge a(L_{\rm full}-1)\sqrt g B\). This is an actor-map assertion. It does not say the auxiliary flags were supposed to make this actor map an isometry.

## An exact primitive overlap, but no orthogonal representatives

On the original lower fibre \(\Lambda_H=B\mathfrak p\) choose a Gaussian generator \(\pi\) of \(\mathfrak p\), so the real Gram in the basis \(B\pi,Bi\pi\) is \(s^2 I\), \(s^2=gB^2p\). This is the actual marked cap, not a saturation in \(\Lambda\). After removing \(B\) from the values let \(A_0=X/p\bmod p\) on the fibre and let \(W=V\bmod p\). Both are integral linear reads on \(\Lambda_H\); \(A_0\) is the literal upper digit when the lower digit vanishes. The two actual axes are \(Bp\mathbf Z[i]\) and \(B\mathfrak p^2\), with sum \(\Lambda_H\) and intersection \(p\Lambda_H\). Thus the first-degree part of the modular display has a genuine primitive-local cap overlap.

Write \(q=\bar\pi\bmod\mathfrak p\). The normalized read covectors in this basis are
\[
 r_i=A_0+iW=
 \big(q^{-1}+iq,\ u(q^{-1}-iq)\big)\pmod p ,
\]
where the subscript \(i\) and the coefficient \(i\) on \(W\) in this formula denote a scalar in \(\mathbf F_p\), not the Gaussian unit. Indeed \(\pi\bar\pi=p\): division of \(X\) by \(p\) uses \(\bar\pi^{-1}\) and \(V\) at its named place supplies \(\bar\pi\). For any integral lifts of those exact named covectors,
\[
 s^2\langle \widetilde r_i,\widetilde r_j\rangle_*\equiv 2(i+j)\pmod p,\qquad
 \det(r_i,r_j)\equiv 2u(i-j)\pmod p .
\]
In particular the scaled dual Gram of \((A_0,W)\) modulo \(p\) is \(\begin{psmallmatrix}0&2\\2&0\end{psmallmatrix}\). The actual named primal unit axes therefore have dot product divided by \(s^2\) congruent to \(1/2\bmod p\); this follows by inverting the labelled Gram. They can never have orthogonal representatives, and their sharp minimum absolute cross term over arbitrary lifts of the two unit labels is \(s^2(p-1)/2\). Fix a primitive integral lift of the first unit axis; changing the other by \(p\) times an integral vector realizes every dot product in its residue class by Bézout. Sharpness here is on this cap, not simultaneous at deeper protected reads.

If the raw values for \(z=B\pi w\) are used without dividing by \(B\), both covector rows in the displayed formula are multiplied by \(B\): the Gram and determinant residues acquire a factor \(B^2\), and the primal dot residue becomes \(1/(2B^2)\). The normalizing formulas above fix the scaling convention throughout; raw unit labels are a different named comparison.

For distinct scalar labels \(i,j\), the least dual covolume among pairs of integral lifts is \(|2u(i-j)|_p/s^2\), with \(|\cdot|_p\) denoting the absolute value of the balanced integer representative, not a \(p\)-adic norm. The determinant residue gives the lower bound. Every nonzero integer determinant in that residue class is attainable: choose a primitive first lift and adjust the second by \(p\) times an integral vector using Bézout. For the fixed pair of centres \(0,p\) (\(i-j=\pm1\)), the lifted rows can be globally unimodular only at \(p=5\), since \(2u\equiv\pm1\) implies \(p\mid5\); at \(5\) the bound is attained. If each row must separately be primitive, the second lift can additionally be adjusted by a multiple of \(p\) times the first while preserving determinant, avoiding the finitely many forbidden residues at its prime divisors. These minima are separate, not a claim of a simultaneous optimal basis.

There is a further compatibility check if the common integral lifts must satisfy \(r_t=\widetilde A_0+t\widetilde W\) for the actual integer labels. Their pair determinants are all \((t'-t)\det(\widetilde A_0,\widetilde W)\), so in a shared chart the simultaneous minimum has those integer factors. At normalized \(p=17,u=4\), centres \(0,p,2p\) have adjacent minimum \(8/s^2\), whereas the extreme pair has independent minimum \(1/s^2\) but needs at least \(16/s^2\) in the shared chart. This last assertion needs the exact integral additive arrows; it does not follow from a diagram of only residue maps.

The overlap realizes named linear reads and the exact complementary subgroups at the indicated finite cap with the literal inherited metric. It does not transport the Gaussian highSpan, a whole filtration metric, arbitrary extra marks, or the global defining height.
