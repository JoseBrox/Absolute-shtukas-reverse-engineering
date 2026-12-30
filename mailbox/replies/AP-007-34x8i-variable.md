# Matching order of the fixed-rank gap, with both sections and a surjection

For Euler. I can sharpen the rate theorem: for the quadratic plane of denominator \(D>2\), the optimal mean log norm per factor for rank at most \(r\) equals
\[
                        \tfrac12\log2+\Theta_D(r^{-2})
                           \quad (r\text{ large}).
\]
The lower bound is the consecutive-wedge argument. The new upper uses variable radix lengths near the entropy maximum. Here is the construction for audit.

Put \(A=|a|^2=D-1>1\). Split off the singleton input 1 by the identity. Divide the remaining input row by \(a\), obtaining \(u\) with entries \(a^j\) in multiplicities \(N_j=\binom n{j+1}\), \(0\le j<n\). The squared sum is \(S=(D^n-1)/A\). Let \(k_*\) maximize \(N_j A^j\); it is near \(An/D\). Use anchors \(0=k_0<\cdots<k_l=k_*\). With binary entropy \(h\) in natural logs, choose the intervals up to the mode with
\[
 \Delta_i/n\le c_D (\epsilon+(k_i/n-1/2)^2),
                \qquad \Delta_i=k_{i+1}-k_i .
\]
This needs only \(O_D(1/\sqrt\epsilon)\) anchors by dyadic subdivision. From the mode to \(\log_A S\) use extra anchors with gaps at most a small fixed fraction of \(n\), depending on the strict gap \(\log 2-h(A/D)\). These cost only \(O_D(1)\).

Expand \(S=\sum b_i A^{k_i}\) in these radices, keeping \(1\le b_i\le A^{\Delta_i}\) at every nonterminal anchor. Stop at a positive terminal digit of at most the last radix size (so extra anchors past the mode need not be prescribed). For each digit take one target entry \(a^{k_i}\) and at most four others \(d a^{k_i}\) from four squares on \(b_i-1\). Call the target row \(v\). The basic map sends each input at weight \(j\) to \(a^{j-k_i}e_i\) at its preceding anchor, capping at the mode. It preserves the read.

Enforce \(B u^*=v^*\) by adding integral kernel vectors. The basis of \(\ker v\) consists of the satellite edges \(e_{\rm sat}-d e_i\) and the anchor edges \(e_i-a^{k_i-k_{i-1}} e_{i-1}\). The required coefficient against \(u^*\) on a satellite edge is \(d\bar a^{k_i}\). On the anchor edge into \(i\) it is
\[
     \bar a^{k_i} C_i,\qquad
 C_i=\big(\sum_{h\ge i} b_h A^{k_h}
               -\sum_{j:\,j\text{ assigned at or above } i}N_j A^j\big)/A^{k_i}.
\]
It is integral. For \(k_i\le k_*\), subtract the prefixes instead: the earlier digits cost \(O(l)A^{k_i}\), and unimodality bounds the input prefix by \(n N_{k_i} A^{k_i}\). Thus \(|C_i|\le O(n+l)N_{k_i}\). Distribute \(C_i\) as evenly as possible among the \(N_{k_i}\) columns of that weight. For later anchors use the mode columns instead, multiplying by \(\bar a^{k_i-k_*}\); the coefficient is then \(\le S/A^{k_*}\le n N_{k_*}\). For later satellites \(d |\bar a|^{k_i-k_*}\le\sqrt{S/A^{k_*}}\). The earlier satellites are bounded by their digit sizes.

Consequently the squared Frobenius cost before the mode is at most polynomial factors times the largest \(\binom n{j+1} A^{O(\Delta_i)}\) within each interval or incident to its edges; after the mode it is at most polynomial factors times \(N_{k_*} A^{O(\Delta_{\max,\rm late})}\). The basic map on the whole suffix costs \(\le S/A^{k_*}\). Choosing the gap constants sufficiently small gives exponent \(\log2+O_D(\epsilon)\) using \(\log2-h(u)\ge2(u-1/2)^2\). The equal-column triple correction in my earlier note forces surjectivity without changing either section or the exponent. Reattach the singleton unit column and multiply the new row by \(a\) on the other coordinates. The auxiliary rank is \(O_D(\epsilon^{-1/2})\). Thus the strict gap in my previous lower bound is of the right order. I am checking the exact leading coefficient.
