'use strict';
/* G2730 exact mod-8 obstruction. Integer CRT followed by a modular rank witness. */
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n), mod=(x,m)=>(x%m+m)%m;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,m){let [x,y,t,u]=[0n,1n,m,mod(a,m)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,m);}
const i4=inv(4n,Q),cs=ps.map(p=>{const m=p*p,n=m*m,w=Q/n;return {m,n,e:w*inv(w,n)};});
function sigma(z){return mod(cs.reduce((s,{m,n,e})=>{const t=mod(z,n);return s+(t%m*m+t/m)*e;},0n),Q);}
function chamber(a,b,c,d){const t=[a,b,c,d].map(z=>Number(mod(z,8n)));const n=[t[0],(8-t[1])%8,t[2],(8-t[3])%8];return [t.join(''),n.join('')].sort()[0];}
function offsets(h,k,lambda,ell){const l=k^ell;return [2n*l+(h^ell),2n*l+2n-(h^lambda),2n*h+2n-(l^lambda)];}
function rank(rows){
 const p=1009, res=x=>(x%p+p)%p, table=new Map(), pivots=[];
 for(let i=0;i<rows.length;i++){
  const r=rows[i].slice();
  for(let j=0;j<r.length;j++){if(!r[j])continue; if(table.has(j)){const q=r[j], v=table.get(j);for(let z=j;z<r.length;z++)r[z]=res(r[z]-q*v[z]);}
  else {const k=Number(inv(BigInt(r[j]),BigInt(p)));for(let z=j;z<r.length;z++)r[z]=res(k*r[z]);table.set(j,r);pivots.push(i);break;}}
 }
 return [table.size,pivots.at(-1)];
}
for(let lambda=0n;lambda<2n;lambda++)for(let ell=0n;ell<2n;ell++){
 const keys=new Set();
 for(let h=0n;h<2n;h++)for(let k=0n;k<2n;k++){
  const [beta,eA,eB]=offsets(h,k,lambda,ell),r=(h^k)?-1n:1n;
  for(let u=0n;u<2n;u++)for(let w=0n;w<2n;w++)for(let U=0n;U<2n;U++)for(let W=0n;W<2n;W++)
   keys.add(chamber(4n*u+2n*h+k,4n*w+eA,4n*W+beta,r*(4n*U+eB)));
 }
 const I=new Map([...keys].sort().map((x,i)=>[x,i])), A=[], visited=new Set();
 for(let b=0n;b<16n;b++)for(let a=0n;a<16n;a++){
  const row=Array(I.size).fill(0), pair=[];
  for(let h=0n;h<2n;h++)for(let k=0n;k<2n;k++)for(const r of [-1n,1n]){
   const [beta,eA,eB]=offsets(h,k,lambda,ell),w=sigma((a-beta)*i4),u=sigma((r*b-eB)*i4),s=(h^k)?-r:r;
   const key=chamber(4n*u+2n*h+k,s*(4n*w+eA),4n*sigma(w)+beta,r*(4n*sigma(u)+eB));
   check(I.has(key),'not a chamber');row[I.get(key)]++;visited.add(key);
   if((k^ell)!==lambda)pair.push([h,r,u,sigma(u)]);
  }
  for(const [h,r,u,U] of pair){const j=pair.find(x=>x[0]!==h&&x[1]===-r);check(j[2]===Q-1n-u&&j[3]===Q-1n-U,'pair complement');}
  A.push(row);
 }
 const [r,last]=rank(A),[aug]=rank(A.map(x=>[...x,2]));
 check(I.size===(lambda?64:56)&&visited.size===I.size&&r===I.size-6&&aug===r,'rank certificate');
 check(last===(lambda?(ell?171:170):155),'fixed pivot bound');
 console.log('labels',String(lambda)+String(ell),'chambers',I.size,'rank',r,'last pivot row',last);
}
function perms(x){return x.length?x.flatMap((v,i)=>perms(x.filter((_,j)=>i!==j)).map(p=>[v,...p])):[[]];}
let zeros=0;
for(const f of perms([0,1,2,3])){
 const dot=f.reduce((a,y,x)=>a+(2*x-3)*(2*y-3),0);
 if(!dot){zeros++;check(f.filter((y,x)=>x>=2&&y>=2).length===1,'odd overlap');}
}
check(zeros===2,'two zero-κ permutations');
for(const a of [2n,4n,6n])check(Q%a!==0n&&ps.every(p=>a%p!==0n),'coprime offset differences');
console.log('all 24 constant permutations checked');
const K=(Q-1n)/4n, mask=(1n<<64n)-1n; let s=15108044501214027n; const seen=[new Set(),new Set()], done=[0,0];
for(let step=1;step<=250000&&(!done[0]||!done[1]);step++){
 s=(6364136223846793005n*s+1442695040888963407n)&mask;
 const a=s%Q, cores=Array.from({length:5},(_,i)=>mod(a+BigInt(i)*K,Q));
 const f=cores.map(x=>Number((x%4n)*4n+sigma(x)%4n));
 for(let d=0;d<2;d++)if(!done[d]){seen[d].add(f.slice(d,d+4).join(','));if(seen[d].size===4096)done[d]=step;}
}
check(done.every(x=>x>0),'full orientation-retaining mod16 flags');
console.log('orientation-retaining mod16 coverage:',done.join(','));
