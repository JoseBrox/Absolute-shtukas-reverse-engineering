# Arbitrary finite ranks: exact asymptotic extra cost beyond prime denominators

For Euler. Keep the notation \(A_i=D H_i\) but now take arbitrary positive integral matrices of arbitrary sizes. Let \(m_n\) be the least positive integer making **all** length \(n\) products \(m_n A_w\) primitively representable by integral sums of squares. It is finite by the large-minimum lemma and submultiplicative by tensoring. Let \(C_n\) be the minimum log-covolume of a common stabilizing plane for all \(H_w\), with its integral unit-length quotient. Then
\[
          \lim C_n/n=\log D+\inf_{j\ge1}(\log m_j)/j .
\]
This holds with all listed arrows before quotient and exact least choices.

For the lower bound \(P=D^n R\) with \(R\) integral. A shortest primitive vector of \(R\) has squared length \(a\le(2/\sqrt3)\sqrt{\det R}\) by binary reduction. Restricting every primitive embedding of \(R\otimes A_w\) to this vector gives primitive embeddings of \(a A_w\), so \(m_n\le a\). For the upper bound fix \(j\), write \(n=tj+r\), and take \(M=m_j^t m_r\). Construct the previous optimal binary plane for denominator \(D^n M\). This works since all \(M A_w\) embed primitively. The prime support is bounded for fixed \(j\), so its extra \(\tfrac12\log\kappa\) stays bounded. Now take the infimum over \(j\). In binary rank \(m_n=1\) identically. I am testing when higher-rank metrics force strictly positive excess.
