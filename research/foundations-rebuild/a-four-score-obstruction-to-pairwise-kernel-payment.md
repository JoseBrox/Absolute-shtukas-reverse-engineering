# A four-score obstruction to pairwise kernel payment

**BSD transfer pilot · Euler team · Substantial, scoped.** Motivated by the same-kernel and local projection bookkeeping in [Glazer, Vol. XVI 234.4–6](https://github.com/elliotglazer/peano-proofs/blob/5409cb500fb799c4cde7221d4a2931ec33024d25/releases/bsd-rank-v1.0.0/vol16.tex#L14512-L14838), we test whether the original pairwise presentations already cover the shared kernel when the fourth score moves. They do not. This is a rank obstruction to a proposed presentation, not a counterexample to the sharp determinant bound.

Use the actual two-ended geometry of [AP23a](a-mixed-determinant-with-four-vector-columns.md), \(q=7\), with coefficient columns \(e_1,e_2,e_1+e_2,e_1+8e_2\). Use the same signed partitions and amplitudes for \(A,B,C\) as in AP23a with \(a=(4,1),b=(1,4)\). Replace the constant fourth score by \(D\) with amplitudes \((1,1)\) on the \(x+y\) partition, the same partition as \(B\). The four underlying scores are different; use shifts \(0,-2,-2,+2\). All pair identities below come from the physical pair charts, not a common scalar law. In particular, \(A,C\) are opposite, and with \(\ell=\log 2\),
\[
 D\sim N(0,4\ell),\qquad A\mid D=s,\ C\mid D=s\sim N(-5s/2,9\ell),
 \qquad B\mid D=s\sim N(5s/2,9\ell).
\]
Here each conditional is taken in its own pair chart. They follow from pair covariance \(\mp10\ell\) and variance \(34\ell\) for the corresponding first score.

## The true second row is larger

At level \(t\ge-1\) put \(U=\{A\ge t\}\), \(V=\{C\ge t+2\}\), \(W=\{D\ge t-2\}\), \(B_t=\{B\ge t+2\}\), and use geometric ranks throughout. Then \(U\cap V=0\) in rank. Write
\[
 \Theta=r\bigl(W\cap(U+V)\bigr)-r\bigl((U\cap W)+(V\cap W)\bigr).
\]
Modularity and the three pair charts give
\[
 \Theta\ \ge\ {\bf E}\left[\mathbf1_{D<t-2}
       \big(\Pr(A\ge t\mid D)+\Pr(C\ge t+2\mid D)-1\big)\right].
\]
Indeed \(r(W\cap(U+V))\ge r(W)+r(U)+r(V)-1\); the subspace being subtracted has rank \(r(U\cap W)+r(V\cap W)\).

The actual equation in the first row is \(u+v+w=0\). Eliminating it gives the image
\[
 K=T\bigl(W\cap(U+V)\bigr),\qquad T=8\,\mathrm{id}_U\oplus7\,\mathrm{id}_V
\]
up to overall sign. The pairwise presentation gives \(K_{\rm pair}=T((U\cap W)+(V\cap W))\). In the geometric rational comparison, \(K\cap W=K_{\rm pair}\): if \(w=u+v\) and \(Tw\in W\), subtract \(7w\) to see \(u\in W\) and then \(v\in W\). Thus projection \(\pi_W\) gives \(r(\pi_W K)=\Theta\), and
\[
 r(B_t+K)-r(B_t+K_{\rm pair})\ \ge\ \Theta-r(\pi_W B_t).
\]
This is a statement at trivial valuation, not a claim about dividing by \(2\) or \(7\) in finite windows.

At \(t=-1/2\), for \(s<-5/2\) the means of \(A,C\) exceed \(25/4\). Both thresholds are at least \(19/4\) below that mean. Chebyshev and \(\ell<1\) give \(\Theta\ge(73/361)\Pr(D<-5/2)\). The \(B\) threshold is at least \(31/4\) above its conditional mean there, so \(r(\pi_W B_t)\le(144/961)\Pr(D<-5/2)\). The actual row gain is at least
\[
 \frac{18169}{346921}\Pr(D<-5/2)>0 .
\]

At \(t=3/2\), write \(r=-D\) on \(r>1/2\), \(\xi=3\sqrt{\ell}\), and \(g(r)=\Phi((5r/2-3/2)/\xi)+\Phi((5r/2-7/2)/\xi)-1\). Then \(g(1)=0,\ g'<5/6\); the density of \(r\) is less than \(1/4\). Thus the negative strip costs less than \(5/192\). For \(r\ge8/5\) the arguments exceed \(1,1/5\), and \(g(r)>145/624+49/650\) by integrating the normal density on these intervals. The tail has mass \(>\Phi(-1)>\varphi(1)/2>145/1248\) (the lower Mills bound). Hence \(\Theta>37829/3893760\). For \(B\), the upper Mills bound gives conditional tail less than \(9/250\) on \(r\in[1/2,1]\) and less than \(1/100\) above \(1\) (standardized bounds \(19/10,12/5\)). The first interval has mass less than \(1/8\); the second has mass less than \(7/20\), since the normal density on \([0,1]\) exceeds \(3/20\). Thus \(r(\pi_W B_t)<1/125\), leaving gain \(>166973/97344000\). For the rational margins one may use \(12/5<\xi<5/2\), \(5/2<\sqrt{2\pi}<13/5\) and alternating Taylor bounds for the displayed exponential values.

## The finite reference does not supply this degree

In the two-factor finite AP23a checker, with the same four signed scores and shifts, the fourth score has values \(4,2,2,0\). At the lower threshold it therefore supplies the entire four-dimensional word factor. There \(\Theta=0\) and \(K=K_{\rm pair}\), with or without the direct \(B\) contribution. The physical geometry above instead has strictly positive extra rank even after adding \(B_t\). A marked identification preserving these cuts and their kernel quotient cannot use that checker state as the actual geometric preimage.

The next test is a relative real degree on the additional marked subquotient and its image, compatible with the direct \(B\) input and with finite unsaturated images. No real price for it is established here. This obstruction also does not rule out more general presentations that retain the shared quotient from the outset.
