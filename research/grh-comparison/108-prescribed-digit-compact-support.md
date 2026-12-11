# CB108 — Order-four compact-support readout of the two next marked digits

CP-082, F0.5c-A; use A210/A211/A214/A223/A238–242, CB80/95/97/107 and the exact fixed AT-1 arithmetic. A44 is pinned at bd7a3fe31397eece725adf5ec09abcc1f6fed639 (checkpoints/CP-A44-prescribed-single-column-digits.md). Its new checker and the full fine-duality inputs have not independently been rerun here. We derive a different finite test, conditional only on those named prior mathematical inputs. No evaluation of the new bits is claimed.

## 1. Reduce the needed primal globalization by two coefficient powers

Retain the actual integral dual/primal lattices L,T with Tate pairing, and write L_n=L/2^n, T_n=T/2^n, F_n=H^1(G_S,L_n). At the dyadic place the original integral primal marks give w=H'-eta and Z'. The prescribed class is y_low=e3 kappa_4(mu) in F_2, mu=119/215. A43 gives its integral lift. A44's actual shadow system implies all three evaluations of a prescribed integral lift are divisible by 16, and gives
$$
b/2\equiv w(Y_7)/16,\qquad d/2\equiv Z'(Y_8)/16\pmod2.
$$
Here Y_n is any actual global lift of y_low, not a compatible collection of local classes. We use its existence, not an already calculated Y_n.

For (m,n)=(w,7) or (Z',8) put s=n-2 and a=2^{n-5}. Let t_n be the local primal tuple with component a m modulo 2^n at two and zero elsewhere. Its reduction t_s pairs to zero with every F_s: the established w(F_5), Z'(F_6) divisibility by 8 gives a*8=2^s. Thus finite Poitou–Tate exactness for the original S and Tate dual coefficients gives a genuine global z in H^1(G_S,T_s) localizing to t_s. The usual modified real convention is understood. No assertion that this z is realized in an arbitrarily chosen finite overgroup is needed.

Use the compact-support mapping cone shifted by -1, with differential
$$
D(x,u)=(dx,\operatorname{loc}x-du).
$$
The local boundary of t_n is represented by (0,t_n). The reduction of this class modulo 2^s vanishes by the existence of z. The coefficient exact triangle for 0 -> T_2 -> T_n -> T_s -> 0 (inclusion by 2^s) produces an actual compact-support class X in H_c^2(G_S,T_2) mapping to the negative of that boundary. Explicitly choose a cocycle for z, a global cochain lift ztilde, local lifts ell of primitives with t_s-loc(z)=d ell modulo 2^s, and define
$$
e=d\widetilde z/2^s,\qquad
u=(\operatorname{loc}\widetilde z+d\widetilde\ell-t_n)/2^s.
$$
Use functorial cochains (modified Tate cochains at the real place); equivalently use the exact triangle itself. Then X=(e,u) is closed and its inclusion is D(ztilde,-elltilde)-(0,t_n). There is no division of a cohomology class by a nonunit.

Compact-support duality, including the compatibility of trace with coefficient inclusion and reduction, gives
$$
2^s\langle y_{\rm low},X\rangle_4
  =\pm a\,m(Y_n) \pmod {2^n}.
$$
The sign depends on the ordering of the compact cup. The right side is either 0 or 2^{n-1}, and is unchanged by negation. Consequently
$$
b/2\ \text{or}\ d/2\bmod2
=\langle y_{\rm low},X\rangle_4/2\bmod2.
$$
This is independent of every lift and primitive choice: any two such X have identical pairings against the actual y_low by its liftability to F_n and the injectivity of multiplication by 2^s on the scalar trace group of order four. A44's single-column precision remains a valid alternative; this procedure asks instead for primal globalizations modulo 32 and 64 and their order-four compact obstruction readout. It is not a reduction to a mere solvability test; those globalizations exist already, and actual cochains (or their induced classes and evaluations) must be constructed.

## 2. The residual scalar calculation is an order-four Artin sum

The actual e3 in the expression y_low=e3 kappa_4(mu) is the invariant mod-four contraction in the untwisted dual of T_2, as in A223/A43. Contract X by e3 to a compact scalar class (E,U) in H_c^2(G_S,Z/4). Its global part is locally trivial. The localization kernel in H^2(G_S,Z/4) is zero by finite Poitou–Tate duality: its dual is the everywhere locally trivial S-Kummer group for mu_4, and a rational S-unit that is a fourth power at every place has all prime valuations divisible by four and is positive, hence is a rational fourth power. This uses the original S (containing 2 and infinity), not an enlarged support.

Choose an actual global one-cochain f with df=E. The local q_v=U_v-f|_v are characters of order dividing four. Subtract D(f,0) from the compact representative and pair with the prescribed quartic Kummer class. By the local invariant/Artin convention of A230/CB107, the trace is, up to the same harmless overall sign, the sum of q_v(rec_v(mu)). At two mu is an eighth power; at three it is a fourth power (its unit residue is 1 and fourth powering is bijective on principal units); at infinity it is positive. All those contributions vanish. Thus
$$
\boxed{\quad b/2\ \text{or}\ d/2\bmod2
=\frac12\sum_{p=5,7,17,43}q_p(\operatorname{rec}_p(\mu))\pmod2.\quad}
$$
The sum modulo four is even. The division is of that scalar residue, not of independent local evaluations. This is a new bounded target for A/C and the independent Support audit: construct the two actual smaller primal globalizations, then an actual global scalar primitive and four local evaluations for each; or compute the invariant directly by another sound method. No new ray-class search for the already resolved Delta is justified.

The basic duality and cochain conventions are the same as CB95/A230, with A44's stronger prescribed normalization. No additional unproved local-global principle is used. Neither bit has been computed, and no exact two-zero scalar is inferred. If b is nonzero its two-zero ideal is zero by A211; otherwise the result still depends on d. A finite zero bit never certifies exact vanishing.
