# AHE21–22 — Certified million-height interior grid and isogeny rigidity tests

CP-H04; H-002; F0.7a-H/F0.5c-H. On AHE5,11,14,15 and the actual isogeny congruence interface of main AKS37 (CP-080). Finite certificates and exact degree-2/3 maps, not an asymptotic counterexample or a lower-bound theorem.

## AHE21. Complete decision through H=2^20

The H03 brute-force range has been expanded by a sparse but exhaustive exact enumeration. It does NOT examine all twenty billion triples individually. For H<=X, primitive positive unordered triples L<=R, L+R=H, one even member divisible by 16, are counted exactly by totient and inclusion-exclusion. For even H only H divisible by 16 is eligible and there are phi(H)/2 pairs. For odd H count even summands divisible by 16, coprime to H, by sum_(k|H) mu(k) floor((H-1)/(16k)). The effective radical d(n) is rad(n) for odd n, 4 rad_odd(n) when v_2(n)=4, 8 rad_odd(n) when v_2(n)>4; set d(n)=0 for ineligible even n. If an interior lift exists, D=H/d(H) must satisfy d(L)+d(R)<=D. Pre-sort L<=X/2 by d(L); for each H visit only L with d(L)<D, L<=H/2, R=H-L eligible and gcd(L,H)=1. This cannot omit an interior lift. The exact CRT progression in j is
\[
 j=d(L)(D\,d(L)^{-1}\bmod d(R))+d(L)d(R)\mathbf Z,
 \qquad 0<j<D ,
\]
where the residue is 0 for d(R)=1. This reproduces the H03 counts.

An independent fixed-point integer interval implementation (grid 10^(-36)) then verifies the complete elliptic integral and full-norm intervals for every retained interior lift. It uses 14 AGM iterations, the AHE15 tail proof with bound (8/7)*2^14*c_15², Machin's identity with the alternating arctan remainder, and the independent complementary Legendre identity enclosure. It verifies all interior values are strictly positive in physical norm and either <1 or >1. For a subunit minimum it verifies uniqueness against all other lifts in its progression. The analytic exterior bound AHE14 covers every other lift and every excluded pair, so the following is a complete decision, not numerical sampling.

* H<=4096: 319076 eligible triples, 159 necessary radical candidates, 22 interior triples, 24 interior lifts (H03 replay).
* H<=1048576: 20,888,283,851 eligible triples counted; 38,170,963 radical candidates visited before the full filter; 55,902 necessary candidates; 891 interior triples with 1,186 interior lifts.
* Exactly 267 triples have s<0, and all remaining triples have s>0; none has S=0. All 624 other interior triples are strictly positive in logarithmic size.
* The unique minimum is (L,R,H)=(80000,453871,533871), shadow P/Q=3800/13689, with
\[
0.000697068634\le\exp(s(U_E))\le0.000697068635.
\]
It is smaller than the H03 record (1,512,513). All nonminimum overlaps in the outward displayed interval ordering are retained; the exact equality of the 16 overlapping pairs is independently explained by AHE22, rather than a false strict ranking.

### Pole descent negative control

Apply AHE13 and AHE20 to each of the 267 certified subunit minimizing lifts. Form the primitive unordered pole triple from |A|/g, |B|/g, |C|/g, using the actual gcd. Four of these poles have height >= original. Of the 267 pole triples, 171 lie in the high-dyadic Q-Frey family with certified positive size, 3 lie there with negative size, and 93 are low-dyadic (no Q-size claim, use AHE6–7 instead). These classifications use the same exact grid and AGM, not an inference from the original size. For example:
\[
 (1701,1046875,1048576),\quad P/Q=7581/65536,\quad
 S\in[0.057133080611,0.057133080612]
\]
has pole triple (14013,1114112,1128125), strictly larger height and no interior lift, hence S_pole>1. Already the H03 record (1,512,513) maps to (1,63,64), with S_pole>1. Thus the pole transform does not in general decrease height, preserve the high-dyadic family or preserve a small physical norm. It is not a descent proof; these examples do not refute the actual Milestone 2 estimate.

## AHE22. Exact isogenies carrying actual minimizers

There is a useful exact rigidity test for the equal-size phenomena. These maps retain the splitting progression, instead of comparing only the invariant or period shapes.

### Degree two

Take coprime positive r<s of opposite parity with the even one divisible by 4, and source
\[
E:y^2=x(x+r^2)(x+s^2),\quad A=r^2+s^2,\ B=r^2s^2.
\]
Its oriented gaps are L=s²-r², R=r², H=s². The target E' has equation Y²=X(X²-2AX+A²-4B), with roots 0,(s-r)²,(s+r)². Its oriented gaps are L'=(s-r)², R'=4rs, H'=(s+r)². Both are primitive eligible triples. The actual degree-2 map is
\[
 X=x+A+B/x,\qquad Y=y(1-B/x^2).
\]
The polynomial identity verifies the equation and the map extends between smooth projective curves, sending O to O. Its degree is two from the rational function X, and it pulls w' back to w. Moreover d(y/x)=(x-B/x)w, so for the primitive de Rham class v'=Xw' one has phi^*v'=2v+Aw. Thus alpha'=2alpha+A for the Hodge projection, and areas satisfy A'_{\rm raw}=A_{\rm raw}/2 by integration along a degree-two map.

The actual grid modulus M=d_Ld_Rd_H is the same at source and target: the odd prime support is rs(s²-r²), and the even exponent of the gap is 2v_2(rs) at the source and 2+v_2(rs) at the target. These both equal 4 when v_2(rs)=2 and both exceed 4 otherwise, giving the same effective dyadic modulus. For any actual raw integral splitting coefficient m on E, put m'=2m-A. At odd p|rs source node is 0 and target node is A; at odd p|s²-r² source node is -r² and target node is 0. The residue conditions are therefore respected. At 2 source colliding roots include 0 and target colliding roots (s±r)² are A modulo the retained modulus 4 or 8, since 4|rs. This is the actual raw dyadic congruence of AHE5/14 after translating to a signed minimal Weierstrass frame; no unscaled integral raw-to-minimal identification. Hence the image coefficients form an index-two subprogression of the actual target progression. In gap coordinates the map of lifts is
\[
u'=2u-L,
\]
with reflection if the orientation of either gap pair is reversed. The exact full norms of the paired lifts agree by the preceding period and area formulas. More precisely let d=|alpha+m|<=M/2 for a minimizing source coefficient. Then the target distance is min(2d,M-2d); its size equals the source size when d<=M/4, and otherwise the sum of the two physical minimum sizes is A_raw M/(2pi). This is an exact complementary-coset phenomenon, not a contradiction to near-splitting. The 13 degree-two interval pairs in the scan are each verified to carry the unique minimizing lift, with the appropriate orientation.

### Degree three

For a signed raw Frey cubic F(x)=x³+Ax²+Bx (A=b-a, B=-ab in AHE5), a kernel abscissa z_0 satisfies psi_3(z_0)=3z_0^4+4Az_0^3+6Bz_0²-B²=0, F(z_0)!=0. The two points over z_0 are nonzero 3-torsion (the polynomial follows by the tangent doubling formula), and define a rational order-three subgroup. Put k=2F'(z_0), ell=k z_0+4F(z_0). The degree-three quotient has
\[
 X=x+k/(x-z_0)+4F(z_0)/(x-z_0)^2,\quad Y=y\,dX/dx ,
\]
\[
Y^2=G(X)=X^3+AX^2+(B-5k)X-4Ak-7\ell .
\]
For the actual three cases below, the identity G(X)=F(x)(dX/dx)^2 is checked in Q(x), as are the signed target coefficients after X is translated by h_0. The displayed X equals x plus sum of the two translated functions x(P+Q)-x(Q) for nonzero kernel points, by the chord formula. It follows that after writing x'=X-h_0, the pullbacks satisfy phi^*w'=w and phi^*v'=3v-(2z_0+h_0)w (translations act trivially on H^1_dR of an elliptic curve, e.g. by the complex translation uniformization). Thus m'=3m+2z_0+h_0 carries the actual lift to one of the same physical size, with target area A_raw/3.

The exact inputs to the three tests (source gaps, target gaps; z_0,h_0; actual signed-frame m,m') are:
1. (448,609725,610173), (351232,453125,804357); 3364,-169128; 56840,8120.
2. (6125,334611,340736), (132651,588245,720896); 12100,-400136; 40040,-255816.
3. (53,492075,492128), (148877,421875,570752); 676,75816; 77168,308672.

The moduli M coincide in each case and the certified minimizing lifts are exactly those related by the displayed map. Thus the transport maps into the actual target progression (index three); here there is no need to presume a general degree-three integral comparison theorem. These checks, together with the degree-two maps, explain all 16 overlapping nonminimum interval pairs by actual isogenies and actual primitive lifts. The resulting equality is not asserted merely because intervals overlap. No rigidity across a graph of scalar isogenies that would force a contradiction for all sufficiently small sizes has been proved; indeed these equalities show the opposite behavior on these examples.

## Reproducibility

See computations/CP-H04, with the C++17 exact count/enumerator, Python standard-library exact interval implementation, and separate SymPy exact isogeny/endpoint checker. Reproduce in that directory:
    g++ -O3 -std=c++17 scan.cpp -o scan
    ./scan 4096 > candidates4096.txt
    ./scan 1048576 > candidates1048576.txt 2> scan-summary.txt
    python cert_scan.py candidates1048576.txt > certificate-output.txt
    python check_isogenies.py certificate-output.txt > isogeny-output.txt
The long deterministic outputs are reproducible from the sources; the recorded summary and hashes in CP-H04 specify the executed tests. The initial proposed strict ranking of all negative values failed on overlapping intervals and was corrected to strict certification of the minimum and individual signs, followed by the exact maps above. This is a genuine finite check and two- and three-isogeny calculation, not a search certificate about unbounded heights.

## Live CP-081 / H-003 update

Main advanced during this session to 4143d1b471c0f00defeb73490ae6334aae79337b. We acknowledge H-003 and credit Main/D's independently derived pole criterion in [107-hodge-milestone-and-exceptional-pole-test.md](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4143d1b471c0f00defeb73490ae6334aae79337b/research/grh-comparison/107-hodge-milestone-and-exceptional-pole-test.md). For s_L=gcd(L,P), s_R=gcd(R,Q-P), the exact g is (H/Q)s_Ls_R and the pole height is max(L(Q-P),RP)/(s_Ls_R). Consequently Q<=d_L d_R ensures strict descent. The new separate check_descent.py verifies both identities for all 267 subunit minima and classifies that sufficient descent stratum: **177** cases satisfy Q<=d_L d_R; all descend, but 114 have positive high-dyadic pole size, 61 have low-dyadic pole, and only 2 retain a negative high-dyadic pole size.

In particular (L,R,H)=(8019,147968,155987), P/Q=33/169, d_L d_R=4488, has S in [0.006245038412,0.006245038413]. Its pole (243,845,1088) has no interior lift and S_pole>1. This disproves propagation of subunit physical norm even on Main's sufficient strict-height-descent subfamily. It does not exclude propagation of some different, suitably strong arithmetic defect; no such uniform theorem is available. The auxiliary check is exact, with the same interval classifier and exterior exclusion, not a heuristic.
