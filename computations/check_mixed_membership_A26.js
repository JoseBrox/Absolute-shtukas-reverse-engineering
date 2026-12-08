"use strict";
// CB49/A138: mixed quotient membership from actual cocycles, valuation and H-order.
const {solveMod,verify}=require("./check_joint_finite_cohomology.js");
function mixedTest(solveMod,p,B,a,s,C,actions,eta,H,Z){
 p=BigInt(p);
 if(![B,a,s,C].every(x=>Number.isSafeInteger(x)&&x>=0))throw Error("clear rational denominators; nonnegative integer exponents required");
 const D=a+s,N=B+D;
 if(B===0)return {ok:true};
 const P=p**BigInt(C),A=[],rhs=[],r=actions[0].length;
 for(let g=0;g<actions.length;g++){
  if(actions[g].length!==r||[eta[g],H[g],Z[g]].some(x=>x.length!==r)||actions[g].some(x=>x.length!==r))throw Error("shape");
  for(let i=0;i<r;i++){
   const row=actions[g][i].map((x,j)=>BigInt(x)-(i===j?1n:0n));
   row.push(P*p**BigInt(B+s)*BigInt(eta[g][i]),P*BigInt(H[g][i]));
   A.push(row);rhs.push(P*p**BigInt(D)*BigInt(Z[g][i]));
  }
 }
 return {...solveMod(A,rhs,p,N+C),matrix:A,rhs,exponent:N+C};
}
function run(solveMod,verify){
 let count=0,seed=8n;
 const rand=m=>{seed=(1103515245n*seed+12345n)%2147483648n;return seed%m;};
 const vp=(x,p)=>{if(x===0n)return 100000;let n=0;while(x%p===0n){x/=p;n++;}return n;};
 const det2=(u,v,i,j)=>u[i]*v[j]-u[j]*v[i];
 const det3=(u,v,w,i,j,k)=>u[i]*det2(v,w,j,k)-u[j]*det2(v,w,i,k)+u[k]*det2(v,w,i,j);
 for(const p of [2n,3n,5n])for(let n=0;n<100;n++){
  let a=n%4,s=Math.floor(n/4)%3;
  const eta=[p**BigInt(a),rand(100n),rand(100n),rand(100n)],H=[0n,p**BigInt(s),p**BigInt(s)*rand(8n),p**BigInt(s)*rand(8n)],Z=[0n,rand(100n),rand(100n),rand(100n)];
  let w2=100000,w3=100000;
  for(let i=0;i<4;i++)for(let j=i+1;j<4;j++){w2=Math.min(w2,vp(det2(eta,H,i,j),p));for(let k=j+1;k<4;k++)w3=Math.min(w3,vp(det3(eta,H,Z,i,j,k),p));}
  const actions=[Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>i===j?1n:0n))];
  for(let B=1;B<=5;B++){
   const o=mixedTest(solveMod,p,B,a,s,0,actions,[eta],[H],[Z]);
   if(o.ok!==(w3-w2>=B)||!verify(o.matrix,o.rhs,p,o.exponent,o))throw Error("mixed membership");
   count++;
  }
 }
 return count;
}
if(require.main===module)console.log(JSON.stringify({mixedLatticeModelChecks:run(solveMod,verify)}));
module.exports={mixedTest};
