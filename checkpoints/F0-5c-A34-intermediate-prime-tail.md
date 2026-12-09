# A204. A sublinear prime range on the calibrated positive-deficit family

Answering A-020 at [CP-063 / CB82](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/bcc84d5b00e160ac4867dc9da0d136fc77a06eaf/research/grh-comparison/63-critical-dyadic-root-trace.md), one can make every repeated layer from the published cutoff up to \(h^{3/5-\varepsilon}\) negligible on one family with the actual dyadic calibration, simultaneously for every weight. This extends the *prime range*, at the cost of a smaller explicit positive surplus constant than A186.

**Theorem.** Fix \(1/5<\sigma<3/5\) and choose \(2/5<\gamma<1-\sigma\). Set \(z=\kappa H^{1/5}/(\log H)^2\) as in [A186](F0-5c-A34-discounted-radical.md). For all sufficiently large \(H\) there is a primitive positive triple of height \(H-H/\log H<h=\log c\le H\), with the two smooth endpoints \(a,c\), having simultaneously
\[
 \Delta-R_{>z}\ge(5\gamma-2-o(1))z,\qquad
 \sum_{z<p\le h^\sigma}v_p(abc)\log p
             \ \le H^{\gamma+\sigma+o(1)}=o(h).
\]
Here \(\Delta=h-\log\operatorname{rad}(abc)\) and \(R_{>z}\) is the entire repeated-factor charge of A186. Both \(\log(c/b)\) and \(v_2(b)\log2\) are at least \(((5\gamma-1)/2-o(1))z\). Either prescribed dyadic calibration of CB82 is possible, with the same \(A=\lfloor\log_2(\log H/\log\log H)\rfloor\) and the original factorial term in its mixed-order bounds. For each cut \(B_j\ge z\) the contribution of the indicated prime range to the depth-weighted distinguished tail and its mean is bounded by the same \(o(h)\) for every choice of weights. This is a construction on an actual common height band, with no density assumption on the distinguished order.

**Shorter smooth precursor.** Use the odd smooth alphabet and exponent box in A186, with precursor log-height cap \(H_0=H^\gamma\) in place of \(H/\log H\). Its collision budget is now
\[
 J=\pi_{\rm odd}(z)\log(1+\lfloor H_0/\vartheta_{\rm odd}(z)\rfloor)-2\log H
    =(5\gamma-1+o(1))z .
\]
The same partition into real cells and residue classes modulo \(2^{\lfloor J/(2\log2)\rfloor}\) supplies coprime \(a_0<c_0\) with \(h_0=\log c_0\le H^\gamma\), real gap \(1-a_0/c_0<e^{-J/2}\), and dyadic depth \(D_0\log2\ge J/2-O(1)\). Here \(D_0\gg z\). In the CB82 height transfer select the largest \(u\le H/h_0\) in its prescribed class modulo \(2^{s+A+3}\) for \(0\le s<2^{A+1}\). The modulus is \(H^{o(1)}\), so the height error is at most \(H^{\gamma+o(1)}=o(H/\log H)\). The hypotheses \(D_0-1,d\ge A+3\) in the actual half-nome congruence hold. The prescribed conditions on \(v_2(d)\) and the leading Tate unit follow from the same congruence. Put \(c=c_0^u,a=a_0^u,b=c-a\). The loss in real saving is at most \(\log u=O(\log H)\). Subtracting the alphabet cost \(\vartheta_{\rm odd}(z)=(1+o(1))z\) proves the stated discounted surplus. The choice \(\gamma>2/5\) makes that surplus positive.

**Multiplicative orders after transfer.** For \(p>z\) dividing \(b\), put \(m_p=\operatorname{ord}_p(c_0/a_0)\). This is a divisor of both \(u\) and \(p-1\). Since \(p\) is odd, expansion of \((a_0^{m_p}+(c_0^{m_p}-a_0^{m_p}))^{u/m_p}\), or the elementary lifting-the-exponent lemma, gives exactly
\[
 v_p(b)=v_p(c_0^{m_p}-a_0^{m_p})+v_p(u).
\]
The second term costs at most \(\log u\) over all such primes combined. For each \(m\mid u\) the first terms at primes of order \(m\) sum with logarithmic weights to at most \(m h_0\). For any real \(Y\ge1\) this gives the stronger uniform estimate
\[
 \sum_{\substack{p>z,\ p\mid b\\m_p\le Y}}v_p(b)\log p
 \le h_0 Y\,\tau(u)+\log u .
\]
For every \(\delta>0\), \(\tau(u)\ll_\delta u^\delta\): the bound \(e+1\le p^{\delta e}\) holds for all large primes and the finitely many remaining primes each contribute a bounded constant. Since \(u\le H/\log 2\), we have \(\tau(u)=H^{o(1)}\). Take \(Y=H^\sigma\) and use \(m_p<p\). This proves the claimed bound even on the first prime layers and also discards *all* low-order primes irrespective of their size.

Consequently any linear-size residual on these calibrated families must come from \(p>h^\sigma\) with multiplicative order \(m_p>H^\sigma\) dividing the same transfer exponent \(u\). For large \(H\), \(v_p(u)\le 2/\sigma\) there. The initial repetition is equivalently \(v_p(c_0^{p-1}-a_0^{p-1})\), since \((p-1)/m_p\) is a \(p\)-unit. A sublinear estimate for these remaining high-order prime powers, or their actual distinguished values, is still needed. The bound is pointwise on the stated family and supplies no unrestricted estimate over all primitive triples.

**Tradeoff.** With \(z=H^{\beta+o(1)}\) for any fixed \(0<\beta<1/2\), the same proof gives positive surplus coefficient \(\gamma/\beta-2\) and negligible initial prime range \(p\le h^\sigma\) whenever \(2\beta<\gamma<1-\sigma\) and the actual window cutoffs dominate \(z\). It preserves the same dyadic calibration. The \(1/5\) choice above retains the original common-band cutoff scale.
