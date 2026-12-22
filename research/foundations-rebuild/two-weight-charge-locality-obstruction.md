# Sharp locality for charge exchange in original weighted windows

**AP-007.26j.1b.** This is the hostile half of one AP-007.26j family. On an original integral summand with **full primitive raw output**, the first diagnostic exchange between charge classes requires at least \(a+b-2\) sites for coprime weights \(a,b\ge3\), and actual original integral relations attain that threshold. Thus no support bound independent of the two weights can cover this repair problem with only one common coordinate buffer per class. This is a sharp projected threshold, not a claim that it generates the whole kernel or gives a leading normalized obstruction.

## Same original copies, two weighted opposed tests

Use the original AP-007.26d marked charts and independent endpoints as in [AP-007.26h](opposed-balanced-window-relation-loss.md). At every site retain the two original right spectator planes; left uses the same fixed genuine high line common to the names. The local right images in \(V=C\oplus A\), after the original maps, are
\[
  U_-=C\oplus\langle u,x\rangle,\quad
  U_0=C\oplus\langle u,y\rangle,\quad
  U_+=C\oplus\langle u+2y,z\rangle,\qquad z=x+y .
\]
Choose a physical division of sites into class \(G_a\) with weight \(a\), and class \(G_b\) with weight \(b\). The three actual local offsets at a site of weight \(w\) are \((-w,0,w)\) on the right, with their negatives on the independent left. Keep the same nominal all-high totals and thresholds as in AP-007.26h. On its common genuine CP105 chamber of probability at least \(cN^{-5}\), adding the actual two inequalities rules out any low sign; the two name sign offsets cancel in that check. In the high branch integrality then forces
\[
      a q_a+b q_b=0,\qquad q_g=\sum_{i\in G_g}\mathrm{sgn}(\omega_i),
      \qquad (q_a,q_b)=(bt,-at)\quad(t\in\mathbb Z).                    \tag{1}
\]
Conversely this condition passes the two windows. They are a single actual upper summed-score test at each original end. In particular no labels are independently added to the observed list.

Fix exactly one site in each weight class in an actual \(C\) coordinate, using the same basis vector \(c\in C\) of each of those sites in the proof. All other sites belong to the \(A\) component. Call this the marked summand. It is an actual direct summand of the original source and target by the native direct decomposition \(V=C\oplus A\), including on the pair lattice. This proof decomposition does not change any inherited real metric. On this marked summand the actual raw output is the whole integral target of rank \(3^{N-2}\) (for the fixed \(C\) coordinate at each buffer). Indeed the sublist with \(q_a=q_b=0\) is already present in (1). In each class, one genuine \(C\) coordinate suffices for integral raw surjectivity: expand the remaining original \(A\) factors initially in the two extreme arms, which sum to \(A\). Whenever total extreme score exceeds one in absolute value, replace one majority arm vector using the integral sum of the **other two** original arms, so both new scores move strictly closer to zero. Finish by padding the score with the available \(C\) label. Tensoring across the two classes proves the assertion. This argument makes the raw prime/depth loss zero on that summand, not on all other summands.

## Independent charge diagnosis and lower bound

Let \(K\) be the actual addition kernel and \(P\) the literal pair relation lattice. Define a diagnostic homomorphism on \(K\) as follows; it does not change the observed raw output. Reduce source terms modulo 2 in the marked summand, and project the output on each non-\(C\) site onto the quotient by \(u\). Its two-dimensional plane has extreme basis \(x,z\), with middle \(y=x+z\) modulo 2. At the two fixed \(C\) sites keep their fixed vector. In this raw projected output, form the sum **separately for each actual charge class \(t\)** of the terms belonging to that class; call the resulting tuple \(\Psi(K)\). The tuple sums over \(t\) to zero for a true relation, but individual entries need not vanish.

The test kills every literal pair relation. In the same charge class the two terms cancel. Across different classes the name change cannot take place just on the two \(C\) positions, since each changes its class charge by at most two and both required increments \(a,b\) are at least three. There is therefore a distinct name on some non-\(C\) site. The original pair intersection there reduces into the common \(u\) line, so the two entries both vanish in the projected output. This uses the genuine old pair intersections: any whole-word pair intersection is the tensor product of its original local pair intersections, by the AP-007.26d/AP-007.26h primitive pair chart.

Now fix a true repair within a slice varying at most \(k\) sites, with all other **original names fixed** but arbitrary allowed tensor coefficients. For one given projected output basis word, an \(A\) site with output \(x\) uses only labels \(-,0\); with output \(z\) it uses only \(0,+\). This gives a score interval of width one per varying \(A\) site. A varying marked \(C\) site can use all three, of width two. Fixed outside labels contribute the same charge regardless of coefficients. For two distinct charge classes to contribute to the same output basis word, the charge widths in \(G_a,G_b\) must therefore be at least \(b,a\), respectively. With only one \(C\) site per class, this requires at least
\[
       (b-1)+(a-1)=a+b-2                                                     \tag{2}
\]
varying sites. For fewer sites, each projected output basis coefficient is supported on at most one \(t\), and so must vanish there by actual output cancellation. Hence \(\Psi\) annihilates all native repairs on fewer than (2) sites, even if they are arbitrary true relations in their source slices, as well as all already present pairs.

## An exact lift at the required support

The following actual local pairs of presentations produce the **same integral tensor** with uniform class score in each presentation, changing that score by \(d\) at exactly \(d-1\) original slots. Write \(c_-,c_0,c_+\) for the same actual \(C\) vector at its three original labels, and use
\[
   D_-=(xy-yx)=D_0=(xz-zx)=D_+=(zy-yz)
\]
on an indicated two-site pair. The subscripts denote scores \(-1,0,+1\); the outputs are equal because \(z=x+y\). Concatenated products below are on disjoint physical slots.
- For even \(d\ge4\), take \(r=(d-2)/2\) and use
  \(c_- D_-^{\otimes r}=c_+D_+^{\otimes r}\).
  The scores are \(-1-r,+1+r\), and the slots number \(1+2r=d-1\).
- For odd \(d\ge5\), take \(r=(d-5)/2\) and use
  \(c_-(xD_-)D_-^{\otimes r}=c_+(zD_0-yD_+)D_+^{\otimes r}\).
  Here the displayed triple uses \(x=z-y\), so its two right summands have the same score \(+1\), whereas its left score is \(-2\). The total scores are \(-3-r,+2+r\), with \(1+3+2r=d-1\) slots.
- For \(d=3\), use \(c_-x=c_0z-c_+y\), of scores \(-2,+1\) on two slots.

The common output of each identity is nonzero modulo 2 after projection to the line complement: every \(D\) is the alternating tensor of two independent lines, and the remaining extra factors are original nonzero \(x\)'s or a fixed \(c\). Each coordinate used is in its original native arm and is lifted by the original arm map. There is no separate solution at an auxiliary prime.

In \(G_a\) take the identity for \(d=b\) in ascending order, and in \(G_b\) for \(d=a\) in descending order. Add fixed pad slots labelled \(z\) or \(x\) in each class to make the first scores \((q_a,q_b)=(0,0)\), and keep those same actual labels and vectors in the second presentation. (The first a-class charge is negative and b-class charge positive, so take \(z\) and \(x\) pads respectively.) The second group now has scores \((b,-a)\). Both tensor products lie in the same actual weighted window by (1), and have the same integral output. Subtract them: in the diagnostic their two nonzero contributions are in classes \(t=0,1\), respectively. This true relation uses at most \(a+b-2\) varying sites and cannot have smaller slice support or be generated by smaller-support repairs together with all pairs, by the proved diagnostic barrier. This makes (2) exact for the existence of a detectable charge exchange.

For a concrete unit-map fixture take \(a=3,b=4\). The a-class transfer 4 uses \(c_-D_-\to c_+D_+\), plus two fixed \(z\) pads, while the b-class transfer 3 uses \(c_0z-c_+y\to c_-x\), plus one fixed \(x\) pad. There are eight actual sites, five varying, and the two weighted presentations have four and two terms respectively. They are signed **integer** equalities of the actual original labelled tensors and have total name shift zero at each endpoint. No repair on four sites or fewer can realize their diagnostic. A second fixture \(a=4,b=5\) has twelve actual sites, seven varying, and uses the odd triple identity.

## Prime/metric scope and optional growth

The exact finiteness of \(K/P\) in this weighted window is the same arbitrary-retained-list statement in AP-007.26h: over \(\mathbb Z[1/2]\) use the common coordinate coframe; every occupied coordinate identifies its original source copies by literal pair equalities. Its integral correction is killed by \(2^N\) from the actual \(2\)-multiples in all local common coordinate axes. Thus the repair quotient after adding all smaller-support genuine repairs is finite 2-primary. Since the diagnostic factors through that quotient and has nonzero image in a field of characteristic two, the first-depth relation correction is at least one, also a lower bound at every positive depth. In the same original real metric the induced kernel log covolume loss is the actual log index, hence at least \(\log 2\). This is separate from zero raw arithmetic on the marked summand.

With fixed \(a,b\), append \(r_a,r_b\) genuine \(A\) sites to the two classes. Tensor the displayed relation by each extra actual per-class balanced line word, keeping its names the same on both terms. The \(t=0\) projected outputs span at least
\[
    (2^{r_a}-\lceil r_a/2\rceil)(2^{r_b}-\lceil r_b/2\rceil)
\]
independent classes, by the AP-007.26h balanced full-complement rank calculation (and injectivity of tensoring with the fixed nonzero original diagnostic output). The site threshold remains the same. This is an absolute lower bound, subleading per retained rank \(3^{N-2}\) on this marked summand when the weights are fixed. It does not refute bounded reconstructions for weight sets with enough common adjustable coordinates, nor does it assert any lower bound for raw index.

**Independent checks.** Exact integer expansion of the signed original line tensors with their \(C\) labels verifies all three transfer branches for \(3\le d\le12\), including uniform endpoint charges and a nonzero common output modulo 2. Complete assembled native weighted identities were checked for \((a,b)=(3,4),(4,5),(5,7)\), yielding respectively \((N,\mathrm{support})=(8,5),(12,7),(16,10)\). The variable support is the fixed union across all true source names; pad sites never vary.
