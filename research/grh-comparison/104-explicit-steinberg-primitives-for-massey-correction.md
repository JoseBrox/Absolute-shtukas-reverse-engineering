# CB106 — Explicit S-unit norm-pair primitives for A234's binary Massey correction

CP-080 continuation. Inputs: A42/A234–235, pinned adc4c6d2b8c97064f58e08ff07bff316e123d017. This independently solves the **specified binary cochain-primitive problem** on every candidate in A234's finite list. It does not choose the actual candidate, construct the actual local decomposition elements of the elliptic division field, or evaluate the original parity d. In particular no claim that every candidate is actually realized is made.

## 1. An explicit primitive of the Steinberg cup on the correct arithmetic group

Let S={2,3,5,7,17,43,infinity}, G=G_Q,S, and chi_x the binary Kummer character of an actual rational S-unit x. Use additive F2 cochains, so d h(g,k)=h(g)+h(k)+h(gk). If x and y=1-x are both nonzero S-units, take in the actual algebraic closure

$$
r^2=x,\qquad t^2=y,\qquad w^2=1+t .
$$

Since (1+t)(1-t)=x, the root w is nonzero and the other root square can be represented by r/w. Define the actual binary sign cochain h_x by

$$
g(w)=(-1)^{h_x(g)}r^{\chi_y(g)}
                      w^{(-1)^{\chi_y(g)}} .
$$

This formula is well-defined because its square is g(1+t). Composition of these actual root operations gives

$$
h_x(gk)=h_x(g)+h_x(k)+\chi_x(g)\chi_y(k)\pmod2,
\qquad d h_x=\chi_x\smile\chi_{1-x}.
$$

Indeed applying g to k(w) contributes the sign chi_x(g)chi_y(k) from r, while the signs of w combine mod two; the exponent of r is chi_y(k)+chi_y(g)(-1)^{chi_y(k)}=chi_y(gk). This gives a primitive of the **ordered** cup, not just its class. No ramification enlargement is required: at every finite prime outside S, r and t are obtained by adjoining square roots of units in odd residue characteristic; both 1+t and 1-t are integral and their product is a unit. Thus w and every conjugate is a square root of a unit on that unramified extension. The normal closure is unramified outside S. Each individual pair needs at most a degree-eight field Q(r,t,w), already normal by the displayed root transformations. Changing the compatible signs produces another primitive differing by an ordinary global quadratic character; the actual local evaluations must use one consistent global choice.

For any two binary characters A,B one also has

$$
d(AB)=A\smile B+B\smile A ,
$$

where AB on the left is pointwise multiplication of their values. These are explicit cochain identities on the true G, not relations in a free artificial radical overgroup.

## 2. A complete primitive basis for rational S-unit cup tensors

Use the ordered rational squareclass basis (-1,2,3,5,7,17,43), and identify its tensor square over F2 with the 49 coordinates (i,j), 0<=i,j<7, row-major. If v_x is the binary squareclass vector of x, its ordered cup tensor is v_x tensor v_y. Every skew-swap tensor e_i tensor e_j+e_j tensor e_i (i<j) has the explicit pointwise-product primitive above.

The 22 further Steinberg tensors v_x tensor v_(1-x) for the following rational x give, together with the 21 swaps, an independent set of rank 43:

~~~
1/2, 2, 1/3, 3, 2/5, 5/2, 1/5, 3/7, 7/3, 2/7, 1/7,
8/17, 17/8, 7/17, 5/17, 3/17, 18/43, 43/18, 16/43, 15/43, 9/43, 7/43
~~~

Both x and 1-x are actual rational S-units in every case. The seven-place Hilbert-symbol matrix of all 49 ordered basis cups has exact binary rank six, checked by ordinary valuation/unit Hilbert formulas at all finite places and signs at infinity. Since every one of the 43 explicit relations has zero Hilbert mask, these 43 independent tensors form exactly the kernel of that local Hilbert test. Hence **any** linear combination of these rational S-unit cups with zero local Hilbert data admits an explicit S-unramified primitive by this basis, with no class-group computation. This conclusion follows from explicit cochains and exact finite rank, independently of any general global duality assertion. It does not say that every binary two-cocycle on G is a combination of rational cups.

## 3. Sparse primitives for the actual A234 candidate list

Use A234's actual notation A=chi_lambda, B=chi_mu, lambda squareclass 1290, mu squareclass 25585. For each specified candidate (alpha,beta,gamma) the remaining binary cocycle is

$$
J=B\smile\chi_\alpha+\chi_\beta\smile A+
                         \chi_\gamma\smile\chi_\gamma .
$$

The exact sparse tensor decompositions below require only two or three Steinberg pairs. For each row, subtract the displayed tensors v_x tensor v_(1-x) from the tensor J (subtraction is addition mod two). The remainder is a sum of swaps: in the row-major 7x7 matrix its diagonal is zero and its off-diagonal entries are symmetric. Denote the upper-triangular coefficients by epsilon_ij. Thus the actual choice

$$
\xi(g)=\sum_{x\ {\rm in\ row}}h_x(g)
       +\sum_{i<j}\epsilon_{ij}\chi_{P_i}(g)\chi_{P_j}(g)
$$

has d xi=J as a genuine cochain identity. The table deliberately covers every candidate rather than treating an arbitrary one as the actual character pair. The checker prints all epsilon_ij.

| A210 case (zero-based) | alpha | beta | gamma | Rational x in the norm pairs |
| --- | ---: | ---: | ---: | --- |
| 2 | -51170 | -17 | 1 | 128/1505, 42/17 |
| 2 | -51170 | 17 | 129 | 1/10, 1505/1377, 17/42 |
| 2 | 51170 | -17 | 301 | 21/17, 306/5, 301/256 |
| 2 | 51170 | 17 | 21 | 8/17, 28/243, 96/215 |
| 2 | -357 | -42 | 129 | 1/10, 128/1505, 42/17 |
| 2 | -357 | 42 | 1 | 1505/1377, 17/42 |
| 2 | 357 | -42 | 21 | 8/17, 28/243, 215/96 |
| 2 | 357 | 42 | 301 | 4/21, 5/306, 45/301 |
| 3 | -51170 | -42 | 129 | 1/10, 243/28, 18/17 |
| 3 | -51170 | 42 | 1 | 16807/14620, 17/42 |
| 3 | 51170 | -42 | 21 | 9/8, 243/215, 8/17 |
| 3 | 51170 | 42 | 301 | 1/10, 28/243, 8/17 |
| 3 | -357 | -17 | 1 | 243/28, 18/17 |
| 3 | -357 | 17 | 129 | 1/10, 16807/14620, 17/42 |
| 3 | 357 | -17 | 301 | 18, 243/215, 36/85 |
| 3 | 357 | 17 | 21 | 28/243, 8/17 |

All identities use exactly the A234 candidates and their gamma table, with both signs retained. Each chosen x was found in a finite search of primitive positive S-smooth triples of maximum <=100000 and their six ordered/signed unit equations. The proof uses the displayed explicit data, not completeness of that search. The checker verifies the S-unit property, each actual zero Hilbert vector, exact ordered tensor equality (not merely equality modulo the swap quotient), kernel ranks, and the sign multiplication law.

On A234's cochain identities, insert this explicit xi into its formula f=F0+4(Theta+xi)+2 tilde chi_gamma mod8. This now gives a primitive as an actual expression in small radical signs and the already specified A234 cochains. **No ray-class computation is necessary for this last binary correction.** The known w_ij orbit of A234 is still required, with its prescribed row and column products. A235's four-place formula for d now asks only for the actual compatible quadratic radical evaluations and the actual frame/character selection; it is not a class-field existence problem for xi. For local evaluation, do not choose independent signs for the various roots at each place unless the resulting embeddings of the common algebraic field and the marked elliptic frame are proved compatible. The root choices can be arbitrary globally within each norm pair, since different resulting xi's differ by a global character and reciprocity makes the final bit independent of that choice. This does not imply that different candidate alpha,beta, or arbitrary local elliptic frames, give the same bit. Match the actual character pair first, or prove that the complete permitted set has one common parity.

## 4. Remaining decisive computation

A should use these explicit primitive formulas as the main F7 route; C/Support should independently check the radical local Artin signs and A234 defining-system identities. In each of the actual A235 four odd places (5,7,17,43), compute the actual F and I evaluations in the common radical/elliptic field with the fixed marked frame; retain the local primitive f_v^0 and the self-pair of the uniformizer. Independently validate the selection of alpha,beta and all local embeddings. A231's degree-16 and A234's degree-four/eight ray algorithms, CB104's exact Schreier system, and AP173's different quadratic embedding remain complete alternatives/checks, but do not spend the main effort on those class groups before testing these explicit cochains. No unknown d value or next b digit is asserted here. F9 stable-basis and exact vanishing of b are separate tasks.

Reproduce: node computations/CP080/check_steinberg_primitives.js. Exact BigInt tensor/Hilbert elimination and 64 sign-composition cases executed in the connector's isolated ECMAScript runtime. This is not a computation of actual local Galois elements or a verification of A234's entire cochain construction. Credit A234 for isolating the binary correction and the primitive candidate data. No proof gate promoted.
