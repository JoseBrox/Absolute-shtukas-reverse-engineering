# Minimum external graph observations under the nonmonomial parity fold

This uses the actual folded basis of [the matching-equivariant CP276 follow-up, shared handoff at full-six-disjoint-folded-rechart.md], over the [disjoint parity chart in CP276, commit 20048e4](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/20048e4/research/intrinsic-comparison/full-six-disjoint-parity-products.md), and the original [CP216 plus graph marks at 33f7e1b9](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/33f7e1b9490a9b7a0e16cdb7a03aa44124da72ee/research/intrinsic-comparison/beal-native-monic-witt-core.md#L51-L59). These are external graph readings on the actual physical rows, not additions to the CP276 covariance table or an assertion resolving its missing parity-oriented split.

## 1. The actual fold is not a binary-word permutation

At a fixed spectator word, write the old physical coordinate vectors \(c,b,a,d\) in order \(++,+-,-+,--\). The new labeled \((B_i,P_{ij})\) columns are
\[
                        c,\quad b,\quad a+b,\quad d.
\]
Thus the literal integral map is \(T=1+N\), \(N a=b\), zero elsewhere. Repeat it with the identity on the complete spectator, row-index, coefficient and fill registers. The actual folded parity-sheet projectors on the old physical lattice are \(\Pi_\pm=T E_\pm T^{-1}\), where \(E_+\) in the new label basis keeps \(c,a\), and \(E_-\) keeps \(b,d\). In the old basis,
\[
\begin{array}{c|rrrr}
       &c&b&a&d\\ \hline
 \Pi_+ &c&0&a+b&0\\
 \Pi_- &0&b&-b&d .
\end{array}
\]
In particular this is neither a coordinate deletion on old words nor the monomial word-CNOT permutation. All coefficient maps here are integral; comparisons on a typed root lift use the same common word coefficient line (neutral/common repaired scalar), not an unjustified reset of its source or target.

For a matching let \(R_g\) read old physical plus-edge sums, and \(M_g=\operatorname{im}R_g^\vee\) be their integral row lattice in \(V^\vee\). Under dual restriction this is the natural restriction of ambient covectors to the old graph; we do not identify their intrinsic pairing with their ambient self-dot. A *port* here can be any additional integral linear read, not necessarily a stationary coordinate pin.

## 2. Sharp obstruction and compatible enlargement for all six original graphs

Write \(R\) for the combined six physical graph reads in a single 16-word lane. The graph has two components, the ordinary parity fibers, each a \(K_8\) minus an antipodal matching; each is nonbipartite. Its integral row lattice \(M\) consists exactly of the coefficient vectors with even sum separately on both fibers, by a spanning tree and an odd cycle. In characteristic two its kernel is spanned by the two ordinary parity constants \(C_0,C_1\). Over the integers the nonunit Smith entries are exactly two copies of \(2\).

Although \(a,b\) have the same **old** parity at every spectator word, \(N C_\varepsilon\) is nonzero only at the \(b\)'s with the corresponding spectator parity. Thus \(NC_0,NC_1\) are independent modulo the old parity constants; they do not have constant values on either component. No output change for the unaugmented graph reads can make \(R T\) factor through \(R\) at 2; any added free linear reads must distinguish **both** old parity constants, not just their difference. A proof independent of all field ranks uses the exact minimal read lattice:
\[
                               M+N^\vee M=V^\vee .
\]
Indeed the old matching \(ij\) contains the pair \(a,b\) at each spectator word and \(N^\vee(a^\vee+b^\vee)=a^\vee\). Taking one spectator of each parity gives two independent parity residues in \(V^\vee/M\cong(\mathbf Z/2)^2\); already these two ports generate the full lattice. This gives a compatible marked enlargement as well as a lower bound. After adjoining the two ports the augmented read is split injective by tree recovery, so transport \(T\) on the actual full observation lattice is an integral automorphism, and the original external readings are recovered by restriction to \(M\) in the transported frame. The same proof applies to \(T^{-1}\), to the conjugate realization on covectors (with \(a,b\) exchanged), and to the genuine middle-plane involution \(a\mapsto-a-b\) that has this reduction at 2. There is no assumption that a port's individual coordinate value stays stationary, and no implication of raw fixed-kernel invariance.

There are two distinct base-change statements. Away from 2 the bare graph already has unit pivots on the saturated output and admits integral transport there. At 2, in terms of actual lattices the bare preimage of that saturation is
\[
                          V^\sharp=V+(1/2)\langle C_0,C_1\rangle .
\]
The transport excess \((V^\sharp+T V^\sharp)/V^\sharp\) is the independent image of \(NC_0,NC_1\) modulo \(2V+\langle C_0,C_1\rangle\), so is exactly \((R/2)^2\) per 16-word lane, over every 2-regular finite coefficient order \(R\). Its arithmetic length normalized by that lane's rank is \(\log2/8\); the free augmentation's comparison is unimodular and has no additional arithmetic price. This is a one-step saturated-graph charge, not CP276's score/branch budget. In characteristic two the same loss is two visible residue directions, not an inverse dividing by 2.

## 3. Folded fixing: the same lower bound globally, but primitive sheet reads

Here *fixing* means the actual projection \(\Pi_\pm\) in the folded frame. It is not old coordinate pin deletion. To recover \(R\Pi_\pm v\) from full augmented observations, **each** \(\Pi_+\) and \(\Pi_-\) requires both former parity directions. For any spectator word, the old edge \(c,d\) of color \(ij\) reads a unit on the projected parity constant of that spectator's parity, and zero on the other parity constant; using the two spectator parities gives an identity on the two old constants mod 2. Thus not even a single fixed folded parity sheet can be read from a one-port full augmentation as a linear observation of arbitrary full inputs. With the full dual read lattice of §2 the correct maps are exact: evaluate on the pullbacks of the new sheet rows. Their compositions are the matrix identities of the literal idempotents, with no reset of coefficient lines.

Yet the **intrinsic sheet matrices** \(R T\iota_\pm\), where \(\iota_\pm\) includes the indicated two labeled columns per spectator, are themselves primitive and need no extra sheet ports. At odd primes the full old graph is injective. At 2 the preimage \(T^{-1}\langle C_0,C_1\rangle\) intersects neither sheet: for a nonzero parity amplitude, pick a spectator of that parity; its \(c,d\) entries are both that amplitude and unaffected by \(T^{-1}\), while each sheet omits one of \(c,d\). Hence the integral matrix is full column rank at every residue field and all its nonzero Smith entries are units. This also applies if both disjoint pairs are folded using the tensor of their disclosed \(T\)'s. In that case the full graph transport still detects both old parity constants: on each global parity there is a local parity stratum with an odd factor, where \(a+b\) changes to \(a\) modulo 2. Each twice-fixed sheet is primitive by the same intersection argument, using an even local factor in at least one populated stratum of each nonzero global parity. For a projection fixing **both** folded parity signs, the number of parity directions read need not always be two: on the simultaneous minus-minus projection only the old even-even stratum survives (one detectable parity constant). This does not reduce the sharp common requirement for the full fold and all its sheet maps.

## 4. A functorial minimal read module across actual different matching restrictions

For a declared color family \(G\) define the following **read lattice**, rather than a fixed choice of coordinate port generators:
\[
        \mathcal L_G= E_+^\vee M_G+E_-^\vee M_G+
                            N^\vee E_-^\vee M_G,\qquad
             M_G=\sum_{g\in G}M_g .
\tag{1}
\]
In fact \(\Pi_+^\vee=E_+^\vee+N^\vee\), since \(N^\vee\) sends \(b^\vee\) to \(a^\vee\) and kills the other basis rows. The smallest integral row lattice containing \(M_G\) and stable under \(T^\vee\) and both \(\Pi_\pm^\vee\) is exactly (1): any stable module contains the two bare \(E\)-projections and the \(N\)-image, and the displayed sum is closed under them (\(N^\vee\) is square-zero and sends the minus rows into plus). The inverse fold is handled simultaneously. Evaluating \(\mathcal L_G\), and restricting observations to the marked sublattice \(M_G\), is thus a minimal linear marked enlargement, with no prescribed stationary coordinate pin. Its typed split is on \(c^\vee,a^\vee\) versus \(b^\vee,d^\vee\), and the actual folded sheets are obtained by the same integral \(T\), not by changing the physical graph definitions.

For changing the declared matching set by inclusion, the maps \(M_{G'}\subset M_G\) and \(\mathcal L_{G'}\subset\mathcal L_G\) are canonical. For a fixed spectator sheet on which all the retained colors are supported, (1) factors literally into the retained module and the free discarded register, so fixing or retaining whole copies restricts the modules exactly. For a color passing through a discarded bit, a literal projection either retains its boundary rank-one rows or discards the unsupported mark; it is not the supported-sheet theorem. This is a functor of read lattices and their marked sublattices, not an assertion that a particular free complement called the port list restricts. The actual examples below show why that distinction matters.

Here is the complete one-color computation on a physical 16-word lane (the two spectators have four words). A *controlling cross* color flips the anchor old bit \(i\) of this fold and one spectator; a *noncontrolling cross* color flips the other folded old bit \(j\) and one spectator.
\[
\begin{array}{c|r|c|c}
\text{old matching color}&\text{free extra reads in (1)}
  &R_gT\iota_+\text{ nonzero Smith}&R_gT\iota_-\text{ nonzero Smith}\\\hline
\text{disjoint spectator pair}&0&1^4&1^4\\
\text{controlling cross}&4&1^8&1^4\\
\text{noncontrolling cross}&8&1^8&1^8\\
\text{internal pair }ij&8&1^4,2^4&1^8
\end{array}
\]
For the disjoint pair, each local letter is paired with the same letter in the spectator mate, so all the \(E\)-parts and \(N\)-images already belong to the matching rows. For a controlling cross at two spectator mates \(t,t'\), the old rows are the two \(c/a\) crosses and the two \(b/d\) crosses. They already split; the \(N^\vee\)-images of the latter recover \(a_t^\vee,a_{t'}^\vee\), filling the plus piece and leaving the minus matching. For a noncontrolling cross the old pairs connect \(c/b\) and \(a/d\) across the spectator mates, and their \(E\)-parts give all coordinate reads. For the internal pair its old rows are \(c+d\) and \(a+b\) at each spectator, also split by the two \(E\)'s into all reads. These proofs are over the integers: the old matching modules and the displayed closures are primitive, so the extra reads are free rank quotients, not a hidden arithmetic torsion price.

The **actual bare-sheet** Smith distinction still matters. For the internal old color at \(P+\), the two columns \(c,a+b\) are read as \(1,2\) by the two old pair sums, respectively; \(P-\) has two unit pivots. Hence the internal \(P+\) read carries precisely four \(2\)'s per physical sheet of rank eight, with normalized charge \((1/2)\log2\) on that sheet (or \((1/4)\log2\) when dividing just its contribution by the full 16-word rank). All other entries in the table follow by the unit eliminations just displayed: in a controlling cross, a minus row reads the plus \(a\)-coordinate after \(T\), and in a noncontrolling cross the two types separately leave unit pivots on each sheet. The augmentation is unimodular on its enlarged read module, and does not erase the named bare internal charge. Combining all six physical reads, as in §3, is a different observation whose sheet images are primitive.

**Two actual different matching restrictions on one small module.** Take simultaneously the disjoint spectator color and one controlling cross color. On each bare \(E\)-part their old matchings give two even four-cycles; thus \(M_G\) has rank \(6+6=12\). The \(N^\vee\)-images fill the plus component: choose one \(a^\vee\)-port in each of its two cycle components, and the integer tree reads recover all remaining plus coordinates. The minus part remains rank six. Thus the minimal stable enlargement has rank \(8+6=14\) and costs only **two free joint ports** per 16-word lane, whereas the controlling cross alone needs four. Both actual folded sheet presentations of this two-color observation have primitive nonzero Smith entries (the plus part has full unit rank from the cross alone; the minus part is the two-cycle integral presentation). This is a concrete useful small joint module, not a minimum inferred by adding individual port counts. When dropping a color the natural map is the inclusion of its read lattice, not a literal injection of its designated 'extra-port' coordinates into the smaller joint port quotient. The module formula commutes with the supported spectator-sheet maps just stated, including these two different matching choices. The two port counts are rank costs and create no odd-prime or 2-primary loss; the separate internal bare-sheet charge above is not charged a second time.

All these maps tensor with the actual coefficient and fill registers and remain integral under the disclosed neutral strict lifts and arbitrary coefficient base change. They control external graph observations and this fold's sheet maps, not general nonlinear flags after folding, a simultaneous parity covariance realization beyond the source scope, or uniform all-prime/depth price closure.

**Sharp anchor-swap test for the fixed external colors.** The same conclusion need not hold if one requires both choices of anchor *without relabeling* the two original external colors. For the actual joint disjoint-plus-\((i,\text{spectator})\) observation, keeping anchor \(i\) gives rank 14 as above. Exchanging the anchor to \(j\) makes that same fixed old cross color noncontrolling, whose individual closure is already the full rank-16 lattice. Thus the minimal common read module stable under both actual anchor folds and their sheets is all of \(V^\vee\), requiring four free joint ports over the old rank-12 module instead of two. This is a relative marked cost: if the external colors are permuted along with an actual pure anchor relabeling, the two rank-14 constructions are equivariant **between** the relabeled observations, with no assertion that one fixed-color module serves both.

[Exact checker](../../computations/check_folded_cp216_external_read_closure.py).
