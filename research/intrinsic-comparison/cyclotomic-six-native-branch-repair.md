# Two native repairs of the actual six-edge cyclotomic shear packets

This continues the 207-mark **literal** six-edge chart and the preceding marked branch calculation. The moved-bit packet has native source/target ratio \(q\), high source flag \(h\) and middle line \(j+cqk\), for the original statuses \(c\in\{0,1,\zeta_{30},\ldots,\zeta_{30}^{4}\}\). The original singleton comparisons use differences of statuses that are units in \(\mathbf Z[\zeta_{30}]\). The same chart uses the usual scalar statuses \(0,1\) on ordinary packets. All assertions concern these named local graphs, their literal independent carries, and the sums/intersections and dual readings obtained by the original packet pivots, not extra parity carries or re-presented alphabet changes.

Work at a base prime \(\ell\). Put \(A=\mathbf Z_\ell\), \(B=A[z]/(z^N-\ell)\) and
\[
 S=B[x,y]/(x^{dM}-z,y^{dL}-z),\quad (M,L)=1,\quad
 X=x^M,\ Y=y^L,\quad \eta=Y/X,\quad Q=dMLN .
\]
Then \(\eta^d=1\) in the generic ring, and the branch \(X=Y\) has order \(T=A[w^L,w^M]\), \(w^Q=\ell\). At site \(i\) the old bit factors are \(X^{a_i},Y^{a_i}\), \(0\le a_i<d\), so \(q_i=\eta^{a_i}\) and all the selected scalar site slopes are zero. When discussing the whole tensor in the unshifted no-carry convention assume \(\sum_i a_i<d\). The cyclotomic coefficient factor is finite **free** over \(A\). Work with the ordinary free \(A\)-module dual of its regular representation; no possibly nonperfect cyclotomic trace pairing is invoked.

## 1. Sharp minimal coefficient repair, with a priced transition

Suppose one keeps the same native slots and wants the actual status graphs in those slots to have no ratio defect before branch projection. A native unit ratio is necessary: if the actual graph has both nonzero moved-bit coordinate residues, its source coefficient can be chosen a unit, which gives \(q_i\in S\); the second coordinate then forces \(q_i\) to be a unit. Equivalently, one actual unit status difference on each moved site forces \(q_i\) to be available integrally. Both kinds of readings already exist in the chart. Merely recomputing on a branch does not check this condition.

In the original rectangular two-root grading a proposed coefficient of degree \(q_i=Y^{a_i}/X^{a_i}\), for \(0<a_i<d\), must lie in the \(B\)-span of the single monomial
\[
 x^{(d-a_i)M}y^{a_iL}=zq_i .
\]
This stays true after adjoining the cyclotomic coefficient multiplicity in degree zero. Hence even a different coefficient of the same degree becomes a nonunit on the selected branch, and cannot retain the unit transposition or its two residue anchors. This is a same-order obstruction to a typed coefficient deformation, not merely an obstruction to using the displayed \(q_i\) literally.

Let \(g=\gcd(d,a_1,\ldots,a_4)\), taking \(g=d\) if every shift vanishes. The **least** scalar overorder inside the same generic algebra in which all the ratios are native units is
\[
 E=S[\eta^g].
\]
Necessity follows because the required powers \(\eta^{a_i}\) generate \(\eta^g\) by Bézout and all are of finite order; sufficiency is immediate. Write \(C=B[X]/(X^d-z)\), a free \(A\)-DVR root order of rank \(dN\). Before adjoining the free tensor factors \(x^M=X,y^L=Y\), the actual two orders have respective bases over \(C\)
\[
 S_0=\bigoplus_{j=0}^{d-1} C X^j\eta^j,\qquad
 E_0=\bigoplus_{j=0}^{d-1} C X^{j\bmod g}\eta^j .
\tag{1}
\]
Indeed multiplication by \(\eta^g\) allows precisely the least exponent in each class modulo \(g\); the displayed sum is closed under multiplication by reduction modulo \(d\) and because \((j\bmod g)+(k\bmod g)\ge((j+k)\bmod g)\). Now \(E=S\otimes_{S_0}E_0\) as actual scalar orders in the generic ring, since \(S/S_0\) is the stated free monic base change of rank \(ML\). Thus the base Smith list of \(S\hookrightarrow E\) has only \(\ell\) and 1, with exact nonunit multiplicity and full-Cartesian-rank-normalized charge
\[
 ML\,d(d-g)/2,\qquad
 \rho=\frac{d-g}{2dN}\log\ell .
\]
For each basis sector use multiplication by \(X^{j-(j\bmod g)}\); this exponent is at most \(d-1\le dN\), so its cokernel is elementary. On \(X=Y\), \(E\) maps to the **same** order \(T\), not to its normalization. Taking \(a_1=1\) and all other shifts zero shows that the scalar repair may cost \((d-1)/2\) times the one-mark output charge, even if the selected branch was normal. This factor is unbounded, so bounded marked charges alone do not control the minimal scalar repair budget.

Over \(E\) use the saturated graph \(E(j+cq_i k)\). Globally all bit factors differ from \(F=\prod_i X^{a_i}\) by actual units, so a common diagonal unit gauge realizes the original status comparisons and graph matrices. This is an explicit **one-time** saturation: tensoring the old nonsplit graph with \(E\) and taking its image does not already give the repaired graph. For a live status and \(a_*=\min(a_i,d-a_i)>0\) its old source ideal is \((X^{a_i},Y^{d-a_i})E=X^{a_*}E\); hence the transition loses a genuine elementary quotient of normalized charge \(a_*\log\ell/(dN)\). No finite integral scalar overorder can make this old ideal unit, because every prime over \(\ell\) contains \(X,Y\). After installing the repaired primitive flags, their true branch transport, not just recomputation, is exact on every further coefficient image of \(E\). In particular one cannot have a retraction \(E\to S\) fixing \(S\) unless \(E=S\): after inverting \(\ell\) it would be the identity on the common generic algebra.

## 2. A smaller genuinely factorwise repair over the original scalar order

If actual native lattice re-grading is permitted, keep \(S\) and replace both native factors at site \(i\) by the **same** fractional factor \(F_i^{-1}\), where
\[
 F_i=X^{a_i}Y^{a_i}\quad(2a_i\le d),\qquad
 F_i=z\quad(2a_i>d).
\]
Each old factor embeds in the new one under the identity in the ordinary labeled generic tensor, by multiplication by \(X^{a_*}\) or \(Y^{a_*}\) in its actual fractional bases. Minimality at one site, among common homogeneous monomials, follows from \((X^{a_i})\cap(Y^{a_i})=(X^{a_i}Y^{a_i},z)\), proved by the same wrapped monomial basis used for the graph calculation. This is a lattice enlargement, not a basis change over \(S\), and does not pretend to retain the old individual word grades. The two crossed comparisons and spectator factors are literal products of these same four factor inclusions. Every new word factor has the same product \(F=\prod_iF_i\); hence the original ordinary coefficients \(c\), actual pivots and statuses are native in the enlarged tensor. The new marked lines are the saturated ones, and the relative rank calibration itself has not changed.

For each word the inclusion of its old row has coefficient \(X^uY^v\), where \(u+v=\sum_i a_{i,*}\). Freely reducing in the \(X^rY^s z^h\) basis, \(0\le r,s<d,0\le h<N\), shows that a column gains either 0, 1 or 2 powers of \(z\) from the two wraps. The normalized ambient charge is exactly
\[
 \sum_i \frac{a_{i,*}}{dN}\log\ell.
\]
If \(N\ge2\) every base Smith exponent is at most 1; for \(N=1\) the exact \(\ell^2\)-count is \(MLuv\) per row and the \(\ell\)-count is \(ML[d(u+v)-2uv]\). After selecting \(T\), where \(X=Y=w^{ML}\), the actual row enlargement is an elementary quotient of length \(ML(u+v)\) because the conductor is \((M-1)(L-1)\) and \(u+v<d\). Thus the normalization convention by the respective whole ambient ranks gives the same charge but need not give the same depth.

The **marked** transition is a different cost from this diagonal ambient inclusion. For a nonzero moved-site status at site \(i\), ignoring the other sites' common spectator multiplication, the old graph's actual source ideal in the repaired coordinates is
\[
  (F_i/X^{a_i})(X^{a_i},Y^{d-a_i})S
       = (z,(XY)^{a_{i,*}})S. \tag{2}
\]
The full-order quotient is elementary of length \(ML(2d a_{i,*}-a_{i,*}^2)\), since modulo \(z\) the basis is \(x^r y^s\), \(0\le r<dM,0\le s<dL\), and the monomial removes an \((d-a_{i,*})M\) by \((d-a_{i,*})L\) rectangle. The selected-branch quotient has length \(2MLa_{i,*}\). Other spectator embeddings multiply (2) by their common monomial, so their lengths add by the exact sequence through this regular multiplication. Thus neither the saturated mark nor its transition is obtained by forgetting the branch defect.

On the selected branch even the full spectator-coupled transition has a closed Smith form. With \(A_*=\sum_j a_{j,*}\), its ideal is \(U^{j_i}T\), \(U=w^{ML}\) and \(j_i=A_*+a_{i,*}\). The order \(T\) is free of rank \(ML\) over \(A[U]\) on the semigroup Apéry basis modulo \(ML\). Write \(j_i=b\,dN+r\), \(0\le r<dN\). Then its base Smith exponents are \(b\) for \(Q-rML\) slots and \(b+1\) for \(rML\) slots. In particular with \(d=5,\ N=1,\ (a_1,a_2,a_3,a_4)=(2,2,0,0)\), activated site 1 has \(j_1=6\): there are \(ML\) depth-two slots in this **marked transition** despite the depth-one result for the ambient inclusion on the same selected branch.

There is also a sharp scalar bound if one drops the requirement of literal inclusions on the individual two-word factors and permits a single homogeneous enlargement for the entire word tensor. Let \(A_0=\sum_i a_i<d\), take the sorted subset sums of the \(a_i\), and let \(G_0\) be their largest consecutive gap (take \(G_0=0\) if \(A_0=0\)). The minimum added selected exponent in units of \(ML\) is \(\min(A_0,d-G_0)\), among common homogeneous monomials. Indeed a proposed common multiple \(F=z^hX^rY^s\), \(0\le r,s<d\), must be a multiple of each shift, in the sense \(F/[X^{A_0-t}Y^t]\in S\) for every subset sum \(t\). If \(h=0\), this forces \(r,s\ge A_0\). If \(h=1\), it forbids a subset sum in \((s,A_0-r)\), since two negative exponent differences require two \(z\) factors. The minimum \(r+s=A_0-G_0\) is attained at a maximal gap. Terms with \(h\ge2\) cannot beat \(2A_0\). Extra \(x,y\) remainders modulo \(M,L\) do not help when dividing the original multiples of \(M,L\), and only increase the selected exponent. For example \(d=11,\ (a_i)=(6,4,0,0)\) has minimum added exponent \(7\), versus the factorwise repair's \(9\). The inexpensive bound for this coarser choice is not a claim that the individual old site-factor comparison maps lift to it.

## 3. Mixed dual reads and strict multi-root restrictions

In the repaired source/low block the generators \(j+ck,j+c'k\) for distinct statuses form a primitive pair: the original \(c-c'\) is a unit. In opposite orientations the two free target blocks and the common source shifted by both actual status maps form a primitive basis. Taking the inverse transpose gives an integral basis on the **actual free dual**, over \(A\) or any scalar base change, and computes annihilator flags and mixed dual reads with the same primitive pivots. These arguments apply also to cyclically repeated cyclotomic rank-eight blocks, since multiplication by a status difference is an integral automorphism whose transpose and inverse are integral. They would not justify an unverified trace-dual identification at primes dividing 30.

For the factorwise repair, the old inclusion goes *forward* on the primal lattice and *backward* on its true dual. A simultaneous nontrivial enlargement in both directions preserving the same perfect evaluation is impossible: if old \(W,W^\vee\) have perfect integral evaluation and \(W'\supset W,\ (W')^\vee\supset W^\vee\), the latter inclusion forces \(W'\subseteq(W^\vee)^\vee=W\). Thus an isometric deformation cannot identify both old integral lattices in the same forward direction unless nothing changed. The new evaluation is genuinely perfect on the repaired pair with the contravariant comparison, not a fake simultaneous cancellation.

All these maps survive strict refinements **before** any branch selection. For \(m'=rm,n'=sn\) by literal root powers, \(S'\) is finite free over \(S\); if \(d'=\delta d\), then \(\eta\mapsto(\eta')^\delta\), \(a_i'=\delta a_i\), and \(g'=\delta g\). Hence \(E'=S'\otimes_S E\) and \(F_i'\) is exactly the image of \(F_i\); the choice \(2a_i\le d\) is preserved. Base Smith lists of the scalar overorder comparison replicate by the free rank, so even their normalized **depth** profile is unchanged. The literal two-root branch maps compose by \(w\mapsto(w')^{Q'/Q}\). Adjoining genuinely independent extra Cartesian roots is again monic and free and does not erase any charged quotient before branch selection. Once a repair is installed, any selected further branch of the repaired order sees the actual inherited primitive graphs, sums/intersections and dual pivots, not just a rank-table recomputation. A branch of the old order that cannot be extended to the repair is not authorized by this claim.

A genuinely wider simultaneous repair can nevertheless have more base depth. For \(k+1\) roots \(X_0,\ldots,X_k\) of relative order \(d\), put \(C=B[X_0]\), \(\eta_j=X_j/X_0\), \(G=(\mathbf Z/d)^k\). If the required ratios generate \(H\le G\), the least coefficient repair is
\[
 E_H=\bigoplus_{j\in G} C X_0^{\ell_H(j)}\eta^j,\qquad
 \ell_H(j)=\min_{h\in H}\sum_{t=1}^k[(j+h)_t]_d .
\]
This follows because multiplying an old sector by a ratio from \(H\) permutes that coset and its minimum is attained; the displayed sum is closed under multiplication by subadditivity of the minimum. The old exponent in sector \(j\) is \(|j|=\sum_t[j_t]_d\); the exact Smith comparison is multiplication by \(X_0^{|j|-\ell_H(j)}\) in \(C\). In the actual four-site chart use three site ratios \(X_1/X_0,X_2/X_0,X_3/X_0\), the fourth site unshifted, \(d=4,N=1\). On each word the old bit factors use at most three copies of any root, so no carry; \(H=G\), \(\ell_H(j)=0\), and \(j=(3,3,3)\) gives base Smith depth **3**. This gives a true mixed-direction boundary to any two-root depth-one claim about a common scalar repair. The exact subgroup basis and the repairing-pivot argument are also compatible with strict common refinements by the same finite-free argument; this does not assert tightness for arbitrary new subgroups of ever-growing root rank.

[Exact checker](../../computations/check_cyclotomic_six_native_branch_repair.py).
