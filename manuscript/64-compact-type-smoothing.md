# 64 — Actual compact-type smoothing charts and selective higher-plane comparisons

**Status:** explicit proper flat stable smoothing family along the separating genus-two boundary with smooth elliptic components; explicit relative dualizing and log-tricanonical frames for the specified branch marking; exact relation calculations. Also a general rank version of the selective Plücker budget. Not a complete universal stable atlas or a numerical mass bound. Tracks F0.5d/F0.6. Independent review pending.

## CS1. The separating smoothing family

Work in characteristic zero. Choose three pairwise distinct a_i and three pairwise distinct nonzero b_i (1<=i<=3), either constants or independent parameters on the indicated open affine base. Introduce a smoothing coordinate t and invert all cross differences t^2 a_i-b_j. For t nonzero the smooth genus-two hyperelliptic curve is
$$
y^2=\prod_{i=1}^3(x-t^2 a_i)\prod_{j=1}^3(x-b_j).
$$
We give its stable extension at t=0, rather than only describing the limiting branch partition.

On the base projective x-line take the blowup of the ideal (x,t^2) near x=0, extended as the unit ideal away from x=0. The two affine charts are
$$xv=t^2,\qquad x=t^2 z,$$
with v=1/z on their common open. The central fiber consists of two projective lines meeting in a single node. Normalize this proper model in the double-cover function field. The normalization is finite (the rings are excellent finite-type characteristic-zero rings) and proper. The following equations identify it near every point of the central fiber.

On the first chart away from x=0 put Y=y/x. The equation is
$$Y^2=x\prod_i(1-a_i v)\prod_j(x-b_j),\qquad xv=t^2.$$
On the main component v=0 this is the smooth elliptic double cover Y^2=x prod_j(x-b_j), including its projective completion. Away from the node the equation is smooth over the parameter base near the central fiber, since the branch roots are simple; at x=infinity use the ordinary degree-six hyperelliptic chart with y/x^3.

On the cluster chart use V=y/t^3. Its equation, including t=0, is
$$V^2=\prod_i(z-a_i)\prod_j(t^2z-b_j).$$
The central equation is a nonzero constant times the squarefree cubic prod_i(z-a_i), an elliptic curve with branch point at z=infinity. Again the finite z locus is smooth over the base near t=0. The charts have the same generic function field; these smooth, hence normal, chart rings describe the actual normalization away from the node.

Near the node of the base put U=prod_i(1-a_i v) prod_j(x-b_j), a unit there. The finite normal double-cover chart has coordinates R,S with
$$R^2=xU,\qquad S^2=v/U,\qquad RS=t.$$
They are the rational functions R=y/x and S=t/R in the generic field. The equations give a finite algebra over the base-node chart since both satisfy monic quadratics. To check normality and the full normalization, pass étale locally to a square root of the unit U (2 is invertible). Then r=R/sqrt(U), s=S sqrt(U) give the equations
$$r^2=x,\qquad s^2=v,\qquad rs=t.$$
Eliminating x and v gives the usual regular total-space chart rs=t over the remaining smooth parameters, with the square-root adjunction still étale. It is normal and flat over the parameter base with reduced nodal central fiber, and generically the specified quadratic field. This verifies the normalization locally. It agrees with the cluster chart on v nonzero: z=1/v and S=z/V there, from V^2=z^3 U. Thus the generic cover extends with one node, with smoothing parameter t, rather than the t^2 of the base curve. These flat charts and the smooth noncentral fibers prove flatness of the proper family. The central normalization components are elliptic, meeting at their indicated ramification points, so the nodal curve is stable.

Every geometric separating boundary point with two smooth elliptic components arises in such a chart after choosing the involutions with origins at the respective node branches: on the main component take the node branch value to zero and the other three branch values to distinct nonzero finite b_i; on the cluster component take the node branch value to infinity and the other three to distinct finite a_i. Over an algebraically closed field the nonzero constant scaling of either ordinate is immaterial. A marked point away from the node can be supplied by base change along the smooth locus; exchanging the two components covers a mark on the other component. This is an actual smoothing family of such boundary points, not a claim that the displayed parameters give an étale or miniversal marked atlas or cover the full stable boundary.

## CS2. Explicit relative Hodge frame through the node

Let omega=dx/y on the generic curve. On the first chart it is x^(-1) dx/Y; on the cluster chart it is t^(-1) dz/V (all differentials here are relative to the parameter base). At the node in the square-root chart of CS1,
$$\omega=\frac{2}{r\sqrt U}\frac{dr}{r}.$$
Here dr/r=-ds/s generates the relative dualizing line. Therefore the sections x omega and t omega extend regularly at the node: their coefficients there are respectively 2r/sqrt U and 2s/sqrt U. Away from the node the same formulas on the two charts show regularity, including the branch points and infinity. On the main central elliptic component x omega specializes to its nonzero regular differential dx/Y and t omega to zero; on the cluster component t omega specializes to dz/V and x omega to zero. They are independent on the noncentral fibers as well. Since H^0 of the dualizing line has constant dimension two and cohomology and base change hold for these proper flat stable curves, they give a relative basis of pi_*omega_(C/S). By relative duality their dual frame gives the H^1(O) presentation. This is an actual family frame, not just the two individual special-fiber dimensions.

## CS3. Explicit log-tricanonical frame with one branch marking

For this calculation take the distinguished section P at x=b_1, y=0 on the main component; put b=b_1. It is a smooth branch section and is disjoint from the node. We give all eight basis sections of L=omega_(C/S)^3(3P) in the generic rational frame omega^3:
$$
t^3,\quad tx,\quad x^2,\quad x^3,\quad
\frac{x^2}{x-b},\quad
\frac{xy}{x-b},\quad \frac{xy}{(x-b)^2},\quad y.
$$
Each extends across the separating degeneration. At the node the coefficient of omega^3 in the logarithmic dualizing cube is 8/(r^3 U^(3/2)), while t=rs, x=r^2, y=r^3 sqrt U and x-b is a unit. The displayed factors cancel all negative powers of r: the first two yield s^3 and s, the next three contain r or r^3 after dividing by r^3, the two mixed factors contain r^2 and the last is a unit. On the cluster chart the omega^3 factor is t^(-3)(dz/V)^3, and substitution of x=t^2z and y=t^3V again gives regular sections near t=0 away from the node. On the smooth main chart the only allowed additional poles are at P, where ord(x-b)=2 and ord(y)=1; the functions have pole order at most three. At infinity omega has a zero of order one at each point of the generic degree-six double cover, and the factors have pole order at most three. The same check using dx/Y at the main component infinity gives regular sections there. These arguments also prove regularity in a neighborhood of each point of the family, not only after restriction to the central fiber.

At t=0 the first two sections are supported on the cluster component and specialize there to 1,z in its regular differential cube frame. The next five are supported on the main component, with factors
$$1/x,\quad 1,\quad 1/[x(x-b)],\quad Y/[x(x-b)],\quad Y/[x(x-b)^2]$$
in the frame (dx/Y)^3. These are independent: the first three rational x-functions are independent, and the two odd functions have distinct exact pole orders at P. Each has zero fiber value at the node in the logarithmic line. The final section is the matching pair of factors Y/x^2 and V; its logarithmic node value is nonzero, and compatibility follows from the actual regular section in the node chart. This gives five independent node-vanishing sections on the main component of degree six and two on the cluster component of degree three, plus one matching section. By BG1 this is a basis on the central fiber. On smooth fibers the even functions and odd functions in y are independent separately, using the pole orders at x=b and the remaining polynomial degrees. The t factors are nonzero there. The degree of L is nine, H^1(L)=0 by stability, and its fiberwise H^0 dimension is eight. Base change and Nakayama therefore give the eight-section relative frame throughout this specified marked family.

The degree-two and degree-three multiplication maps are surjective on each stable fiber by LA1; their kernels are locally free after relative base change. The displayed frame makes their equations computable by ordinary polynomial arithmetic with the common denominator (x-b)^2 on smooth fibers and x^2(x-b)^2 on the main central component. On the central cluster component no denominator is needed. The companion computations/check_separating_smoothing.py evaluates these actual multiplication matrices exactly for a=(-1,0,1), b=(2,3,5), at t=0,1/2,1,2. In every fiber the ranks in degrees one to three are 8,17,26, giving 19 quadratic and 94 cubic relations. The cubic products of the quadrics have rank 93 at t=0 and rank 94 in the three smooth examples. Thus the central fiber has a genuinely extra cubic generator. The code checks kernel relations by substitution; the relative frame is proved above, not inferred from four samples.

This is a finite-dimensional family presentation across a smoothing, improving the fixed-graph calculation of Chapter 59. It does not execute the full polynomial coefficient stratification for arbitrary marks, the noncompact-type smoothing locus or the universal mass-cover searches. In particular no numerical uniform metric constant or GP inequality is obtained.

## CS4. Selective Plücker comparison in arbitrary enclosing rank

The comparison in MP1 does not inherently require a two-plane. Let U be an r-dimensional rational subspace of the translation quotient containing the given configuration, 2<=r<=m-1. Let H_U be the maximum-coordinate projective height of the Plücker vector of the complete oriented edge embedding of U in exterior degree r. There is a subset S of r+1 finite labels containing label 1 for which
$$
\boxed{h_{\rm diff}(x)\le h_{\rm diff}(x|_S)+H_U+\log r.}
$$
Indeed choose r independent restrictions to U of the differences a_i-a_1. Every edge functional is their linear combination with coefficients given by ratios of r-row minors to the nonzero chosen minor. At each finite place the maximum absolute value of all edges is at most the maximum of the chosen edges times the maximum minor ratio; at infinity use the triangle inequality and insert r. Sum using the product formula for the chosen minor. This is exactly the MP1 proof with r rows, and uses no assumption on minimum slopes of U.

For r=2 this recovers the conditional abc transfer of Chapter 58. For r>2 the smaller marked height is not a three-point height; it requires an independent bound on that smaller configuration. Only if the enclosing plane height is independently small and such a bound is available can this give a sharp transfer. The assertion is selective, not a general reduction of all configurations to bounded-height planes, and it does not revive the false tangent-slope theorem.
