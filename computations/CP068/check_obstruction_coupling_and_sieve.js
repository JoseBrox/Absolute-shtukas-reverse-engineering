"use strict";
function runChecks(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b)[a,b]=[b,a%b];return a};
 const mod=(a,p)=>(a%p+p)%p;
 const pow=(a,n,p)=>{let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r};
 const primes=Array.from({length:400},(_,i)=>i).filter(p=>p>=2&&Array.from({length:Math.floor(Math.sqrt(p))-1},(_,i)=>i+2).every(d=>p%d));
 const trace=(x,r)=>{if(x===0||x===1)return null;let s=0;for(let a=0;a<r;a++){let v=mod(a*(a-1)*(a-x),r);s+=v===0?0:pow(v,(r-1)/2,r)===1?1:-1}return -s};
 const sf=n=>{let s=n<0?-1:1;n=Math.abs(n);for(let p=2;p*p<=n;p++)while(n%(p*p)===0)n/=p*p;return s*n};
 const cusp=[[2,96,215],[3,96,215],[5,215,96],[7,119,215],[17,119,215],[43,215,96]];
 let witnesses=[];
 for(const [p,a,c] of cusp)for(let i=0;i<2;i++){
  let ws=[];
  for(const r of primes.filter(r=>r>=5&&r!==p&&215%r!==0&&c%r!==0)){
   const x=mod(a*pow(c,r-2,r),r),y=i===0?pow(x,p,r):mod(1-pow(1-x,p,r),r);
   const t=trace(mod(96*pow(215,r-2,r),r),r),u=trace(y,r);
   if(t===null||u===null)continue;
   if((t===0)!==(u===0)||(t!==0&&u!==0&&sf(t*t-4*r)!==sf(u*u-4*r)))ws.push([r,t,u]);
   if(ws.length===2)break;
  }
  assert(ws.length===2,"two witnesses "+p+","+i);witnesses.push([p,i,ws]);
 }
 const v2=n=>{if(n===0n)return Infinity;let t=0;while(n%2n===0n){t++;n/=2n}return t};
 let valuationCases=0;
 for(let d=1;d<=3;d++)for(let u=1n;u<=255n;u+=2n){
  const c=[3n+6n*u-u*u,12n*(1n+u),6n*(3n+u),12n];
  assert(c.every(n=>v2(n)>=2),"shift coefficients");
  assert(v2(1n+2n**BigInt(d)*u)===0,"unit");
  valuationCases++;
 }
 const exponents=[2,3,5,7,17,43].map(p=>p===2?9:Array.from({length:4},(_,j)=>v2(BigInt(p)**BigInt(j+1)-1n)).reduce((a,b)=>a+b,0));
 assert(exponents.join(",")==="9,9,11,11,19,9","local allowances");
 const choose=(n,k)=>{if(k<0||k>n)return 0n;let c=1n;for(let i=1;i<=k;i++)c=c*BigInt(n+1-i)/BigInt(i);return c};
 const det=A=>{A=A.map(r=>r.slice());let sign=1n,prev=1n;for(let i=0;i<A.length-1;i++){let p=i;while(p<A.length&&A[p][i]===0n)p++;if(p===A.length)return 0n;if(p!==i){[A[p],A[i]]=[A[i],A[p]];sign=-sign}let pivot=A[i][i];for(let j=i+1;j<A.length;j++){for(let k=i+1;k<A.length;k++)A[j][k]=(A[j][k]*pivot-A[j][i]*A[i][k])/prev;A[j][i]=0n}prev=pivot}return sign*A[A.length-1][A.length-1]};
 function subsets(s,j,start=0,prefix=[]){if(j===0)return [prefix];let out=[];for(let i=start;i<=s-j;i++)out.push(...subsets(s,j-1,i+1,[...prefix,i]));return out}
 let jets=0,minors=0;
 for(let c0=2;c0<=15;c0++)for(let a0=1;a0<c0;a0++){
 const c=BigInt(c0),a=BigInt(a0);if(gcd(c,a)!==1n)continue;let d=0n;while((1n+a*d)%c!==0n)d++;const b=(1n+a*d)/c;
 for(let s=1;s<=6;s++)for(let j=1;j<=s;j++){
  const n=s-1,A=Array.from({length:j},(_,r)=>Array.from({length:s},(_,i)=>{let x=0n;for(let t=0;t<=r;t++){let z=r-t;if(t>n-i||z>i)continue;x+=choose(n-i,t)*choose(i,z)*c**BigInt(n-i-t)*d**BigInt(t)*a**BigInt(i-z)*b**BigInt(z)}return x}));
  const leading=det(A.map(row=>row.slice(0,j)));
  assert(leading===c**BigInt(j*(s-j)),"jet degree");
  let g=0n;for(const ids of subsets(s,j)){g=gcd(g,det(A.map(row=>ids.map(i=>row[i]))));minors++}
  assert(g===1n,"primitive wedge");jets++;
 }
 }
 let sieveCases=0;
 for(const Q of [2,4,8,16])for(let a=1;a<Q;a+=2)for(let b=1;b<=16;b++)for(const d of [3,5,7,11,15,21,35,105]){
 let n=0;for(let t=0;t<d;t++){let w=a+Q*t;let z=BigInt(w)*BigInt(b*w+1);if(z%BigInt(d)===0n){/* root of product at all primes */n++}}
 let e=[3,5,7,11].filter(p=>d%p===0).reduce((x,p)=>x*(b%p===0?1:2),1);
 assert(n===e,"CRT root count");sieveCases++
 }
 let totientCases=0;
 for(let s=0;s<=20;s++)for(let J=0;J<=22;J++)for(let w of [3,5,7,11]){
 let z=0n;for(let j=0;j<=s-J;j++)z+=BigInt(w-1)*(j===0?1n:2n**BigInt(j-1));
 assert(z<=(s>=J?BigInt(w)*2n**BigInt(s-J):0n),"earlier-factor mass");totientCases++;
 }
 return {witnesses,exponents,valuationCases,jets,minors,sieveCases,totientCases};
}
console.log(JSON.stringify(runChecks(),null,2));
