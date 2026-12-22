#!/usr/bin/env node
// AP26L finite replay. Standard Node.js; no dependencies.
// Run: node verify-ap26l-two-score-interval-gluing.js
// Counts excluding the separate multi-tight fixture:
// 110592 original affine name/sign assignments (3 accepted),
// 11496 actual buffer preimage checks, 1374 exact integer identities,
// 18 joint-recentering identities, 27 field-span assertions.
function rng(k){return Array.from({length:k},(_,i)=>i)}
function words(k){return rng(k).reduce(a=>a.flatMap(w=>[-1,0,1].map(x=>[...w,x])),[[]])}
const z=w=>w.reduce((s,x)=>s+x,0), t=(x,y)=>x.flatMap(a=>y.map(b=>a*b));
const prod=A=>A.reduce((r,x)=>t(r,x),[1]);
const row=a=>a===-1?[1,0]:a===0?[0,1]:[1,1];
const cart=A=>A.reduce((L,V)=>L.flatMap(x=>V.map(y=>[...x,y])),[[]]);
const pairs=[[-1,0],[0,1]];
const M=(d,a,v)=>{let [v1,v2,v3,t]=v,P=[v1,v2,v3,t,0],Q=[v3,v1+v3,v2,0,t+d*(v1+v3)];return a===-1?P:a===0?Q:P.map((x,j)=>x+Q[j]);};
const inv=(d,a,v)=>{let [u,w2,w3,x,y]=v;return a===-1?[u,w2,w3,x]:a===0?[w2-u,w3,u,y-d*w2]:[w2-w3,w2-u,u-w2+w3,x];};
let preimages=0;
function checkInput(d,a,v){let x=inv(d,a,v),out=M(d,a,x);if(out.some((x,i)=>x!==v[i]))throw Error("bad original lift");preimages++;}
function pad(q,m,u,g){
 let options=u===1?pairs.map(x=>[x]):cart([pairs,pairs]);
 for(let X of options) {
  let labelChoices=cart(X),available=labelChoices.map(z);
  for(let f=-(m-u);f<=m-u;f++){
   if(!q.every(y=>available.includes(y-f)))continue;
   const fixed=rng(m-u).map(i=>i<Math.abs(f)?Math.sign(f):0);
   for(let d of [2,14])for(let [i,p] of X.entries()){
    let a=p.map(x=>g===2?-x:x),v=a.includes(-1)?[1,0,0,0,0]:[1,0,0,0,d];
    for(let j of a)checkInput(d,j,v);
   }
   for(let d of [2,14])for(let j of fixed){let x=g===2?-j:j;checkInput(d,x,[1,0,0,0,x===1?d:0]);}
   return q.map(y=>[...fixed,...labelChoices.find(x=>z(x)===y-f)]);
  }
 }
 throw Error("padding defect "+JSON.stringify({q,m,u}));
}
function rank(rows,p,n){let r=0,mod=x=>(x%p+p)%p,A=rows.map(w=>w.map(mod));for(let j=0;j<n&&r<A.length;j++){let i=r;while(i<A.length&&!A[i][j])i++;if(i===A.length)continue;[A[r],A[i]]=[A[i],A[r]];let u=1;while(mod(u*A[r][j])!==1)u++;for(let k=j;k<n;k++)A[r][k]=mod(u*A[r][k]);for(let z=r+1;z<A.length;z++){let c=A[z][j];if(c)for(let k=j;k<n;k++)A[z][k]=mod(A[z][k]-c*A[r][k]);}r++;}return r}
function test(k,m){
 const l=z(k),bound=2**l, cases=cart(k.map(words));
 function interval(w,g){let ii=g??rng(3);if(!ii.length)return [-Infinity,Infinity];return [Math.max(...ii.map(g=>z(w[g])-m[g])),Math.min(...ii.map(g=>z(w[g])+m[g]))]}
 const labels=cases.filter(w=>{let [a,b]=interval(w);return a<=b;});
 const n=labels.length, key=x=>x.map(y=>y.join(",")).join("|"), ids=new Map(labels.map((w,i)=>[key(w),i])), A=labels.map(w=>prod(w.flat().map(row)));
 const B=rng(3).filter(g=>m[g]<=1);
 let R=[],exact=0,mid=0;
 function add(repair,tgt,mode){
  let r=rng(n).map(()=>0);
  for(let [c,w] of repair){let j=ids.get(key(w));if(j===undefined)throw Error('not admitted');r[j]+=c;}
  for(let j=0;j<bound;j++)if(r.reduce((s,x,i)=>s+x*A[i][j],0))throw Error('not zero');
  for(let g of rng(3)){
   let need=repair.map(([c,w],j)=>tgt[j]-z(w[g])), spread=Math.max(...need)-Math.min(...need);
   if(mode==='cross' && spread>1)throw Error('not adjacent');
   if(mode==='strip' && spread>2)throw Error('too wide');
   if(spread){let p=pad(need,m[g],mode==='cross'?1:2,g);if(p.some((v,j)=>z(v)!==need[j]))throw Error('not actual named');}
   else if(Math.abs(need[0])>m[g])throw Error('outside m');
  }
  R.push(r);exact++;if(mode==='cross')mid++;
 }
 for(let w of labels){
  const [a,b]=interval(w),[u,v]=interval(w,B);let dest=u>0?u:v<0?v:0;
  if(a<=dest&&dest<=b)continue;
  const dir=a>dest?-1:1,cur=dir===-1?a:b,o=dir===-1?1:-1;
  let tight=rng(3).filter(g=>z(w[g])+dir*m[g]===cur), inds=tight.map(g=>w[g].indexOf(o));
  if(tight.some(g=>B.includes(g))||inds.some(j=>j<0))throw Error('no majority');
  const cmb=cart(tight.map(()=>dir===-1?[[1,-1],[1,0]]:[[1,1],[-1,0]]));
  let R0=[[1,w]];for(let m of cmb){let q=w.map(x=>x.slice()),c=-1;m.forEach(([s,x],i)=>{q[tight[i]][inds[i]]=x;c*=s;});R0.push([c,q]);}
  add(R0,[cur,...cmb.map(()=>cur+dir)],'cross');
 }
 for(let g of rng(3))if(m[g]>=2){
  const ext=rng(3).filter(j=>j!==g);
  for(let other of cart(ext.map(j=>words(k[j])))){
   let w=[[],[],[]];ext.forEach((v,j)=>w[v]=other[j]);
   const [u,v]=interval(w,B); if(u>v)continue;
   let b=u>0?u:v<0?v:0;
   if(Math.abs(b)>m[g]||ext.some(j=>Math.abs(z(w[j])-b)>m[j]))continue;
   function lift(I,e,pat){let rr=pat.map(([c,pat])=>{let x=0,y=0,T=w.slice();T[g]=rng(k[g]).map(i=>I.includes(i)?pat[x++]:e[y++]);return [c,T];});add(rr,rr.map(()=>b),'strip');}
   for(let i=0;i<k[g];i++)for(let e of words(k[g]-1))if(Math.abs(z(e)-b)<=m[g]-1)lift([i],e,[[1,[1]],[-1,[0]],[-1,[-1]]]);
   for(let i=0;i<k[g];i++)for(let j=i+1;j<k[g];j++)for(let e of words(k[g]-2)){
    let s=z(e)-b,mg=m[g];
    if(s===mg-1)lift([i,j],e,[[1,[0,1]],[1,[-1,1]],[-1,[1,0]],[-1,[1,-1]]]);
    if(s===mg)lift([i,j],e,[[1,[0,-1]],[1,[-1,1]],[-1,[-1,0]],[-1,[1,-1]]]);
    if(s===-mg+1)lift([i,j],e,[[1,[1,-1]],[-1,[0,-1]],[-1,[-1,1]],[1,[-1,0]]]);
    if(s===-mg)lift([i,j],e,[[1,[1,-1]],[-1,[0,1]],[-1,[-1,1]],[1,[1,0]]]);
   }
  }
 }
 function upper(){
  if(!B.length)return bound;
  return cart(B.map(g=>words(k[g]))).reduce((s,w)=>{
   let names=[];B.forEach((g,i)=>names[g]=w[i]);let [a,b]=interval(names,B);if(a>b)return s;
   let t0=a>0?a:b<0?b:0;
   return s+rng(3).filter(g=>!B.includes(g)).reduce((r,g)=>r*(Math.abs(t0)<=m[g]?2:3)**k[g],1);
  },0);
 }
 for(let p of [2,3,7]) {let r=rank(R,p,n);if(n-r>upper()||(!B.length&&n-r!==bound))throw Error("rank fail "+JSON.stringify({k,m,p,n,r,upper:upper()}));}
 return {n,exact,mid,down:n-rank(R,2,n),upper:upper()};
}
let out=[],sumR=0,sumMid=0;
for(let [k,m] of [[[2,1,1],[2,2,2]],[[3,1,1],[2,2,2]],[[3,1,1],[1,2,2]],[[1,2,2],[0,2,2]],[[2,1,1],[1,1,2]],[[3,2,0],[0,1,2]],[[1,2,1],[0,0,2]],[[2,1,1],[0,0,0]],[[1,2,2],[2,2,3]]]){
 let r=test(k,m);sumR+=r.exact;sumMid+=r.mid;out.push({k,m,...r});
}
let scoreTests=0,accepted=0;
for(let a of words(3))for(let mask=0;mask<4096;mask++){
 const q=[a[0]+a[2],a[1]+a[2]],aa=[9997,10000,10003];
 let s=rng(4).map(j=>rng(3).reduce((u,k)=>u+aa[k]*(mask>>(3*j+k)&1?-1:1),0)+(j%2?-1:1)*10000*q[j>>1]);
 let ok=s.every(x=>x>=29999);
 if(ok!==(mask===0&&q.every(x=>x===0)))throw Error("affine signs");
 scoreTests++;if(ok)accepted++;
}
const summary={fieldRankChecks:out.length*3,integerIdentities:sumR,jointRecenteringIdentities:sumMid,originalBufferPreimages:preimages,affineControlTests:scoreTests,accepted};
if(Object.values(summary).join(",")!=="27,1374,18,11496,110592,3")throw Error("regression counts");
let tight=[];
tight.push([1,[1,1,1],false]);
for(let q of cart(rng(3).map(()=>[-1,0])))tight.push([-1,q,true]);
let fieldVectors=[], names=[];
for(let [sigma,select,after] of tight){
 let coords=[], siteNames=[];
 for(let g of rng(3)){
  let colored=[select[g],1,1], padLabels=[-1,after&&select[g]===-1?0:-1];
  let oriented=[...colored,...padLabels], actual=oriented.map(x=>g===2?-x:x);
  siteNames.push(actual);
  for(let i of rng(3)){
   let a=colored[i], v=g!==2?row(a):a===-1?[1,1]:a===0?[0,-1]:[1,0];
   coords.push(v);
   for(let d of [2,14])checkInput(d,actual[i],[0,0,0,...v]);
  }
  for(let i of [3,4])for(let d of [2,14])checkInput(d,actual[i],[1,0,0,0,g===2?d:0]);
 }
 let q=siteNames.map(z);if(q[0]+q[2]||q[1]+q[2]||q[0]!==Number(!after))throw Error("joint charge");
 names.push(siteNames.flat());
 fieldVectors.push([sigma,prod(coords)]);
}
if(fieldVectors[0][1].some((x,i)=>fieldVectors.reduce((s,[c,v])=>s+c*v[i],0)))throw Error("all-tight output mismatch");
let variable=rng(15).filter(j=>new Set(names.map(x=>x[j])).size>1).length;
if(variable!==6||names.length!==9)throw Error("all-tight support");
console.log(JSON.stringify({summary,out,allTightControl:{actualNames:names.length,varyingSites:variable,originalInverseChecks:preimages-summary.originalBufferPreimages}},null,2));

