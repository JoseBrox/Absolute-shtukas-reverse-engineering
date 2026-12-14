# CP088-O — When a strict low overlap comparison is cyclic-algebra-linear

**F0.7b / F0.5c-C,E,D.** Main D-008, on CP087-O, the actual C43/AP203–205, E31/RA211–213 and Support's [S12.1–5](CP-S12-phase-overlap-audit.md), at source pin 5b2ac5dcf9c37bebf5e12a5f479dc422884e8ba2. Credit Support for the free low DG quotient and the exact stricter chain-homotopy criterion. We derive a useful precision schedule in the actual finite-coefficient cyclic-algebra module category, distinguish it from the full higher gauge comparison, and record the joint phase obstruction. No new assertion about arbitrary animated algebra models or marked syntomic maps.

Keep M=5^n, h=g_1=5^(n-N_1), m=g_2=5^(n-N_2), 1<=N_2<N_1<n, k=m/h=5^s, s=N_1-N_2. The actual row contact v>0 has Z=r^v V with V unit, r^M=5. Work on D with the original W-root and actual optional splitting extension as in CP087-O; take coefficient reduction R=D/5^P. The actual comparison F:K_m->K_h on the exterior/divided-power models has gamma_j coefficient c^j, c=k Z^(m-h). The high DG ideal is I_m gamma_1 in degree 2 and every term of degree>=3. Its quotient Q_m is the bounded free low DG algebra of S12, with terms in degrees 0,1,2. Retain the actual cyclic algebra A_m(R)=R[T]/(T^m-1), acting on K_h through the quotient A_m->A_h.

## 1. Reviewed exact criterion

S12.5 computes the necessary and sufficient condition for the restriction of F to the high ideal to be nullhomotopic by **A_m(R)-linear chain maps**:

$$
c\in h Z^{h-1} R+Z\,\operatorname{Ann}_R(k).
\tag{O1}
$$

For necessity the degree-two homotopy is determined by the image u e gamma_1 of (1-T)gamma_1; since its annihilator includes the norm vector N_m and N_m->kN_h, k aug(u)=0. The degree-three homotopy on e gamma_1 contributes the norm vector with coefficient Z^(h-1). The degree-three identity is Zu+Z^(h-1)d_0 N_h=c; taking augmentation gives (O1). For sufficiency choose eta,d_0 with k eta=0, c=Z eta+hZ^(h-1)d_0. Use the actual integral c/Z and correct the augmentation of (c/Z)1-Z^(h-2)d_0 N_h by an element of Ann(Z). This gives u and the two lower homotopy equations. The remaining extension uses a_2 with (1-T)a_2=cu, which exists because aug(cu)=0, and the explicit c powers in S12.5; their identities use kZ^(m-1)=cZ^(h-1). This supplies the proof of sufficiency also in the nonregular coefficient reduction. Unlike CP087-O's D-linear homotopy, this calculation requires the full cyclic-algebra action. It is an actual chain-homotopy criterion on these models, not a nonexistence theorem for all derived module or algebra factorizations.

In r-exponent units, putting C=Ms+v(m-h), (O1) is equivalent over R to

$$
C\ \ge\ \min(MP,\ M(n-N_1)+v(h-1),\ v+\max(MP-Ms,0)).
\tag{O2}
$$

Here k and Z are actual monomials times units; the free root-algebra presentations make the scalar ideal computation exact.

## 2. A useful output-precision schedule (new consequence)

Take the **actual finer coefficient precision** P=N_1. Then if N_1>=2N_2, one always has the cyclic-algebra-linear homotopy (O1): s>=N_2 and m-h>=1 imply

$$
C=Ms+v(m-h)\ge MN_2+v=v+M(P-s).
$$

This does not require the literal DG map to vanish in its high terms. Indeed AP205 and S12.2 show literal vanishing only at the stronger depth threshold determined by MP. The homotopy is useful when that literal vanishing fails.

There is a complementary exact no-homotopy regime for the actual shallow-contact rows. Suppose s<N_2, n-N_1>=s+1 and v<=5^{N_2}=L_2. Then

$$
C/M=s+v(1/L_2-1/L_1)<s+1.
$$

But every term of the minimum in (O2) is at least M(s+1): P=N_1>=s+1, the target root exponent n-N_1>=s+1, and P-s=N_2>=s+1. Hence (O2) fails. This gives a clean stop rule for that proposed cyclic-algebra-linear strict homotopy at narrow output increments. It includes the original v=1,5,2 low-contact domains with the stated root-order threshold.

## 3. Consequence at the derived module level

At the broad schedule N_1>=2N_2, the positive homotopy result is more than a statement on individual Tor. The exact sequence of A_m(R)-complexes

$$
0\to\mathscr T_m(R)\to K_m(R)\to Q_m(R)\to0
$$

is preserved by the stated coefficient reduction (all the displayed underlying D-module quotients are free). It gives a distinguished triangle in D(A_m(R)). Because the restriction of F to the high ideal is nullhomotopic by A_m(R)-linear maps, exactness of derived Hom on this triangle gives a morphism Q_m(R)->K_h(R) in D(A_m(R)) whose composite with K_m(R)->Q_m(R) equals F. Equivalently map the cone of the high inclusion using the explicit homotopy; that cone is quasi-isomorphic to Q_m(R) as an A_m(R)-module complex. This proves an underlying **cyclic-algebra-linear derived factorization** at those precision jumps. No A_m-linear splitting of the inclusion of the high ideal in degree 2 is assumed, and the derived morphism need not be a literal DG algebra map or an E-infinity morphism.

The bounded Q_m is free over R and has degrees 0,1,2; it is not asserted projective as a complex over A_m(R). Retain S12.3's full low cone including the degree-three contribution after derived coefficient reduction. Retain also S12.4/RA211–212's essential low Ext residue a modulo (Z,k) (or modulo (Z,k,Ann_R Z) for arbitrary new ordinary reduced lifts). These are not independent removable homology summands. In particular at low contact the quotient phase into mu_k can have primitive residual even when the genuine inclusion into mu_(L_1) has conormal coefficient L_2 a and the true projected mixed divided-conormal cup vanishes, as C43/AP204 shows. The broad schedule does not remove that coefficient distinction, the original raw-return obstruction or the actual second-root path.

A prospective system of strict output transitions may use jumps of at least twice the lower exponent while increasing the geometric root level enough to accommodate them. The theorem is for **each fixed-M comparison**; it does not prove a global compatible factorization through simultaneous varying-M root/Frobenius refinements. That would require comparing actual transition maps and the surviving homotopies under those refinements. Nor does failure of the narrow chain homotopy rule out a different derived factorization. The new goal is to test the *actual* trace-specific higher marked comparison on the broad schedule, including its nonzero original phases/marks and full finite-real costs.

Exact checks of (O2) at the broad and narrow schedules are in [CP-088 checker](../../computations/CP-088/check_joint_pressure.js): 750 sufficient-schedule cases and 262 narrow shallow-failure cases, executed with BigInt. The proof is the ideal inequality, not inference from sampled levels. No actual higher syntomic or Lean verification.
