// CP-059: finite algebraic checks, not computations of elliptic Selmer groups.
"use strict";
function run(){
 const cnt={annihilator:0,wedge:0,exponent:0,anchor:0,cyclic:0,unsmoothing:0,dimension:0};
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 // Finite dual quotient model of CB64, using (Z/8)^2.
 const q=8, pts=Array.from({length:q*q},(_,i)=>i);
 const add=(a,b)=>((a%q+b%q)%q)+q*((Math.floor(a/q)+Math.floor(b/q))%q);
 const dot=(a,b)=>((a%q)*(b%q)+Math.floor(a/q)*Math.floor(b/q))%q;
 function subgroup(gs){let S=new Set([0]);for(const g of gs){const old=[...S];for(const x of old){let y=x;for(let i=0;i<q;i++){S.add(y);y=add(y,g)}}}return [...S]}
 const ann=S=>pts.filter(x=>S.every(y=>dot(x,y)===0));
 const D=subgroup([1]), AD=ann(D);
 for(const x of pts)for(const y of pts){
   const A1=subgroup([x,y]), J=A1.filter(z=>D.includes(z));
   const A0s=new Set(J.map(z=>subgroup([z]).sort((a,b)=>a-b).join(",")));
   for(const a0s of A0s){const A0=a0s.split(",").map(Number);
     const U=ann(A0), V=new Set(ann(A1).flatMap(z=>AD.map(w=>add(z,w))));
     assert(U.length*A0.length===V.size*J.length,"finite annihilator identity");
     cnt.annihilator++;
   }
 }
 // Integer exterior orders in a basis (valuation,unit,nonbottom,bottom).
 const pow=(p,e)=>BigInt(p)**BigInt(e);
 function vp(x,p){if(!x)return Infinity;let n=0,P=BigInt(p);while(x%P===0n){x/=P;n++}return n}
 function det(M){if(M.length===1)return M[0][0];let z=0n;for(let j=0;j<M.length;j++)z+=(j%2?-1n:1n)*M[0][j]*det(M.slice(1).map(row=>row.filter((_,i)=>i!==j)));return z}
 function choose(n,k,start=0){if(!k)return [[]];let ret=[];for(let j=start;j<=n-k;j++)for(const a of choose(n,k-1,j+1))ret.push([j,...a]);return ret}
 function wo(cols,p){return Math.min(...choose(4,cols.length).map(I=>vp(det(I.map(i=>cols.map(c=>c[i]))),p)))}
 for(const p of [3,5,7])for(let s=0;s<=2;s++)for(let g=0;g<=3;g++)for(let nu=0;nu<=3;nu++)for(let a=1;a<=4;a++)for(let c=0;c<a;c++){
   const h=[0n,pow(p,s+g+1),pow(p,s+g),pow(p,s)];
   const z=[0n,pow(p,nu+g+1),2n*pow(p,nu+g+1),pow(p,nu)+pow(p,nu+g+1)];
   const eta=z.map((v,i)=>2n*v+(i===0?pow(p,a):i===1?pow(p,c):i===2?pow(p,a):0n));
   const b=nu+g;
   assert(wo([h,z],p)===s+b,"bottom-dominance wedge");
   assert(wo([eta,h],p)===s+Math.min(c,b),"mixed plane");
   assert(wo([eta,h,z],p)===s+c+b,"mixed triple");
   cnt.wedge+=3;
 }
 // A114 directional exponent bound. Formula in A114 uses valuation exponent a, unit exponent c.
 for(let k=2;k<=24;k++)for(let a=2;a<=k;a++)for(let c=1;c<a;c++){
   for(let j=0;j<=k;j++){
     let E=j+1;
     for(let i=j+1;i<=k;i++){
       let m0=i-j,delta=c*m0;
       for(let m=1;m<=m0;m++)delta=Math.min(delta,c*(m0-m)+a*m-j-m);
       E=Math.max(E,i+1-delta);
     }
     assert(E<=(j===k?k+1:j+1+Math.max(0,j+2-a)),"directional exponent");cnt.exponent++;
     if(j===k)assert(E<=2*k+1-a,"max exponent");
   }
 }
 function mod(a,m){return ((a%m)+m)%m}
 function mp(a,n,m){let x=1n;while(n){if(n&1n)x=x*a%m;a=a*a%m;n>>=1n}return x}
 for(const [p,v,res] of [[11,0,85],[13,0,114],[37,1,333]]){
   const P=BigInt(p),m=P*P;let z=0n;
   for(let x=1n;x<m;x++)if(x%P!==0n)z=mod(z+(x%2n===0n?1n:-1n)*mp(mp(x,P*(P-1n)-1n,m),5n,m),m);
   z=mod(z*((m+1n)/2n),m);
   assert(z===BigInt(res)&&vp(z,p)===v,"CB53 finite anchor");cnt.anchor++;
 }
 // GT29 cyclic-group model, Ktheta=8Kz, exact kernel and annihilator.
 for(let n=1;n<=12;n++)for(let z=0;z<=n;z++)for(let G=z;G<=n;G++){
   const theta=Math.max(0,z-3);
   assert(2**(G-theta)===2**(z-theta)*2**(G-z),"quotient exact sequence");
   assert(2**(z-theta)<=8,"bounded kernel");cnt.cyclic+=2;
 }
 for(let d=0;d<=20;d++)for(let v=0;v<=20;v++)for(let j=0;j<=20;j++){
   assert(Math.min(d,v+j)<=v+Math.min(d,j),"unsmoothing inequality");cnt.unsmoothing++;
 }
 // CB63 dimension identity models with C,P inside an ambient k+2-space.
 for(let k=4;k<=20;k+=2)for(let dimC=0;dimC<=k+2;dimC++)for(let t=0;t<=Math.min(2,dimC);t++){
   if(dimC+2-t>k+2)continue;
   const annih=k+2-(dimC+2-t);
   assert(annih===k-dimC+t,"marked annihilator dimension");cnt.dimension++;
 }
 return cnt;
}
const counts=run(); console.log(JSON.stringify(counts)); console.log("total",Object.values(counts).reduce((a,b)=>a+b,0));
