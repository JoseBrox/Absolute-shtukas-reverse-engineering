# Two adjacent equality cuts on the original three-site tensor

**AP-007.26o.1a.** Two equality cuts on adjacent physical sites have full-rank images separately. The image of their simultaneous restriction has smaller rank, and even in its rational span it misses two independent \(d\)-divisibility directions per copy of the marked three-site tensor. Nevertheless, for any two prescribed bounds on the **separate** one-step price slopes of a section of the ordinary image intersection, one actual integral section attains all the sharp prime-depth bounds simultaneously. This is a result for the physical overlap of \(\{1,2\}\) and \(\{2,3\}\); it does not use three disjoint physical pairs and a shared Boolean predicate.

## 1. The original source and its ordinary images

Use the calibrated all-high chamber of [the original two-balance window](rare-class-raw-loss-in-two-score-windows.md), §§1–2. There are two rare singleton sites and \(n\) shared sites. The two literal equations are \(a_i+s=a_{i'}+s=0\), where \(a_{-}=-1,\ a_0=0,\ a_+=1\) and \(s\) is the sum of the shared names' scores. In particular \(i=i'\) and \(s=-a_i\). Keep the original right local arrays and the independent common high lines and spectators with their inherited metrics. The nonconstant local target and its three named images are
\[
  \begin{split}
  V&=C\oplus A,\qquad C=\mathbf Z\langle C_0,C_1\rangle,\qquad
  A=\mathbf Z\langle u,x,y\rangle,\qquad z=x+y,\\
  U_-&=C\oplus\langle u,x\rangle,\qquad
  U_0=C\oplus\langle u,y\rangle,\qquad
  U_+=C\oplus\langle u+dy,z\rangle .
  \end{split}
\]
Here \(d=2\) in the unit-entry chart and \(d=14\) in its fixed companion. The local computations below require only \(d\ge2\); the asserted native embedding uses these two charts.

Distinguish three actual shared sites \(1,2,3\). Restriction \(1\) requires their first two names to agree, and restriction \(2\) requires their last two names to agree. Fix a \(C/A\) summand of the other \(n-3\) sites with at least five genuine \(C\) slots, and let \(M_f\) be its free tensor target. The following images are also valid on a direct sum of those summands. In the notation, common unit lines and any common free spectator multiplicity are suppressed, not removed from either metric.

Set \(P=V^{\otimes3}\), \(R=\sum_i U_i^{\otimes2}\), and \(H_0=\sum_i U_i^{\otimes3}\). Use \(M\) for the actual ambient target, \(L\) for the unrestricted raw lattice of the retained rare mask, \(J_1,J_2\) for the two separate raw images, and \(H\) for the image of the simultaneous restriction. Then
\[
 \begin{aligned}
 M&=V^{\otimes2}\otimes P\otimes M_f,&
 L&=R\otimes P\otimes M_f,\\
 J_1&=R\otimes(R\otimes V)\otimes M_f,&
 J_2&=R\otimes(V\otimes R)\otimes M_f,\\
 I&=J_1\cap J_2,&
 H&=R\otimes H_0\otimes M_f .
 \end{aligned}
\]
These equalities are for ordinary integral images, not for product lists of admissible names. To prove the reverse inclusions, fix the literal rare name and the three chosen names in each tensor term. The remaining score is in \([-4,4]\). In the order of the free \(A\) sites choose the unimodular basis \((u,x,y)\) with names \((-,-,0)\) at nonnegative running score, and \((u,y,z)\) with names \((0,0,+)\) otherwise. This gives an integral tensor basis by successive basis choices in each prefix summand and stays in \([-1,1]\). As in [the two-level original price comparison](exact-index-for-a-two-level-original-price.md), §1, the common \(C\) vectors then permit any required residual correction in \([-5,5]\) without changing their outputs. Pull each such vector back through its original named map and pad each term of an expansion separately. This preserves all equalities on the specified sites. On unrestricted sites the sum of the three named arms is \(V\). The forward inclusions are immediate from the name restrictions.

## 2. A simultaneous integral frame

Write \(c=u-dx\), so \(c,x,z\) is a unimodular frame in \(A\), and the three \(A\) arms are
\[
 X=\langle c,x\rangle,\qquad Y=\langle g,w\rangle,\qquad
 Z=\langle c,z\rangle,\qquad g=c+dx,\quad w=z-x.
\]
The last equality of arms uses \(c=(u+dy)-dz\). Let \(\ell:V^{\otimes2}\to\mathbf Z\) take \(x\otimes z\) to \(1\), \(z\otimes x\) to \(-1\), and all other basis pairs to zero. Then \(R=\ker(\ell\bmod d)\): on \(A^{\otimes2}\), \(X^{\otimes2}+Z^{\otimes2}\) supplies all but the two mixed axes; \(w^{\otimes2}\) and \(g\otimes w\) supply their sum and \(d\) times one of them modulo those old axes. Every \(C\)-containing sector of the pair is full. Thus on \(P\), the two predicates impose \(\ell_{12}=\ell\otimes1\) and \(\ell_{23}=1\otimes\ell\) modulo \(d\), where the remaining factor is \(V\).

The \(C/A\) summands of the three chosen sites are respected by every image. With at most one \(A\) site, the joint image is full. With two \(A\) sites and one \(C\) site, \(H_0\) scales exactly one pair axis by \(d\) for each of the two \(C\) directions. On the \(A\) pair replace \(x\otimes z,z\otimes x\) by \(x\otimes z+z\otimes x,x\otimes z\). If the two \(A\) sites are adjacent, exactly the corresponding separate cut imposes that scale. If they are the outer sites, neither separate cut imposes it.

On \(A^{\otimes3}\), \(X^{\otimes3}+Z^{\otimes3}\) generates the fifteen coordinate axes whose words omit \(x\) or omit \(z\). For the twelve other axes let \(e_{ij}\) have \(z\) at \(i\), \(x\) at \(j\), and \(c\) at the remaining site, for \(i\ne j\). Let \(P_i\) have \(z\) at \(i\) and \(x\) elsewhere; let \(Q_i\) have \(x\) at \(i\) and \(z\) elsewhere. Define
\[
 \begin{aligned}
 B_i&=\sum_{j\ne i}e_{ij}+dP_i,\\
 D_k&=-e_{ij}-e_{ji}+d(Q_k-P_i-P_j) \quad(\{i,j,k\}=\{1,2,3\}),\\
 P_\Sigma&=\sum_iP_i,\qquad Q_\Sigma=\sum_iQ_i,\qquad
 W=P_\Sigma-Q_\Sigma .
 \end{aligned}
\]
After removal of the fifteen already generated axes, the words of \(Y^{\otimes3}\) in \(g,w\) give zero for \(g^{\otimes3}\); \(dB_i\) for the single \(w\) at \(i\); \(D_k\) for the single \(g\) at \(k\); and \(W\) for \(w^{\otimes3}\). The identity
\[
 \sum_i B_i+\sum_k D_k+dW=0
\]
is integral. Define \(\beta_1=-B_1\), \(\beta_2=-(B_1+B_2)\). The frame on the twelve axes is
\[
 \beta_1,\ \beta_2,\ D_1,\ D_2,\ D_3,\ W,\ e_{12}-B_1,\
 P_\Sigma,\ P_1,\ P_3,\ Q_1,\ Q_3 .
\]
Indeed \(W,P_\Sigma,P_1,P_3,Q_1,Q_3\) form a unimodular basis in the \(P_i,Q_i\) coordinates: subtract \(P_\Sigma\) from \(W\), then recover \(P_2,Q_2\). The other six columns, projected to the \(e_{ij}\) coordinates, recover \(e_{13},e_{12},e_{21},e_{31},e_{23},e_{32}\) successively by integer combinations with unit pivots. For example \(e_{12}-B_1\) projects to \(-e_{13}\), \(\beta_1\) to \(-e_{12}-e_{13}\), and \(D_3\) to \(-e_{12}-e_{21}\). This proves unimodularity before reduction.

In this frame \(H_0\) uses \(D_1,D_2,D_3,W,d\beta_1,d\beta_2\) on the mixed axes. Modulo \(d\), the only nonzero outputs under \((\ell_{12},\ell_{23})\) are
\[
 \begin{aligned}
 \beta_1&\mapsto(c,0),& P_1&\mapsto(-x,0),& Q_1&\mapsto(z,0),\\
 \beta_2&\mapsto(0,c),& P_3&\mapsto(0,x),& Q_3&\mapsto(0,-z).
 \end{aligned}
\]
The original unit axes of \(H_0\) are killed by both forms, as are the fifteen old axes. In particular, the first two displayed scales are shared by the separate and joint conditions, but the four other axes tested by these forms are absent from \(H_0\).

The full frame on \(P\) has the following types. The first two columns record the exponents of \(d\) for \(R\otimes V\) and \(V\otimes R\); the third records the exponent for \(H_0\), or an omitted direction.

| First exponent | Second exponent | Joint exponent | Number |
|:---:|:---:|:---:|---:|
| \(0\) | \(0\) | \(0\) | \(111\) |
| \(1\) | \(0\) | \(1\) | \(3\) |
| \(0\) | \(1\) | \(1\) | \(3\) |
| \(0\) | \(0\) | \(1\) | \(2\) |
| \(0\) | \(0\) | absent | \(2\) |
| \(1\) | \(0\) | absent | \(2\) |
| \(0\) | \(1\) | absent | \(2\) |

In particular each separate image has rank \(125\) with five \(d\)-scales. Their meet scales ten axes in this frame, whereas \(H_0\) has rank \(119\) with eight \(d\)-scales relative to its saturation in \(P\). Only two scales remain after comparing \(H_0\) inside the rational overlap with the meet. They occur at the outer \(A\) sites with a genuine \(C\) site between them. For example, \(x\otimes C_0\otimes z\) belongs to both separate images but not to the joint image: \(\ell\) on the outer pair detects it modulo \(d\).

## 3. The three depth comparisons

Put \(m_f=\operatorname{rk}M_f\), \(m_0=24m_f\), \(m_1=m_f\), and \(m=m_0+m_1\), adding multiplicities over good summands when appropriate. In the actual ambient \(M\), the rare pair contributes \(m_0\) unit copies and \(m_1\) copies scaled by \(d\) of the three-site frame. Write \(\rho=0,1\) for the corresponding rare exponent. Passing from the \(L\)-basis to ambient coordinates adds \(\rho\) to each finite exponent; an omitted direction remains omitted. Thus
\[
  D=\operatorname{rk}I=\operatorname{rk}L=125m,\qquad
  \operatorname{rk}H=119m,\qquad
  I/H\simeq \mathbf Z^f\oplus(\mathbf Z/d\mathbf Z)^t,
  \qquad f=6m,\quad t=2m.
\]
The rank gap \(f\) and torsion count \(t\) are different, as is the loss from the rare pair in \(M/L\).

For a prime \(p\), a depth \(h\ge1\), and lattices \(A'\subset S\), define the ordinary cap and the truncation function
\[
 C_{p,h}(S,A')=\log_p\left|S/(A'+p^hS)\right|,\qquad
 v=v_p(d),\qquad \varepsilon(s)=\min(h,s).
\]
On \(L\), the baseline caps of a separate image, the meet, and the joint image are
\[
 C_{p,h}(L,J_i)=5m\varepsilon(v),\qquad
 C_{p,h}(L,I)=10m\varepsilon(v),\qquad
 C_{p,h}(L,H)=m\bigl(6h+8\varepsilon(v)\bigr).
\]
On \(M\), their baselines are the sums over \(\rho=0,1\) of \(m_\rho\) times the respective entries
\[
 \begin{split}
 &120\varepsilon(\rho v)+5\varepsilon((\rho+1)v),\\
 &115\varepsilon(\rho v)+10\varepsilon((\rho+1)v),\\
 &6h+111\varepsilon(\rho v)+8\varepsilon((\rho+1)v).
 \end{split}
\]
The original ambient cap of \(L\) is \(125m_1\varepsilon(v)\). In the rational span of \(H\), the relative cap inside \(I\) is \(t\varepsilon(v)\); on all of \(I\), the cap of \(H\) is \(fh+t\varepsilon(v)\). These are caps of ordinary images, not fresh solutions modulo \(p^h\). For any two nested full-rank lattices the ratio of their covolumes in the same fixed metric is their ordinary index. A covolume comparison with \(H\) itself must instead use its inherited subspace metric.

## 4. Two separate source price slopes on one section

Let \(F:E\to L\) be the actual addition map of the original word-direct-sum source, with \(E_1,E_2\) the two direct sums of word blocks satisfying the respective equalities. Then \(F(E_i)=J_i\) and \(F(E_1\cap E_2)=H\). A section of a full-rank \(L'\subset I\) is a lift lattice \(X'\subset E\) for which \(F:X'\to L'\) is an isomorphism. It can use arbitrary sums of actual native columns.

In the original direct-sum metric, discount the squared norms of \(E_i\)'s word blocks by a factor \(T\ge1\), leaving the other blocks unchanged. For a basis wedge \(w_{X'}\), the exact exponent of the normalized square \(T^D\|w_{X'}\|_T^2\) as \(T\to\infty\) is
\[
 \ell_i=D-\dim_{\mathbf Q}\bigl((X'\otimes\mathbf Q)\cap(E_i\otimes\mathbf Q)\bigr).
\]
Indeed the projection to the complement of \(E_i\) has rank \(\ell_i\). Take that many independent coordinate restrictions there and complete them to a basis of the dual of \(X'\otimes\mathbf Q\) using coordinates in \(E_i\). This exhibits a nonzero Plücker coordinate with exactly \(\ell_i\) nondiscounted rows, while one with more must vanish. Word blocks are orthogonal in the source direct-sum metric. In fixed integral coordinates a nonzero Plücker coordinate has absolute value at least one, so the least eigenvalue of the fixed unweighted exterior metric gives a uniform positive lower coefficient at this finite chart, even if a different integral lift is selected for each \(T\). No orthogonality of the target frame or across the \(C/A\) summands is assumed.

Evaluate both slopes on the **same** \(X'\), each using its own one-step discount and the same original unweighted metric. Their sum is a budget on two separately measured ranks, not the slope of a single ray discounting by both cuts: the extremal Plücker multidegrees need not be simultaneous.

Fix integer ceilings \(k_1,k_2\ge0\), meaning \(\ell_i\le k_i\), and put \(K=k_1+k_2\). The intersection \(X'\cap E_1\cap E_2\) is primitive in \(X'\), since the original common word source is a direct summand. It has rank at least \(D-\ell_1-\ell_2\), and \(F\) carries it to a primitive subgroup of \(L'\) lying in \(H\). Thus \((L'+H)/H\) is generated by at most \(K\) elements, even if \(H\) is not contained in \(L'\). Full rank requires \(K\ge f\); the exact meet \(L'=I\) requires \(K\ge f+t\), because \(I/H\) needs \(f+t\) generators, as seen by reducing at any \(p\mid d\).

For each substrate \(S=I,L,M\), take \(G_{p,h}\) to be the image of \(I\) in \(S/(H+p^hS)\). If its invariant lengths are \(\lambda_1\ge\lambda_2\ge\cdots\), then the cap gain from \(L'+H\) over \(H\) is at most \(\sum_{j\le K}\lambda_j\), padding by zeros. To see the generator bound, let \(B\) be any \(K\)-generated subgroup of \(G_{p,h}\). For every \(a\ge0\) the elementary abelian group \(p^aB\cap B[p]\) lies inside \(p^aG_{p,h}\cap G_{p,h}[p]\), and has dimension at most \(\min(K,\#\{j:\lambda_j>a\})\). Summing those dimensions gives the claimed upper bound on \(\log_p|B|\). Enlarging \(L'\) to \(L'+H\) only decreases its cap, so this applies as a lower bound for the original comparison even when the enlarged lattice is not asserted to fit either source ceiling.

In \(I\), \(G_{p,h}\) has \(f\) lengths \(h\) and \(t\) lengths \(\min(h,v)\). Thus if \(K=f+q\) with \(0\le q\le t\), every admissible section satisfies
\[
 C_{p,h}(I,L')\ge (t-q)\min(h,v),\qquad
 [I:L']\ge d^{\,t-q}.
\]
The latter bound follows by taking large \(h\) at each \(p\mid d\). At the minimum total \(K=f\) that preserves rational rank, the extra index is at least \(d^t\).

## 5. One section attaining all the bounds

For \(f\le K\le f+t\), keep \(q=K-f\); for \(K>f+t\) use \(q=t\) and any allocation within the ceilings of \(f+t\) original noncommon lift vectors. There are \(f\) coordinate directions of \(I\) absent from \(H\), called free directions here, and \(t\) in which \(H\) is \(d\) times the corresponding \(I\)-basis vector, called torsion directions. Their lengths in \(G_{p,h}\) are as follows.

| Substrate | Free directions with unscaled three-site axis | Free directions with scaled three-site axis | Torsion directions |
|:---|:---|:---|:---|
| \(I\) | \(h\) | \(h\) | \(\min(h,v)\) |
| \(L\) | \(h\) | \((h-v)_+\) | \(\min(h,v)\) |
| \(M\), rare exponent \(\rho\) | \(U_\rho=(h-\rho v)_+\) | \(B_\rho=(h-(\rho+1)v)_+\) | \(\tau_\rho=\min(v,(h-\rho v)_+)\) |
| Multiplicity for each \(\rho\) | \(2m_\rho\) | \(4m_\rho\) | \(2m_\rho\) |

Here \(r_+=\max(r,0)\), and a direction means its \(I\)-primitive vector, with all original scale factors retained in the substrate. For a free direction this gives the order of its actual vector modulo \(p^hS\); for a torsion direction it also imposes the \(d\)-scale of \(H\). This explains why one cannot add separately truncated ambient losses.

Construct a lattice and its section before taking any prime or depth. Use the unit axes of \(H\) relative to \(I\). Take the first \(q\) torsion directions as \(I\)-primitive vectors, ordering them by rare exponent \(0,1\); this orders their lengths decreasingly in all three substrates. Order the free directions by \(B_1,B_0,U_1,U_0\), using the types in the \(M\)-row even when working in either other substrate. This orders their lengths increasingly in all three substrates. In the given order, pair the \(t-q\) remaining torsion directions with the first \(t-q\) free directions. For a pair of \(I\)-basis vectors \(e,t_j\) take the two vectors \(e+t_j,dt_j\); unpaired free directions remain as separate basis vectors. Include the \(q\) individually selected torsion vectors. This lattice contains \(H\) and has index exactly \(d^{t-q}\) in \(I\): each paired block has determinant \(d\) in its \(I\) coordinates, and all other blocks have determinant one.

These are actual source sections. Each \(e+t_j\), each unpaired free direction, and each separately selected torsion vector belongs to \(I\subset J_1,J_2\), so lift it through either original restriction as chosen. All remaining basis vectors belong to \(H\), and lift through the original jointly equal-name source. The tensor expansions and termwise pads of §1 supply integral lifts in exactly those source word sums. There are \(f+q\) vectors of the first kind. Assign \(r_1\) to restriction \(2\) and \(r_2\) to restriction \(1\), with \(r_1+r_2=f+q\) and \(r_i\le k_i\). This produces \(\ell_i\le r_i\). In fact equality holds separately: any smaller sum would contradict the intrinsic index lower bound for this same lattice, and both slopes are already bounded by their allocations.

The gain attained in \(G_{p,h}\) by a paired vector is the maximum of the two coordinate lengths, since the two cyclic coordinates are independent. Distinct slots have disjoint support; hence their gains add. If \(a_i\) is the increasing list of paired free lengths and \(b_i\) the decreasing list of paired torsion lengths, then every omitted value \(\min(a_i,b_i)\) is at most every retained paired value \(\max(a_j,b_j)\): for \(i\le j\) use \(a_i\le a_j\), and for \(i\ge j\) use \(b_i\le b_j\). Unpaired free lengths and the \(q\) separately selected torsion lengths are also at least every omitted value. Thus the retained lengths are precisely the \(f+q\) largest, counting ties. The section attains the upper gain bound simultaneously at every prime and depth, in \(I\), \(L\), and \(M\).

Equivalently the exact excess cap over the meet in each substrate is the sum of the paired minima. In \(I\) and \(L\) these are, respectively,
\[
 (t-q)\min(h,v),\qquad
 (t-q)\min\bigl((h-v)_+,\min(h,v)\bigr).
\]
In \(M\) use the explicit rare-exponent lengths and the same pairs in the table; add their minima to the ambient baseline \(C_{p,h}(M,I)\) from §3. In the raw substrate \(L\), the excess is invisible at \(h\le v\) and recovers its full relative value at \(h\ge2v\). In \(M\) a rare scale can postpone its visibility further. The ordinary covolume excess over \(I\), in the unchanged target metric, is exactly \((t-q)\log d\) in logarithmic units.

The conclusions concern these good masks, the ordinary meet, and the same section at all primes and depths. They do not optimize the intercepts of real norms or identify a common price parameter for arbitrary cuts.

## 6. Exact replay and provenance

The native embedding and the ordinary pair frame are those of AP-007.26l.1b and AP-007.26m.2b, cited above. The three-site frame and its cap comparison use the explicit integral reductions of §§2–5. The companion verifier, `computations/overlapping-price-flags/overlapping-price-flags-exact.py`, runs with Python 3 and SymPy. It constructs all \(125\) frame columns at \(d=2,14\), checks determinant \(+1\) in the verifier's order, and transforms the actual \(J_1,J_2,H\) columns before reduction. It checks divisibility and zero rows, then requires identity Hermite form on each normalized active row matrix, thereby verifying integral generation, not just ranks of reductions. Independent integer checks count \(88{,}533\), \(29{,}511\), \(29{,}511\), and \(9{,}837\) residual pad instances for the unrestricted, first, second, and joint predicates, respectively, and \(3{,}672\) capped gain comparisons on the paired slots. The variable-size assertions follow from the proofs, not from the finite checks.
