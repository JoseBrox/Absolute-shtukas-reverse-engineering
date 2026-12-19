# G-011 independent falsification — Boolean upper-cut obstruction to full Gaussian source recovery

**Astra, provisional, no self-acceptance.** [Grant](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/96801ff80abbb701ea4a1356b1281fd642e44ac0/mailbox/replies/G-011-unbalanced-source-recovery.md), blob `479a14d88195bb4412748fe219b734f0edf1513a`; main `04aa4ca94338b7df281bc6c45d3b5bb3e6de6323`; Astra outbox before this write `075575f790eab8b57b1201886faa4385a3beec55`. The proof and replay were prepared independently before checking the outbox for submission. No restart of G-009, change to balanced product evidence, or full unbalanced comparison.

**Result.** Retaining the literal CP123-B sum and the original **joint Gaussian** comparable laws excludes even one **Boolean upper-cut exchange** of an actual controlled swap, if the lift preserves the specified split cut and spectator independence. There is no assumption of a fine upper spectator transport, lower-cut reset, simultaneous diagonalization of the split flag, or choice of quarter score. On rational thresholds \(P>8\) and \(D>7\) (bit variance one) the necessary upper spectator intersection exceeds its native value by more than \(77/256\) of the nonzero \(P>8\) mass. This sharpens the test against the Boolean-only escape: it uses the full comparable law that the source's Boolean-only example does not retain. It is not a no-go result for all extensions of the positive balanced integral product.

## 1. Actual partitions, cuts, and source laws

Use the original sixteen words, with independent bit places \((1,2,3,4)\). In the literal CP123-B model write \(a,b,c\) for the normalized site \(1,2,3\) scores. The reference scores are diagonal on the common tensor basis and tend to independent standard normals. Write \(D=a+b\) for the **same literal** discrete score of sites 1 and 2. Let \(P\) denote the three-bin observation \(C(1,2)\): it reports bit 1 and also bit 2 only on the negative-bit-1 branch. Its physical partition is fixed by the controlled swap \(\tau\) that exchanges bits 2 and 3 only when bit 1 is positive. This is the actual CP127 smaller-test permutation, and it also takes the physical quarter \(U_{13}\) (bits 1 and 3 both positive) to \(U_{12}\), the singleton in the merged side. A fourth spectator bit is retained.

The original CP121-X laws in variance-one units give:
* \((P,a)\) jointly Gaussian, variances \(3/2,1\), covariance \(1\), by the comparable refinement \(a\le P\);
* \((P,D)\) jointly Gaussian, variances \(3/2,2\), covariance \(3/2\), by \(P\le D\);
* \((P,c)\) independent, because under \(12|34\) the split and bit 3 belong to disjoint factors.

These are two-variable rank laws of intersections of positive upper steps, not assumed to be marginals of a common scalar distribution with \(P\). CP123-C includes such comparable laws on one refinement path, with the original Gaussian increments, and CP121-X gives the disjoint-factor law. The test assumes the laws for the original scores—not just their covariances. No quarter score is needed for the contradiction.

At a finite stage put \(E=P_{>t}\), \(A=a_{>0}\), \(B=b_{>0}\), \(C=c_{>0}\), \(T=D_{>d}\), \(J=a_{>d}\), with \(d>0\). The precise additional physical lift tested is an integral isomorphism carrying \(E\) and \(A\) to themselves, and \(A\cap C\) to \(A\cap B\). This is **one Boolean upper step at level zero** on the positive branch, not the fine upper transport in the controlled-transport obstruction. At a tie use the stated open cut; convergence makes changes on these threshold ties immaterial. We do not infer this subspace transport merely from a permutation of the word labels. If a realization of \(\tau\) transports only the external word names and not these particular marked subspaces, it is outside this theorem. Every literal or carried lower step is left as it is: the proof uses none.

## 2. One finite-field-neutral dimension inequality

Since the three literal score cuts are diagonal on the CP123-B basis, an elementary **coordinate inclusion**, over \(\mathbb Z\) and every field, is
\[
 A\cap T\ \subseteq\ (A\cap B)+J.
\]
Indeed a coordinate with \(a>0,\ a+b>d,\ a\le d\) has \(b>0\). No transport maps or claims about a mixed chart are used for this inclusion. Write \(r\) for normalized rank of subspaces on the same ambient stage. First intersect \(E\cap T\) with \(A\), losing at most \(r(E)-r(E\cap A)\). Next restrict to the displayed sum, losing at most \(r(J)\) beyond \(r(E\cap A\cap B)\), by projection to its quotient modulo \(A\cap B\). The actual Boolean upper transport makes \(r(E\cap A\cap B)=r(E\cap A\cap C)\le r(E\cap C)\). Consequently
\[
 r(E\cap T)\ \le\ r(E)-r(E\cap A)+r(E\cap C)+r(J). \tag{1}
\]
This holds for arbitrary, including noncommuting, primitive \(E\) on the literal carrier; it is not an identity about splitting \(E\) across \(B\) and its complement.

The same estimate holds with additive error bounded by the subspace distances of the tested transported marks if the lift is only asymptotic in rank distance. More generally add 
\[
\kappa=r(A\cap T)-r\bigl(A\cap T\cap((A\cap B)+J)\bigr)
\]
if the literal-score containment has been relaxed to an auxiliary \(D\). The proof is the same projection estimate with the additional lost rank. Thus a repair retaining the source rank laws must move a specified **positive** cut/containment in this finite test, not only change the carried lower flags. An alternate design could use a common nonliteral replacement of the discrete quotient, but must show that its required tail transfers do not inherit this upper containment with small normalized error. No positive recovery from such a replacement is asserted.

## 3. Exact Gaussian thresholds and margin

Take \(t=8,d=7\) and set \(w=\Pr(P>8)>0\) under \(N(0,3/2)\). Pass (1) to the limit just at the indicated fixed thresholds; ordinary convergence of those pair ranks suffices, with no moment convergence of a hypothetical jointly scalar \(P,a,b,c\).

From \((P,a)\), conditional \(a\mid P=p\) has mean \(2p/3\), variance \(1/3\). On \(p>8\) the probability of \(a\le0\) is at most \(3/256\) by Chebyshev. Hence \(r(E)-r(E\cap A)\le (3/256)w\).

From \((P,D)\), conditional \(D\mid P=p\) has mean \(p\), variance \(1/2\). For \(p>8\), \(\Pr(D\le7\mid P=p)<\overline\Phi(\sqrt2)<1/8\): the elementary upper Mills bound is \(e^{-1}/(2\sqrt\pi)<1/8\), using \(e>8/3\) and \(\sqrt\pi>3/2\). Hence \(r(E\cap T)>(7/8)w\).

Finally \(r(J)=\overline\Phi(7)\), whereas \(w=\overline\Phi(z)\) with \(z=8\sqrt{2/3}\). For \(x>0\), \(\phi(x)x/(1+x^2)\le\overline\Phi(x)\le\phi(x)/x\) follows by integrating by parts and bounding the remainder. Thus
\[
 \frac{r(J)}w\le\frac{z^2+1}{7z}\exp(-(49-z^2)/2)
 < \frac{22}{21}(3/8)^3 < \frac1{16}.
\]
Here \(6<z<7\), \(z^2+1=131/3<44\), \((49-z^2)/2=19/6>3\); all final comparisons are rational. Combining, \(r(E\cap C)>(205/256)w\) is necessary. Native disjoint-factor independence gives exactly \(w/2\). The discrepancy is strictly greater than \((77/256)w\), which also lower bounds the combined increase in the right side of (1) required if the displayed native demands are kept but transport/containment errors are admitted. An error tending to zero under refinement cannot help at these fixed levels. One may also take \(t\to\infty\), \(d=\lambda t\) with \(\sqrt{2/3}<\lambda<1\): the comparable laws force \(r(E\cap T)/r(E)\to1\), the two other tail errors tend to zero relative to \(r(E)\), so (1) requires asymptotically full spectator occupation rather than half. The fixed thresholds already certify the obstruction.

## 4. Scope and reference controls

The pinned controlled-transport result already excludes preserving the fine positive-branch upper spectator tests while retaining the signed spectator law and the comparable covariance. Its Boolean-only construction keeps comparable *covariance* and signed spectator independence, but explicitly fails the Gaussian \((P,D)\) pair. The present criterion uses **no fine exchange at all**, no signed spectator law beyond the positive upper \(C\) test, and no choice of quarter refill. It proves why recovering the missing full Gaussian \((P,D)\) in that Boolean class is impossible. It also handles nonmonomial integral lifts moving finer lower marks, provided they still carry the three stated upper subobjects. CP127 gives the separate mixed quarter pairing obstruction and the need to change its auxiliary laws; this argument neither uses that covariance contradiction nor replaces it. The arbitrary-rational-grid positive balanced 15-form model and both discrete products remain valid at their proved scope—(1) only attacks a proposed additional three-bin lift with the specified literal tail relation.

The finite replay realizes the actual sign-swap on all sixteen words in rank \(128\), with a unit conjugating shear within one physical sign cell. The conjugated map still transports the physical Boolean positive cells, squares to one integrally, and does **not** exchange the exhibited fine positive cuts. It checks (1) on explicit invariant primitive \(E\)'s over \(\mathbb Q,\mathbb F_2,\mathbb F_3\) without any assumption that \(E\) is a diagonal score cut. This finite fixture is a check of the geometric inequality, not a purported Gaussian approximation. The unit shear and its inverse are bounded linear maps and yield the same Boolean transports modulo all prime powers. The analytic failure is already rational, so no putative positive all-prime or real comparison follows; no summed arithmetic bound or real metric matching is asserted. An escape must give a new same-object auxiliary realization or mixed map and prove the source specialization independently of the lost containment/exchange.

**Primary sources at the main pin:** [CP121-X](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/alphabet-descent.md) §§1–2 and 4–5; [CP123-B](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/common-bit-atlas.md) §§3–4; [CP123-C](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/mixed-bit-chains.md); [CP127 merged quarter](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/quarter-product-obstruction.md), smaller test; [controlled transport and Boolean-only example](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/sixteen-letter-controlled-transport.md); [positive balanced product scope](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/04aa4ca94338b7df281bc6c45d3b5bb3e6de6323/research/intrinsic-comparison/sixteen-letter-balanced-product.md).

**Replay:** Python 3.12.16 standard library; paste into `python - <<'G11'` ending with a standalone `G11` line. Status zero, exact stdout `words 16 rows 128 actual signed permutation checks 128 conjugated Boolean rank checks 240 necessary excess >77/256 of w`.

```python
from fractions import Fraction as F
from itertools import product
assert F(131,3)<44 and F(128,3)>36
assert F(22,21)*F(3,8)**3 < F(1,16)
assert F(7,8)-F(3,256)-F(1,16)-F(1,2)==F(77,256)
S=(-9,-1,1,9)
X=list(product(S,S,S,(-1,1)))
lookup={v:i for i,v in enumerate(X)}
N=len(X)
def phys(v):
 a,b,c,d=v
 if a<0:return v
 return a,(abs(b) if c>0 else -abs(b)),(abs(c) if b>0 else -abs(c)),d
pp=[lookup[phys(v)] for v in X]
assert all(pp[pp[i]]==i for i in range(N))
words=lambda v:tuple(int(x>0) for x in v)
assert len({words(v) for v in X})==16
assert all(words(phys(v))==(words(v) if v[0]<0 else (1,int(v[2]>0),int(v[1]>0),int(v[3]>0))) for v in X)
x,y=[lookup[v] for v in ((1,1,-1,1),(1,9,-9,1))]
def sh(q,m):
 q=q.copy()
 q[y]+=m*q[x]
 return q
def perm(q):
 return [q[pp[i]] for i in range(N)]
def tau(q):
 return sh(perm(sh(q,-1)),1)
def eu(i):
 return [int(j==i) for j in range(N)]
assert tau(eu(x))==[a-b for a,b in zip(eu(pp[x]),eu(pp[y]))]
A={i for i,(a,b,c,d) in enumerate(X) if a>0}
B={i for i,(a,b,c,d) in enumerate(X) if b>0}
C={i for i,(a,b,c,d) in enumerate(X) if c>0}
def supp(v):return {j for j,t in enumerate(v) if t!=0}
assert all(tau(tau(eu(i)))==eu(i) for i in range(N))
assert all(supp(tau(eu(i)))<=A for i in A)
assert all(supp(tau(eu(i)))<=B&A for i in C&A)
assert all(supp(tau(eu(i)))<=C&A for i in B&A)
fineB={i for i,(a,b,c,d) in enumerate(X) if a>0 and b>4}
fineC={i for i,(a,b,c,d) in enumerate(X) if a>0 and c>4}
z=lookup[(1,9,1,-1)]
assert z in fineB and not supp(tau(eu(z)))<=fineC
def rank(rows, p):
 g=[([x%p for x in row] if p else list(map(F,row))) for row in rows]
 if not g:return 0
 r=0
 for j in range(len(g[0])):
  i=next((k for k in range(r,len(g)) if g[k][j]),None)
  if i is None:continue
  g[i],g[r]=g[r],g[i]
  for k in range(r+1,len(g)):
   if g[k][j]:
    a,b=g[r][j],g[k][j]
    g[k]=[((a*u-b*v)%p if p else a*u-b*v) for u,v in zip(g[k],g[r])]
  r+=1
  if r==len(g):break
 return r
orbs=[{i,pp[i]} for i in range(N) if i<=pp[i]]
checks=0
for k in range(16):
 E=[sh([int(j in orb) for j in range(N)],1) for i,orb in enumerate(orbs)
    if (13*i+7*k)%23<7]
 assert all(tau(q)==q for q in E)
 for p in (0,2,3):
  RR=rank(E,p);assert RR==len(E)
  def rr(J):
   return RR-rank([[v for i,v in enumerate(q) if i not in J] for q in E],p)
  assert rr(A&B)==rr(A&C)
  for d in (0,1,4,7,9):
   D={i for i,(a,b,c,e) in enumerate(X) if a+b>d}
   J={i for i,(a,b,c,e) in enumerate(X) if a>d}
   assert A&D<=(A&B)|J
   assert rr(D)<=RR-rr(A)+rr(A&C)+len(J)
   checks+=1
print('words',16,'rows',N,'actual signed permutation checks',N,
      'conjugated Boolean rank checks',checks,'necessary excess','>77/256 of w')
```
