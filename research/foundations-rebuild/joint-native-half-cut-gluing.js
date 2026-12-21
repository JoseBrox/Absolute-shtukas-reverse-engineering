"use strict";
// Native sparse-frame local checks extracted from the two fixed half-cut sources.
// No use of unpinned residues to identify any nuisance prime.
const need=(b,s)=>{if(!b)throw Error(s);};
const e=new Map([[0,-1n],[2,1n],[12,1n],[14,-1n],[37,1n],[363,1n],[372,1n],[374,-2n]]);
const rr=[156,162,301,302,303], a7=9,b7=145;
const gcd=(x,y)=>{if(x<0n)x=-x;if(y<0n)y=-y;while(y)[x,y]=[y,x%y];return x;};
const scale=i=>i===302||i===303?7n:i%48<=1&&i<288?2n:1n;
const val=(x,p)=>{if(x<0n)x=-x;if(!x)return Infinity;let s=0;while(x%p===0n){x/=p;s++;}return s;};
const rem=(x,m)=>(x%m+m)%m;
const pow=(p,h)=>p**h;
function taggedPrimitiveControl(){
 need(rr.every(i=>!e.has(i)&&scale(i)%2n),'supports not disjoint or r lane is dyadic');
 need([...e].every(([i])=>scale(i)===(i===0?2n:1n)),'wrong e support/weights');
 const f=[...e], es=f.map(([i,x],j)=>[i,f.slice(j).reduce((a,p)=>gcd(a,p[1]),0n)]);
 const jumps=es.slice(0,-1).map(([i,g],j)=>[i,es[j+1][1]/g]).filter(([,r])=>r!==1n);
 need(jumps.length===1&&String(jumps[0])==='372,2','wrong native e tail');
 need(b7%7!==0&&b7!==1&&b7!==342,'wrong residue for nuisance criterion');
 // Both examples agree with native modular constraints and primitive last gcd;
 // neither is asserted to be the native coefficient.
 const hypothetical=[145n,488n];
 for(const b of hypothetical)need(b%343n===145n&&gcd(9n,b)===1n,'compatible controls');
 let two=1n, exponent=0;
 while(two!==145n&&two!==198n){two=two*2n%343n;exponent++;need(exponent<294,'not a unit');}
 return {dyadicJump:jumps.map(([i,r])=>[i,String(r)]),rLastGcd:"7 (pinned original checker)",
   nuisanceIllustrations:hypothetical.map(b=>[String(b),val(b,2n),val(b,5n)]),
   sameResidueSignedPowerOfTwo:[two===145n?"+":"-",exponent]};
}
function dyadic(){
 let checks=0,positions=0;
 for(let h=1;h<=7;h++)for(let k=1;k<=h;k++){
   const L=h-k+1,Q=1n<<BigInt(L),d0=1n<<BigInt(k-1);
   for(const s of [1,2,3,5,Infinity])for(const d of [0,1,2,3]){
     const delta=s===Infinity?0n:(1n<<BigInt(s))*7n**BigInt(d),c=delta-1n;
     // e132(Z_{0,1})=1, so a scaled probe x is the ACTUAL e read.
     // Unit first coefficient means each y has exactly one split solution x.
     let split=0;const shared=[];
     for(let y=0n;y<Q;y++){
       const x=rem(-c*y,Q);need(rem(x+c*y,Q)===0n,'split x');split++;positions++;
       if(x===y)shared.push(value(d0*x,h));
     }
     function value(x,h){return String(x%(1n<<BigInt(h)));}
     const m=Math.min(L,s),ex=Array.from({length:2**m},(_,j)=>String(BigInt(j)*(1n<<BigInt(h-m))));
     need(BigInt(split)===Q&&String(shared)===String(ex),'literal shared dyadic e image');
     checks++;
   }
 }
 return {checks,positions,equalClock:'shared same physical e-bit'};
}
function seven(){
 let checks=0,terminalWitnesses=0;
 for(let h=1;h<=3;h++)for(let k=0;k<=h;k++)for(const d of [0,1,2,3,Infinity]){
   const Q=pow(7,h),K=pow(7,k);
   // y,z live in same two raw detector columns 302,303 on both copies.
   // Counts only these variables; x is exactly solved separately on i=301.
   const delta=d===Infinity?0:4*pow(7,d);
   const epsilon=Number(k>d);
   for(let i=301;i<=304;i++){
     let actual=0,primitive=0;const output=[];
     for(let y=0;y<Q;y++)for(let z=0;z<Q;z++){
       const A=(!(i>302)||7*y%Q===0)&&(!(i>303)||7*z%Q===0);
       const P=(!(i>302)||y===0)&&(!(i>303)||z===0);
       const u=(delta*(a7*y+b7*z))%K;
       // i=303 primitive tail has been divided by the exact gcd of its single coefficient.
       const up=i===303?(delta*z)%K:u;
       if(A&&(i===301||7*u%K===0)){actual++;if(i===304)output.push([y,z]);}
       if(P&&(i===301||up===0))primitive++;
     }
     need(actual===primitive*pow(7,[0,epsilon,1+epsilon,2][i-301]),'true 7 sharing invariant');
     if(i===304){
       const T=pow(7,h-1), wanted=[];
       for(let y=0;y<Q;y+=T)for(let z=0;z<Q;z+=T)wanted.push([y,z]);
       need(JSON.stringify(output)===JSON.stringify(wanted),'wrong named terminal T_h square');
       terminalWitnesses+=output.length;
     }
     checks++;
   }
 }
 return {checks,terminalWitnesses,significance:'same terminal subgroup at all selector dial values'};
}
function nuisance(){
 let capped=0;
 for(const p of [2n,5n,29n,61n])for(let k=1;k<=6;k++)for(const s of [1,2,4,Infinity])for(const b of [145n,488n]){
   const delta=s===Infinity?0n:2n**BigInt(s)*49n, v=val(delta,p), vb=val(b,p),
      h=Math.min(k,v+vb)-Math.min(k,v);
   // Exact 1D congruence cardinality independent of valuation formula.
   const N=p**BigInt(k), ca=gcd(7n*b*delta,N), cp=gcd(delta,N);
   need(ca===cp*p**BigInt(h),'shared r-tail nuisance clipping');
   capped++;
 }
 return {capped};
}
const main=()=>({tagged:taggedPrimitiveControl(),dyadic:dyadic(),seven:seven(),nuisance:nuisance()});
if(typeof require!=='undefined'&&require.main===module)process.stdout.write(JSON.stringify(main(),null,2)+'\n');
