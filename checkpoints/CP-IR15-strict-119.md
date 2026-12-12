# CP-IR15 — Integral lifting of the prescribed mod-eight class

Independent all-lines experiment, BN-05 / F0.5c-A, branch research/independent-all-bottlenecks, [issue #20](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/issues/20). Experiment main pin a26553bc902baaeecc984869e18ca43cecc0be38, with CB76, CB77 and CB93. The reviewed CP082 input is a8adec04d058dcc97df31891845b288eeced5bef. The specialist inputs are A210–211 at 2a815ce5fe19f444e02ca284b6c149ba084ec9bb, A230 at e93e89a650b0df483140b80337602a7ab36eef81, A239 at 36349a876d18607f906ea2a5fc79bfbfb010cde9, A242 at bd7a3fe31397eece725adf5ec09abcc1f6fed639 and A243–244 at ad742051d4e3005e7faf8f459f7cb9d446658b93. Continue the [IR1](CP-IR01-marked-normalization.md), [IR2](CP-IR02-quadratic-transfer.md) and [IR3](CP-IR03-marked-digit.md) calculations on the fixed weight-four AT-1 fiber at coefficient prime two.

[IR15](../research/independent/16-strict-119.md) applies the quadratic transfer to the actual strict order-eight primal class $x_{119}$ for the specified mod-eight reference $y_8^*$. Its quadratic contraction is $32\{\mu,540\}_4$, with a scalar primitive from a rational ordered tensor identity. The local calculation retains both split embeddings, corrects the root phases, includes the two rational binary terms and verifies the summed contraction against the stacked primitive equations. The grouped local contributions at $2,3,5,7,17,43,\infty$ are $(64,64,96,32,0,0,0)$ modulo $128$.

The strict 119 pairing vanishes. Together with the IR3 strict 714 pairing and the A244 fine-kernel identification, this proves $\delta_8(y_8^*)=0$. The prescribed reference has an integral preimage. Its unique A243 projection gives zero on all three original normalized dyadic marks modulo $32$. With $w=H'-\eta$, the next binary digits are $b/4=w(Y_8)/32\bmod2$ and $d/4=Z'(Y_9)/32\bmod2$ on any prescribed lifts $Y_8,Y_9$ at moduli $256,512$, respectively. Both lifts exist. The readings and exact scalars remain open.

Run the following checks from the repository root with Python 3.12.14 and the standard library.

- [strict_tensor.py](../computations/CP-IR15/strict_tensor.py) verifies the 49 ordered tensor coordinates modulo four.
- [strict_small.py](../computations/CP-IR15/strict_small.py) checks the small-place generator values in eight cases apiece.
- [check_119.py](../computations/CP-IR15/check_119.py) checks the contraction rows and phase tests, the odd-prime total on 320 cases including the $540$ phase offsets, and the prescribed global projection from IR1.

## Next steps

1. Compute the prescribed lift evaluations at moduli $256$ and $512$ for the original next bits. The prior IR3 and IR15 tests use the fixed actual fiber and the pinned fine-duality data.
2. Continue the exact determination of the two marked scalars and the two-zero ideal at their existing gates.
