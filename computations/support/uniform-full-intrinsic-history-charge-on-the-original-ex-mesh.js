#!/usr/bin/env node
// Exact native EX two-donor affine enclosure and formal prefix-incidence controls.
const result = (() => {
"use strict";
const A=(ok,m="assert")=>{if(!ok)throw Error(m)};
const det=m=>m.length===0?1n:m[0].reduce((z,x,j)=>z+(j%2?-1n:1n)*x*det(m.slice(1).map(r=>r.filter((_,k)=>k!==j))),0n);
const M=[[1,-1,0,0,0,0,0,0],[1,0,-1,-1,0,0,0,0],[0,0,0,0,1,-1,0,0],[0,0,0,0,1,0,-1,-1],[1,0,0,0,1,0,0,0]].map(r=>r.map(BigInt));
const gram=M.map(r=>M.map(s=>r.reduce((z,v,k)=>z+v*s[k],0n)));
const I=gram.map((r,j)=>r.map((v,k)=>v+BigInt(j===k)));
const unit=det(M.map(r=>[r[1],r[2],r[5],r[6],r[0]]));
A(unit===1n&&det(gram)===20n&&det(I)===253n);
let prefixForms=0,lastEquationProtects=0;
for(let n=1;n<=12;n++){
 // Formal coordinate indicators only: P_j first contains a symbol at birth,
 // R_j last contains it at death. Tests the prefix arrow and its last equation,
 // not an EX realization or a calculation of torsion.
 for(let birth=0;birth<=n;birth++)for(let death=0;death<=n;death++){
  for(let i=0;i<=n;i++){
   const As=[],Bs=[];
   for(let j=1;j<=i;j++){if(j<=birth&&j>death)As.push(j);if(j<birth&&j>death)Bs.push(j);}
   const expected=i>=birth&&birth>death?1:0;
   A(As.length-Bs.length===expected,"prefix boundary count");
   const cols=Bs.map(j=>As.indexOf(j));A(cols.every(j=>j>=0));
   // Actual row a_j-a_{j+1}, restricted to the own-row diagonal columns.
   const D=Bs.map(j=>Bs.map(k=>BigInt(j===k?1:j+1===k?-1:0)));
   A(D.every((r,j)=>r[j]===1n&&r.slice(0,j).every(x=>x===0n)),"unit prefix pivot and right-to-left solve");
   const omit=(i<birth&&i>death)?1:0; if(omit){A(Bs.at(-1)===i);lastEquationProtects++;}
   prefixForms++;
  }
 }
}
const rows=[];
for(let n=9n;n<=59049n;n*=3n){
 const U=(1n<<18n)*27n*n,r=U,omega=U/16n,lambda=U/256n,eta=lambda/32n,room=eta/8n,Dlt=omega/n;
 const abase=-3n*r/2n,bbase=3n*r/2n,fbase=-r,ebase=r;
 const E=(s,theta)=>[abase+s-theta,bbase+s+theta,fbase+s/16n+theta,ebase-s/16n-theta];
 const address=(s,v)=>{
  const theta=abase+2n*s-v;
  const [a,b,f,e]=E(s,theta),[,b0,f0,e0]=E(0n,theta),[aw]=E(omega,theta);
  A(theta>-r/3n&&theta<r/3n&&a<b0&&aw<b&&f<e&&f0<e0,"including legal nonphysical numerical endpoints");
  return [e0,-f0,a,-b0,e,-f,aw,-b];
 };
 let edgeCases=0,outsideFinal=0,anchor=0,globalEndpointControls=0;
 for(const v of [abase-room,abase+omega,abase+2n*omega+room]){
  for(const s of [0n,omega,omega+omega/9n]){address(s,v);globalEndpointControls++;}
 }
 for(const theta of [-room,-room/2n,0n,room/2n,room]){
  const [aw,bw]=E(omega,theta),[,br]=E(5n*omega/9n,theta);
  A(aw<br&&br<bw,"same complete B_R anchor");anchor++;
  for(let i=1n;i<=n;i++){
   const s=i*Dlt,v=E(s,theta)[0]+s, here=address(s,v),next=address(s+Dlt,v);
   const slopes=[-32n,-32n,-16n,-32n,-33n,-33n,-32n,-48n];
   for(let j=0;j<8;j++)A(16n*(next[j]-here[j])===slopes[j]*Dlt,"actual affine slope");
   A(next[2]===E(s-Dlt,theta)[0],"actual older left boundary exactly restored");
   A(next.every((x,j)=>x<=here[j]),"same true signed raw enclosure");
   if(i===n){A(s+Dlt>omega);outsideFinal++;}
   edgeCases++;
  }
 }
 rows.push({n:Number(n),edgeCases,outsideFinal,anchor,globalEndpointControls});
}
return {formal_prefix_presentations:prefixForms,necessary_last_prefix_equations:lastEquationProtects,actual_matrix:M.map(r=>r.map(Number)),unit_minor:Number(unit),det_gram:Number(det(gram)),det_regularized:Number(det(I)),actual_meshes:rows,scope:"Exact scalar matrix, formal prefix incidence and original endpoint checks. No independent synthetic stock or native measured torsion values."};
})();
console.log(JSON.stringify(result, null, 2));
