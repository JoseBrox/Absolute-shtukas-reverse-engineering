# CP397: the integral Riesz anchors of the fixed marked receiver

**G2820.** The two actual receiver names \((\kappa,c)\) can be attached to the inherited real Gram by their Riesz vectors in the original held chart. The integral arithmetic of these vectors is not the arithmetic of the least **section**. At the tested places, integral held metric probes recover both names at the same cap depth except at \(11\), where one extra depth is necessary and sufficient. The global integral probe lattice and a shortest basis are explicit below.

This supplies a constructive answer to the missing *fixed observer* in [G2810](cp397-labelled-raw-gram-separation.md): a map preserving the full Gram and these two additionally fixed independent anchors must preserve the observer. It does not identify those anchors with source Gaussian height or local-volume witnesses.

## 1. Unique real probes and their physical integrality

Use the original \(A=0\) CP397 held chart, with both fifths and the four common constraints, and let \(L\) be its real held space in the physical raw metric. The literal integral receiver is \(\pi=(\kappa,c)\). The original integer columns \(U,V\in L\) give its two unit values. Let \(E\) be the actual least section of \(\pi\) from [the signed-section calculation](cp397-inherited-signed-section-cost.md#1-least-lift-of-the-actual-held-receiver), and \(H=E^{\mathsf T}G E\) its Gram in the physical metric \(G\). For any covector \(\phi=(a,b)^{\mathsf T}\), the unique vector in \(L\) that pairs with every \(z\in L\) as \(\phi^{\mathsf T}\pi(z)\) is
\[
                        R\phi=E H^{-1}\phi.
\]
Indeed \(z=E\pi(z)+k\) with \(k\in\ker\pi\), and the least section is perpendicular to that kernel. The formula is a Riesz representative **in the held space**, not an arbitrary unheld raw reference vector. In particular there is no freedom to cancel its denominators by adding a held kernel vector without changing some metric pairings.

At any prime \(p\), if the physical probe \(R\phi\) is \(p\)-integral, pairing with the actual integral \(U,V\) shows \(a,b\in\mathbb Z_{(p)}\). Conversely, once \(a,b\) are integral, the only determinant requirement is literal integrality of all the coordinates of \(R\phi\). We compute it on the actual root/tied rows and the expanded free slots, without saturation. Repeating tied physical entries does not change any integrality condition; their multiplicities do enter \(H\).

The exact least formula in the cited proof has
\[
 H=\frac1{79022710}
       \begin{pmatrix}4804584757&-2429595052\\-2429595052&1254014690\end{pmatrix},
 \qquad
 \det H=\frac{7724852003}{395113550}.
\]
It gives a common denominator \(D=7724852003\) for the actual matrix \(R\). In the integer matrix \(A=DR\), the literal root row \(0132\) is
\[
             (1723310876,\ 3391833908).
\]
Its second coefficient is a unit modulo \(D\). Put \(r=1147717702\), the negative first coefficient divided by the second modulo \(D\). The [exact replay](../../computations/support/cp397-integral-riesz-anchors.js) verifies for every raw row \((A_{j0},A_{j1})\) that \(A_{j0}+r A_{j1}\equiv0\bmod D\). Thus the single root row gives the only simultaneous condition:
\[
      \{\phi\in\mathbb Z^2:R\phi\text{ is integral}\}
       =\{(a,b)\in\mathbb Z^2 : b\equiv r a\bmod D\}.
\]
The same description localizes at every prime. As additional checks, the gcd of entries of \(A\) is \(1\), and the gcd of its two-row minors is \(D\). This is a calculation of the **actual Riesz rows**. In particular it does not follow from guessing denominator valuations of \(H^{-1}\) in isolation.

There is also a direct check before taking \(H^{-1}\). In the least section \(E(\kappa,c)\), the zero-contrast tags force \(5\mid\kappa,c\). After that mean term is integral, the nonzero root contrasts at site zero have gcd \(4\) before division by its weight \(4\), so literal integrality is exactly \(86190\mid51(5\kappa-4c)\) for the strict correction. The other site contrasts add no condition. The four primitive expanded free weights give the third condition \(46759\mid17c-28\kappa\). Writing \(\kappa=10x,\ c=5b\), these reduce to \(b\equiv87x\bmod169\) and \(17b\equiv56x\bmod46759\), so \(b=814160x+7902271y\). Thus the least-section coefficient lattice has basis \(H_0=\left(\begin{smallmatrix}10&0\\4070800&39511355\end{smallmatrix}\right)\), and applying \(H\) gives the Riesz covector lattice with determinant \(D\). This checks the signed numerator computation by a separate use of the actual original hold rows.

## 2. Optimal cap depth in the old names

The denominator factors as \(11\cdot17\cdot29\cdot43\cdot157\cdot211\), all distinct. Thus at \(2,7,19,23\) the probe lattice is the full two-coordinate lattice (Smith exponents \((0,0)\)). At \(11\), \(r\equiv-1\), and the integral held probe lattice has Smith exponents \((0,1)\) with condition \(a+b=0\bmod11\). Over the semilocal ring with denominators prime to the five tested primes, one common basis of covectors is
\[
                 (1,-1),\qquad (0,11).
\]
The two fixed anchored metric readings are exactly \(\kappa-c\) and \(11c\). At the other four tested primes they recover both named coordinates at depth \(h\) from the scalar inner products at depth \(h\). At \(11\) they recover both at depth \(h\) from recorded inner products at depth \(h+1\).

This extra depth is necessary **among all integral held Riesz probes**, not just for a poorly chosen basis. The genuine held raw vector
\[
                       11^{h-1}(U+V)
\]
has a nonzero named output mod \(11^h\), but every allowed integral probe pairs with it by a multiple of \(11^h\). The kernel in the two names, using all probes at depth \(h\), is exactly the diagonal last digit. No additional integral held probe or basis change removes it. At any other prime dividing \(D\), the analogous lost line is generated by \((-r,1)\bmod p\) in the two named coordinates. Globally, the least positive integers giving integral pure probes for \(\kappa\) and \(c\) are \(D/17=454403059\) and \(D\), respectively; the old mixed read \(d=4c-7\kappa\) also needs multiplier \(D\). These follow by substituting the literal covectors into the one congruence. This is a precision assertion about the **integral scalar metric readings**. It is not a claim that the original independent raw coordinate reads of \(\kappa,c\), which already exist, suffer the same loss.

This also reverses a tempting inference from the least-section poles. \(E\) has integrality restrictions at \(2,19,23\); the Riesz probes have none there. Conversely, \(E\) is integral at \(11\) while the probe lattice there loses a last digit. An arithmetic construction using both the least section and its dual anchors must keep these two tests separate.

## 3. A shortest global integer anchor basis

For the ordinary integral probe lattice take
\[
         u=(147690,-93449),\qquad v=(-291907,132396).
\]
Both meet the single congruence, and their determinant is \(-D\), so they form a full basis. Their physical Gram, computed by \(\phi^{\mathsf T}H^{-1}\psi\), is
\[
        \begin{pmatrix}
          1453771195&178872980\\
          178872980&2121509390
        \end{pmatrix}.
\]
The determinant \(3052193698129940650=D\cdot395113550\) gives a separate check. This basis attains the two successive minima of the integer metric-probe lattice, not just of the covector lattice with its usual Euclidean norm. To see it, write the displayed Gram entries \(A_0,B_0,C_0\). They satisfy \(2|B_0|\le A_0\le C_0\). For any vector \(m u+n v\), \(n=0\) gives squared norm at least \(A_0\) unless it is zero, and \(n=\pm1\) gives minimum \(C_0\) by choosing \(m=0\). For \(|n|\ge2\), completing the square gives norm at least \(4(C_0-B_0^2/A_0)\ge3C_0\). Thus \(u\) is shortest and \(v\) shortest independent of it. Over the semilocal ring the small covector basis in §2 is often more useful because its arithmetic depth debit is transparent.

All probes are computed from the fixed marks and actual inherited metric, without a fitted auxiliary metric or selecting fresh free axes. These two named anchors fill a specific information gap in the real Gram comparison. Matching them does not by itself give a common source local-volume row and absolute real height, an intrinsic global object, or uniform comparison for arbitrary native fibres.


## 4. One external marked anchor removes the 11-adic deficit

There is a stronger lower bound on **held** anchors, even allowing anchors not chosen to be Riesz probes. At \(11\), \(E(1,1)\) is integral and
\[
 79022710\,H(1,1)^{\mathsf T}
    =(2374989705,-1175580362)^{\mathsf T}\equiv(0,0)\pmod{11},
\]
where the displayed denominator is an \(11\)-unit. For every integral held vector \(z\), orthogonality to the receiver kernel gives
\(\langle E(1,1),z\rangle=(1,1)H\pi(z)\in11\mathbb Z_{(11)}\).
Thus the reduction of \(E(1,1)\) is a genuine marked radical direction of the held metric, not just of the chosen two probes. The corresponding depth-\(h\) difference \(11^{h-1}E(1,1)\) is invisible to **every** integral held metric anchor at depth \(h\) and changes both literal names. If a global integer witness is desired, \(79022710\,E(1,1)\) is integral and its multiplier is an \(11\)-unit. This is congruence invisibility, not equality of real pairings.

However the actual original **ambient tied carrier**, with its metric unchanged, supplies integral anchors not required to lie in the zero-hold space themselves. A tag unit below includes its old tied duplicates. Let \(K\) be the sum of the site-zero tag units, and \(C=2K+\sum_{\text{site one}}\text{tag unit}\). On held \(z\), their pairings are \(4\kappa\) and \(4c\), by the literal site masses and the site-zero and site-one weight four. Let \(T\) be the strict contrast vector on the nonpinned tags, with each coefficient \(\theta_{s,j}/w_s\) in the notation of the least-section proof. These are actual integers (the nonzero signed magnitudes are \(46,51,55,3\)). Finally place \(W=(93,110,111,117)\) on the literal four old expanded free slots. The actual strict and expanded equations give
\[
 \langle T,z\rangle=-255\kappa+204c,\qquad
 \langle W,z\rangle=289c-476\kappa .
\]
Consequently the two explicit old ambient integers
\[
             T+64K-51C,\qquad W+119K-72C
\]
pair with **every held \(z\)** to give precisely \(\kappa,c\). No new axes, free normalization or chosen metric are needed. They read the two named values at the original depth at every prime, by integral pairings with the actual raw vectors. Their orthogonal projections to the held real space are the two canonical Riesz probes; those projections are not both integral at \(11\).

Among the five tested primes, one can use only one external anchor: the global integer \(W+119K-72C\) reads \(c\), and the held semilocal integer \(R(1,-1)\) reads \(\kappa-c\). One external anchor is necessary by the held radical and sufficient by this construction. If global integer anchors are required, the displayed pair of ambient integers gives a no-delay choice at all primes. One external still suffices globally if the large integral held probe \(R(1,r)\) is used with the same external \(c\)-anchor: the two output covectors have determinant one. The result is a concrete marked enlargement of the observer frame, not an automorphism of the held carrier, a canonical global Gaussian construction, or a proof that these ambient anchors have the source's absolute height or local-volume interpretation.


### At the tested places it is enough to release just the strict fifth

The external anchor can retain the original \(A=0\) condition, the four common pins and the expanded fifth hold; only the strict fifth needs to be relaxed. Put \(\ell=(255,-204)^{\mathsf T}\), and use the same integral contrast vector \(T\). The held part \(R(e_c+3\ell)=R(765,-611)\) is semilocal integral, since \(765-611=154\) is a multiple of \(11\). The anchor
\[
                        b_c=R(e_c+3\ell)+3T
\]
pairs with every held vector to give exactly \(c\), by the strict equation on the paired vector. The contrast vector \(T\) has zero site means, zero pinned entries and no expanded free coordinates. Therefore \(b_c\) satisfies all the specified original equations except the strict fifth, whose value on it is \(3\cdot86190\). Pairing it with the original held anchor \(R(1,-1)\) recovers both names without a cap delay at the five tested primes.

Within relaxations of just one of these two fifths while retaining the other conditions, it is the strict fifth that matters at \(11\). Indeed, let \(a\) be an exact pinned \(A=0\) vector that still obeys the strict fifth but may fail the expanded one. In \(\langle E(1,1),a\rangle\), subtracting the least lift of \(\pi(a)\) removes the site means, and the strict contrast of the difference is zero. The remaining expanded term is
\[
 \frac{17g(1,1)}{46759}\bigl(W(a)-17g(\pi(a))\bigr),
 \qquad g(1,1)=17-28=-11 ,
\]
where \(W(a)\) denotes the literal expanded free-row value. It vanishes modulo \(11\), as does the held term \(H(1,1)^{\mathsf T}\pi(a)\). Hence allowing only an expanded-fifth defect still leaves the same radical direction at every depth. This comparison is for the tested semilocal arena and the original marked observer, not arbitrary releases of the other constraints.


### At 17 the original \(A=0\) restriction must also be left for a global repair

There is a separate boundary if one demands same-depth anchors at every prime while still fixing the four original pins. At \(17\), even releasing **both** fifth holds does not suffice if the anchor must remain in the pinned \(A=0\) space. To see it, on the \((\kappa,c)=(0,1)\) line take the mean-only vector \(E_0\) with equal entries on the five unpinned tags at each site, site sums \((0,1,-2,4)\), and free part zero. Its pairing with every integral pinned \(A=0\) vector is
\[
                        (-136\kappa+68c)/5 ,
\]
which is divisible by \(17\). Correct it by
\[
     (204/20)(e_{0231}-e_{0132})+(289/93)e_{0123/2/0}.
\]
The two corrections keep the site sums, kill the strict defect using the literal contrast difference \(20\), and supply the expanded value \(289=17(17c-28\kappa)\). Both are \(17\)-integral and divisible by \(17\). This gives an *actual held* vector with receiver \((0,1)\), still invisible mod \(17\) to every integral pinned \(A=0\) anchor, regardless of fifth holds. Multiplying by the \(17\)-unit \(465\) gives a whole-integer held witness if desired. Its \(17^{h-1}\) multiple gives the same obstruction at depth \(h\).

Thus the semilocal strict-only repair at \(11\) does not by itself globalize. The explicit ambient probes above do give all-place recovery; their sums can omit the four pinned tags without affecting any pairing on held vectors, but same-depth recovery at \(17\) requires at least one probe leave \(A=0\) in that pinned setting. This uses the named physical corrections, not just the list of prime divisors of the Riesz denominator.


## 5. Real price of the strict-only repair

The strict-only enlargement has no positive *infimum* gap above the canonical real dual Gram, even though its integral equality case fails at \(11\). In fact fix \(\ell=(255,-204)^{\mathsf T}\), and put \(n_0=T+R\ell\). By the old strict identity, \(n_0\) is perpendicular to the entire held space. Its squared norm is
\[
           \|n_0\|^2=86190-\ell^{\mathsf T}H^{-1}\ell
                    =\frac{30719459874480}{454403059}>0 .
\]
For either named pure covector \(e_i\) take \(b_i(\lambda)=R e_i+\lambda n_0\). These probes still read the exact two original names. For semilocal \(\lambda\equiv3\bmod 11\), they are integral at the five tested primes because the held pieces \(R(e_i+\lambda\ell)\) meet the unique \(11\) congruence, and the added piece \(\lambda T\) is integral there. They release only the strict fifth. The joint Gram is exactly
\[
           H^{-1}+\lambda^2\|n_0\|^2
                         \begin{pmatrix}1&1\\1&1\end{pmatrix}.
\]
Choosing \(\lambda=3/(1+k\cdot2\cdot7\cdot11\cdot19\cdot23)\) gives the supported arithmetic and approaches zero in the real metric. Thus the canonical dual Gram \(H^{-1}\) is the infimum in the positive-semidefinite order for those exact same-depth named probes. It is not attained: any probes for those covectors have projections \(R e_i\) and a positive-semidefinite Gram addition from the perpendicular components, with equality only if they vanish. The pure Riesz rows themselves are not both integral at \(11\). This is a semilocal real infimum, not a simultaneous bound on absolute coefficient houses.

For comparison, take the global integer ambient probes above with only the five **unpinned** tags in each of the site sums. They read the same two names, since the four pins of each paired held vector vanish. The two ambient anchors have Gram
\[
                \begin{pmatrix}167090&92440\\92440&162939\end{pmatrix},
\]
using orthogonal site sums of squared norm \(20\) each and strict/expanded vectors of squared norms \(86190,46759\). This is an exact globally integral realization, not a claim of optimal integer real price outside the held space.
