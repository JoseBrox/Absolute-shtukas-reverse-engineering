# A swapped-packet construction and the obstruction to using the literal shear

The [integral isomorphism](sixteen-letter-eight-donor-integral-isomorphism.md) on the original paired \(24E+4A+4J\) allocation is retained as a diagonal comparison. This result gives a constructive Schur rule whenever there is an appropriate swapped mate, and rules out the most direct attempt to get such a mate from a union of literal original graph/scalar chart slots with the already verified frozen companions. It does **not** preclude a general marked map between sublattices cutting through the charts, or arbitrary off-diagonal maps from the complement.

## Integral swap rule without assuming the inverse is marked

Use row action. On \(S\) let \(q\) have image \(X\) and comparison \(A:P\to X\). Suppose a reducing marked subpacket \(S_0\) of \(S\) has a literal swapped mate \(T\), so its \(P_0,X_0\) are respectively the head and the partner on \(T\) after transport. Suppose the inclusion and projection \(j:T\to S\), \(p:S\to T\) through this identification carry every second-head mark and intertwine the frozen first/fourth maps, and \(jp=I_T\). Let \(r\) be the old marked second retraction on \(T\), with image \(P_0\), commuting with its frozen heads. Define the following on \(S\oplus T\):
\[
 Q=\begin{pmatrix}
 q&(1-q)p r\\
 -(1-r)j q&r+(1-r)j q p r
 \end{pmatrix}.
\]
It maps to \(X\oplus P_0\) and is the identity there, hence is a retraction; its diagonal on \(S\) is exactly the installed \(q\). Addition and composition of the displayed actual marked maps preserve the required marks and commutations. Each extra arrow is integral. There is no assumption that the inverse of the comparison \(A\) carries all marks.

Write \(R=r|_{X_0}\). Let \(j_X,p_X\) and \(j_P,p_P\) denote the induced inclusions and projections on the true named \(X,P\) lattices. The partner comparison of \(Q\) has blocks
\[
 A,\quad p_P-Ap_XR,\quad -j_X+Rj_PA,\quad 2R-Rj_PAp_XR.
\]
If \(A\) is an integral unit, the Schur complement of its diagonal block is exactly \(j_X A^{-1}p_P:X_0\to P_0\). This is an integral unit criterion on the actual compressed inverse (not a general division rule). In the case \(S_0=S\), the complement is \(A^{-1}\). In fact the whole swapped comparison is integral invertible for any \(A\) in this full case, by the explicit factorization
\[
 \begin{pmatrix}I&0\\R&I\end{pmatrix}
 \begin{pmatrix}A&I\\-I&0\end{pmatrix}
 \begin{pmatrix}I&-R\\0&I\end{pmatrix}.
\]

## Actual literal physical shear fails even on a reducing chart subset

Let \(\sigma\) be the physical linear shear with columns \([1,3,4,8]\), i.e. \(2\mapsto2+1\). On a physical-to-template graph frame \(F\), use **right** composition \(F\sigma\). It interchanges labels 2 and 3, fixes all seven \(K_2\) labels, and is distinct from the **left** template permutations used to carry a published clean representative into its other occurrences. The allowed target mates in this test have the already published first and fourth retractions transported on complete original clean \(H_{24}\) packets by all exact preserving template permutations. The scalar coordinates already attached to the exceptional packets have not been retiled.

Of the 288 raw solved graph frames per sign, their shear images have exactly the following distribution:
- E: 24 images already in solved E slots (one per exceptional packet), and 72 outside in previously approved clean packets.
- A: 96 outside, all in previously approved clean packets.
- J: 96 outside, all in previously approved clean packets.

The images lie in 76 old \(H_{24}\) cosets, none of which is wholly filled by these images. Thus there is no disjoint whole literal shear mate. Each whole A or J donor has shear images in six old cosets.

For the stronger partial result, connect two raw chart/scalar slots whenever either exact frozen companion has a nonzero block between them in either direction. A chart-subset reducing for both matrices must be a union of connected components. Test only components with a nonzero graph-chart contribution:
- In all 24 exceptional packets the four graph charts lie in one component with scalars. For each of the 24 components, exactly one of its four graph charts is sent to an already occupied slot of a different exceptional packet.
- In the four J packets there are 24 graph components, each of four charts. Every such component shears to more than one frozen \(H_{24}\) block. Therefore at least one of its nonzero connecting companion blocks cannot match under a chartwise shear intertwiner.
- In the four A packets all 96 graph charts are isolated reducing source components. Each candidate shear mate in its actual approved target \(H_{24}\) coset admits exactly two preserving template transporters. In all **192** exact checks the target reduces and matches the frozen fourth retraction, but is not reducing for the frozen first retraction. This is a genuine frozen-matrix obstruction, not a head-rank discrepancy or a fourth-head failure.

Consequently no nonzero graph chart-subset of the solved menu has a literal shear mate of this form. Taking unions cannot fix the obstruction: if the chartwise identification intertwined both operators on reducing unions, images of reducing source components would themselves reduce the target inside that union and hence in the full target. Taking annihilator signs preserves the exact block support obstruction (transpose reverses arrow directions); no assumption is made of self-duality of the new second map. Cutting within charts, mixing different charts without respecting their individual raw slots, changing the frozen companions, or using unrelated off-diagonal maps are outside this obstruction. This does not contradict the separate positive one-way incoming spans in the required relative-cut quotients.

This test does not rule out a purely scalar subset. It concerns reducing unions of original whole chart slots with any required attached scalar slots and the literal physical shear as the coordinate identification.

## Exact replays

The [primary replay](sixteen-letter-literal-shear-gluing-boundary.js) checks the actual marked supports and integer companion blocks on the literal shear images. The [independent component check](sixteen-letter-literal-shear-gluing-boundary-independent.js) additionally verifies the census on each exceptional and J component and counts both permitted transports for each A chart. From this directory use Node 18 or later:

```sh
E=sixteen-letter-exceptional-graph-coordinate-fourth-head-unit.js
D=sixteen-letter-degree-one-clean-orbit-fourth-head-unit.js
node sixteen-letter-literal-shear-gluing-boundary.js "$E" "$D"
node sixteen-letter-literal-shear-gluing-boundary-independent.js sixteen-letter-literal-shear-gluing-boundary.js "$E" "$D"
```
