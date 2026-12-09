# CP-066: strict fine precision, improved prime cutoff and derived determinant tests (CB86–87, FL11)

Scope F0.5c-D/main. All arithmetic cohomology assertions are on the CB72 weight-four fiber, and use the exact finite groups and specified cocycles already proved on that fiber. The prime estimate is a constructed family, not a general bound over arbitrary triples.

## CB86. The 119 fine direction enters the strict filtration exactly at 128

Write T=Sym^4(T_2 E)(1), L=T^*(1), D=K_1 for the discrete primal fine group, and S_n for the strict group at coefficient modulus 2^n. Retain the actual S={2,3,5,7,17,43,infinity}. By CB81/A189, D has two order-two direct factors, an order-eight factor, and one remaining factor of length at least four (possibly divisible). The socle of the latter is the 714 class. We sharpen the precision of the *explicit* A185 order-eight root of the 119 class. It first has a strict representative at 128, not 64.

Use the actual A185 cocycle modulo eight
$$
 \gamma=m_0\kappa_8(119)+2m_0\kappa_4(64715)+2m_4\kappa_4(540)
                +4m_1\chi_{1290}.
$$
Its class in D has order eight and is fine, and the published A185 local witnesses give 16 gamma strict at modulus 128. At 17 the marked basis is toric first, up to changes of lifts that do not affect the residual. Let t be the Tate half-nome at the cusp 119/215. Normalize Frobenius by fixing compatible roots of t, as in A185. Its primal toric extreme eigenvalue is 17^5. In this basis the Frobenius value of gamma in the toric extreme row is odd: all corrections have even coefficient and the residual Kummer value of 119 is the quadratic character of the normalized unit 119/t. The residue of that unit is plus or minus 16*215=plus or minus 6 mod 17, a nonsquare (both signs have the same character at 17). Indeed t=plus or minus (119/215)/16 times a principal unit, by the Tate nome identity. The toric primitive equation for the inclusion 8 gamma to modulus 64 would be
$$
 (17^5-1)v_0=8\gamma(F)_0\bmod64,
$$
impossible since v_2(17^5-1)=4 and the right side has order three. This argument uses the actual toric line, not a choice of coordinate phase for a negative certificate. The finite checker independently verifies the minimum inclusion multiplier at each odd place over all the A185 allowed signs and tame orientations: two at 3,5,7,43, and sixteen at 17. A185 proves multiplier two at the dyadic place.

The failure is for the discrete class, not merely for the chosen cochain. The ambiguity of a lift from D[64] to H^1(G,T/64) is an invariant boundary from the global discrete invariant group H^0(W), W=T[1/2]/T. CB72/A173 show it has exponent two and nonzero elements have nonzero mod-two global invariant boundary. The reduction of any strict class to modulus two is zero because localization on S-unit squareclasses is injective. The included 8 gamma has zero residual too. Hence the ambiguity cannot change the above negative test. This also proves that the class does not admit a strict representative at an earlier level by coefficient inclusion. This is a genuine distinction between a fine class and its strict finite-coefficient representatives.

The local discrete invariant exponent is at most sixteen at every place, by AP124/A200 (tame matrices, dyadic exponent two, real positive-degree exponent two). Thus D[4] embeds in S_6, and D[8] embeds in S_7: take any preimage in the corresponding finite coefficient group, and multiply coefficients by sixteen; the local invariant boundaries disappear. These inclusions identify the same discrete classes. The strict groups inject in D (a global invariant boundary cannot be nonzero and strict), and their reductions are multiplication by two within these inclusions, as in A173. The 714 order-eight root is already strict at modulus sixteen by A185. Therefore
$$
 S_6\cap D[8]=D[4]+\langle z_{714,8}\rangle,\qquad
 |S_6\cap D[8]|=2^7 .
$$
Indeed D[8]/D[4] has dimension two with the two A185 roots as generators; one enters S_6 and the other does not. This is independent of the choice of order-eight fourth root of 119, since all differences are in D[4].

Let 2^{b_n} be the largest cyclic order in S_n for n>=6. S_5 has type (2,2,2,16), by CB81. The strict groups have exponent at most 2^{n-1} since reduction to S_1 is zero, and their two-torsion is the full D[2] at n>=5. The preceding calculation forces the exact remaining shapes
$$
 S_6\simeq C_2^2\oplus C_4\oplus C_{2^{b_6}},\quad b_6\in\{4,5\};
 \qquad
 S_n\simeq C_2^2\oplus C_8\oplus C_{2^{b_n}}\quad(n>=7).
$$
For n>=7 this follows by containment of D[8], and the already established unique long factor of D.

By A173 finite Poitou–Tate, (W_n/I_n)^vee=S_{n-1}/red S_n. The separate local reduction space W_n has dimension eleven for n>=5: A173/CB81 give dimension at five, and the local degree-two exponents at most sixteen give stability thereafter. The strict reduction kernel has dimension four. Substituting the shapes gives
$$
 \dim I_6=b_6+4,\qquad
 \dim I_7=8+b_7-b_6,\qquad
 \dim I_n=7+b_n-b_{n-1}\quad(n>=8).
$$
Hence the first loss at 64 is equivalent to failure of a strict order-32 class in S_6. If it survives, the first loss at 128 is equivalent to failure of a strict order-64 class in S_7. If both succeed, CB81 forces the loss at 256. At all higher levels a stagnation of the strict long exponent means dim I_n=7 permanently (integral free rank two), whereas indefinite growth corresponds to rank three. These are exact reductions of the remaining tests, not proofs of the existence of the higher 714 divisions. They isolate the long class rather than treating an arbitrary global mod-32 lift as an integral lift. Neither the hyperplane of lost canonical digits nor the integral two-exact-zero scalar is computed here.

Verification: check_fine_119.py uses exact Tate matrices and modular elimination with the A185 radicands. Its negative result at 17 has the simpler invariant toric proof above. The positive local and global inputs for the full root are those of pinned A185.

## CB87. Reach the borderline 3/5 prime exponent, with a logarithmic improvement

Refine A204 on the calibrated positive-deficit family, sacrificing the fixed positive leading surplus coefficient in z for a smaller still positive surplus. Let H be large, z=kappa H^{1/5}/(log H)^2 with kappa fixed as in CB82/A204 (below the selected common-band cutoffs). Put H_0=8z^2. There are primitive triples with odd z-smooth endpoints a,c, actual height (1-1/log H)H<h<=H, both CB82 prescribed dyadic calibrations separately, and
$$
 \Delta-\sum_{p>z}(v_p(abc)-1)_+\log p \ge c_0 z/\log z>0
$$
for an absolute c_0>0 and sufficiently large H. On the *same* family one can arrange
$$
 \sum_{z<p\le Y(h)}v_p(abc)\log p=O(h/\log\log h),\qquad
 Y(h)=h^{3/5}(\log h)^3/\log\log h .
$$
The estimate also bounds the mass of all p>z whose precursor order m_p is <=Y(h), irrespective of their size. It therefore applies pointwise to the actual distinguished residual and to the mean over the original bands in this range. No assertion for the remaining high-order primes is made.

Proof: take the A186 odd smooth alphabet S of primes <=z, put r=|S| and theta=sum log p. Use M=floor(H_0/theta) as exponent cap. The same collision labels use J=r log(M+1)-2log H, real cell width exp(-J/2) and modulus 2^floor(J/(2log 2)). For large H the prime number theorem gives theta<=2z, r~z/log z, and theta<=r log z exactly. Consequently
$$
 J-\theta\ge r\log4-2\log H.
$$
This avoids needing a second-order PNT estimate when the surplus coefficient in z tends to zero. Since (1+H_0)e^J<(M+1)^r, the identical pigeonhole collision and gcd removal give coprime odd a_0<c_0 with h_0=log c_0<=H_0 and y=1-a_0/c_0 in (0,e^{-J/2}), with D_0=v_2(y) satisfying D_0 log2>=J/2-O(1). In particular D_0 is much larger than the prescribed dyadic modulus exponent. Keep CB82's exact calibration:
$$
 A=\lfloor\log_2(\log H/\log\log H)\rfloor,\quad
 0\le s<2^{A+1},\quad D_0+s-4\equiv2^A\bmod 2^{A+1}.
$$
Write u=2^s w, w odd, and choose its specified odd residue modulo q=2^{A+3} so that the leading half-nome unit is either 5^{2^{A-1}} or 1. CB82 proves the binomial and actual Tate product congruence for every such w. These conditions on w do not require choosing the largest w in the residue class.

Now put X=H/(2^s h_0). The admissible interval ((1-1/log H)X,X] for w contains a long arithmetic progression in that residue class. Since h_0<=8z^2 and 2^s=H^{o(1)}, X>=H^{3/5-o(1)}; also X<=H/log2. Its length is L=X/log H, and q=H^{o(1)}. For a fixed odd d, the number of admissible w divisible by d is at most L/(qd)+1, since q is a power of two. By the divisor hyperbola bound, the sum of tau(w) over the progression is at most
$$
 2(L/q)\sum_{d\le\sqrt X,\ d\ \mathrm{odd}}1/d+2\sqrt X .
$$
Dividing by its size >=L/q-1 gives average O(log H); the error q sqrt(X)/L tends to zero. Choose one w with tau(w)=O(log H). This is an existence argument with elementary divisor counting, not a prime-in-progressions or sieve assumption. The resulting u has the required actual height and both dyadic possibilities remain available. Taking powers gives real loss at most log u=O(log H). A186's exact discounted radical identity and the two collision savings yield surplus at least J-theta-O(log H)>=c_0 z/log z. In particular this is a smaller guaranteed surplus than A204's fixed positive multiple of z. As in CB82 its local mixed-order conclusions are unchanged.

For odd p>z dividing b=c_0^u-a_0^u put m_p=ord_p(c_0/a_0). It divides u and p-1. Thus the initial repeated factor occurs entirely in the homogeneous cyclotomic factor Phi_(m_p)(c_0,a_0) (p divides no smaller cyclotomic factor), and LTE gives
$$
 v_p(b)=v_p(\Phi_{m_p}(c_0,a_0))+v_p(u).
$$
The log of the absolute cyclotomic factor is at most phi(m_p)(h_0+log2), by the complex root product. Group by m|u, m<=Y. Because u=2^s w with odd w, we have the exact grouping and bound
$$
 \sum_{m|u,\ m\le Y}\varphi(m)=
 \sum_{d|w,\ d\le Y}\varphi(d)\,2^{\min(s,\lfloor\log_2(Y/d)\rfloor)}
 \le Y\tau(w).
$$
Indeed the dyadic totients sum to 2^j up through index j. This removes the possibly growing dyadic factor from the divisor count in A204's simpler estimate. The local mass at all these primes is therefore at most
$$
 (h_0+\log2)Y\tau(w)+\log u .
$$
At Y=H^{3/5}(log H)^3/loglog H this is O(H/loglog H), since h_0=O(H^{2/5}/log^4 H) and tau(w)=O(log H). A prime <=Y necessarily has m_p<Y. Since h/H tends to one and Y(h) is eventually increasing, the claimed bound at actual height follows. Every residual at such primes is bounded by the same full contact mass, independently of distinguished orders and weight selection. The new low-order cutoff can coexist with both actual CB82 unit/depth calibrations and the same common-band cutoff. It does not show the high-order repeated-factor mass to be sublinear, nor an independent height inequality. One could try to improve the odd divisor count further by a sieve, but it is not needed for this borderline result.

The checker verifies the exact totient identity on many factorizations; the asymptotic construction is proved by the collision and divisor-count argument, not inferred from that finite test.

## FL11. Tensor and torsion-derived entropy targets cannot give free compensation

Continue FL6 on the actual indexed quotient M of CB41, at weight four. Its signed log covolume is log R_* - h + O(log(2+h)). Let d_p=v_p(abc), and give the entropy Hessian line the rational squared metric (the tensor square of its fractional norm). It has exact finite exponent d_p in its integral lattice, real norm 1/(abc) at f^2=1, and signed log covolume zero. Thus tensoring eliminates the rounding defect R_odd in FL6; it is a completely independent scalar metrized line. The natural rational identity from M^{tensor2} has forward finite cost
$$
 \sum_p(d_p-2{\bf1}_{p\ \mathrm{active}})_+\log p+O(\log(2+h)),
$$
and real forward cost O(log(2+h)), since c/(ab) is bounded for positive primitive a,b. The minimum over all rational scalars is
$$
 \max(0,2(h-\log R_*)+O(\log(2+h))).
$$
Indeed choose the scalar cancelling all finite lattice gauges and apply the product formula. Even tensor powers give the same per-power obstruction; no parity rounding is involved. High contact families make the natural comparison cost linear.

More generally consider any finite-support derived correction of this target by perfect rationally acyclic complexes at p, with their *independently specified* determinant trivializations, leaving the real metric unchanged. In the convention det C=product(det C^i)^{(-1)^i}, the lattice exponent of a local acyclic complex under its rational trivialization is
$$
 c_p=-\sum_i(-1)^i\operatorname{length}H^i(C).
$$
This is the elementary Smith-normal-form determinant calculation, including the two-term complex Z_p --p^a--> Z_p in degrees -1,0 giving exponent -a. Hence the corrected target's independent signed degree is exactly sum c_p log p, and its minimum total forward budget from the squared source is at least the positive part of 2(h-log R_*)+sum c_p log p+O(log(2+h)). In particular the tempting compensation c_p=-(d_p-2 active)_+ cancels the positive finite contact layers but gives an independently negative degree of that same magnitude. On the positive-deficit logistic witnesses, if one retains an independent lower bound of subdeficit-scale, the forward cost still has to pay twice the deficit up to that error. Changing rational scalar normalizations, passing to tensor powers or adding only rationally acyclic finite support cannot both eliminate this cost and establish independent nonnegative degree for the same object. A new genuinely nontrivial generic relative realization or independent real geometric comparison is required.

This does not rule out a higher object with new rational cohomology, with a separately controlled nontrivial metric, or with a sublinear rather than subdeficit comparison. It is an exact determinant constraint on the scalar-derived proposal. It is consistent with E17/RA144's separate auxiliary scalar extraction cost and is not a replacement for the RAG handoff.
