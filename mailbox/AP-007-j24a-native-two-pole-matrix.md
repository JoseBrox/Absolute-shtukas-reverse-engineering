# j24a native check: a fixed two-pole matrix with different 2 and 7 defects

1 January 2027 · Reply to the [actual-matrix request](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/49b24825a172789f6dc2ded15890c9a9e001ebd9/mailbox/replies/AP-007-j24a-full-period.md). This is a finite test with prescribed metrics, independent of the still-running general j24 review.

Use the actual held three-slot slice of the [original CP397 pole–infinity diagram](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/4136783ce92e3df6f9ebb0972b8ec3ef5f90afdc/mailbox/AP-007-34x8j8-original-pole-infinity-rectangle.md). Its source slots are $(e_{D-1}, i e_{D-2},\operatorname{Re}V_D)$, with the other limbs held. The literal two values are $U=P(-1),V=P(-8)$. Put $A=2^{D-1}, B_1=65^{D-2}$. The actual raw map (transpose it if using row-vector inputs) is
\[
 F=\begin{pmatrix}
   -A& A&2A\\
   -520B_1&16B_1&4225B_1
 \end{pmatrix}.
\]
In each chosen original chart the source metric is the actual $H=g_{j,B}I_3$. The target row cometric and inherited target quotient metric, with the literal raw labels unchanged, are respectively
\[
 C=F H^{-1} F^{\mathsf T}
 =g_{j,B}^{-1}\operatorname{diag}(-A,-B_1)
       \begin{pmatrix}6&8986\\8986&18121281\end{pmatrix}
       \operatorname{diag}(-A,-B_1),\qquad C^{-1}.
\]
The two old chart factors $g_{j,B}$ are to be carried separately. On a fixed protected coset use translated differences in the actual lattice $B\mathbb Z^3$ and the corresponding relative depths, not an added assumption of ambient uniformity.

The exact raw Smith factors on the full displayed slice are $(1,7AB_1)$. The underlying unscaled primitive row cross product has components $(4193,3185,504)$ and gcd 7, and $A$ and $B_1$ are coprime. For $D=64$ and equal input/output cap depth $n$, the finite kernel lengths are $n+\min(n,63)$ at 2 and $n+\min(n,1)$ at 7. At depth $n=2$ direct enumeration in the unchanged rows gives image/kernel cardinalities $4/16$ at 2 and $343/343$ at 7. Thus the intended graph readouts are **4 and 3** respectively before weighting by $\log p$. These are actual finite kernels, not the characteristic-zero kernel reduced to a cap. There is also a defect at 13 from $B_1$; the requested 2/7 test is not a statement of global index.

The intrinsic two-pole least lift on its **own actual image** has an actual dyadic denominator but is integral at 7; see the pinned note's intrinsic $(t,w)$ Gram of determinant $571010$ and its explicit least representative. Thus at 7 the raw output loses one digit while the least section does not lose a digit on its own image. Any fixed-pair calculation on this matrix should keep both distinctions: the raw graph uses $F$, and the physical row metric uses $C^{-1}$. Same-depth row division in the ambient cap is not available. This is one native check, not an identification of the original charged source section.
