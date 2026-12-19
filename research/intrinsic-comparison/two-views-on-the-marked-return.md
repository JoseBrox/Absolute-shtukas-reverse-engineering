# The two views of the marked return

The selected literal return and the ordered site return are different operations on the [actual matching triangle](three-matching-labelled-triangle.md) and its [two-sheet repair](literal-triangle-marked-cover.md). We compute the smallest record retaining their two reads on the selected pair, and the exact obstruction to identifying them. We also check the corresponding scaled reads on the [relative monic order](relative-twisted-monic-order.md). None is a scalar holonomy obtained by multiplying weight changes on successive, *different* overlap pairs.

## The named charts and their reciprocal weights

In the chart \(K=\texttt{0312}\), order \((a,b,e,f)\), the literal pair \(be\) is short: \(b\) uses slot \(01\) with \((Q_1,A_0)\), \(e\) uses slot \(10\) with \((Q_0,A_1)\). Their signed reciprocal magnitudes have weight \(U^{-4}\). In the old \(M=\texttt{0123}\), order \((b,c,d,e)\), the pair \(be\) is long and occupies slots \(00,11\) with \((Q_0,A_0),(Q_1,A_1)\), at weight \(U^{-5}\). The genuine last edge carries \(K\) to \(M'=\texttt{0132}\) and keeps \(b,e\) pointwise in their short slots. The whole lap's site return is \((23)\): it takes old long \(be\) to long \(cd\), and old short \(cd\) to short \(be\). It does not carry old long \(be\) to short \(be\). Holding the literal words \(b,e\) fixed while comparing \(K\) to old \(M\) is the different, weight-changing shortcut.

Write \(I_k=U^kR\), \(Q_k=R/\operatorname{Ann}_R(U^k)\). In the original equalizer a strict signed pair has one coordinate \(x\in I_k\); a full pair has \((x,B-x)\) with \(B\in I_7\). The underlying marked evaluations are represented by \(Q_k\), never by finite division. On the common physical short/long submodule \(I_5\), write \(x=U^5b\). The two aligned normalized values are
\[
       ([Ub]_4,[b]_5),\qquad [b]_5\in Q_5 .
\]
This is an injective graph on the common physical input. For example \(U^5(b-e)\) gives short value \(U\) and long value 1 (after aligning the signs); \(U^4(b-e)\) at a bad prime gives short value 1 and has no long reproduction when this leading layer survives. A full common pair adds the common \(B\), with its second value determined. This graph is not an unmarked equality. It does carry an exact relative comparison: \(U:Q_5\to UQ_4\) is an isomorphism, so on the common physical \(I_5\) both old labelled projections can be kept and compared without changing the literal value. The price is excluding \(I_4/I_5\) and retaining the types, not making the normalized numbers identical.

More generally, comparing a short pair to an independently chosen long pair, equality under the old reciprocal scaling means the long physical pair is \(U\) times the short physical pair. Equality also in literal coordinates forces \((U-1)x=0\) for each physical value (equivalently for the first value and the total). Over the integral order \(U-1\) is regular because \((U-1)(1+\cdots+U^6)=5\); at primes other than 5 it is a unit. At \(p=5\), \(U\) is a unit, so there is no distinction between the normalization kernels, and the monic equations show
\[
 \operatorname{Ann}(U-1)
   =5^{h-1}(O/5^h)\,(1+U+\cdots+U^6)
 \quad\text{in }T/5^hT,\qquad O=\mathbb Z[\zeta_{15}].
\]
Indeed the six nonconstant coefficient equations say all seven coefficients are equal, and the remaining equation says five times the common coefficient is zero. This gives one coefficient layer for the strict line, two for a full pair, transient under depth reduction. It is not a full compatible transport. These equality tests already allow alignment of signed marked positions by contributing word; literally holding the old \(Q_r,A_j\) indices fixed makes a stronger demand.

For the comparison that asks only for the two prescribed probes (literal physical value and normalized output put at the common old \(U^5\) scale), put \(P_k=I_k\oplus I_7\) in first-and-total coordinates. Its minimal additive joint image is
\[
  W=\Gamma_U(P_4)+\Delta(P_5)\subset P_4\oplus P_5,
  \qquad W\simeq P_4\oplus(1-U)P_5 .
\]
The two inclusions are \(v\mapsto(v,Uv)\) and \(z\mapsto(z,z)\); the isomorphism sends \((v,e)\) to \((v,Uv+e)\). Their intersection is precisely the simultaneous locus above. Any additive receiver of both probes maps onto this prescribed image, so cannot identify more. Per free coefficient lane its finite length is \(28h-23\) at 2 or 3 (strict signed line \(14h-9\)), \(28h-2\) at 5 (strict \(14h-1\)), and \(28h\) at other good primes (strict \(14h\)). This is the joint image for these specified probes, not a sector in which the old pivot names have been identified.

## Ordered return and the information in the two views

Write the original \(M\) first values on \(be,cd\) as \(l\in I_5,s\in I_4\), independently. The read of literal \(be\) in old \(M\) is the stationary pair; the read of \(be\) after genuine \((23)\) is the transported old \(cd\) pair. In \(E\) they are
\[
       (l,B-l),\qquad(s,B-s),\qquad B\in I_7.
\]
Thus \(I_5\oplus I_4\oplus I_7\) is an exact simultaneous record. Any record recovering both reads on all sections must distinguish these independent parameters (even if it is not linear). With the fixed long pair already known one needs the full \(I_4\), not just \(I_4/I_5\). If the two physical pairs are instead expressly required to match, only the common graph above remains. Widening the long read on one *matched* full short input adds only \(I_4/I_5\): use the formal symbol \(U^{-1}Q_4\) for the would-be long reciprocal on \(I_4\), not a localization or a choice of section of a finite annihilator quotient. Equivalently, if one is allowed to *re-encode* the long mark, enlarge the long physical carrier to \(I_4\oplus I_7\) and encode its old \(Q_5\) by the injective \(U:Q_5\to Q_4\). On the enlarged carrier use the short normalized typed read, with its physical total constraint; on the original long part this is exactly \(U\) times the old long mark, recovering the old value in its own type. This is a relative gauge, not equality of unscaled old readings. The carrier enlargement is forced by literal reproduction of every old short pair. These common-pair and independent-return information bounds answer different questions.

In \(F\) the exact two-view record is \((l,s,T_L,\Delta)\), with \(T_L\in I_7,\ \Delta\in J_4\): the read pairs are \((l,T_L-l),(s,T_L+\Delta-s)\). All parameters occur by choosing \(T_L\) as the common reference and varying the one short correction; allowing local generation before pasting gives the same projection, so these two views alone do not distinguish the two generated models. Conditional on either full pair the extra information is now the other first value and one \(J_4\)-correction. With one full pair and one singleton, the correction is not determined; the exact observable record uses \(I_5\oplus I_4\oplus I_7\). With two singletons it uses only the two independent word values \(I_5\oplus I_4\). These assertions apply to fixed masks, not zero fill. The literal positive masks at sites 0 and 3 keep \(e\) and \(b\), respectively, on \(be\); their joint keeps neither. Under the actual return \((23)\) the old site-3 mask is instead site 2, and the old pair is \(cd\). Thus a cut also retains its indicated transport, not just a count of retained words. At bad depths \(h\ge2\) the \(F\) full/full, full/singleton and singleton/singleton record lengths per coefficient lane are \(28h-27\) at 2 or \(28h-24\) at 3, \(21h-16\), and \(14h-9\), respectively. All three are five at depth one. This comparison does not impose a separate site-parallel condition on the original placed sections; that would restrict the independent values. Zeroing all words outside a fixed mask is also a separate test, especially if the site-return moves the mask. For the strict signed line one kept word detects its whole signed value up to the old sign.

The full original chart can have a nonzero raw fixed value under \((23)\), namely \(b=c,\ d=e\), even though the ordered marked state does not return to itself after one lap. Requiring also unchanged same-word normalized evaluation compares weight 4 to weight 5 on each of these values and imposes the same \(U-1\) condition. In particular the raw fixed locus is not a proof of compatibility of the marked loop.

## Transport kernels and the old long correction

On a strict line, \(U:I_4\to I_5\) is onto. At each bad integer depth \(h\) its kernel is the one top layer \(U^{7h-1}R\). It does not split as an \(R\)-module map: a lift of \(U^5\) would be \(U^4\) plus an element of that kernel, and multiplication by \(U^{7h-5}\) annihilates \(U^5\) but not the lift. The exact reciprocal sequences are
\[
 0\longrightarrow\operatorname{Ann}(U^5)/\operatorname{Ann}(U^4)
 \longrightarrow Q_4\longrightarrow Q_5\longrightarrow0,\qquad
 0\longrightarrow Q_5\xrightarrow{\cdot U}Q_4\longrightarrow I_4/I_5\longrightarrow0.
\]
Under the two identifications with physical lines their composition acts by \(U\) on \(Q_4\). Scaling both values on a full pair also scales the total \(B\) to \(UB\); its extra kernel \(\ker(U:I_7\to I_7)\) and its total cokernel \(I_7/I_8\) are each one layer at bad depths \(\ge2\) and zero at depth one. Scaling only the first value but insisting on the old total leaves the second-mark discrepancy \((1-U)B\).

For the [old absolute and reduced long residues](unsplit-long-residue-repair.md), \(UJ_4=J_5\) at 2; at 3 and \(h\ge2\) the typed power lands in \(I_9\), one layer larger than \(J_5=I_{10}\). Thus multiplication by \(U\) defines a typed map from the old reduced residue \(I_7/J_4\) to the absolute long record at 2, while at 3 one must refine the short source to \(I_7/I_9\) or weaken the long target. In either case the resulting image in \(I_7/J_5\) is \(I_8/J_5\), one layer short of the entire long residue. The actual triadic short correction \(2U^8\) on \(be\) scales to \(2U^9\), with the same normalized value \(2U^4\) but a nonzero long marked discrepancy. This uses physical image multiplication, not division by \(U\).

## The shifted relative control

For the changed source \(V^7=6^p\), \(V\mapsto U^p\) and embedded coefficient order \(B\), the two rails are \(U^{4p}B,U^{5p}B\) and the correct map is multiplication by \(U^p\). The native abstract overflow \(I_4(V)/I_5(V)\) has length \(\min(h,p)\), while the finite physical embedded overflow has length \(\min(p,\max(h-1,0))\). Its stable exponent layers are \([8,15]\) at 2 or \([12,19,26]\) at 3; omit exponents \(\ge7h\) at finite depth. In the saturated target the corresponding layers are \([8,9]\) or \([12,13,14]\). The map from the embedded overflow into the saturated one hits only the first layer, so its kernel and missing layers are distinct: respectively \([15]\) versus \([9]\), or \([19,26]\) versus \([13,14]\), subject to the same finite cutoffs. The layers follow directly from the monic exponent masks \(p\mathbb N+7\mathbb N\) in the embedded order. Even after stabilization the embedded overflow is a cyclic coefficient module \(O/(6^p)\) (under multiplication by \(U^{4p}\) in \(B/(U^p)\)), whereas the saturated overflow is \((O/6)[U]/U^p\), killed by \(p\) and carrying \(p\) distinct residue-weight slots. They have equal lengths but are not isomorphic as coefficient modules. Thus neither returning to the old multiplier \(U\) nor passing silently to saturation makes these actual reads equal.

**Reproduction.** [The exact checker](../../computations/check_marked_weight_transport_cycle.py) verifies the named positions, physical and typed receivers, exceptional monic locus, and bad-depth and shifted controls. This is a result on a named comparison cycle and its literal cuts, not a reconstruction of every alphabet change.

[Lean verifies the exact coefficient equalizer of the seven-slot shift](../../computations/formal/cp379/MonicReturnKernel.lean). This certificate verifies the monic kernel, not the physical loop or its tags.
