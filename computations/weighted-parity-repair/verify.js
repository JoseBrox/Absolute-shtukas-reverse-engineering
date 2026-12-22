#!/usr/bin/env node
// AP26K original finite diagram replay, no dependencies; run: node verify-ap26k-rare-weight-parity.js
// Tested counts: 36 diagrams; 5874 pairs, 56 shifted-slice repairs, 634 lifted parity repairs;
// 162 ordinary-depth raw/pair/repaired cap comparisons. The two deliberately poor cases
// are included in these counts and are not asserted repaired. Each triple is [raw,before,after].
// All matrix computations are exact integers: only the fixed small d=2,14 diagrams are used,
// with prime-power reduction controlled before modular products.

const range=n=>Array.from({length:n},(_,i)=>i), words=n=>range(n).reduce(w=>w.flatMap(x=>[-1,0,1].map(y=>[...x,y])),[[]]);
const binary=n=>range(n).reduce(w=>w.flatMap(x=>[...[0,1].map(y=>[...x,y])]),[[]]);
const sum=w=>w.reduce((a,b)=>a+b,0), sig=w=>w.reduce((a,b)=>a+Number(b!==0),0)%2;
const tensor=(x,y)=>x.flatMap(a=>y.map(b=>a*b)), prod=A=>A.reduce((r,x)=>tensor(r,x),[1]);
const basis=(d,a)=>a===-1?[[1,0,0],[0,1,0]]:a===0?[[1,0,0],[0,0,1]]:[[1,0,d],[0,1,1]];
const coeff=(w,a)=>[w[0],a===0?w[2]:w[1]];
const inter=(d,a,b)=>a===b?basis(d,a):a+b===-1?[[1,0,0]]:a+b===0?[[1,-d,0]]:[[1,0,d]];
const orig=(d,a,v)=>{let [v1,v2,v3,t]=v,P=[v1,v2,v3,t,0],Q=[v3,v1+v3,v2,0,t+d*(v1+v3)];return a===-1?P:a===0?Q:P.map((x,j)=>x+Q[j]);};
const inverse=(d,a,v)=>{let [w1,w2,w3,x,y]=v;return a===-1?[w1,w2,w3,x]:a===0?[w2-w1,w3,w1,y-d*w2]:[w2-w3,w2-w1,w1-w2+w3,x];};
function rationalRank(rows) {
 const basis=[];
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a;};
 for (const row of rows) {
  let v=row.map(BigInt);
  for (const [j,u] of basis) {
   if(v[j]===0n)continue;
   const a=u[j],b=v[j];
   v=v.map((x,k)=>a*x-b*u[k]);
   const g=v.reduce(gcd,0n);
   if(g>1n)v=v.map(x=>x/g);
  }
  const j=v.findIndex(x=>x!==0n);
  if(j<0)continue;
  const g=v.reduce(gcd,0n);
  if(g>1n)v=v.map(x=>x/g);
  basis.push([j,v]);
  basis.sort((a,b)=>a[0]-b[0]);
 }
 return basis.length;
}
function modImageLen(rows,n,p,h){
 const q=p**h,mod=x=>(x%q+q)%q,A=[...new Map(rows.map(r=>r.map(mod)).filter(r=>r.some(x=>x)).map(r=>[r.join(','),r])).values()];
 const val=x=>{if(!x)return h;let s=0;while(x%p===0){x/=p;s++;}return s;};
 let out=0;
 for(let r=0;r<A.length&&r<n;r++){
  let best=h,bi=-1,bj=-1;
  for(let i=r;i<A.length;i++){for(let j=r;j<n;j++){let v=val(A[i][j]);if(v<best){best=v;bi=i;bj=j;if(!v)break;}}if(!best)break;}
  if(bi<0)break;
  [A[r],A[bi]]=[A[bi],A[r]];for(let row of A)[row[r],row[bj]]=[row[bj],row[r]];
  let pivot=p**best,unit=A[r][r]/pivot,iv=1;while(mod(iv*unit)!==1)iv++;
  for(let j=r;j<n;j++)A[r][j]=mod(iv*A[r][j]);
  for(let i=r+1;i<A.length;i++){let c=A[i][r]/pivot;if(!Number.isInteger(c))throw Error('not divisible');if(c)for(let j=r;j<n;j++)A[i][j]=mod(A[i][j]-c*A[r][j]);}
  out+=h-best;
 }
 return out;
}
function pairs(d,L,A,local=false){
 let result=[];
 for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++){
  const x=L[i],y=L[j];if(local&&x.filter((s,k)=>s!==y[k]).length>2)continue;
  const ex=A.map(s=>inter(d,x[s],y[s])).reduce((r,V)=>r.flatMap(t=>V.map(x=>[...t,x])),[[]]);
  for(let f of ex){
   let a=prod(f.map((z,k)=>coeff(z,x[A[k]]))),b=prod(f.map((z,k)=>coeff(z,y[A[k]])));
   let data=[];
   a.forEach((v,f)=>{if(v)data.push([v,x,f]);});b.forEach((v,f)=>{if(v)data.push([-v,y,f]);});result.push(data);
  }
 }
 return result;
}
function indexOfMask(A,J){return A.reduce((s,j)=>2*s+Number(J.includes(j)),0)}
function slotWord(n,I,ext,pat){let x=0,y=0;return range(n).map(j=>I.includes(j)?pat[x++]:ext[y++])}
function parityRepairs(d,n,A,C){
 const W=words(n).filter(w=>sig(w)===0),out=pairs(d,W,A,true);
 for(let m=0;m<2**A.length;m++){
  const J=A.filter((_,i)=>m>>i&1),B=range(n).filter(i=>!J.includes(i)); 
  if(B.length){
   const buffer=B[0];
   for(let j of J)for(let w of words(J.length-1)){
    let g=[];for(let [c,a] of [[1,1],[-1,-1],[-1,0]]){
     let z=0,W=range(n).map(i=>i===j?a:J.includes(i)?w[z++]:0);W[buffer]=sig(W)?-1:0;g.push([c,W,indexOfMask(A,J)]);
    }out.push(g);
   }
  }else if(n>=2){
   for(let i of J)for(let j of J)if(i<j)for(let e of words(n-2)){
    if(!sig(e))out.push([[1,[0,0]],[-1,[1,1]],[1,[1,-1]],[1,[-1,1]],[-1,[-1,-1]]].map(([c,p])=>[c,slotWord(n,[i,j],e,p),m]));
    if(n%2&&e.every(x=>x))out.push([[1,[0,1]],[-1,[0,-1]],[-1,[1,0]],[1,[-1,0]]].map(([c,p])=>[c,slotWord(n,[i,j],e,p),m]));
   }
  }
 }
 return out;
}
function shiftedRepairs(n,A,C,b){
 const out=[];
 for(let mk=0;mk<2**A.length;mk++){
  const I=A.filter((_,i)=>mk>>i&1),m=n-I.length,F=range(n).filter(j=>!I.includes(j)&&j!==C[0]);
  function add(S,e,pat){
   let needed=pat.map(([c,x])=>b-sum(e)-sum(x)),fixed=Math.max(-m+1,Math.max(...needed)-1);
   if(fixed>Math.min(m-1,Math.min(...needed)+1))throw Error('shift pad');
   let g=[];
   pat.forEach(([c,x],k)=>{let z=0,U=rngN(n);for(let j of I)U[j]=S.includes(j)?x[S.indexOf(j)]:e[z++];
      F.forEach((j,i)=>{if(i<Math.abs(fixed))U[j]=Math.sign(fixed);});U[C[0]]=needed[k]-fixed;
      if(sum(U)!==b||Math.abs(U[C[0]])>1)throw Error('not shifted');g.push([c,U,indexOfMask(A,I)]);});
   out.push(g);
  }
  function rngN(n){return Array(n).fill(0)}
  for(let i of I)for(let e of words(I.length-1))if(Math.abs(sum(e)-b)<=m-1)add([i],e,[[1,[1]],[-1,[0]],[-1,[-1]]]);
  for(let i of I)for(let j of I)if(i<j)for(let e of words(I.length-2)){
   const s=sum(e)-b;
   if(s===m-1)add([i,j],e,[[1,[0,1]],[1,[-1,1]],[-1,[1,0]],[-1,[1,-1]]]);
   if(s===m)add([i,j],e,[[1,[0,-1]],[1,[-1,1]],[-1,[-1,0]],[-1,[1,-1]]]);
   if(s===-m+1)add([i,j],e,[[1,[1,-1]],[-1,[0,-1]],[-1,[-1,1]],[1,[-1,0]]]);
   if(s===-m)add([i,j],e,[[1,[1,-1]],[-1,[0,1]],[-1,[-1,1]],[1,[1,0]]]);
  }
 }
 return out;
}
function make(d,n1,n2,A1,A2,poor=false){
 const C1=range(n1).filter(j=>!A1.includes(j)),C2=range(n2).filter(j=>!A2.includes(j)),r=Math.floor(n1/2)+1;
 const W1=words(n1).filter(w=>sig(w)===0),W2=words(n2),W=W1.flatMap(x=>W2.filter(y=>sum(x)+2*sum(y)===0).map(y=>[...x,...y]));
 const A=[...A1,...A2.map(j=>j+n1)],u=A1.length,v=A2.length,k=u+v,block=2**k, l=W.length*block, target=3**k, by=new Map(W.map((w,j)=>[w.join(","),j]));
 const Cout=[];
 for(let a of [-1,0,1]){
  const list=[...basis(d,a).map(([u,x,y])=>[u,0,0,x,y]),[0,1,0,0,0],[0,0,1,0,0]];
  for(let q of list)if(orig(d,a,inverse(d,a,q)).some((x,j)=>x!==q[j]))throw Error('preimage false');
 }
 for(let w of W)for(let q of binary(k)){
  let out=prod(A.map((j,l)=>{let [u,x,y]=basis(d,w[j])[q[l]],h=orig(d,w[j],inverse(d,w[j],[u,0,0,x,y]));return [h[0],h[3],h[4]];}));Cout.push(out);
 }
 let counts={p:0,s:0,b:0}, Pg=[],Rg=[];
 function add(out,g,circ){
  let row=Array(l).fill(0),names=[];
  for(let [c,w,e] of g)if(c){
   if(!by.has(w.join(",")))throw Error('not weighted named');row[by.get(w.join(","))*block+e]+=c;
   names.push(w);
  }
  for(let j=0;j<target;j++)if(row.reduce((s,x,i)=>s+x*Cout[i][j],0))throw Error(JSON.stringify({msg:'false',circ,d,n1,n2,A1,A2,g,j,v:row.reduce((s,x,i)=>s+x*Cout[i][j],0)}));
  if(circ!=='p'&&range(n1+n2).filter(j=>new Set(names.map(w=>w[j])).size>1).length>3)throw Error('nonlocal');
  counts[circ]++;out.push(row);
 }
 for(let g of pairs(d,W,A))add(Pg,g,'p');
 if(!poor){
  for(let w of W1)for(let g of shiftedRepairs(n2,A2,C2,-sum(w)/2))for(let m=0;m<2**u;m++){
   add(Rg,g.map(([q,w2,k])=>[q,[...w,...w2],m*(2**v)+k]),'s');
  }
  let inner=words(v).filter(w=>Math.abs(sum(w))<=1),G=parityRepairs(d,n1,A1,C1);
  for(let g of G)for(let f of inner)for(let m=0;m<2**v;m++){
   const need=g.map(([c,w,k])=>-sum(w)/2-sum(f)),p0=Math.max(-r+1,Math.max(...need)-1);
   if(p0>Math.min(r-1,Math.min(...need)+1))throw Error('mixed pad');
   let L=[];
   for(let i=0;i<g.length;i++){
    let [c,w,j]=g[i],w2=range(n2).map(()=>0);
    A2.forEach((j,i)=>w2[j]=f[i]);
    C2.slice(1,r).forEach((j,k)=>{if(k<Math.abs(p0))w2[j]=Math.sign(p0);});
    w2[C2[0]]=need[i]-p0;if(Math.abs(w2[C2[0]])>1)throw Error('mixed labels');
    L.push([c,[...w,...w2],j*(2**v)+m]);
   }
   add(Rg,L,'b');
  }
 }
 let out={d,n1,n2,A1,A2,len:l,target,...counts,pCaps:{}},actualRank=rationalRank(Cout);
 if(!poor&&actualRank!==target-Number(!C1.length&&n1%2)*(3**v))throw Error('bad expected raw '+actualRank);
 for(let p of d===2?[2]:[2,7]){
  let oo=[];
  for(let h of [1,2,3]){
   let rho=actualRank*h-modImageLen(Cout,target,p,h),
       sigma=(l-actualRank)*h-modImageLen(Pg,l,p,h),
       tau=(l-actualRank)*h-modImageLen([...Pg,...Rg],l,p,h);
   if(rho<0||sigma<0||tau<0||(!poor&&(rho||tau)))throw Error('cap fail');
   oo.push([rho,sigma,tau]);
  }out.pCaps[p]=oo;
 }
 return out;
}

let cases=[];
for(let [n1,n2] of [[0,2],[1,1],[1,2],[2,2]])for(let cm1=0;cm1<2**n1;cm1++)for(let cm2=0;cm2<2**n2;cm2++){
 const A1=range(n1).filter(j=>!(cm1>>j&1)),A2=range(n2).filter(j=>!(cm2>>j&1));
 if(n2-A2.length<Math.floor(n1/2)+1)continue;
 cases.push([n1,n2,A1,A2,false]);
}
cases.push([2,3,[0,1],[2],false],[3,2,[0,1,2],[],false],[1,2,[0],[0,1],true]);
let T={p:0,s:0,b:0,depth:0,fixtures:0},res=[];
for(let d of [2,14])for(let [i,c] of cases.entries()){
 let x=make(d,...c);for(let k of ['p','s','b'])T[k]+=x[k];T.depth+=d===14?6:3;T.fixtures++;
 if(i>=cases.length-3)res.push(x);
}
console.log(JSON.stringify({T,res},null,2));

