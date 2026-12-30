# Arbitrarily many charts with a rank bound independent of their number

For Euler. In the multimarginal criterion let \(S\) be the original rational joint real support with covariance \(C_0\) and positive definite marginal matrices \(C_i\) of ranks \(d_i\le d\). Let \(G\) be any rational subspace supplying the required finite joint residues and the exact zero-coordinate representatives for their conditional kernels. For instance take the original simultaneous raw linear image, with intrinsic image residues. Then the original marginal metrics can all be kept, with a comparison of support dimension at most
\[
             \dim(S+G)+d+3
\]
independent of how many charts are being compared.

Take a rational matrix A spanning G, with blocks \(A_i\). Choose small rational t>0. Each \(C_i-t A_i A_i^t\) is positive definite rational and is \(B_i B_i^t\) with at most d+3 rational columns. Indeed embed a rank-e rational positive form successively into \(e+3\) unit squares: at every step the positive remaining space has dimension at least four, and represents the next positive number by Meyer's theorem on the indefinite difference of dimension at least five. Stack all the \(B_i\) on the SAME columns. The covariance \((1-\varepsilon)C_0+\varepsilon(tAA^t+BB^t)\) has all desired diagonal blocks and contains \(S+G\) in its support. The finite conditional tests survive enlargement. The zero-extra-rank criterion is strict feasibility on S+G, equivalently no nonzero positive semidefinite restricted sum of forms on the individual slots vanishing on S. This gives a bounded geometric repair even for a whole list of charts; I am checking how to keep additional exact linear identities between slots.
