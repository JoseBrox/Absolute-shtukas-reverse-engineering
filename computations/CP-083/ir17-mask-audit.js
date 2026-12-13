// CP-083: independent exact modular check of IR17's mask and its limitation.
// Run: node computations/CP-083/ir17-mask-audit.js
// All Number operations have exact integer inputs < 2^53. Binary masks use BigInt.
function audit(){
const M=1024, mod=(x,m=M)=>((x%m)+m)%m, assert=(c,msg="assert")=>{if(!c)throw Error(msg)}, inv=(x,m=M)=>{for(let y=1;y<m;y++)if(mod(x*y,m)===1)return y;throw Error("nonunit")}, eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), mm=(a,b)=>a.map(r=>b[0].map((_,j)=>mod(r.reduce((s,v,i)=>s+v*b[i][j],0)))), im=g=>{let [a,b]=g[0],[c,d]=g[1],v=inv(a*d-b*c);return [[mod(d*v),mod(-b*v)],[mod(-c*v),mod(a*v)]]};
const dual=g=>{let [[a,b],[c,d]]=im(g);return Array.from({length:5},(_,j)=>{let r=[1];for(let i=0;i<4;i++){let [u,v]=i<4-j?[a,c]:[b,d];r=Array.from({length:r.length+1},(_,k)=>mod(u*(r[k]??0)+v*(r[k-1]??0)))}return r})};
const P=[[1,0,0,0,0],[0,0,0,0,1],[1,4,6,4,1],[0,4,0,0,0],[0,0,0,4,0]];
const places=[3,5,7,17,43,0], frames={3:[[0,1],[1,0]],5:[[0,1],[1,-1]],7:eye(2),17:eye(2),43:[[0,1],[1,-1]]};
const parity=x=>{let r=0;while(x){r^=1;x&=x-1n}return r};
function patterns(p,s){
let gs=p?[[[p,0],[0,1]],[[1,2],[0,1]]].map(g=>{let B=mm(frames[p],[[1,0],[0,s]]);return mm(mm(im(B),g),B)}):[[[M-1,0],[0,1]]];
let A;if(p){let F=dual(gs[0]),I=dual(gs[1]),pow=eye(5),sum=eye(5).map(r=>r.map(()=>0));for(let j=0;j<p;j++){sum=sum.map((r,i)=>r.map((v,k)=>mod(v+pow[i][k])));pow=mm(pow,I)}A=eye(5).map((r,i)=>r.map((v,j)=>mod(v-pow[i][j])).concat(F[i].map((v,j)=>mod(v-sum[i][j]))))}else{let D=dual(gs[0]);A=eye(5).map((r,i)=>r.map((v,j)=>mod(v+D[i][j])))}
let bits=[];for(let i=0;i<gs.length;i++){for(let [f,rows] of [[128,eye(5)],[16,P]])for(let r of rows){let row=Array(5*gs.length).fill(0);r.forEach((v,j)=>row[5*i+j]=f*v);if(f===16)bits.push(A.length);A.push(row)}}
let L=eye(A.length),n=A[0].length,rank=0;
for(let k=0;k<n;k++){let best=M,ii=-1,jj=-1;for(let i=k;i<A.length;i++)for(let j=k;j<n;j++){let v=A[i][j],d=v&-v;if(v&&d<best){best=d;ii=i;jj=j}}if(ii<0)break;[A[k],A[ii]]=[A[ii],A[k]];[L[k],L[ii]]=[L[ii],L[k]];for(let r of A)[r[k],r[jj]]=[r[jj],r[k]];let u=inv(A[k][k]/best);A[k]=A[k].map(v=>mod(v*u));L[k]=L[k].map(v=>mod(v*u));for(let i=k+1;i<A.length;i++){assert(A[i][k]%best===0);let q=A[i][k]/best;A[i]=A[i].map((v,j)=>mod(v-q*A[k][j]));L[i]=L[i].map((v,j)=>mod(v-q*L[k][j]))}for(let j=k+1;j<n;j++){assert(A[k][j]%best===0);let q=A[k][j]/best;for(let i=0;i<A.length;i++)A[i][j]=mod(A[i][j]-q*A[i][k])}rank++}
assert(A.every((r,i)=>r.every((v,j)=>i===j||!v)));
let checks=L.slice(rank).map(r=>bits.reduce((a,j,i)=>a|(BigInt(r[j]%2)<<BigInt(i)),0n));
let vals=[];for(let b=0;b<1<<bits.length;b++)if(checks.every(c=>!parity(c&BigInt(b))))vals.push(BigInt(b));return vals
}
let offset=0,positions={},constraints=[];let known={3:[10,11],5:[12,4],7:[6,4],17:[6,0],43:[11,11],0:[2]},bmask=0n,hom={},spaces={};
for(let p of places){positions[p]=offset;let a=patterns(p,1),b=patterns(p,3);assert(a.length===(p?32:4));assert(a.join()==b.join());hom[p]=a.length;spaces[p]=a;for(let x of a)constraints.push(x<<BigInt(offset));known[p].forEach((x,i)=>bmask|=BigInt(x)<<BigInt(offset+5*i));offset+=p?10:5}
const U=[-1,2,3,5,7,17,43],t={3:[96,3440],5:[215,1536],7:[119,3440],17:[119,3440],43:[215,1536]};
function vu(a,b,p){let v=0;while(a%p===0){a/=p;v++}while(b%p===0){b/=p;v--}return [v,mod(a*inv(b,p),p)]}
function pp(a,e,p){let r=1;for(let i=0;i<e;i++)r=r*a%p;return r}
function loc(u,p){if(!p)return [+(u<0)];let [v,a]=vu(u,1,p),[w,b]=vu(...t[p],p);assert(w===1);let bb=1;for(let i=0;i<Math.abs(v);i++)bb=bb*(v>=0?inv(b,p):b)%p;return [+(pp(a*bb%p,(p-1)/2,p)===p-1),mod(v,2)]}
function h2(a,b){let va=0,vb=0;while(a%2===0){a/=2;va++}while(b%2===0){b/=2;vb++}return mod((a-1)/2*((b-1)/2)+va*(b*b-1)/8+vb*(a*a-1)/8,2)}
let columns=[];for(let j=0;j<5;j++)for(let u of U){let z=0n;for(let p of places)loc(u,p).forEach((v,i)=>{if(v)z|=1n<<BigInt(positions[p]+5*i+j)});columns.push(z)}
let bt=Array.from({length:35},(_,i)=>h2(U[i%7],[-10,1,-5,10,1][Math.floor(i/7)]));assert(constraints.every(c=>!parity(c&bmask)));assert(columns.every((c,i)=>parity(c&bmask)===bt[i]));
let target=Array.from({length:35},(_,i)=>Math.floor(i/7)===1?h2(U[i%7],2):0);
let E=constraints.map(r=>[r,0,0n]).concat(columns.map((r,i)=>[r,target[i],1n<<BigInt(i)])),k=0;
for(let j=0;j<offset;j++){let i=E.findIndex(([r],i)=>i>=k&&(r>>BigInt(j)&1n));if(i<0)continue;[E[k],E[i]]=[E[i],E[k]];for(let i=0;i<E.length;i++)if(i!==k&&(E[i][0]>>BigInt(j)&1n)){E[i][0]^=E[k][0];E[i][1]^=E[k][1];E[i][2]^=E[k][2]}k++}
let failure=E.find(([r,b])=>!r&&b);assert(failure&&k===53);let w=failure[2],squareclasses=Array.from({length:5},(_,j)=>U.reduce((p,u,i)=>w>>BigInt(7*j+i)&1n?p*u:p,1)),v=columns.reduce((s,c,i)=>w>>BigInt(i)&1n?s^c:s,0n);
assert(h2(squareclasses[1],2)===1);assert(E.length>0);
let witness={};for(let p of places){let n=p?10:5,z=v>>BigInt(positions[p])&((1n<<BigInt(n))-1n);assert(spaces[p].includes(z));witness[p]=Array.from({length:n/5},(_,i)=>Number(z>>BigInt(i*5)&31n))}
return {homogeneousPatternCounts:hom,verifiedIR17Mask:true,combinedRank:k,d4MaskExists:false,witnessSquareclasses:squareclasses,witnessLocalPatterns:witness}
}
console.log(JSON.stringify(audit(), null, 2));
