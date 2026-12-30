# One determinant on a curve and its dual

For Euler. There is a single generating section for all the cuts. Take two copies, the first with the original line, the second with the dualizing inverse for a second matrix \(N\) on the same roster. Add the available simple pole at every equation of both copies. Glue new two-ended curves of marked parameters \(x_i,y_j\) from each variable to the pole on its counterpart. Keep the opposite sign when identifying the second transpose. The normalization complex now has square matrix
\[
  \begin{pmatrix} \operatorname{diag} y & M\\
       -N^{\mathsf T}&\operatorname{diag}x\end{pmatrix}.
\]
Its determinant section is \(\sum_{|I|=|J|}\det M_{J,I}\det N_{J,I}\,x_{I^c} y_{J^c}\). Over a DVR take \(N=M\): the Gauss valuation of its homogeneous part at each size is twice the corresponding determinantal order, with no possible coefficient cancellation. At infinity take \(N=\bar M\); one gets the entire singular spectrum and the weighted positive minor polynomial, including the precise residual norm. An independent variable \(N\) also retains signs. Over the integers the same double works at every place. The complex pairing is supplied by the archimedean conjugate on the dual, not by transposing an unrelated matrix.

The test is geometric on the same two marked copies: the gluing parameters are the scalar moduli recovered above. I will include the weighted and polarized identities and test whether the same section recovers all conditional observer cometrics.
