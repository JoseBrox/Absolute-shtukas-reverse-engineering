'use strict';
function check(ok,msg){if(!ok)throw new Error(msg);}
const mod=(a,m)=>(a%m+m)%m;
function inv(a,m){for(let i=1;i<m;i++)if(mod(i*a,m)===1)return i;throw new Error('nonunit');}
function pack(x,m){return x.reduceRight((s,a)=>s*m+a,0);}
function support(m){
 const S=new Set();
 for(let a=0;a<m;a++)for(let b=0;b<m;b++)
 for(let c=0;c<m;c++)for(let d=0;d<m;d++)
 S.add(pack([a*c%m,a*d%m,b*c%m,b*d%m],m));
 return S;
}
function count(p,h,L){
 let n=1;
 for(let j=1;j<=h;j++)n+=(p-1)*p**(j-1)*(p**(j-1)*(p+1))**L;
 return n;
}
const results=[];
for(const p of [7,11,19,23]){
 const S=support(p);check(S.size===count(p,1,2),'actual-depth prime pure count');
 const pu=p*p,lambda=mod(13*inv(12,p),p),z=1+p*lambda;
 const v=mod(inv(2,pu)*z,pu),u=v%p;
 const graph=mod(u+p*mod(lambda*u,p),pu);
 check(graph!==v && mod(2*z*v,pu)===mod(z*z,pu),'combined first tensor alias witness');
 const unit=2,unitInv=inv(unit,p);
 const old=pack([1,-2,-2,4].map(y=>mod(y,p)),p);
 const neo=pack([1,-2*unit,-2*unitInv,4].map(y=>mod(y,p)),p);
 check(old!==neo,'first-view gauge changes fifth tensor');
 results.push({p,h1L2:S.size,rightGraphLift:z,alternateRightLift:v});
}
const p=7,m=p*p,S=support(m),blocks=new Map();
for(let a of S){
 const d=[];
 for(let j=0;j<4;j++){d.push(a%m%p);a=Math.floor(a/m);}
 const k=pack(d,p);blocks.set(k,1+(blocks.get(k)||0));
}
check(S.size===count(p,2,2),'actual second depth pure count');
check(blocks.size===count(p,1,2),'surjective pure reduction');
check(blocks.get(0)===count(p,1,2),'zero pure reduction fibre');
check([...blocks].every(([k,n])=>!k||n===p**3),'uniform nonzero reduction fibre');
const poleChecks=[];
for(const p of [7,11,19,23]){
 const a=inv(12,p);
 check(mod(12*a,p)===1,'literal flat first-three control derivative');
 for(let L=1;L<=8;L++){
  let diff=0n,maskDiff=0n;const P=BigInt(p);
  for(let B=0;B<1<<L;B++){
   let parity=0,mon=1n;
   for(let j=0;j<L;j++){const bit=(B>>j)&1;parity^=bit;mon*=1n+P*BigInt(bit);}
   const s=(parity^L%2)?-1n:1n;diff+=s*mon;
   maskDiff+=B===(1<<L)-1?s:0n;
  }
  check(diff===P**BigInt(L)&&maskDiff===1n,'L-fold difference and unit mask charge');
 }
 poleChecks.push({p,unitDerivative:a,wordLengths:[1,8]});
}
console.log(JSON.stringify({results,depthTwoAtSeven:S.size,zeroFibre:blocks.get(0),otherFibre:p**3,poleChecks}));
