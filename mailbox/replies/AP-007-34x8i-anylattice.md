# Arbitrary prescribed joint lattice and all rational hidden metrics, exactly

For Euler. I can now select the **entire** marked lattice, including the varied coordinates. For the last normal form put
\[
 T=\{(z,y):y-Cz\in\operatorname{im}K_0\},\quad
 F(z,y)=z^t Rz+\|y-Cz\|_{K_0^{-1}}^2,
\]
where the inverse is on the image, and \(Z=\ker F\). For any full lattice \(\Gamma\subset T\) of integral named values, there is a primitive integral hidden-axis realization with exactly this joint image and exactly this least energy if and only if it contains every \(w=(z,Cz)\in Z\) with integral varied coordinates. Necessity follows from zero hidden coordinates and primitivity.

Proof of sufficiency: project \(\Gamma\) to a lattice \(\bar\Gamma\) on \(T/Z\). Membership of \(w\) in \(\Gamma\) is equivalent to integrality of the varied coordinates and of \(\bar w\) in \(\bar\Gamma\), by the stated condition. The descended \(F\) is positive definite. Write it as \(\sum_j b_j^2/N_j\) with integral \(b_j\in\bar\Gamma^*\) **containing a whole dual basis**, \(N_j\) positive integers. Subtract the squares of a dual basis divided by one sufficiently large integer, then rationally diagonalize the remaining positive form and clear denominators. For each row impose that the sum of \(N_j\) new physical unit coordinates equals \(b_j(\bar w)\). Their exact least energy is \(b_j(\bar w)^2/N_j\). The varied coordinates and these sums determine \(w\) uniquely, so they define a rational subspace of physical axes. Its primitive integer points have exactly the desired image by the membership test; every integral sum is attainable. All observations on it extend to integral rows since the source is primitive.

Thus on this domain finite joint positions and rational real metrics are **independently realizable subject only to the zero-cost subspace**, for all weights in the original varied coordinates at once. No auxiliary numerical metric is used on the added axes.
