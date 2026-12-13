# CP-IR05 — Exact CM Hodge denominators

Independent experiment, BN-07 / F0.7a-H, [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20), branch `research/independent-all-bottlenecks`. The main pin is `a26553bc902baaeecc984869e18ca43cecc0be38`. Use the AHE1–2 normalization integrated at `06ff19cec5bd25fc9e55172a0f392acf7c7003a1` and the H06/AHE32 eigenline and maximal-prime calculation at `fe71dd9a85feb4555cd7dfcdb8b4047f8706126f`. [AHE Milestone 1](CP-HM1-reviewed-semistable-hodge-extension.md) · [AHE32](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/fe71dd9a85feb4555cd7dfcdb8b4047f8706126f/research/arithmetic-hodge-extension/18-cm-integral-eigenline-obstruction.md)

[IR5](../research/independent/06-cm-denominators.md) computes the normalized local denominator of the actual CM orthogonal Hodge splitting for every order. It starts with a locally maximal CM lattice and uses the successive differential valuations of its cyclic conductor isogeny. Weierstrass preparation gives $A_j=1/(2p^j)$ in the ramified case and $A_j=1/(p^{j-1}(p+1))$ in the inert case. Étale kernels give $A_j=0$ in the split case. Frobenius rank one makes the off-diagonal entry a unit in the first two cases. The resulting recurrence has no equal-valuation cancellation at ramified primes, including the two dyadic discriminant exponents. Every ramified prime obstructs integrality, including when it divides the conductor.

The exact finite-place sum $\mathcal D(E)=\sum_p\tau_p\log p$ is at most $\tfrac12\log|D_F|+O(1+\log\log(3f))$. Thus on the full CM domain the AHE2 normalized size satisfies $s(U_E)\ge-2h_F(E)-\log\pi-\mathcal D(E)$. This sharpens the conductor dependence in AHE32's denominator term. The height coefficient remains $2$.

Status is **proved here** on the stated good CM domain, with independent review pending. The exact rational recurrence was replayed through $j=20$ at $(p,v_p(D_F))=(2,2),(2,3),(3,1)$ as a check of the displayed formulas. The first three exponents were respectively $(1/2,1/8,1/16)$, $(1,1/4,1/16)$ and $(1/6,1/18,1/54)$. In particular the first terms at $(2,2)$ and $(3,1)$ agree with AHE32's independently obtained $-16$ and $-27$ coordinate calculations. The written recurrence proves the statements at all levels.

## Next steps

1. Review the local CM lattice and finite-flat kernel arguments, including the height-one idempotent summands in the split dyadic case.
2. Seek an additional estimate for the actual Hodge size with height coefficient strictly below $2$ on the critical family. The CM denominator calculation leaves the non-CM and Milestone 2 estimates open.
