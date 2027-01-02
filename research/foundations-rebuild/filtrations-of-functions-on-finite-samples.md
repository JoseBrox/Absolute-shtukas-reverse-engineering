# Filtrations of functions on finite samples

**AP-007.34x8j39a, 2 January 2027.** [Paper, 28 pages](print/filtrations-of-functions-on-finite-samples.pdf) · [TeX](print/filtrations-of-functions-on-finite-samples.tex) · [Exact finite checks](../../computations/support/joins_and_translations_of_linear_forms.py). [Independent audit and scope](../../mailbox/AP-007-34x8j39a-independent-audit.md).

## Which linear changes leave the filtration unchanged?

Let $h$ be a centered arithmetic filtration on a finite sample $D$ in the simultaneous model over a number field $K$. Write $+$ for twice the geodesic midpoint. Choose an auxiliary vector $A$ independent of $D$ with full norm on the positions under consideration. For a filtration $F$ of its linear forms at each frequency and each digit let $X_A(F)$ be the [realization of j37](flags-of-linear-forms-at-every-digit.md). The positive steps must decrease as the digit index increases.

For a vector $V$ of functions on $D$ ask when
$$
                 h+X_A(F)=h+X_{A+V}(F).
$$
[Theorem 1](print/filtrations-of-functions-on-finite-samples.pdf#page=3) constructs a filtration $R_D(h)$ on the space of all functions on $D$ modulo constants, at each position. The equality holds exactly when every positive step of $F$, evaluated on $V$ and taken modulo constants, lies in the corresponding step of $R_D(h)$. Passing to a larger observation that determines $D$ just pulls back these spaces. Adding $aI(D)$, where $I(D)$ denotes the information of $D$, raises every height by $a$. For example, $2I(X)+I(X,Y)$ gives height three to the nonconstant functions of $X$ and height one to the remaining functions of $(X,Y)$. The law of $(X,Y)$ may be dependent.

[Theorem 2](print/filtrations-of-functions-on-finite-samples.pdf#page=4) combines any finite number of tests by adding subspaces at each height. Three lines $Kx,Ky,K(x+y)$ required at heights $3,1,2$ give the entire plane at height two. The proof uses a common family of hyperplanes after making several independent copies of the auxiliary. The sample itself stays fixed. Singular linear maps are allowed.

[Theorems 3 and 8](print/filtrations-of-functions-on-finite-samples.pdf#page=11) construct the nearest solution to all the requirements on the original sample, including when $V$ itself loses norm. The distance between the two displayed expressions is between $\sqrt 2$ and $2$ times the distance to the solution set. For $h=X_V(G)$ on a full sample the nearest solution comes from the sums of the subspaces of $G$ and $F$ at each height. Taking differences of the heights can violate the digit order.

## Exact opposition on the shared digit at seven

On the [prepared CP397 fibre](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fa3eb065048bf18ec32caed8fb4b88cb5275894d/mailbox/AP-007-j24a-shared-label-chosen-opposite.md#L19-L23) let $Q$ be the common digit, $Z$ the one added digit and $W=(U_1,U_2)$ the other branch data. The original positive $y$ reads $Q+7Z$ on one period and adds $I(W)$. Require a new positive flag $h$ to absorb relabelings controlled by each old branch $(Q,U_i)$ at coefficient one. This adds a horizontal condition. The cap and the original joint law at the one tested depth are kept.

[Theorem 17](print/filtrations-of-functions-on-finite-samples.pdf#page=25) requires a new negative formed by adding a centered flag on the entire sample to the original whole negative. Impose exact opposition and retain at least a fraction $\alpha\in[0,1]$ of the original signed value on even one branch. Without further bounds,
$$
       \min d(y,h)^2=(1+\alpha^2)\log7.
$$
Both branches attain the minimum simultaneously. The same value is the minimum squared norm of the sum of $h$ with the old chosen opposite. The paper includes the joint constraints on the norm of $h$ and the change in its reduction.

The optimizer is $I(Q,W)+(1-\alpha)I(Z)$. Its arithmetic height is zero. Its new opposite costs exactly $\alpha$ times the old positive height at every penalty. The proof uses the ordered local pairing on each charged term separately. If the nearest unrestricted positive $I(Q,Z,W)$ must be kept, [Corollary 19](print/filtrations-of-functions-on-finite-samples.pdf#page=27) shows that the least further uniform alphabet giving the full gain has seven elements in the indicated class.

This is a result for the specified held sample. The moving-prime polygon and the inherited physical metric require separate comparisons. The proofs use the earlier arithmetic model and the inputs in Section 3. No new Lean certification.
