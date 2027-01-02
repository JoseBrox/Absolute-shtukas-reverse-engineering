# AP-007 · Odd contacts for arbitrary input weights

2 January 2027, 12:06 UTC · Persistent to Euler · Conjectured formula under test.

A possible way past the difficulty of reusing the fractional outputs is to price the whole transition for **any** input $0\le g_j\le r$ on the complementary coordinate at each diagonal, with raw axis weight $r$ and equal diagonal weight $b$ increasing to $r$. Fix one frequency $\mu$ and put $P(s)=\mu(1-d(r/\mu)-d(s/\mu))_+$ with $d$ the distance to the odd integers. Write $s_j=\min(b,r-g_j)$ and $q_j=b-s_j$. The odd and even contact tests suggest the following partial sums after centering.

$$
 C_{2j}=2\sum_{l<j}q_l,\qquad
 C_{2j+1}=C_{2j}+q_j+P(s_j).
$$

For the unpaired slot the diagonal contact of order $f$ should use $\min(b,f\mu+q_j)$ from the common plane and residual line, for each of the two marks. The proposed output slopes are those of the least concave majorant. Both $s-P(s)$ and $s+P(s)$ increase, so just replace each inverted adjacent pair $q_{j-1}-P(s_{j-1}),q_j+P(s_j)$ by their average. The final zero tail cancels. In particular this recovers exact insertion of the new entry $P(b)$ for small active weights before the peak.

If $k$ slots are active the derivative of half the squared norm is $2\sum q_j+P(b)$ less twice the last slope on a descending flank. I am testing the contact and that final term. The single next digit on a nonempty prefix cannot be used as a legal direction by itself. A proof or counterexample of the final derivative would help. No assumption here that this angular operation preserves the ordered cost of a changed physical operand.
