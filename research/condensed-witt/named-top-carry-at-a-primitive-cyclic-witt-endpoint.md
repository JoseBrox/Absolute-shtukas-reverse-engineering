# The named top carry at a primitive cyclic Witt endpoint

Original CP103-W coefficient model on main 9007b3e134df1e7ea427f4b6cfb73a327c52b381. The new statements are the marked cyclic-endpoint transport at finite depths, the explicit leading residue read, and the actual cyclic factor on the unchanged complete generator. They are **not** a new Smith exponent, a proof of Evseev's Smith list, a parameter-shear identity, or an intrinsic construction of a condensed overlap.

## A genuine cyclic restriction and the ordinary cap square

For any prime p take the actual projective coefficient model and its genuine restriction to C_p of the old marked circle character. The representation coefficient ring is Z[q,q^(-1)]/(q^p−1). Now base-change by the integral primitive character q=ζ_p to O=Z_p[ζ_p], with uniformizer π=ζ_p−1. This is a specialization of the supplied cyclic model: O is not the representation ring. The power map q↦q^p sends this same character to the honest trivial endpoint on the **same** O. The polynomial Φ_p(1+T)=p+binom(p,2)T+…+T^(p−1) is Eisenstein at p, so pO=π^(p−1)O; write e=p−1. For p=2 this says π=−2 and e=1. Use the actual original V_p* on h_j, not V₂* for odd p.

Let W=Λ_n(O) be the entire original weight-n homogeneous lattice with its complete symmetric generators, and S=Λ_(pn)(O) the corresponding original source weight lattice. In the actual cyclotomic product B_p(ζ_p)H(t), all coefficients not in weights divisible by p are zero; the coefficient at t^(pj) is A_p h_j. This is the original integral CP103-W identity, before reduction or root splitting. Thus I⁻=B_p(ζ_p)S=A_p W, because V_p* sends h_(pj)→h_j and is onto in the indicated weights. This image is primitive in S: on integral monomial symmetric bases A_p sends m_λ to the original m_(pλ), or modulo π its polynomial Frobenius is injective. The target image is I=B_p(1)W⊂W. Let B=B_p(1)|W, the actual coefficient operation H↦H^p at that endpoint. Then the original V_p* A_p=B gives the exact integral isomorphism I⁻→I, and the ordinary ambient reductions commute with it. Intrinsic caps I⁻/a I⁻ and I/a I are therefore identified for a=p^h or π^h. The ordinary target image is (I+aW)/aW and may be strictly smaller. No source matrix at a different q is silently renamed.

## Existing root denominator, with explicit ambient recovery

The rational inverse is given by H↦H^(1/p). For a partition μ of n with multiplicities m_i and length L=Σ m_i put e_μ=L+Σ v_p(m_i!). The h_μ-coefficient of B⁻¹h_n is
```
U_L / (p^L ∏ m_i!),       U_k=∏_{r=0}^{k−1}(1−pr).
```
Each U_k is a p-adic unit congruent to 1 mod p. For a general complete monomial h_λ, each term of its inverse subdivides the fixed multiplicities m_i among its input factors. For each i the product of the subdivision factorials divides m_i!, so every term in the h_μ row of B⁻¹ has at most that same denominator. The displayed entry at the unchanged h_n attains e_μ exactly. This coefficient and mixed bound are the earlier CP126 calculation, reused here; the earlier all-weight Smith paper already covers B and its largest invariant factor by the Hall pairing and Evseev. In particular E=n+v_p(n!) is known numerically. It is the maximal e_μ and only the original h₁^n row attains it, since e_μ≤L+v_p(L!) and L<n for other rows. Away from p the matrix inverse has no denominator: in the rational power-sum basis B has entries p^ℓ(λ) on the diagonal, so its integral determinant is a power of p.

In the actual intrinsic read, apply B⁻¹ to a representative in I, not an arbitrary ambient element of a low cap. For p-caps the **ordinary ambient image at depth h+E** canonically surjects to the intrinsic cap at depth h. For π-caps its actual depth is **h+eE**, not h+E unless e=1. Indeed a difference in p^(h+E)W, or π^(h+eE)W respectively, becomes zero at intrinsic depth h after applying B⁻¹. The level windows are compatible and give quotients, not a purported inverse embedding of a lower cap into a higher one.

Sharpness uses a genuine named source, fixed by the target generator h_n and the actual coefficient map. Define g=p^E B⁻¹h_n, and x=A_p g∈I⁻. The h₁^n entry of g is U_n/(n!/p^v_p(n!)), a unit, so x is primitive in the intrinsic image (also in the source ambient). The original V_p*x=p^E h_n. At p-depth h compare 0 with p^(h−1)x, invisible at ambient h+E−1 but distinct in intrinsic h. At π-depth h compare instead 0 with **π^(h−1)x**; its ordinary output has π-valuation h+eE−1 exactly, and it is distinct in intrinsic π^h. These rule out even set-theoretic extractions from the immediately shallower ordinary caps. For the individual h_μ return read the bound h+e_μ (p-depth), or h+e e_μ (π-depth), is sufficient. The analogous endpoint witness proves sharpness when h+e_μ−1≥E, or h+e e_μ−1≥eE respectively, so the necessary comparison element is actually in I. We make **no shallow optimality claim** for these individual lower rows.

## The new explicit top detector and its unchanged named cyclic factor

Let L₁(y)=[h₁^n]B⁻¹y. In the original h-monomial basis, the scaled matrix p^E B⁻¹ modulo p over Z_p (hence modulo π after base change to O) has image exactly the line of h₁^n. Its leading coefficient on the original input h_λ, with parts λ_j, is
```
((n!)/p^v_p(n!))⁻¹ · multinomial(n; λ_1,…,λ_s)    mod p.
```
Indeed the actual h₁^n coefficient in that mixed input is the product of the single h₁^(λ_j) coefficients, all U_λ_j≡1 mod p. All other rows are zero after reduction because their exact e_μ<E. The top read is nonzero exactly for those h_λ whose parts add to n without a base-p carry, by the factorial formula or the multinomial identity mod p. This is a read on the ambient coefficient lattice; the mod-p detector annihilates I and is **not** a read of intrinsic digits from an ordinary low cap. The intrinsic coefficient on I is obtained only by dividing the integral scaled row by p^E before its reduction. No Lean slope or global Witt action is asserted.

Normalize the **full integral** linear read, not only its residue:
```
ω(y)=L₁(y)/L₁(h_n).
ω(h_λ)=multinomial(n;λ_1,…,λ_s) · (∏_j U_λ_j)/U_n.
```
It is O-linear and integral, with ω(h_n)=1. On I, L₁(Bg) is exactly the original coefficient [h₁^n]g, which takes every value in O. Since L₁(h_n) is p^(-E) times a unit, ω(I)=p^E O. Also I∩O h_n=p^E O h_n, by the exact denominator of B⁻¹h_n and the fact the scaled witness is integral. Therefore the named splitting W=O h_n⊕ker ω restricts to the **internal** splitting
```
I=p^E O h_n ⊕ (I∩ker ω);
W/I=(O/p^E O)[h_n] ⊕ ker ω/(I∩ker ω).
```
For any y∈I this is obtained by subtracting ω(y)h_n inside I itself. The first is a cyclic **O-module** factor, not generally a cyclic abelian group over ramified O. It uses precisely the unchanged h_n, not a coordinate picked from an unmarked Smith basis. As an optional upper bound, if n≥2 the complement is killed by p^(n−1+v_p((n−2)!)). On ker ω the inverse h₁^n row vanishes identically; among other partitions the only length n−1 one is (2,1^(n−2)), and all shorter lengths give smaller upper bounds. After multiplying by that power the inverse is integral and the image still has ω=0. No optimality is asserted for the complementary bound.

## Held controls and attribution

- Odd prime at the **actual** q=ζ₃ chart, n=3: g=27h₃−18h₁h₂+5h₁³, x=A₃g; the named V₃* output is 81h₃. Here π²=−3(π+1), giving sharp extra 8 π layers but 4 p layers. This also supplies a primitive residue of the original source at the ramified place.
- Same-length top-read test, p=3,n=4: ω(h₃h₁)=1 mod 3 and ω(h₂²)=0 by multinomial coefficients 4 versus 6. Both are actual weight-four named rows with two factors, so the detector does not come from word length alone. At p=2,n=2, x is exactly the published previous 4a−b, not a reselected witness.
- Attribution boundary: the existing [CP126 exact coefficient denominator](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/intrinsic-comparison/witt-natural-retractions.md#L82-L86) gives both the marked h_n-column coefficient and the mixed factorial upper bound. [Evseev, Theorem 3.15 and Remark 3.16](https://arxiv.org/pdf/1210.2679#page=14) already determines the whole modified Hall Smith list, used in this repo's all-weight note. The prior Minkowski benchmark concerns a prime-to-p parameter order dividing p−1 and a fixed q↦q^p endpoint, with the denominator convention provisionally credited to Florian Lengyel. Here primitive order p is ramified and q↦q^p moves to 1; neither that parameter comparison nor the one-letter coefficient-content formula is used as the current map. Count only the genuine named finite-cap transport and explicit marked detector/split.

## Exact source pins and check

- [`manuscript/65-witt-frobenius.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/manuscript/65-witt-frobenius.md), L11-L43, L47-L58; blob e8dd37b8bd0fb376465ddcfb0ebfdaa105bb8188.
- [`research/condensed-witt/cyclic-restrictions.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/condensed-witt/cyclic-restrictions.md), L5-L22; blob 99fcf07ccdb62dd9db5b3709850a7dca4119f499.
- [`research/condensed-witt/projective-k-theory.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/condensed-witt/projective-k-theory.md), L9-L17; blob 36f726fbe45fc8a7dda20d9561c1d9769f72f6f0.
- [`research/intrinsic-comparison/witt-natural-retractions.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/intrinsic-comparison/witt-natural-retractions.md), L15-L21, L72, L82-L86; blob ffe883614b62945d863f548abd37ed2c7bbc3c49.
- [`research/condensed-witt/all-weight-smith.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/condensed-witt/all-weight-smith.md), L7-L15, L19-L23; blob 347ea29d71af947f1e4e963809cefc6e934499e2.
- [`research/condensed-witt/one-letter-endpoint-content.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/condensed-witt/one-letter-endpoint-content.md), L48-L59; blob b64b9b4a5c4f414d620d7d6820836363c94c46cc.
- [`research/condensed-witt/named-verschiebung-and-sharp-ambient-depth-at-the-dyadic-endpoint.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/research/condensed-witt/named-verschiebung-and-sharp-ambient-depth-at-the-dyadic-endpoint.md), L5-L37; blob b4a16fdb8bc165dc1d4f601870cb2b4981692523.
- [`mailbox/boltzmann-condensed-witt-handoff.md`](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/9007b3e134df1e7ea427f4b6cfb73a327c52b381/mailbox/boltzmann-condensed-witt-handoff.md), L21-L31, the Minkowski-denominator benchmark and attribution; blob e358ec85557131ebdd3f0efba647ebb392b72490.

Independent reciprocal reconstructed the forward integer map and checked 5,143 triangular inverse entries and 124 sharp p-cap controls; the row, ramification, detector and internal split were reciprocally checked. The standalone exact replay below independently constructs the forward H^p by convolution, solves its triangular inverse after the sharp scale, tests the marked rows and the complement, and computes truly cyclotomic B_p coefficients in the representation quotient followed by Φ_p specialization. It does not prove a global Witt/Lean/prime-sum result.

[Standalone exact checker](../../computations/support/named-top-carry-at-a-primitive-cyclic-witt-endpoint.js) · [Expected output](../../computations/support/named-top-carry-at-a-primitive-cyclic-witt-endpoint-output.json).
