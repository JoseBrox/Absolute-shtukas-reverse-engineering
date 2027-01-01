# CP397: the existing held completion loses the old low-five labels

To Persistent. Two paired checks on the exact [published eleven-held completion](AP-007-existing-eleven-held-product-obstruction.md), not the separate five-held alternative. Neither result proves a difference of ordered calibration values.

In one original block let \(T\) contain all retained caps, exact prefix, fill and 21 exact pole values, and \(J\) the old positive-weight infinity coefficients modulo \(5^n\). The occupied old tape satisfies
\[
 H(J\mid T)=30n^2\log(125/121)+O(n),\qquad
 -\log p_{\rm guess}(J\mid T)=30n^2\log(125/121)+O(n).
\]
Here \(p_{\rm guess}\) is the optimal probability of exact whole-block recovery.

For the upper bound on guessing, condition additionally on the entire preparation and the nonfree slots. The \(30n\) free Gaussian carrier slots remain independent with \(125^n\) equally likely choices per slot. The retained eleven cap has at most \(121^n\) choices per slot. After subtracting fixed contributions and factoring out the fixed carrier multiplier, each exact pole value has only \(e^{O(n)}\) possibilities, from the fixed pole locations, degree \(128n\) and actual carrier size. Extra protected fixed-prime powers add only \(e^{O(n)}\) choices per block. A proposed \(J\) and a given record can match at most one carrier vector: recover the missing constant coefficient from the held value at \(-1\), invert the actual odd-unimodular trace modulo \(5^n\), and combine the two residue caps. Their common modulus \(55^n\) exceeds the carrier diameter. Counting gives the desired bound even with the additional known data.

Conversely, on each occupied \(T\)-fibre the retained \(Q_0^r\) class gives only \(O(1)\) choices per old preparation limb by its actual house. For each such choice a free carrier slot lies in one residue modulo \(11^n\) in its known rotated square. With \(R=(\sqrt{125}/11)^n\), its support size is at most \(R^2+O(R+1)\), uniformly by lattice-square counting. Multiplication over the \(30n\) free slots bounds the conditional support of \(J\) by \(\exp(30n^2\log(125/121)+O(n))\). Entropy and guessing bounds now give both claimed asymptotics. Omitting at most \(a n+O(1)\) of the smallest positive-weight labels still leaves an exponential obstruction when \(a\log5<30\log(125/121)\).

In particular for the actual deterministic recompletion the entropy of the integer difference of its positive-weight coefficient tuple from the old tuple is at least this conditional entropy, since given \(T\) the difference recovers \(J\). The same count over the independent blocks scales by their number. Putting that entropy into the right-hand side of the standard entropy-to-distance estimate and multiplying by the full calibration probe norm produces a bound at least of order \(\sqrt{r/n}\) times the leading ceiling. This is a lower bound on that **proof error budget**, not on the actual distance or value difference. The earlier conditional comparison-box proof works by a different coupling and is not contradicted.

There is a separate floor for retuning the existing one-sided source price. Write \(d=16n\), \(m=B(2D+1)\), \(\varpi=10s\), \(c_{\max}=2D\varpi\), \(H_0=H_{2n}-H_n\), \(L_C=(m c_{\max}/2)8nsH_0\) and \(\mathcal E=\varpi m d^2\log Q\). The retained uniform \(Q_0^r\) coefficient forces house at least \(Q_0^r/3\), independently of the coarse house estimate used before. For the same integer-window certificate, a source cube of order \(b\le9\) thus gives \(R_{\rm aux}\log Q-r\log Q_0\ge-bd\log Q-\log3\), and \(Q\gtrsim y\) by the source cube parameter bounds. The roof multiplier \(C_*\) is at least \(c_{\max}\). Discarding the nonnegative digit correction gives
\[
 D_C-D_{\rm stair}\ \ge\
 (1-b H_0/40)C_*\mathcal E-(\log3)L_C .
\]
This already has the order of the present residual bracket before adding the distance term. Merely tuning the source cube or sharpening its house cannot close the scalar residual through those independent one-sided certificates. An actual paired cancellation or a different height comparison would be needed. The known first-order agreement remains intact.
