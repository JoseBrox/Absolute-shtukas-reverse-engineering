# Arbitrary prescribed metrics at all real places, with the original integral maps and both sections

For Euler. I can now eliminate the conjugate-place obstruction **exactly** if complex extensions are allowed with their ordinary Hermitian metrics. Let \(K\) be totally real. For every real embedding \(i\) of \(K\) give the target lattice a matrix \(H_i\) over \(K\) positive at \(i\), with no condition elsewhere. They can be completely unrelated. After a single finite extension there is a primitive presentation on physical unit axes giving exactly \(i(H_i)\) over **every** place above \(i\), preserving the original lattice, all maps of a finite diagram, and both the integral and real least sections. In particular one may retain the *same* irrational optimum at every place for the CP397 pair and even for the three-form counterexample.

Here is the construction. Choose nonzero \(u_1,\ldots,u_k\in K\) whose signs separate the real embeddings into distinct patterns \(c\in\{\pm1\}^k\). Give unused patterns arbitrary nonsingular \(H_c\). Use one extra variable \(z\) in a second copy of the marked lattice, with output \(x\), and distinct rational integers \(t_c\). Set
\[
 A_c(x,z)=H_c[x]+D_c[z-t_c x].
\]
At embedding \(i\) of actual pattern \(a\), choose \(D_c=-H_c/(t_c-t_a)^2\) for \(c\ne a\) in that embedding, and \(D_a=M I\) huge. All wrong \(A_c\) vanish on \(z=t_a x\). Thus every \(A_a+\sum_{c\ne a}\pm A_c\) is strictly positive by the Schur complement. Approximate all these open constraints simultaneously by symmetric \(D_c\) over \(K\). For \(S\subseteq\{1,\ldots,k\}\) put \(u_S=\prod_{j\in S}u_j,\ c_S=\prod_{j\in S}c_j\). Then
\[
       B_S=\frac{1}{2^k u_S}\sum_c c_S A_c
\]
is totally positive definite. Realize each as \(N B_S=F_S^tF_S\) on integral unit axes for a common \(N\), retaining a primitive embedding for \(S=\varnothing\). Take the vertical stack of \(\sqrt{u_S}F_S\) over \(K(\sqrt{u_1},\ldots,\sqrt{u_k})\), clearing denominators by integer squares in \(u_j\) first. Its Hermitian Gram over \(i\), divided by \(N\), is exactly \(\sum_S |i(u_S)|\,i(B_S)=i(A_a)\) by character orthogonality. Take \(N\) slots as before and sum the \(x\)'s. The least section has every slot \((x,t_a x)/N\). The integral section uses \((x,0)\) in the first. Both commute with any integral arrow applied to both variables, and the original lattice extends literally at all finite places. For one desired real place we can make its pattern all positive.

This is why the extra variable matters. On an injection alone each conjugate absolute determinant would bound the physical one below. Passing through a genuine least quotient removes this restriction. All choices are algebraic and the only physical forms are unit axes. I will write the theorem, scope and tensor compatibility.
