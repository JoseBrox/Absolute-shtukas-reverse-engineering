"use strict";
// Integer counts on the original 469-letter alphabet, compressed only by
// equal physical pair types. This does not rebuild CHAIN45 or recompute ε.
const m=469n,c=m*m,a=64n**2n,other=c-2n*a,outside=341n;
const pow=(b,e)=>b**BigInt(e),pow2=e=>pow(2n,e);
const choose=(n,k)=>{if(k<0||k>n)return 0n;let v=1n;for(let i=1;i<=k;i++)v=v*BigInt(n+1-i)/BigInt(i);return v;};
const pop=d=>d.toString(2).split("1").length-1;
const sum=(w,k)=>[...w.slice(0,k)].reduce((q,h)=>q+(h==="+"?1:-1),0);
const bcount=(i,s)=>{let v=0n;for(let k=0;k<=i;k++)if(2*k-i<s)v+=choose(i,k);return v;};
const hcount=(n,d,t)=>{let v=0n;for(const u of [-1,1])for(let k=0;k<=n-d;k++)if(d*u+2*k-(n-d)<t)v+=choose(n-d,k);return v;};
function prefixes(n,L){
 let dp=new Map([["|",1n]]);
 for(let j=0;j<L;j++){
  const out=new Map();const add=(k,w)=>out.set(k,(out.get(k)||0n)+w);
  for(const [key,w] of dp){
   const [x,y]=key.split("|");add(key,other*w);
   for(const u of ["+","-"]){
    add((x+u).slice(0,n)+"|"+y,(a/2n)*w);
    add(x+"|"+(y+u).slice(0,n),(a/2n)*w);
   }
  }
  dp=out;
 }
 if([...dp.values()].reduce((z,w)=>z+w,0n)!==pow(c,L))throw Error("literal word count");
 return dp;
}
function direct(n,dp,sets,s,t){
 const totals=sets.map(()=>0n), patterns=new Map();
 for(const [key,w] of dp){
  const [x,y]=key.split("|");if(sum(x,n)>=s)continue;
  if(sum(y,n)<t)for(let i=0;i<sets.length;i++)totals[i]+=outside*w;
  for(const u of ["+","-"]){
   if(sum(u+y,n)>=t)continue;
   let live=0;
   for(let i=0;i<sets.length;i++){
    let equal=true;
    for(let k=1;k<=n;k++)
     if((sets[i]&(1<<(k-1)))&&sum(u+y,k)!==sum(y,k))equal=false;
    if(equal){totals[i]+=32n*w;live|=1<<i;}
   }
   patterns.set(live,(patterns.get(live)||0n)+32n*w);
  }
 }
 return [totals,(i,j)=>[...patterns].reduce((z,[live,w])=>z+(((live>>i)&1)!==((live>>j)&1)?w:0n),0n)];
}
function formula(n,L,sets,s,t){
 let B=0n,A=0n;
 for(let i=0;i<=L;i++)for(let j=0;j<=L-i;j++){
  const ii=Math.min(i,n),jj=Math.min(j,n);
  const c0=choose(L,i)*choose(L-i,j)*pow(a,i+j)*pow(other,L-i-j);
  const z=c0*bcount(ii,s)/pow2(ii);
  B+=z*bcount(jj,t)/pow2(jj);
  if(j>=n)A+=z;
 }
 return sets.map(d=>outside*B+64n*A*hcount(n,pop(d),t)/pow2(n+1));
}
let rosterComparisons=0,pairComparisons=0,evenZeroControls=0;
for(let n=1;n<=4;n++)for(let L=0;L<=6;L++){
 const dp=prefixes(n,L);
 const sets=Array.from({length:1<<(n-1)},(_,i)=>i|(1<<(n-1)));
 for(let s=-n-1;s<=n+1;s++)for(let t=-n-1;t<=n+1;t++){
  const [q,xor]=direct(n,dp,sets,s,t),e=formula(n,L,sets,s,t);
  for(let i=0;i<sets.length;i++){
   if(q[i]!==e[i])throw Error("roster formula");
   rosterComparisons++;if(n%2===0&&s===0&&t===0)evenZeroControls++;
   for(let j=i+1;j<sets.length;j++){
    const u=sets.indexOf(sets[i]|sets[j]);
    if(xor(i,j)!==e[i]+e[j]-2n*e[u])throw Error("union/literal XOR");
    pairComparisons++;
   }
  }
 }
}
const sets=[5,6,7],L=645,dp=prefixes(3,L),[q,xor]=direct(3,dp,sets,0,0),x=xor(0,1);
const S=pow(c,L),Jgood=S-[0,1,2].reduce((z,b)=>z+choose(L,b)*pow(a,b)*pow(c-a,L-b),0n);
const P=i=>choose(L,i)*pow(a,i)*(pow(c-a,L-i)-[0,1,2].reduce((z,b)=>z+choose(L-i,b)*pow(a,b)*pow(other,L-i-b),0n));
if(q[0]!==q[1]||x!==q[0]+q[1]-2n*q[2]||x!==2n*(2n*Jgood-2n*P(0)-P(2)))throw Error("canonical n=3");
const [small,smallXor]=direct(3,prefixes(3,4),sets,0,0);
if(small[0]!==small[1]||smallXor(0,1)!==(1n<<52n))throw Error("short exact control");
const lowerNumerator=(x*10n**15n)/(m*S);
if(lowerNumerator!==8522934447165n)throw Error("canonical interval");
console.log(JSON.stringify({rosterComparisons,pairComparisons,evenZeroControls,canonicalPrefixStates:dp.size,shortNumerator:"4503599627370496",canonicalInterval:["0.008522934447165","0.008522934447166"]}));
