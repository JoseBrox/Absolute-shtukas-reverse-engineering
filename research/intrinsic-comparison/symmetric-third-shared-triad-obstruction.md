# Three incident edges exceed the symmetric shared-triad budget

The corrected [two-edge shared-triad construction](shared-triad-two-edge-calibration.md) gives full covariance agreement on its named shared-coordinate marks. Consider extending its **same** motif to \(m\) edges \((x,y_i)\), \(1\le i\le m\), with the reserved triad shared by all edges. This note gives a sharp budget cap for that motif, even with arbitrary binary switch schedules, reversed score ordering, varying per-triad gaps, and arbitrary rank-flag corrections independent of the carrier. For \(m=3\) its cap is too small. This is not a three-edge impossibility for other geometries or for asymmetric/multiple triads with different bit supports.

## 1. Fixed support and the required gain

Normalize by \(\log 2\), write \(p=1-\tfrac38\log_2 3\), and use actual independent scalar bits \(B_x,B_{y_i}\). On each reserved triad the two target rows are \(x=+,y_1=\cdots=y_m=+\), with every \(D_i\) taking values \(+1,-1\) at the two targets. The source row is \(x=+,y_1=\cdots=y_m=-\), all \(D_i=0\). Every reserved row has weight \(1/n\); let \(t\) be the total normalized mass of each one of the three row roles. The \(D_i\)'s have norm \(1/2\) and zero pairings with the bits, just as in the shared-triad construction. No conditions on their remaining states are needed for this own-edge upper test.

Let \(E\) be a common centered scalar carrier orthogonal to all the bits and to all \(D_i\)'s, giving the two targets of every individual triad equal scores. Its source-minus-target gap \(g\) may vary by triad and may even be negative. Set \(e^2=\|E\|^2\). On each edge the two labels of either bias start with the same structural score \(pJ_i\pm2pD_i+E\); allow the indicated unit graph shear into the corresponding low target for any subset of label/triad pairs, and no other carrier changes. This is the same binary shear rule, not an assumption of identical switching across edges. The remaining corrections can be arbitrary rank flags on a tensor factor independent of the carrier, of each-label squared norm \(v=2p-3p^2-e^2\); they need not be mutually scalar, independent of one another, or uncorrelated between edges.

On a fixed edge, average the two within-bias comparisons and the four opposite-bias comparisons. Before the shears their difference is \(2p^2\), by the native \(pJ_i,\pm2pD_i,E\) norm ledger. Let \(M\) be the decrease of the first average under the shears and \(Q\) the decrease of the second. If the corrections' within-bias average is \(a\), their opposite-bias average is at most \((v+a)/2\) by double rank-convolution superadditivity and Cauchy on the two correction half-convolutions. Since \(a\ge-v\), their opposite-minus-within advantage is at most \(v\). Equality of all distinct own quarter covariances would therefore require
\[
                    M-Q-e^2\ge p(5p-2).                  \tag{1}
\]
In particular adjusting correlations or adding more independent private/common fills at the same norm budget cannot improve (1).

## 2. All binary schedules, including reversed lane

Write \(w=4p\). On a triad with \(0\le g\le w\), the plus raw levels are \(w,g,0\) in plus-target/source/minus-target order, and minus levels reverse the two target roles. Shearing one label decreases its same-bias comparison with an unsheared partner by \(g^2\) before division by ambient rank; if both or neither are sheared there is no loss. All opposite-bias comparisons are unchanged (the same rank-three opposite basis as in the two-edge construction). If \(g<0\), the source is lower than the chosen target in either bias and the elementary shear preserves the singleton flag, so both losses are zero.

For \(g>w\), the source is the raw highest grade of both groups. Same-bias mismatch still loses \(g^2\), now by exchanging the highest and lowest directions while the middle target stays fixed. The opposite-group matched-product sum is \(g^2\) if neither is sheared, \(gw\) if just one is sheared (a three-cycle), and \(w^2\) if both are sheared (opposite grades). These permutations have actual unit common bases. For example, for both sheared in the order of the plus flag one can use \(j+i_-, j+i_-+i_+, j+i_+\), determinant \(\pm1\); for only plus sheared one can use \(j+i_-,i_+,j\). All expressions are continuous at \(g=w\).

Write \(S,T\in\{0,1,2\}\) for the counts of sheared plus and minus labels on a triad and \(a_0=g-w>0\). Thus for reversed lane the contribution to \(M-Q\) before rank normalization is
\[
 \frac{g^2}{2}\bigl(\mathbf 1_{S=1}+\mathbf 1_{T=1}\bigr)
  -\frac{ga_0}{2}(S+T)+\frac{a_0^2}{4}ST .
\]
Its maximum occurs at \(S=T=1\), where it is \((g+w)^2/4\). The remaining distinct cases up to exchanging \(S,T\) are \(0,gw/2,-ga_0,(g^2-3ga_0+a_0^2)/2,-2ga_0+a_0^2\) at \((0,0),(1,0),(2,0),(2,1),(2,2)\) respectively; each is no larger. Thus with expectation over equal-mass triads,
\[
    M-Q\le t\,\mathbb E\Gamma(g),\qquad
    \Gamma(g)=\begin{cases}
            0 & g\le0,\\
            g^2 & 0\le g\le w,\\
            (g+w)^2/4 & g\ge w.
           \end{cases}                                   \tag{2}
\]
This is an averaged necessary bound; it does not assert evenness of individual comparisons.

## 3. Variance bound allowing varying and negative gaps

Let \(L=3-8mt\), positive in the physical range considered (in particular at \(m=3\): the two target roles occupy one slot of mass \(1/16\), so \(t\le1/32\)). On each triad the vector of scores \((-1,-1,+2)\) is centered and perpendicular to its two target signs of \(D_i\). Sum these vectors over all triads to obtain \(V_0\). Then \(\|V_0\|^2=6t\), \(\langle V_0,B_x\rangle=0\), and \(\langle V_0,B_{y_i}\rangle=-4t\). Its component off the bit directions has norm squared \(2tL\), and its pairing with \(E\) is \(2t\,\mathbb E g\). Independently weight those triad vectors by \(g-\mathbb E g\): the resulting score is orthogonal to every bit, the uniform triad vector and all its projections. It has norm squared \(6t\operatorname{Var}(g)\) and pairing \(2t\operatorname{Var}(g)\) with \(E\). Bessel in this actual common scalar grid gives
\[
 e^2\ \ge\ \frac{2t}{3}\mathbb E g^2
           + t c_0(\mathbb E g)^2,\qquad
 c_0=2/L-2/3\ \ge0 .                                      \tag{3}
\]
This is not a restriction that \(E\) equal the original projected raw score: extra variance or shapes orthogonal to the two test axes cannot improve this lower bound.

Combining (2) and (3), set \(\phi(g)=\Gamma(g)-2g^2/3\). It equals \(-2g^2/3\) for negative \(g\), \(g^2/3\) on \([0,w]\), and decreases on \([w,\infty)\). We can maximize the resulting upper bound with \(g\le w\) and reduce to one active mass. Here are details, including negative gaps. Let \(z\) be the positive mass, \(s=\mathbb E(g\,1_{g>0})\), and \(u=\mathbb E(-g\,1_{g\le0})\). For fixed positive scores, the contribution of the negative part and the mean penalty is at most
\[
       -\frac{2u^2}{3(1-z)}-c_0(s-u)^2
            \le -c_{\rm eff}(z)s^2,\qquad
       c_{\rm eff}(z)=\frac{c_0}{1+(3/2)c_0(1-z)} .
\]
The endpoints \(z=0,1\) have their evident interpretation. The effective penalty is nondecreasing in nonnegative \(s\); replacing positive \(g>w\) by \(w\) raises the positive \(\phi\) contribution and lowers \(s\). Now \(\mathbb E(g^2 1_{g>0})\le ws\), and \(z\ge s/w\). Since \(c_{\rm eff}(z)\) is increasing in \(z\), put \(\theta=s/w\) and obtain the upper bound
\[
 M-Q-e^2
 \ \le\ t w^2\left(\frac{\theta}{3}-c_{\rm eff}(\theta)\theta^2\right)
 =t' w^2\,\frac{1-8mt'}{3-8mt'},\qquad t'=t\theta .
\]
The last equality is substitution of \(c_0=2/L-2/3\). Thus the most efficient abstract cap is attained by an active uniform subset at the transition \(g=w\); variation or negative inactive gaps cannot beat it.

For \(u=8mt'\) with positive value, \(0<u<1\). Maximizing \(u(1-u)/(3-u)\) gives \(u=3-\sqrt6\) and value \(1/(5+2\sqrt6)\), by a one-variable derivative. Consequently any such motif satisfies
\[
          M-Q-e^2\ \le\ \frac{2p^2}{m(5+2\sqrt6)} .
\]
At \(m=3\) this is \(<0.01108149\), whereas (1) requires \(p(5p-2)>0.01143711\). Thus the exact symmetric shared-triad layout cannot extend to a third incident edge, even allowing the foregoing repairs. The [independent exact checker](../../computations/check_symmetric_third_shared_triad.py) checks the symbolic rank-order cases, the nine schedule values and the rational entropy comparison. A third-edge construction must change the common carrier, use different supports or grade patterns, or entangle the correction with the carrier; merely retuning independent filler correlations does not suffice.
