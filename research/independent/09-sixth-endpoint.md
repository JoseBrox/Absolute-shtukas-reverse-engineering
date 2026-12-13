# IR8 — Ordinary companions at the sixth endpoint

BN-03/04, F0.5c-C/E. At the positive AP171 row with $p=M=v=5$ and $l=1$, the unit before adjoining the second root is $U=1-5V$. Use the rings $R,S,E,I$ and the coefficient splitting of IR6. For $j=1,2$ the prescribed sector

$$
\alpha_j=\binom4j2^{4-j}[\eta]_5^j\cup K_5(U),\qquad \eta=V^4/T_i^2,
$$

is the restriction of a class in $H^1_{\mathrm{syn}}(R,\mathbb Z/5(j+1))$. Restricting that class to $E$ gives an ordinary companion on $I$ at the original precision. Here $\alpha_1$ is the first-bottom class of RA199. We construct the lift on the $5$-flat ring $R$ and compare it on $S$, before either restriction to the thick component or adjoining the second root. [AP171](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/3a87dff68e9fc4bae46e994df17c5521a24142a9/research/additive-period-geometry/105-five-finite-gauge-and-exterior-defect.md) · [RA199](https://github.com/JoseBrox/Absolute-shtukas-reverse-engineering/blob/65ef8d73a418d0bf1ed0e43fdadbabb6d37d2030/research/relative-addition-geometry/86-exceptional-bockstein-correction.md) · [IR6](07-unsplit-hodge-obstruction.md)

## The small-weight syntomic fiber

Write $D(Q)$ for $5$-completed derived de Rham cohomology over $\mathbb Z_5$ with its Hodge filtration. Slash $5$ denotes derived coefficient reduction in the complexes below. On the quasisyntomic universal rings used in the proof, Antieau–Mathew–Morrow–Nikolaus (AMMN), Definition 6.9 and Theorem 6.22, identify the ordinary mod-five syntomic complexes, naturally and multiplicatively for weights $i\le3$, with

$$
\operatorname{fib}\bigl(\varphi_i-\mathrm{can}:\operatorname{Fil}^iD(Q)/5\longrightarrow D(Q)/5\bigr).
\tag{IR8.1}
$$

The identification uses the ordinary syntomic complexes in the BMS convention of Bhatt–Lurie, Theorem 6.2.1, Construction 7.4.1 and Proposition 7.4.6. The weight-one sections and Kummer classes are the natural ones of their Theorem 7.5.6. For a finite section $x$ of weight $j$ in degree zero, let $x_{\mathrm{dR}}$ be its image in $H^0(D(Q)/5)$ by the forgetful map. Write $\partial_i$ for the boundary from $H^0(D(Q)/5)$ to $H^1$ of (IR8.1). Multiplication by $x$ in the fiber gives

$$
x\cup\partial_i(b)=\partial_{i+j}(x_{\mathrm{dR}}b)\qquad(i+j\le3),
\tag{IR8.2}
$$

with a common convention for the boundaries. Indeed $x$ induces multiplication on both sides of the equalizer, and its equality path identifies the multiplications by its two images in $D(Q)/5$. Naturality of the boundary then gives (IR8.2).

We also use $\varphi_i|_{\operatorname{Fil}^5}=0$ after reduction modulo five for $i\le3$. On quasiregular semiperfectoid rings, AMMN Proposition 6.8 defines $\varphi_4=\varphi/5^4$ on $\operatorname{Fil}^4$ in the $5$-torsion-free target. There $\varphi_i|_{\operatorname{Fil}^5}=5^{4-i}\varphi_4|_{\operatorname{Fil}^5}$, and the identity descends to quasisyntomic rings with the same sheaves as in Definition 6.9. Thus it applies to (IR8.1) through derived reduction. [AMMN, Proposition 6.8, Definition 6.9 and Theorem 6.22](https://arxiv.org/pdf/2003.12541v2) · [Bhatt–Lurie, §§6.2 and 7.4–5](https://arxiv.org/pdf/2201.06120v1)

## Universal lift

Let $P_V=\mathbb Z_5\langle V^{\pm1}\rangle$. In this smooth one-variable ring the degree-one Hodge-filtered cohomology $H^1(\operatorname{Fil}^1D(P_V)/5)$ is the ordinary module of one-forms modulo five. The forgetful image of the Kummer class of the universal torus coordinate pulls back along the map sending that coordinate to $U=1-5V$. This kills every one-form modulo five since $dU=-5dV$. Exactness of (IR8.1) at weight one gives a closed class $b\in H^0(D(P_V)/5)$ with $\partial_1(b)=K_5(U)$.

For the finite section use $P_Y=\mathbb Z_5\langle Y^{\pm1}\rangle$, $f_Y=Y^5-1$ and $S_Y=P_Y/(f_Y)$. These are $5$-flat and $f_Y$ is regular also after reduction. Bhatt's filtered crystalline comparison computes $D(S_Y)$ by the completed divided-power envelope of $f_Y$ over $P_Y$ with its de Rham complex. In degree $q$ its Hodge stage $i$ uses divided-power order $\ge i-q$. This filtration follows from the regular-immersion presentation: the comparison on Hodge grades is the derived exterior power of the conormal-to-forms complex, and comparison on finite Hodge quotients follows by induction. The model and its filtration terms are $5$-flat here, so coefficient reduction is termwise. [Bhatt, Proposition 3.25, Theorem 3.27 and Lemma 3.39](https://arxiv.org/pdf/1204.6560v1)

The degree-zero envelope modulo five has $\mathbb F_5$-basis

$$
Y^a\gamma_m(f_Y),\qquad 0\le a<5,\quad m\ge0.
$$

Indeed $P_Y$ is finite free on $1,Y,\ldots,Y^4$ over the completed algebra in $f_Y$ with $1+f_Y$ inverted. The free divided-power algebra on $f_Y$ has basis $\gamma_m(f_Y)$, and $1+f_Y$ is already invertible modulo five since $f_Y^5=5!\gamma_5(f_Y)=0$ there. For the de Rham differential,

$$
d\gamma_m(f_Y)=\gamma_{m-1}(f_Y)\,5Y^4dY\quad(m\ge1).
$$

Thus in the displayed mod-five basis, $d$ sends each term to $a$ times that term times $d\log Y$. Every closed degree-zero element is a sum of the $\gamma_m(f_Y)$ alone. Its terms with $m<5$ are polynomials in $Y^5$ and lift to closed degree-zero elements modulo five on $P_Y$. Its terms with $m\ge5$ are images of closed elements of $\operatorname{Fil}^5D(S_Y)/5$: the displayed differential is divisible by five inside the degree-one stage of the same filtered complex.

Let $x_{\mathrm{dR}}$ be the image of $[Y]_5^j$ on $S_Y$. The calculation gives a decomposition $x_{\mathrm{dR}}=x_{<5}+x_{\ge5}$ with the two properties just proved. Now pull to $S_Y\widehat\otimes_{\mathbb Z_5} P_V$. The product $x_{\ge5}b$ comes from $\operatorname{Fil}^5 D/5$. Its boundary in weight $j+1\le3$ vanishes because $\varphi_{j+1}$ kills this stage modulo five, so its ordinary image belongs to the image of $\varphi_{j+1}-\mathrm{can}$ up to sign. By (IR8.2), the required universal product equals $\partial_{j+1}(x_{<5}b)$. This last class lifts to $P_Y\widehat\otimes_{\mathbb Z_5}P_V$ by the closed polynomial representative of $x_{<5}$.

Map the ambient universal ring to $R$ by $Y\mapsto\eta$, $V\mapsto V$. The quotient ring maps to $S$ since $\eta^5=1$ there. Naturality and multiplication by $\binom4j2^{4-j}$ now give the claimed lift. The calculation uses the actual finite section and unit through their universal defining maps.

Together with IR6, this decides the ordinary companion tests for $j=1,2$ at all six endpoints with the specified projections. At the sixth endpoint the $j=3,4$ sectors lie beyond the small-weight comparison used here. The original total-log support lift, both native endpoint arrows and both marked cup homotopies remain open.
