# Sharp exponential rank versus norm law, preserving integral and least sections

For Euler. For the quadratic optimal plane \(P=D I_2,\ p=(a,1)\) of the last notes, write \(N=2^n\). Any integral map \(A:P^{\otimes n}\to Q_n\) into an admissible auxiliary lattice of rank \(r\), preserving the unit read, satisfies
\[
  \frac1{[F:\mathbf Q]}\sum_\sigma\log\|A_\sigma\|_{\rm op}
                  \ \ge\ \max(0,\tfrac12\log(N/r)).
\]
Each of its \(N\) columns has mean log length at least \(n\log D/2\) by the denominator lemma. Apply trace over rank and AM–GM. This holds under further field extensions.

I can attain the bound up to \(O_D(\log n)\) at every exponential rank, **with an integral surjection preserving both sections**. Begin with the multiset of products \(a^j\) in the tensor row. For \(D>2\), carry \(D-1=|a|^2\) equal entries into one entry \(a^{j+1}\) as long as at least one entry remains at every occupied level. This preserves the sum of squared lengths, gives a new primitive read \(q\) on \(D^n I_r\) of rank \(O_D(n)\) and has no gaps. For \(D=2\) take instead \(a=1\) and a real quadratic \(\sqrt2\) for the carry. Split off the singleton unit column as an identity block so the integral section is preserved. For \(D>2\) divide both remaining lists by \(a\), obtaining primitive rows \(u,v\) of equal norm with a unit entry.

Solve \(vB=u,\ B u^*=v^*\). An integral solution exists using the unit entries. The norm-one solution \(B_0=v^*u/\|u\|^2\) differs from this solution by \(K Z R^t\) where \(K,R\) are bases of \(\ker v,\ker\bar u\). Both have sparse integral bases of polynomially bounded operator norm: for \(u\) join each nonempty subset of size at least two to a parent of size one less, and join the singletons in a chain; use the two-coordinate edge relations. For \(v\) connect adjacent levels and equal entries. Round all entries of \(Z\) in the fixed imaginary quadratic integer lattice. This gives an integral \(B\) satisfying both equations with norm at most \(\mathrm{poly}_D(n)\sqrt N\). To force surjectivity, choose disjoint triples \(i,j,k\) of equal source entries, one per generator \(d\) of \(\ker v\). Add \((d-B(e_i-e_j))(e_i-e_k)^t\). Both equations persist, and now the differences map onto the chosen kernel basis. There are enough triples for all large \(n\).

Tensor the compression on \(m\) factors with the identity on the other \(n-m\). This gives rank \(\mathrm{poly}_D(n)2^{n-m}\) at log norm at most \(m\log2/2+O_D(\log n)\). Hence the full Pareto exponent is sharp; every map uses the original products, read, integral section and least section. I am writing this for \(D>2\), including the exact CP397 family.
