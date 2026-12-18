# Sharp limit on enlarging the eight-cut common core by independent products

This is an exact no-go in a stated broad catalogue, not a claim that arbitrary nonlinear partitions cannot be made into rank flags. Keep the [pure tagged projection ports](folded-two-port-gluing.md) and the [240-mark common fold chart](full-six-disjoint-quarter-products.md), with both literal joint bits \(J_A,J_B\) and their full actual joint. An extra product must use its actual rank convolution, have the usual normalized entropy, and obey native independence, comparability, and equal-table tests with the declared marks and its factors. To be counted it must preserve **every genuine tagged ray projection** in both blocks on each cutoff and be common under the specified joint-preserving chart transports. We allow arbitrary physical partitions on each of the two four-word blocks, and further an arbitrary local partition multiplied by a physically independent binary-linear factor which may mix both blocks. Within this catalogue there is no ninth additional distinct cutoff flag: the existing eight are sharp. We also classify all linear standalone marks satisfying the same port pin.

## 1. An actual port identity

An all-port-stable cut reduces the old joint corner/middle grading of each block. Indeed the two old complement chart projections act as complementary rank-one ports in the middle; their product projects to the pure \(++\) corner, and the product of their complements projects to \(--\). The remaining middle projector follows, and the six actual middle retractions generate both matrix off-diagonals by differences, as in the two-port result. Thus on each matched middle and its registers, the cut is the full two-dimensional middle factor times a register subspace. With two blocks this holds blockwise on each of the nine corner/middle factors. This is a statement about actual cuts, not covariance linearity for general noncommuting rank flags.

Consequently, for any such actual rank flag \(R\) and any of the three pure binary forms \(\xi\) in block \(G=A,B\),
\[
           \langle R,\xi\rangle=\tfrac12\langle R,J_G\rangle .
\tag{1}
\]
The two middle rows have identical \(R\) spectral data when split by the indicated pure chart, and the \(\pm1\) bit contributions cancel there. The pure corners have bit grades \(\pm1\) while \(J_G\) has grades \(\pm2\). Scalarity and block reduction likewise justify the actual identity
\[
   \|R\|^2=\langle R,J_A*J_B\rangle
            =\langle R,J_A\rangle+\langle R,J_B\rangle .
\tag{2}
\]
The first equality uses physical refinement by the full word joint and the native comparable test. Hence all assertions below apply even to a new port-stable flag that need not have the old packet description.

## 2. Every separated two-block product

Let \(F_A,F_B\) be arbitrary physical partitions of the respective four equiprobable words, with normalized entropies \(H_A,H_B\). Suppose their actual independent product \(R=F_A*F_B\) were port-stable and accepted, with both factors as native marks. Rank-superadditivity and the comparable/independent tests imply
\[
 \langle R,J_A\rangle\ge \langle F_A,J_A\rangle+\langle F_B,J_A\rangle=H_A,
 \qquad
 \langle R,J_B\rangle\ge H_B.
\]
By (2) their sum is exactly \(H_A+H_B\), so both local equalities hold. If \(F_A\) determines any local pure bit \(\xi\), then the full product still determines that bit and \(\langle R,\xi\rangle=1\). By (1), \(H_A=2\), so \(F_A=J_A\) as a physical partition. This works in either block.

The partitions of a four-word square have block sizes \(4,\ 3+1,\ 2+2,\ 2+1+1,\ 1+1+1+1\), with counts \(1,4,3,6,1\). Every \(2+2\) partition is itself a local pure linear bit. Every \(2+1+1\) partition determines the unique pure binary linear form constant on the merged pair: the pair difference is nonzero, and exactly one nonzero dual form vanishes on it. Thus every proper allowed factor is constant or a quarter singleton. With the full joint allowed, all resulting products are already present in the 240 list. Identical physical partitions with equal entropy norm cannot add a second actual flag (their joint diagonal table forces distance zero).

Across both anchor folds, only one old own quarter phase per fixed companion joint/no carry can remain a universal actual alias, and only one of the sixteen disjoint-quarter products can remain. Indeed the [intrinsic associated-grade defect](full-six-disjoint-quarter-products.md) changes from zero to \(X\), or vice versa, for some single-block fold on every nonzero old phase difference. In a product its defect adds across blocks, so the single-changing-block fold detects any distinct product phase pair. Thus the sharp universal count in this catalogue is
\[
 \underbrace{3}_{J_A,J_B,J_A*J_B}
 +\underbrace{2}_{\text{one bare quarter per block}}
 +\underbrace{2}_{\text{one quarter with opposite joint per block}}
 +\underbrace{1}_{\text{one disjoint-quarter product}}
 =8 .
\]
The common-gauge chart attains this with the \(++\) phases. This is a no-new-actual-mark result even if one proposes previously absent local split partitions in the separated factors.

## 3. Binary-linear marks, and products with a mixed linear factor

Let a physical binary-linear observation \(L\) report a subspace of word linear forms, with rank \(d\). If its local intersection in one block has dimension one, it determines one pure bit of that block but is physically independent of the other two pure bits (independence of binary forms under uniform words). This is incompatible with (1). Hence both local intersection dimensions \(d_A,d_B\) are 0 or 2. Its local joint comparison is respectively 0 or 2 by independence or comparability, so \(d=d_A+d_B\) by (2). Thus a port-stable linear mark is only the trivial mark, either full block joint, or both. This argument admits arbitrary choices of actual rank flags for mixed linear maps; it does not just test the physical monomial basis.

More generally consider an actual \(R=F_A*L\), with \(F_A\) an arbitrary local partition and \(L\) an independent binary-linear observation, possibly spanning both blocks. If \(L\) contains a nonzero local \(A\)-form then every block of \(F_A\) splits evenly over that bit. All block sizes are even, so \(F_A\) is trivial or a balanced binary linear partition; \(R\) itself is linear and the preceding classification applies. Otherwise \(L\) is transverse to the local \(A\) dual and its rank \(d\le2\). Its outputs are uniform conditional on each full \(A\) word.

* **Rank one.** Its nonzero \(B\)-component gives two other \(B\) rays independent of the entire pair \((F_A,L)\), by uniformity on the \(B\) word, even conditional on the \(A\) word. Equations (1)–(2) give \(\langle R,J_B\rangle=0\) and \(\|R\|^2=\langle R,J_A\rangle\le\|R\|\sqrt2\). Thus \(H(F_A)\le1\), so \(F_A\) is trivial, singleton or balanced. Each such factor already has the old literal \(B\)-bit carry in CP-276. Since \(L\) is uniform conditional on the whole \(A\) word, the pair \(R,J_A\) has its exact table and thus comparison \(H(F_A)\), contradicting the extra bit of product entropy.
* **Rank two.** After a basis change in the two reported outputs, \(L\) is the full \(B\) word shifted by a linear map of the \(A\) word. Let \(k=0,1,2\) be that map's rank. If \(F_A\) is full, then the product is just the old full joint. If \(F_A\) is proper with entropy \(H\ge1\), it determines an \(A\) ray, so (1) gives \(\langle R,J_A\rangle=2\). Because \(L\) is independent of \(J_A\) and comparable to \(R\), \(\langle L,J_A\rangle=0,\ \langle L,R\rangle=2\), but \(d(R,J_A)^2=H\). The rank pairing is \(\|L\|\)-Lipschitz in its second argument (by the pair metric and distances to \(tL\) as \(t\to\infty\)); thus \(2\le\sqrt{2H}\), impossible for a proper factor. It remains \(H<1\), i.e. trivial or singleton. For these the old carry \(F_A*J_B\) is present. Uniformity conditional on the \(A\) word makes its table with \(J_A\) equal to \(R\)'s, so \(\langle R,J_A\rangle=H\) and \(\langle R,J_B\rangle=2\).

  Let \(D_B\) be the common local linear part of \(L\) and \(J_B\), of dimension \(2-k\). It is the trivial flag for \(k=2\), the relevant old pure bit for \(k=1\), and \(J_B\) for \(k=0\). The comparison \(\langle L,J_B\rangle=2-k\) is a native table: for \(k=1\) compare the old two literal joints sharing a bit (two equal \(2\times2\) blocks), and for \(k=2\) use independence. Since \(D_B\) is coarser than all of \(L,R,J_B\), its comparison with each is \(2-k\). In the CAT(0) rank-filtration metric, the [Berg–Nikolaev metric Cauchy–Schwarz inequality](https://doi.org/10.1007/s10711-008-9243-3) bounds the absolute four-term pairing difference by \(d(L,D_B)d(R,J_B)\): substitute the definition of their quadrilateral product in terms of squared distances. Here that difference is
\[
 \langle L,R\rangle-\langle L,J_B\rangle-
               \langle D_B,R\rangle+\langle D_B,J_B\rangle=k,
\]
while \(d(L,D_B)^2=k\) and \(d(R,J_B)^2=H\). Thus \(k\le\sqrt{kH}\) is impossible for \(k=1,2\) if \(H<1\). Only the separated \(k=0\) can survive.

These arguments leave nonlinear mixed factors outside the stated catalogue, as well as simultaneous projections that do not preserve the actual cut or omit the native factor/comparable tests. The [exact checker](../../computations/check_port_stable_product_catalogue.py) verifies all 15 local partitions, all 67 linear subspaces, the 12 transverse one-bit tables and all 16 transverse rank-two shifts with their actual pure-word table matches. The mathematical exclusions rest on the rank-cut identity (1) and entropy/comparability, not on a trial of scalar coefficient assignments.
