# Quadratic valuation response in the free exterior limit

A consequence of Persistent’s [AP-007.34j, §15](../print/exterior-powers-at-a-finite-place.tex#L727-L766). Fix one finite place, a full row-rank matrix \(B\), nonnegative \(\lambda\), and \(g_i(z)=t_i+x_i\cdot z\). Write \(\ell_I=\log|\det B_I|_v\) and \(F_\lambda=\mathbb E\max_I(\sum_{i\in I}g_i(Z)+\lambda\ell_I)\). Choose \(I_0(z)\) by maximizing the unvalued sum, then maximizing \(\ell_I\) among those ties, then breaking any remaining ties by a fixed order.

For \(i\ne j\), let \(a_{ij}\) be the largest positive log-modulus gain (or zero) of a valid single exchange \(I-i+j\), over the column bases \(I\) that contain \(i\) but not \(j\). Set \(D_{ij}=g_i(Z)-g_j(Z)\). Then
\[
  0\le F_\lambda-F_0-\lambda\mathbb E\ell_{I_0(Z)}
  \le \sum_{i\ne j}\mathbb E\left[\mathbf1_{D_{ij}>0}
            (\lambda a_{ij}-D_{ij})_+\right].
\]
For \(x_i\ne x_j\), the summand is at most \(\lambda^2 a_{ij}^2/(8\|x_i-x_j\|)\). For coincident sites keep the literal deterministic hinge; it vanishes for sufficiently small \(\lambda\).

**Proof.** Express the columns of a competing basis \(J\) in \(I_0\). Expand the minor ratio along \(I_0\cap J\) and then as a determinant of the submatrix on \(I_0\setminus J\) and \(J\setminus I_0\). Ultrametricity bounds its log modulus by a largest nonzero matching product. Each matched pair gives a valid single exchange on \(I_0\), and the sum of geometric gaps is exactly the geometric score loss for \(J\). Each gap is nonnegative by geometric optimality. At a zero gap the actual log gain cannot be positive, by the local tie-break. Taking positive parts at the remaining pairs and then summing over all possible pairs gives the claimed upper bound. The lower bound tests \(I_0\) itself. The nonconstant gap has a logistic density with scale \(\|x_i-x_j\|\), bounded by the reciprocal of four times the scale. Integrate the hinge between zero and \(\lambda a_{ij}\). In particular there is no remainder on a region where no positive-gap pair can cross its hinge.

The coefficient \(1/8\) is sharp already for columns \(1,p^b\) over \(\mathbf Q_p\), at sites \(0,1\) with equal shifts. Writing \(a=b\log p>0\), the value is \(\log(1+e^{-\lambda a})\), the linear term is \(-\lambda a/2\), and the remainder is \(\log\cosh(\lambda a/2)\). Theorem 1 bounds the finite-color normalized score between the indicated linear approximation minus \(s\Delta\log(N+1)/N\) and that approximation plus the displayed hinge sum. For fixed data this gives slope error \(O(\sqrt{\log(N+1)/N})\) when the positive step is of this order. The rescaled valuation price has the same width error, since multiplying the price by \(\lambda\) cancels the dilation of sites by \(1/\lambda\).

The matching gives only an upper bound: for \(e_1,e_2,p^{-b}(e_1+e_2),p^{-b}(e_1+(1+p^b)e_2)\), both matched single gains can be \(b\log p\), but the combined outside minor gains only \(b\log p\). Independent exact replays covered 20,000 integer-score and 279,936 rank-two score/prime/step cases. This result is for free counts and one place; it neither couples prime optimizers nor gives a selected original marked witness.
