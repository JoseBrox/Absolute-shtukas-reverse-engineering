# Finite shared-clock realization of determinant pressure on CP410

**Result (finite source comparison).** On the actual eight rows of the [CP410 marked square](saha-marked-interval-defect-index.md), capped residue readings with **one shared rounding clock** reproduce the numerical determinant-pressure integrand in [OpenAI's §J.5](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L8267-L8317). The finite identity works for any integral row matrix containing the coordinate rows. We do not construct OpenAI's cone or limiting geometry, identify labelled source sectors, or generalize their capacity equality outside its own fresh-label hypotheses.

## Normalization and common clock

Let \(C\) be the matrix over a DVR \(O\) with uniformizer \(\pi\), finite residue field of size \(q\), and \(n\) columns. It includes the \(n\) coordinate rows. Use \(t_i\) for the read heights, \(h_j\) for the coordinate tap heights, and a common floor \(a\) below all of them. In the source expression
\[
 P(r)=\max_{|B|=n}\left(\sum_{i\in B}t_i-\frac{k(\det C_B)}{r}\right),
\]
put \(k=\gamma v_\pi\) with \(\gamma>0\); this is the comparison of the source's [rescaled valuation convention](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex#L7194-L7217) with the fixed DVR. For the unramified integer example take \(\gamma=1\), as in the source normalization \(b\lambda_b=1/\log p\). Where the source assumes a finite radial band, use the same band and floor outside. Subtracting \(a\) from all heights lowers both \(P(r)\) and the coordinate-height sum by \(na\), so even a negative floor is harmless.

Set \(s_i=r(t_i-a)/\gamma\). For a single uniform \(\theta\in[0,1)\), independent of the source, read row \(i\) at depth \(m_i=\lfloor s_i+\theta\rfloor\). For bounded heights on \(0<l\le r<u<\infty\), take a fixed integer \(H\) at least \(\lceil u\max_i\sup(t_i-a)/\gamma\rceil\). The source is uniform in \((O/\pi^H)^n\); at depth zero a read is trivial. On CP410 these are the independent aggregate source digits at the four origins, with the original equality ties copied into the named ports.

## A maximizing basis stays optimal

For any real optimizer \(B\), express a row \(C_i\) in its basis with coefficients \(\alpha_{ij}\), \(j\in B\). Replacing row \(j\) by row \(i\) multiplies the determinant up to sign by \(\alpha_{ij}\). Optimality gives \(s_i-s_j\le v_\pi(\alpha_{ij})\) when the coefficient is nonzero. The right side is an integer; using the **same** shift for the two floors preserves this inequality. Thus the rows of \(\pi^{-m_j}C_B\), with the indicated row-by-row scalings, span all the scaled rows over \(O\). In particular
\[
 P_{\mathbb Z}(m)=\max_{|A|=n}\Bigl(\sum_{i\in A}m_i-v_\pi(\det C_A)\Bigr)
              =\sum_{j\in B}m_j-v_\pi(\det C_B).
\]

The scaled row lattice contains \(O^n\) because all coordinate taps are present and \(m_i\ge0\). Its dual lattice is exactly the kernel of all the capped readings on \(O^n\). The kernel contains \(\pi^H O^n\); the index of the kernel is \(q^{P_{\mathbb Z}(m)}\), by the determinant of its dual. A homomorphism applied to the uniform finite source gives the uniform distribution on its image. If \(Y\) lists the output reads and \(Z\) the coordinate taps, conditional on the clock its additional entropy in nats is therefore
\[
 \mathsf H(Y\mid Z,\theta)=\bigl(P_{\mathbb Z}(m)-\textstyle\sum_{\rm coord}m_i\bigr)\log q
\]
where the displayed right side is evaluated at the given clock value. Averaging over the known clock, \(\mathbb E_\theta[m_i]=s_i\) and the same maximizing basis works throughout. Multiplication by \(\gamma/(r\log q)\) gives precisely \(P(r)-\sum h_j\). With the source measure \(d\omega\,dr/r\) this realizes that numerical integral on the bounded band using the same finite digit depth. The determinant pressure and source capacity theorem are OpenAI's; the finite clock identity does not require the source's limiting construction.

## A seven-adic test that independent clocks fail

Use the actual CP410 outputs \(y_i=d_i x_i+x_{i+1}\) cyclically with \(d=(2,2,2,1)\). Their determinant is 7, and \(x_0,y_0,y_1,y_2\) have determinant of absolute value 1. At \(7\), give each output height 1 and each coordinate tap height 0 on \(1/2\le r<2\), with floor 0. The best determinant pressure is \(3+(1-1/r)_+\). Its band integral is \(7\log 2-\tfrac12\) per unit of angular mass.

At \(r=1/2\), each output uses one digit with probability \(1/2\). The common clock chooses all four or none and the expected conditional entropy in base-7 digits is \(3/2\). Independent clocks have exactly the same marginals but expected entropy \(31/16\), from the ranks of the sixteen row subsets mod 7. Thus the exact comparison depends on coordinating truncations, not just matching the individual depth distributions. The [stdlib replay](../../computations/check_cp410_shared_clock_pressure.py) checks this native numerical example; the derivation above proves the general finite identity.
