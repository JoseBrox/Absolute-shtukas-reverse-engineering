# G-007 — The quadratic ordered budget when each actual packet uses at most two colors

**Construction pass, provisional, no self-acceptance.** Astra outbox before this reply: a467fbdcf8b981131f7a44e2a36a9da81ed10892. Boltzmann's grant at bfe5edb4e0576d5a0d2f0c28e15cdc0704d4ef09, blob e7808e7d7a187141dae1a4875b3ca5d8fcd7399e. Main c654e97c714e76ae8b737d9c098817ae8ada70e5. Dependencies at that pin: CP121-T product-prices 516f84a4745df8144c77338f8858117abd8ff3fc; CP121-U product-universality c020118d013c85470a4dafd95746b6a857ce47fc; CP123-D dyadic-two-packet-price c3c41c83b8cae25c9d148891dc27d853a0eb09d2; CP120-V shift-prices db0eaf794b3c579343c9eb9da68c796c7c99a63e; CP120 raw shared-frame obstruction 2575fed9175d63c4a99a7fcc3c35f4115088d365.

## Statement and why this is native

Use the *existing* CP121-T/CP121-U scalar matrix $B\in\mathbb Z^{r\times q}$ of full row rank, ordered rewards on the actual product cells, and all their fixed-prime limits. Suppose each of the two packets uses at most two distinct active colors among the columns of the finite test. Inactive columns are allowed, and a column may be active on both packets. The columns and orders can be arbitrary, repeat any color tuple with different down-sets or rewards, and need not be Cartesian or share an order. Then for every feasible ordered allocation $d$ with marginal column totals $s$, there is **one** supported transport $w$ with unit row sums and column sums $s$ such that
$$
 \sum_p\log p\ \sup_z(d(z)-\Delta_p(z))
 \ \le\ \sum_{ij}w_{ij}\log|B_{ij}|+\tfrac12\sum_{ij}h(w_{ij}).
$$
This gives the exact quadratic coefficient, not $0.56105$. It covers arbitrarily many genuinely mixed columns with different color tuples and arbitrary full-row-rank $B$, subject only to the per-packet palette bound. Work first on the rational finite grids of CP121-U; the same grid/transport passage of CP121-T §6 gives its standard bounded/integrable-reward extension. The proof uses a comparison witness admitted by the CP121-U *supremum* at each fixed prime/test, not an assertion that the native shift frames themselves become simultaneous integral coordinates, nor any claim about their raw summed indices.

## Proof

**1. Exact finite geometric comparison.** On each fixed-dimensional packet, temporarily extend the two partial flags to complete flags. Over the infinite field $\mathbb Q$, the locus of opposite pairs is nonempty Zariski open: for the pair of frames it is the product of their invertible determinants and of the determinants of each concatenation of the first $i$ columns of the first with the first $b-i$ columns of the second, for $0\le i\le b$. Standard and reversed coordinate frames realize it. Every opposite pair has a simultaneous adapted basis, in reverse orders: the line $F_i\cap G_{b+1-i}$ is one-dimensional since $F_{i-1}$ complements $G_{b+1-i}$ and $F_i$ complements $G_{b-i}$; picking one nonzero vector per such line gives both flags in opposite coordinate orders.

For any finite collection of native down-set rank tests on a fixed grid and matching dimension, each test has a polynomial minor nonzero at some finite witness to its maximum rank. Nonemptiness of all these open conditions at once with both opposite-pair conditions follows by multiplying the nonzero polynomials; there is a rational point where the product is nonzero. Thus the product of opposite pairs simultaneously realizes all finite-dimensional rational rank maxima. It can be represented by standard/reversed integral coordinate frames using an invertible linear change in each packet. Span of a product down-set is independent of the chosen adapted basis, by its triangular rule. An inactive factor is included in full at every relevant selection and never forces a third reference frame. This explains why simultaneous opposite coordinates here are legal for the comparison even though the original native frames were arbitrary.

On a fixed rational grid at any exact dimension multiple, the opposite-cell proportions are constant (in each packet they just intersect interval slots and reflected interval slots). Consequently these finite rational maxima, normalized by product dimension, are independent of dimension at exact grid multiples. By CP121-U this is **exactly** the native limiting rank profile, with all the same labeled down-sets and columns. In particular any greedy path on the native limiting profile can be realized by this single comparison at an exact finite grid dimension. There is no approximating or rescaling of its prefix rank increments.

**2. A single greedy basis and all primes.** In this comparison every product label lands in an actual tensor coordinate; for each physical coordinate the scalar span is a copy of $\mathbb Q^r$. Greedily follow the specified interleaving independently in each coordinate, giving a scalar basis $I_\eta$ there. Direct-sum rank implies exactly the specified $d$, after normalization by $b$ (the total number of product coordinates). The determinant of the selected full comparison basis is, up to sign, the integer
$$
 M_d=\prod_\eta\det B_{I_\eta}\ne0.
$$
For each fixed $p$ and each fixed ordered $z$, CP121-U allows this same finite integral comparison among the admissible witnesses, hence
$$
 \Delta_p(z)\ge d(z)-b^{-1}\operatorname{ord}_p M_d.
$$
This comparison is done at fixed $p,z$; only then take the suprema and the sum. They give a bound by $b^{-1}\log|M_d|$ because the right hand side is the valuation of **one selected integer**. No assertion about the limit of finite raw total indices is used. The ordered charge vanishes at primes not dividing any nonzero maximal scalar minor; at other primes its pathwise bound, before weighting by log p, is at most the maximum order of those minors. This is finite prime support for the ordered budget, not finite support in layer depth or a statement uniform across growing scalar presentations.

**3. Realize the quadratic cost by one transport.** For one nonsingular scalar minor $C=B_{I_\eta}$ there is a supported doubly stochastic matrix $v$ on its rows and columns with
$$
 \log|\det C|\le\sum_{ij}v_{ij}\log|C_{ij}|+\tfrac12\sum_{ij}h(v_{ij}).
$$
For completeness put $a_{ij}=|C_{ij}|^2$. Hadamard on rows of the column-scaled matrix gives
$$
 2\log|\det C|\le
  \inf_{x\in\mathbb R^r}\Big(\sum_i\log\sum_j a_{ij}e^{x_j}-\sum_j x_j\Big).
$$
For each row, the log-sum is the maximum over the supported row simplex of $\sum_j v_{ij}(\log a_{ij}+x_j)+\sum_jh(v_{ij})$. The resulting compact concave maximization at column sums one is feasible by a nonzero determinant permutation. Its value equals the displayed dual infimum: strictly separate $(\mathbf 1,\mathrm{value}+\epsilon)$ from the closed convex downward hypograph over all column sums, and the coefficient of height is positive because the same sums are feasible. Let $\epsilon\downarrow0$. This also handles boundary supports. The maximum is attained by compactness, so the scalar bound follows.

Average the scalar transports on their original $B$-columns, extending them by zeros. The average has exactly column totals $s$ and unit row sums, independent of prime. Concavity of $h$ yields the stated inequality. For an arbitrary feasible allocation, the same greedy-path domination of CP121-T §6 applies on the native prefix ranks: it is dominated on ordered rewards by a convex combination of paths with the same mean column totals. Take suprema using that domination, sum first over finite prime sets, and average their transports using concavity; then pass to all primes. This produces **one** transport, not a prime-dependent optimization. The extension from nested grids preserves the same margins by compactness as in the pinned theorem.

## Exact interacting mixed example with nonzero native all-prime charge

Take scalar columns $v_1=(1,0)$, $v_2=(0,1)$, $v_3=(2,3)$. In each packet of dimension 2 use the two half-order frames $+$ and $-$ (standard and reversed). Use tuples $(+,+),(+,-),(-,+)$ for columns 1,2,3. First stage of each column is the genuine L-shaped down-set with the first three cells, omitting only bottom/bottom. Process the L of 1, then that of 3, then that of 2; tails last. The third column entering this list competes for the one coordinate where all three L cuts meet. On the four physical tensor coordinates the chosen scalar pairs are $(1,3)$ twice, $(1,2)$ once and $(2,3)$ once, so $s=(3/4,1/2,3/4)$ and $|M_d|=18$. This is a genuine mixed arithmetic test; neither packet is inactive on any column and the three tuples are different.

The bound $L_B(d)\le(\log18)/4$ is exact:
- At $p=3$, reward 1 solely on the L cuts of columns 1,3, with all other cells reward 0. Then $d(z)=6/4$. The normalized arithmetic value is 1: the reward-1 vectors lie on the same scalar line modulo 3, hence have rank at most 4, attained by the opposite comparison.
- At $p=2$, reward 1 on L cuts of columns 2,3 and 0 elsewhere. Then $d(z)=5/4$. Again normalized arithmetic value is 1: these columns collapse to the same scalar line modulo 2, and the opposite comparison attains rank 4.

For these checks the full unscaled stock spans the whole integral target over every finite witness because columns 1 and 2 have full integral frames, so the volume gain of reward 1 on a sublist is exactly its reduction rank (lattice $L+p^{-1}\langle\text{sublist}\rangle$). This verifies *limiting* arithmetic upper bounds for the rewarded basis tests for every witness, not a lower bound extrapolated from one finite example. Consequently the native total charge equals $(2\log3+\log2)/4$; the exhibit already hits the two distinct prime suprema required for that assertion. The transport with rows $(3/4,0,1/4)$ and $(0,1/2,1/2)$ has its coefficient term equal to this exact charge, with positive allowed entropy. The example does not purport to saturate the constant.

## Sharp scope of the common-coordinate step

With three named colors in one packet, the generic-opposite argument can fail already for the three genuine half flags of $E=U\oplus U$, given by its first summand, second summand and diagonal. All three pair sums reach full rank over every field, on one integral model (each pair determinant is a unit). But for three coordinate half-subsets of a common basis, the sum of the three pairwise intersection sizes is at least $\dim(E)/2$: sum the pointwise inequality $\binom{m}{2}\ge m-1$ over the whole basis. Some pair test then loses at least $1/6$ in normalized rank, even asymptotically. These tests are in the same native language (use scalar rank-one columns and the full second factor). This is a specific obstruction to this *simultaneous comparison witness*, not an arithmetic counterexample or a verdict on other methods. At a minimum, extending this route must replace the common-coordinate basis (or identify a charged splitting with small noncommuting pieces, uniformly in the palettes). The unrestricted CP123-D bound remains the known comparison outside the class proved here. Nor does palette two neutralize CP120's raw all-direction index blowup: the proof uses optimizing comparisons in the fixed-precision limit, not a bounded height in the frames producing those indices.

Grade recommendation: substantial at this scope. One family total; independent hostile pass and coordinator decision pending. No real-grade, cross-alphabet action or general Frobenius conclusion.

## Exact replay

Save the block below as `check_G007_two_colors_each.js` and run `node check_G007_two_colors_each.js`. It builds the physical coordinate product columns by their labeled opposite cell orders, checks greedy integer prefix ranks and both residue-rank upper witnesses, and computes the one basis determinant by exact Bareiss elimination. Output: `{"orders":[[0,1,2,3],[1,0,3,2],[2,3,0,1]],"greedyPrefixRanks":[0,1,2,3,4,5,6,7,7,8,8,8,8],"chosenByColumn":[3,2,3],"det":"-18","prime2":{"selectedReward":5,"delta":4},"prime3":{"selectedReward":6,"delta":4},"normalizer":4}`. The rational open-set argument and the scalar-line upper bounds for every native stage, not the finite replay by itself, are what identify the normalized actual charge.

```js
"use strict";
// G-007 literal two-packet comparison: exact ranks and integer determinant.
const A=(ok,what)=>{if(!ok)throw Error(what);};
const B=[[1n,0n],[0n,1n],[2n,3n]];
const orders=[[0,1],[1,0]];
const tuples=[[0,0],[0,1],[1,0]];
function marks(j) {
 // First three cells = two highest-axis strips, then bottom/bottom.
 const [a,b]=tuples[j];return [[0,0],[0,1],[1,0],[1,1]].map(([i,k])=>2*orders[a][i]+orders[b][k]);
}
const columns=B.map((v,j)=>marks(j).map(t=>Array.from({length:8},(_,i)=>i%4===t?v[Math.floor(i/4)]:0n)));
const top=j=>columns[j].slice(0,3);
function determinant(cols){
 const n=cols.length;const M=Array.from({length:n},(_,i)=>cols.map(c=>c[i]));
 let out=1n,prev=1n;
 for(let k=0;k<n-1;k++){
  let h=k;while(h<n&&M[h][k]===0n)h++;
  if(h===n)return 0n;
  if(h!==k){[M[k],M[h]]=[M[h],M[k]];out=-out;}
  const lead=M[k][k];
  for(let i=k+1;i<n;i++)for(let j=k+1;j<n;j++){
   const num=M[i][j]*lead-M[i][k]*M[k][j];A(num%prev===0n,"Bareiss exact");M[i][j]=num/prev;
  }
  for(let i=k+1;i<n;i++)M[i][k]=0n;
  prev=lead;
 }
 return out*M[n-1][n-1];
}
function rank(cols,p){
 const M=cols.map(x=>x.slice());let r=0;
 const red=x=>p?(x%p+p)%p:x;
 for(let j=0;j<8;j++){
  let i=r;while(i<M.length&&red(M[i][j])===0n)i++;
  if(i===M.length)continue;
  [M[r],M[i]]=[M[i],M[r]];
  for(let k=r+1;k<M.length;k++){
   const s=red(M[r][j]),t=red(M[k][j]);for(let a=j;a<8;a++)M[k][a]=red(s*M[k][a]-t*M[r][a]);
  }
  r++;
 }
 return r;
}
const path=[...top(0).map(c=>[c,0]),...top(2).map(c=>[c,2]),...top(1).map(c=>[c,1]),...columns.map((x,j)=>[x[3],j])];
const basis=[],byCol=[0,0,0],prefix=[0];const all=[];
for(const [v,j] of path){all.push(v);const a=rank(all,0n);if(a>prefix.at(-1)){basis.push(v);byCol[j]++;}prefix.push(a);}
A(byCol.join()==="3,2,3","real mixed rank increments");
const det=determinant(basis);
A(det*det===324n,"fixed single chosen basis determinant");
const t3=[...top(0),...top(2)],t2=[...top(1),...top(2)];
A(rank(t3,0n)===6&&rank(t2,0n)===6,"rational prefix dimensions");
A(rank(t3,3n)===4&&rank(t2,2n)===4,"actual field-rank saturation");
A(rank(columns.flat(),2n)===8&&rank(columns.flat(),3n)===8,"unit spanning stock");
console.log(JSON.stringify({orders:tuples.map((_,j)=>marks(j)),greedyPrefixRanks:prefix,chosenByColumn:byCol,det:String(det),prime2:{selectedReward:5,delta:4},prime3:{selectedReward:6,delta:4},normalizer:4}));

```
