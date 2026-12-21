# Pairwise evaluation does not recover the cubic Witt lattice

The three actual two-point evaluation rings, even with both Witt markings, do not determine their common three-point lattice. The missing condition is a second divided difference. This is a test of pairwise-only reconstruction, not an obstruction to an overlap that independently supplies a common section.

## The two integral orders

Work over \(R=\mathbb Z[q,q^{-1}]\). Put \(d=q-1\), \(e=q^2-1\). Let \(A\subset R^3\) be the image of the [native evaluation map](trace-norm-overlap.md) at the ordered roots \(1,q,q^2\), and let \(B\subset R^3\) consist of triples whose differences at each of the three pairs are divisible by the corresponding root differences. The marked element in both orders is \(z=(1,q,q^2)\).

The differences from the first point give the basis
\[
  1=(1,1,1),\qquad e_1=(0,d,0),\qquad e_2=(0,0,e)
\]
of \(B\): the third condition is automatic because \(q^2-q=qd\) and \(q\) is a unit. The conditions are closed under multiplication, and both orders have the same image on each pair. Indeed, any compatible pair is already the evaluation of a linear polynomial; this identification keeps the marked root and both labeled arrows to \(R\).

Evaluating the Newton basis \(1,X-1,(X-1)(X-q)\) gives \(1,e_1+e_2,qd\,e_2\). Thus in the displayed \(B\)-basis one has
\[
  c_0+c_1 e_1+c_2e_2\in A
  \quad\Longleftrightarrow\quad c_2-c_1\in dR,\qquad
  B/A\simeq R/(d).
\]
Evaluation identifies \(A\) with the monogenic algebra: the Newton matrix is injective over the domain \(R\) and its three columns span the polynomial image by monic division. Inverting \(de\) identifies both orders with the same split algebra. Consequently the trace of \(z\) and the norm of \(H(zt)\), for every formal series \(H\) with constant term one, agree over \(R\) and after arbitrary base change. To see the base-change assertion, compare each determinant coefficient over the polynomial ring in the finitely many relevant coefficients of \(H\); equality after localization descends in this torsion-free ring and then specializes. These are precisely the two marked rules in the trace-and-norm presentation.

At \(q=1\), the abstract base changes still have rank three. Writing \(y=z-1\), the first is the algebra on \(y\) with \(y^3=0\) and \(y^2\ne0\) over any nonzero specialization ring. In the second, \(e_1e_2=0,\ e_1^2=d e_1,\ e_2^2=e e_2\); hence the rank-two ideal spanned by \(e_1,e_2\) is square-zero at \(q=1\). The specialized comparison sends \(y\) to \(e_1+e_2\) and kills \(y^2\). Keeping the marks and the labeled pair rings has not kept this product.

## Exact depth of detection in ambient evaluations

Let \(D\) be a discrete valuation ring, with uniformizer \(\varpi\), and specialize \(q\) to a unit with \(de\ne0\). Put \(a=v(d)\), \(b=v(e)\), so \(0\le a\le b\). Here compare the **images in** \((D/\varpi^h)^3\), not the abstract rank-three base changes. The pairwise conditions solved directly in this window give exactly the image \(B_h\) of \(B\): both differences from the first point lie in the images of their two principal ideals, and the third condition is redundant even in the window. Write \(A_h\) for the actual polynomial evaluation image there.

Modulo the diagonal, the two coordinates of \(B_h\) are the values of \(c_1,c_2\) modulo \(\varpi^{(h-a)_+}\) and \(\varpi^{(h-b)_+}\), respectively. Since the latter exponent is no larger, the map \(c_2-c_1\bmod\varpi^{\min(a,(h-b)_+)}\) is well defined and surjective. A lift belongs to \(A\) exactly when the difference can be made divisible by \(d\): the allowed changes in that difference generate \((\varpi^{(h-b)_+})\). Thus
\[
 B_h/A_h\simeq D/(\varpi^{\min(a,(h-b)_+)}).
\]
For \(a>0\) the first detecting window is \(h=b+1\), and the defect has reached full length \(a\) at \(h=b+a\). If \(a=0\) there is no defect. These assertions about evaluation images are separate from the abstract special fibers above.

At \(q=3\) over \(\mathbb Z_2\), the three roots are \(1,3,9\), and \(a=1,b=3\). The vector \((0,0,8)\) satisfies all three pairwise conditions modulo \(16\). A native interpolation would have first Newton coefficient a multiple of \(8\), since \(2c_1=0\bmod16\); its third value would then be \(8c_1+48c=0\bmod16\), a contradiction. Modulo \(8\) the pairwise and native images still agree.

The [exact replay](check-three-point-evaluation.js) compares raw polynomial evaluations with fresh pairwise tests at \(2,3,5\). The acceptance test for a proposed condensed overlap is to **derive** the common second divided difference from its own data, or to supply a comparison that already preserves the centered square. Stipulating the Newton basis would only recover the benchmark.
