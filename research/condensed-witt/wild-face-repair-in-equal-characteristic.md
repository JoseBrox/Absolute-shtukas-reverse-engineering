# The full wild face-repair defect after reduction by the integer prime

**F0.7b; BOL-COND-001 / D-019. By [@artuskg](https://github.com/artuskg) (AI-assisted), submitted as [PR #102](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/pull/102) under CC BY 4.0. Independently reviewed paper proof; editorial clarifications below do not change the theorem.** Proof base `c9b36eff0e1deda14d76193ca8015a5706a7f75c`. The exact contributor face-order series is independently audited and integrated on main at c3e8e17596fb. In particular [wild support and first detection](wild-face-repair-support-and-first-detection.md) counts generators but not lengths. We prove the entire quotient modulo the integer prime (including its nilpotent cyclotomic structure) and the full ambient cyclic lengths at every equal-characteristic DVR cap. We do not assert that the mixed-characteristic integral quotient is killed by p.

## 1. Statements

Use exactly the labelled m-by-2 pairwise evaluation chart and modules P, C, S=P+C, H, M=H/S from [tame composite repair](tame-composite-face-repair-and-algebra-closure.md) and [wild support](wild-face-repair-support-and-first-detection.md). Thus the labels are x+my, the base is R=Z[q,q^(-1)], and H/C in the target Newton frame is the sum of R/(g_i) for 1<=i<m, where g_i=prod_{d|m,d<=i} Phi_d(q). As in the previous papers let b_i=prod_{d<=i} Phi_d(q), B=q^m-1 and h_i=b_i B/g_i.

Fix a **wild** prime p|m, m=Lw, L=p^a, a>=1, p not dividing w, and write A=F_p[q,q^(-1)]. Let e run over divisors of w and r=eL, W=w/e, J_e={j>=1:p^j<W}. Bars on integral polynomials denote reduction modulo p.

**Theorem 1.** As an A-module the full reduced universal defect is

    M/pM  ≅  direct sum over e|w of
             (A/(bar(Phi_e)^L))^(r * |J_e|).                    (1)

This is an isomorphism of modules, not a claim of a diagonal presentation in the named Newton directions. In particular the dimension over F_p is exactly

    sum_{e|w} phi(e) e L^2 * |J_e|.

For each e and charged block the thickness is *exactly L* along each irreducible factor of bar(Phi_e), not merely bounded by L. Prime-to-p components may be separated because their reductions are coprime; no wild cyclotomic factors within one component are individually split. The theorem for L=1 was already proved integrally on the tame base.

**Theorem 2 (all equal-characteristic caps).** Let D be any DVR of characteristic p, with normalized valuation v, and specialize q to a unit u. As before H_t,S_t are the actual ambient images over D/pi^t (all D coefficients permitted). If the residue of u has order e dividing w, let s=v(u^e-1). For finite s, H_t/S_t has exactly r cyclic factors of length

    min( s L, max(0,t-s L p^(j-1)) )                           (2)

for every j in J_e; factors of length zero are omitted. In particular the total length is the sum of (2) times r, with no unknown intermediate jumps. If the residue does not have order dividing w, or u^e=1 exactly, the quotient is zero at all depths. At a generic (noncollision) equal-characteristic specialization the stable length is r s L |J_e|. For example, width 20, p=2, u=1+z in F_2[[z]], has four factors of maximal length 4 starting just after depth 4, and four more starting just after depth 8. At t=10 the total length is 24, not merely the generator count 8.

These formulas are for actual ambient images, rather than images of an abstract universal quotient in place of the cap. They retain the earlier support and first detection formulas and decide every subsequent digit in equal characteristic. The supplied evaluation chart still does not construct an intrinsic overlap.

## 2. Local integral polynomial reduction

The proof uses the independently audited normalized projection of the wild-support paper, equation (4). Put l=k-i. The source columns in H/C are zero for k<=i or l>m, and otherwise

    F_ik = q^(im+l(l-1)/2) (b_k/b_i)(g_i/B) {m choose l}_q
            mod g_i.                                          (3)

The fractions are cancelled as actual integral Laurent polynomials before reducing. In particular one may calculate their valuation in the following DVR after reduction, without dividing by zero on a cap.

Fix a monic irreducible factor f of bar(Phi_e) in A; O=A_(f), z=f, and write v_z(z)=1. The polynomial bar(Phi_e) is square-free since e is prime to p. As in the prior proof, bar(Phi_d) contains f only for d=e p^c, with valuation phi(p^c). Define

    alpha_i = 0 (i<e), otherwise p^floor(log_p(i/e)),
    gamma_i = min(alpha_i,L).

Then v_z(b_i)=alpha_i, v_z(g_i)=gamma_i, and v_z(B)=L. Indeed the sum of phi(p^c) from c=0 to c=d is p^d. The reduction of H/C is the sum of O/z^gamma_i, with the zero terms allowed. The reduction of (3) is, after multiplying rows and columns by units of O,

    z^(alpha_k-alpha_i+gamma_i-L) a_(k-i),                      (4)
    a_l = q^(l(l-1)/2) {m choose l}_q.

This unit normalization uses only the units of b_i,g_i,B after removal of their powers of z, and q^(im); it does not mix rows or columns. When the exponent is negative the product is an integral element; use (3) or the bound below.

Define

    V_n(T) = prod_{d=0}^{n-1}(1+q^d T).
    A_m(T)=V_m(T)-1 = sum_{l>=1} a_l T^l.
    D_r(T)=(V_r(T)-1)/leading_coefficient(V_r).

The last polynomial is monic of degree r with zero constant coefficient. For 0<l<r put delta_l=0 if e does not divide l, and otherwise delta_l=p^v_p(l/e). By the exact polynomial q-binomial identity
{n choose l}_q (1-q^l)=(1-q^n){n-1 choose l-1}_q,
valid by multiplying the product formula, both V_m and V_r have their l-th coefficient of valuation at least L-delta_l. In particular if c_l is a coefficient of D_r for 0<l<r,

    v_z(c_l) >= L-delta_l >= (r-l)/e.                          (5)

The leading coefficient is a unit. Also V_m mod z is a polynomial in T^r with nonzero degree-r coefficient (as proved in the wild-support paper). More precisely, V_m=prod_{b=0}^{W-1} V_r(q^(br) T). Since q^r=1 modulo z^L, we have

    A_m(T) ≡ (V_r(T)-1) U(T) mod z^L,
    U(T)=1+V_r(T)+...+V_r(T)^(W-1).                            (6)

Here U has unit constant term W. A stronger congruence, useful at the first dyadic block, holds modulo z^(2L-1): if p divides l, the coefficient change under multiplying T by q^(br) has valuation at least pL, by Frobenius; if p does not divide l then v_z(q^(brl)-1)>=L and the coefficient of V_r has valuation >=L-1 by (5) (l=r is divisible by p). The constant term does not change. Each block is therefore unchanged modulo z^(2L-1), and multiplying proves (6) at that stronger modulus as well.

## 3. Separation into finite blocks

In (4) source columns k<=i give zero. For i>=r, if k crosses the next alpha threshold, alpha_k-alpha_i >=(p-1)alpha_i>=L, so the component vanishes modulo z^L. For i<r the exponent in (4) is alpha_k-L; if k>=rp it is at least (p-1)L, which kills the row. Consequently, there is a first block of rows and columns indexed 0<=i,k<rp (zero rows for i<e), followed by independent blocks r p^b<=i,k<r p^(b+1) for b>=1. Truncate the target rows at m-1 and keep the source columns up to 2m-1. Complete blocks are those ending before m, i.e. r p^(b+1)<m; equality cannot occur because W is prime to p (except W=1, when no complete charged block exists). By the earlier wild-support computation there are no charged residue rows in the final incomplete block. More explicitly, its next threshold and m are both multiples of r and differ by at least r. Each nonzero row i<m of this block therefore has its residue pivot k=i+r still inside the same block and among the original columns. The unit triangular residue argument and Nakayama give zero quotient. If m<rp the same applies to the sole incomplete first block; the rows i<e are zero terms.

Each complete block has exactly r residue generators by the charged-row computation of that theorem. Each of its row modules is killed by z^L; hence its quotient has O-length at most rL. We will construct a surjection to (O/z^L)^r, proving equality and the full module isomorphism. No inference of this thickness from the residue generator count alone is used.

## 4. Polynomial division gives all r thick independent directions

For a complete block with length N after translating its indices to 0,...,N-1, divide T^N by the monic D_r(T):

    T^N=D_r(T) Q_N(T)+E_N(T),  deg E_N<r.

Q_N is monic of degree N-r. In the usual descending division algorithm, a replacement of a leading monomial T^h by lower degrees uses coefficients c_l and degree decrease r-l. A contribution to a coefficient at degree i of the remainder uses total degree decrease N-i. A contribution to the quotient coefficient at degree i uses total decrease N-r-i. Each contribution has valuation at least that decrease divided by e, by (5); sums preserve the lower bound. This follows equally by induction on successive long-division steps. Whenever N>=2r-1, every remainder coefficient has valuation >=L. For the first block N=rp; every later complete block has N=r p^b(p-1)>=2r for b>=1. Thus in all these blocks E_N is zero modulo z^L.

For j=0,...,r-1 use the coefficients x_i of X_j(T)=T^j Q_N(T) as a functional on row coordinates. In every later block all row moduli equal z^L, so this pairing is well-defined. The source column indexed k pairs to the k-th coefficient of A_m(T) X_j(T) because the matrix is the upper triangular convolution (4) with alpha_k=alpha_i and gamma_i=L; source columns of other blocks have zero restriction. By (6) and the division identity, A_m X_j has no coefficients below degree N modulo z^L. Thus all these functionals annihilate the source. Their last r coordinate coefficients form a triangular matrix with units on the diagonal, since X_j is monic of degree N-r+j and has no higher coefficients. On those r untruncated row modules they give a surjection onto (O/z^L)^r. By the length upper bound in section 3 this is an isomorphism on the quotient.

The first block needs more care: its earlier row moduli are smaller than z^L, and some source columns were divided by powers of z. Keep the original indices i,k in [0,rp). Here alpha_i<=L and gamma_i=alpha_i, so the reduced source map is z^(alpha_k-L) a_(k-i). A valid pairing into O/z^L by x_i requires v_z(x_i)>=L-alpha_i; annihilation at column k<r requires the stronger valuation 2L-alpha_k for the k-th coefficient of A_m X_j. (Columns k<e have no entries.) For k>=r the usual requirement L suffices.

If p>=3, N-r=(p-1)r>=2r. The degree-decrease bound on Q_N makes all coefficients at i<r zero modulo z^L, even after nonnegative shifts by T^j. Choose these coefficients to be exactly zero as lifts. Then the early-column pairing is zero, the later equations are unchanged modulo z^L, and the same monic last r coefficients give the surjection. The first block is therefore fully resolved for odd p.

### Dyadic first block: Frobenius resolves the coupled rows

Now p=2, N=2r, and L>=2. For an early index 0<=i<r, the terms in the quotient coefficient of Q_N have total degree decrease r-i. If i=0 the bound (5) gives valuation at least L. If e does not divide i, some decrease r-l is not divisible by e, so (5) in its stronger first form gives at least L from that factor alone. If e divides i and i>0, either the same is true or every decrease is divisible by e. In the latter case, the sum of those decreases divided by e is L-i/e, with two-adic valuation v_2(i/e)<a. At least one summand has two-adic valuation <=v_2(i/e); for that summand the corresponding l/e has the same two-adic valuation (since L is a higher power of 2). Its coefficient therefore contributes valuation >=L-delta_i>=L-alpha_i. This proves the required divisibility of the early Q_N coefficients. It persists on T^j Q_N because alpha_i is nondecreasing. In particular the absent rows i<e give zero modulo z^L.

It remains to check the stronger early-column equations, not just the pairing's well-definedness. We claim that the remainder E_(2r) has each coefficient at index i<r of valuation >=2L-alpha_i. In O[T]/(D_r), we have T^r=-sum_{0<l<r} c_l T^l. In characteristic 2 squaring gives T^(2r)=sum c_l^2 T^(2l). If e does not divide l then c_l^2 is divisible by z^(2L), which suffices. For e|l and l<r/2, degree 2l<r and 2 delta_l<=alpha_(2l), so (5) gives the bound directly. If l=r/2, then v_z(c_l^2)>=L, and the one further replacement of T^r yields coefficients of valuation >=2L-delta_i>=2L-alpha_i (the constant term is zero). If l>r/2 and e|l, then delta_l<=L/4, so v_z(c_l^2)>=3L/2. Every further replacement of a degree >=r uses a coefficient of valuation >=L/2, since delta_i<=L/2 for all 0<i<r. Hence after the first replacement its valuation is >=2L, and subsequent replacements can only increase it. This proves the stronger remainder bound, including zero coefficients.

Using (6) modulo z^(2L-1), A_m X_j equals a unit times U T^j(T^(2r)-E_(2r)) to that precision. For k<r the remainder coefficient bound survives multiplication by U and T^j because alpha_k is nondecreasing. The error term z^(2L-1) suffices since alpha_k>=1 for each nonempty early source column. For k>=r the remainder has valuation at least L and T^(2r) is above the entire block. If we replace coefficients of x_i by other representatives modulo z^L, the early equations are preserved: a_(k-i) has valuation >=L-delta_(k-i)>=L-alpha_k, so the changed product is divisible by z^(2L-alpha_k). Thus the absent-row coefficients may be set to zero or reduced without changing the argument.

These r functionals are genuinely well-defined on the first block and annihilate every weighted source column, not just the late ones. The last r rows have full modulus z^L, and monicity again makes their joint map surjective. Length comparison proves the first dyadic block is (O/z^L)^r. This includes the previously coupled width-six example: two independent thick factors, not four independent thin factors or separate row ideals on the original named axes.

## 5. Global and ambient consequences

The module M/pM is the cokernel of the reduced presentation (3) by right exactness. It is killed by bar(B)=(q^w-1)^L. The distinct bar(Phi_e) for e|w are pairwise coprime and square-free. Our completed local block proof gives precisely r copies of O/z^L for each complete block, i.e. each j in J_e, at every irreducible factor f of bar(Phi_e). CRT across the distinct f factors and the structure theorem over the principal ideal domain A now gives (1). This does not annihilate M itself by p, nor choose an integral marked-row diagonalization.

For specialization to an equal-characteristic DVR D with finite s and residue order e, f(u) has valuation s: in q^e-1 the other residue factors are units and e is prime to p. Nonzero f(u) makes D a torsion-free, hence flat, O-module (or one can simply transport the presentation and the explicit isomorphisms). The components other than the unique irreducible f-component selected by the residue of u are units and disappear. Within each complete block, the specialized ambient H column scalars h_i have common valuation s L p^(j-1), j=b+1, because v_z(h_i)=alpha_i+L-gamma_i=max(alpha_i,L), which equals L on the *entire* first block, including its early rows. In the actual ambient unimodular Newton frame the cap kernel on these normalized mixed coordinates is the uniform ideal pi^max(0,t-s L p^(j-1)). The zero-second-index columns already belong to C. Consequently quotienting by this actual kernel on the block truncates each of its r factors of length sL by that same exponent. The final incomplete block is already zero. This gives (2), rather than assuming that abstract base change alone computes ambient caps.

If residue order does not divide w, B is a unit and H=C upon specialization. At exact collision u^e=1, every relevant h_i vanishes (it has a positive valuation exponent at the relevant f before specialization); all possibly charged coordinates are inactive, as in the prior theorem. The quotient is zero. This covers equal characteristic whether or not the residue field is finite. Mixed characteristic, including possible p^2 torsion of M, wild algebra closure at nonzero defect, and intrinsic geometric gluing remain open in this proof.

## Verification and scope

The independent checker treats actual integral labelled Newton differences prior to reduction, then tests the entire filtration by powers of bar(Phi_e) in characteristic p. It also separately computes ambient module lengths directly in equal-characteristic finite truncated polynomial rings. The attached Lean lemmas concern the elementary block and cap arithmetic only. Neither finite tests nor those lemmas amount to a formalization of the polynomial division theorem.

Contributor’s original replay: CPython 3.15.3, 5,491 exact controls: 4,940 literal normalized integral source projections (widths 2–20); 236 full cyclotomic filtration rank comparisons (every wild p dividing those widths, every e|w, every exponent d=1,...,L, with Laurent multiples); and 315 cap lengths by independent elementary row/column elimination on the actual ambient rows in F_p[z]/z^t. The caps use (m,p)=(6,2),(10,2),(12,2),(12,3),(14,2),(15,3),(18,2),(20,2),(24,3),(8,2),(9,3), residue u0=1 or p-1, u=u0+z^s for s=1,2 or exact u=u0, depths t=1,2,3,5,7,9,10. In particular the nonidentity wild component at width 24, p=3, residue order two was included. Five scoped Lean lemmas ran under Lean 4.33.0, commit d8b18978322de05a8f3dba51ef03cf5461676c17, Std only; four use [propext, Quot.sound], capTruncation also uses Classical.choice, none use a sorry axiom. 

Independent review at submitted head `58091ac0d4f209a207be7c34f88deb3b82d9cbbf`: two passes checked the reduced Laurent module and the equal-characteristic cap proof, including the stronger divided-column precision in the first dyadic block and the actual ambient cap kernel. Fresh finite-field elimination verified 21 full-thickness quotients and 26 finite caps from the local presentation. A separate fresh q-Pascal replay constructed the original labelled ambient images and verified 205 quotient-filtration dimensions across 20 caps, including a nonidentity dyadic residue of order three in F4. The Python and Lean files are carried unchanged from the contributor. The independent pass inspected the five elementary Lean lemmas; it did not recompile them or formalize the paper theorem.
