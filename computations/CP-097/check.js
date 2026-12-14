// CP-097 exact finite lattice column comparison checks; no released Lean kernel replay.
function audit(){
const ok=(b,msg)=>{if(!b)throw Error(msg||"assert")};
const abs=x=>x<0n?-x:x;
function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a}
function det(A){if(!A.length)return 1n;let s=0n;for(let j=0;j<A.length;j++)s+=(j%2?-1n:1n)*A[0][j]*det(A.slice(1).map(row=>row.filter((_,k)=>k!==j)));return s}
function comb(n,k){let out=[];function go(i,a){if(a.length===k){out.push(a);return}for(let j=i;j<=n-k+a.length;j++)go(j+1,[...a,j])}go(0,[]);return out}
function index(cols,r){let g=0n;for(const rows of comb(r,cols.length)){g=gcd(g,det(rows.map(j=>cols.map(c=>c[j]))))}return g}
function perm(a){if(a.length===0)return [[]];return a.flatMap((x,i)=>perm(a.filter((_,j)=>j!==i)).map(y=>[x,...y]))}
const tall={fullCases:0,coordinateLayers:0,stageIndexIdentities:0,weightedMarginalChecks:0,permanentBounds:0,exactEntropyCertificates:0,counterexamples:0};
function check(r,d,init,V){
const all=Array.from({length:r},(_,j)=>Array.from({length:r},(_,i)=>BigInt(i===j))).concat(V);
let shapes=Array(all.length).fill(0),numer=Array.from({length:r},()=>Array(all.length).fill(0)),total=1n,Ps=[];
let W=Array.from({length:r},()=>Array(all.length).fill(0));
let layers=[];
for(let ell=0;ell<d;ell++){
 let ids=Array.from({length:r},(_,j)=>j).filter(j=>(init[j]>>ell)&1);
 let cols=ids.map(i=>all[i]),g=index(cols,r),p=1n;ok(g===1n,"initial primitive");
 for(let i=r;i<all.length;i++){if(cols.length===r)break;let newg=index([...cols,all[i]],r);if(newg===0n)continue;ok(newg%g===0n,"relative index");p*=newg/g;ids.push(i);cols.push(all[i]);g=newg;tall.stageIndexIdentities++;}
 if(cols.length!==r)return;
 ok(p===abs(det(Array.from({length:r},(_,j)=>cols.map(c=>c[j])))),"telescoping");
 let terms=perm(ids).map(t=>[t,t.reduce((m,i,j)=>m*abs(all[i][j]),1n)]).filter(x=>x[1]!==0n);
 let P=terms.reduce((s,x)=>s+x[1],0n);ok(P>=p,"permanent");
 let num=Array.from({length:r},()=>Array(all.length).fill(0n));
 for(const [t,u] of terms)t.forEach((i,j)=>{num[j][i]+=u});
 for(let j=0;j<r;j++)ok(num[j].reduce((s,z)=>s+z,0n)===P,"row");
 for(let i=0;i<all.length;i++)ok(num.reduce((s,row)=>s+row[i],0n)===(ids.includes(i)?P:0n),"column");
 // A support-matching (permutation) probability distribution gives the bound.
 // For an exact small arithmetic certificate of entropy subadditivity:
 // P^P * prod_{j,i} num[j,i]^num[j,i] <= P^(r P)*prod_terms u^u.
 // This is equivalent to H(permutation)<=sum H(row) after raising to P.
 if(P<=80n){
 let left=P**P,right=P**(BigInt(r)*P);
 for(const row of num)for(const u of row)if(u)left*=u**u;
 for(const [,u] of terms)right*=u**u;
 // H(Perm) = log P - sum u log u / P.
 // inequality log P - sum u log u/P <= r log P - sum num log num/P.
 // left as written and right as written match.
 ok(left<=right,"entropy subadditivity");tall.exactEntropyCertificates++}
 ids.forEach(i=>shapes[i]++);total*=p;Ps.push(P);layers.push(num);tall.coordinateLayers++;tall.permanentBounds++;
}
if(layers.length!==d)return;
let denom=Ps.reduce((s,z)=>s*z,1n);
let Wnum=Array.from({length:r},(_,j)=>Array.from({length:all.length},(_,i)=>layers.reduce((s,num,l)=>s+num[j][i]*(denom/Ps[l]),0n)));
for(let j=0;j<r;j++){ok(Wnum[j].reduce((s,z)=>s+z,0n)===BigInt(d)*denom);for(let i=0;i<all.length;i++)ok(all[i][j]!==0n||Wnum[j][i]===0n);tall.weightedMarginalChecks++}
for(let i=0;i<all.length;i++){ok(Wnum.reduce((s,row)=>s+row[i],0n)===BigInt(shapes[i])*denom);tall.weightedMarginalChecks++}
tall.fullCases++;return {total:total.toString(),r,d,shapes,weightsNumerators:Wnum.map(row=>row.map(String)),weightsDenominator:String(denom*BigInt(d)),permanents:Ps.map(String)};
}
let seed=513951;function next(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
for(let r=1;r<=4;r++)for(let d=1;d<=4;d++)for(let k=0;k<110;k++){
let init=Array.from({length:r},()=>next(1<<d));
let V=Array.from({length:r+2},()=>Array.from({length:r},()=>BigInt(next(7)-3)));
check(r,d,init,V);
}
const example=check(3,4,[3,5,8],[[2n,1n,1n],[1n,3n,2n],[1n,1n,5n]]);
// U1=e1, U2=e1+N e2 in two-dimensional E, add (1,1)E.
// determinant N; released row-entropy bound 2 log 2, normalized defect log N/2.
// Compare N>16 exactly, not numerically.
for(let N=17n;N<=256n;N++){let cols=[[1n,0n,0n,0n],[0n,0n,1n,N],[1n,0n,1n,0n],[0n,1n,0n,1n]];
ok(abs(det(Array.from({length:4},(_,j)=>cols.map(c=>c[j]))))===N&&N>16n,"nonaligned failure");tall.counterexamples++}
return {tall,example}
}
console.log(JSON.stringify(audit(),null,2));
