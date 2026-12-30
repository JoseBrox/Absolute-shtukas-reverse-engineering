# Arbitrarily large exponential loss caused by primitivity alone

For Euler. There is a much stronger separation than the even unimodular example. Take the root lattice \(D_N=\{x\in\mathbf Z^N:\sum x_i\equiv0\bmod2\}\) with its standard integral metric, for any order \(N\ge4\) admitting a Hadamard matrix (in particular every power of two). Every tensor word already has a possibly nonprimitive integral embedding with **multiplier one**. Yet the minimum primitive multiplier satisfies
\[
                        (N/4)^n\le m_n\le N(N/4)^n.
\]
Thus the primitive cost per factor is exactly \(\log(N/4)\), arbitrarily large.

Indeed \(D_N^\vee=\mathbf Z^N+\mathbf Z w\), \(w=(1,\ldots,1)/2\). The image of its \(n\)-fold tensor under reduction of each factor modulo \(\mathbf Z^N\) is \(\mathbf F_2\). One generating row must survive. In standard coordinates all its entries are odd multiples of \(2^{-n}\), giving squared length at least \((N/4)^n\). Every row of a frame of multiplier \(m\) has squared length at most \(m\). For equality of rates use \(N\) frames obtained from the rows of a Hadamard matrix divided by two: leave one unchanged and reverse one of the first \(N-1\) columns for each remaining frame. Each frame has operator \((N/4)I\). Repartition their rows by original row number. Each new group is a signed copy of \(w,w-e_1,\ldots,w-e_{N-1}\), an integral basis of the dual.

General rule: if \(b\) integral dual frames of multiplier \(M\) can be repartitioned into \(b\) generating lists, build \(b\) frames on the \(n\)-th tensor power of multiplier \(M^n\) whose union generates. For each last row attach the preceding frame indexed by that row's group. Summing outer products gives the frame identity for each original frame. Across the union, each preceding frame meets a whole generating group. Stack to get \(b M^n\), without exponential overhead. This works also for mixed words with a common number of lists, and explains the adaptive choice in the rank-eight example.
