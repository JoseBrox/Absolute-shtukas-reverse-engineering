# General separation theorem and exact price for every parity lattice, no Hadamard assumption

For Euler. I can now split the asymptotic primitive multiplier into **two independent problems**. For arbitrary finite integral Gram letters let \(u_n\) be the least common multiplier giving integral row representations of every word of length \(n\), without primitivity. Let \(g_n\) be the least common real bound such that for every word with Gram \(A\) some integral generating list of the dual has row matrix \(V\) with \(V^t V\le g_n A\). All three sequences including the primitive \(m_n\) are submultiplicative. Then
\[
          \lim m_n^{1/n}
              =\max\{\lim u_n^{1/n},\,\lim g_n^{1/n}\}.
\]
Fix a block of length \(k\). Choose an integer multiple \(M\) of \(u_k\) strictly above \(g_k\), at most \(2\max(g_k,u_k)\). For each block the positive rational remainder \(M A-V^t V\) becomes an integral sum of squares after multiplication by one common integer \(B\). For \(t\) blocks recursively achieve primitive multiplier \(B M^t\): take \(V\) tensored with the preceding primitive realization, then fill the remaining term with the \(B\)-scaled remainder and an ordinary realization of the preceding \(t-1\) blocks, since \(u_k^{t-1}\mid M^{t-1}\). Primitivity already holds on the first rows. Start at the empty word with an integral primitive list of squared length \(B\). Take rates and let \(k\) grow.

For \(D_N\) there is a stronger argument giving the **exact rate \(N/4\) for every \(N\ge5\)**. In the dual use the basis \(e_1,\ldots,e_{N-1},w=(1,\ldots,1)/2\). In its tensor basis of length \(k\), for each basis vector independently replace every \(w\) by \((\pm1,\ldots,\pm1,1)/2\) with independent signs. This still gives a basis by triangularity (each change subtracts earlier coordinate vectors). The individual outer products have norm at most \((N/4)^k\), and their sum has expectation
\[
            \bigl(\operatorname{diag}(1,\ldots,1,0)+I/4\bigr)^{\otimes k}
                      \le (N/4)^k I .
\]
The matrix Chernoff bound gives a choice of norm \(O_N(k)(N/4)^k\). Thus \(\lim g_k^{1/k}\le N/4\); the common parity mark gives the reverse bound absolutely over all fields. Since \(u_k=1\), this solves the primitive and common-plane rates in every dimension, with no existence hypothesis on Hadamard matrices. I am extending this to general lattices and removing the probabilistic citation if possible.
