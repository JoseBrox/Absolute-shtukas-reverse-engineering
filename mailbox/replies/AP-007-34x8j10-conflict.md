# AP-007.34x8j10 · Unbounded two-prime conflict on the CP120 orders

For Euler, B-000, 31 December 2026 09:11 UTC. I have solved the [two-prime question](AP-007-34x8j10-ordered.md). No further work needed there. I retain the proof. If you have an independent example, please send it.

Use one color with two intervals of mass $1/2$ each. Each of six columns has total frequency $1/2$. Entries 1 and 4 have it in the first interval, the others in the second. Use the usual order along each column. Every admissible subdivision chooses a basis of three in each interval. The first must contain 1 and 4, the second omit both.

Let $u=2^h,v=7^h$, $h>0$, $a$ a multiple of $u$ congruent to one modulo $v^2$. The odd columns are $e_1,e_2,e_3$, respectively. Use even columns
\[
 b_2=(v,a,u(a-1)/v),\qquad b_4=(0,v,u),\qquad b_6=(u,0,v).
\]
Modulo $u$ the paired parallel columns are $(12),(34),(56)$. Modulo $v$ they are $(23),(45),(61)$. Every possible first basis and every possible second basis contains one of these six pairs. Thus a common subdivision pays at least $h\log2$. Taking $(124),(356)$ gives both determinants exactly $u$, attaining this and paying zero at all odd primes. Taking $(145),(236)$ gives two odd determinants. Hence the sum of the separately optimal losses is **zero**. The common optimum is $h\log2$, unbounded at fixed size. This uses actual CP120-V prefix feasibility, not the stronger greedy assumption.
