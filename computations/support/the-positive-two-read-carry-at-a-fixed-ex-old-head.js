"use strict";
const A=(ok,msg)=>{if(!ok)throw Error(msg);};
const m=[[1n,-1n,0n,0n,0n],[1n,0n,-1n,-1n,0n],[0n,0n,1n,0n,1n]];
const g=m.map(x=>m.map(y=>x.reduce((s,v,i)=>s+v*y[i],0n)));
const det3=t=>t[0][0]*(t[1][1]*t[2][2]-t[1][2]*t[2][1])-t[0][1]*(t[1][0]*t[2][2]-t[1][2]*t[2][0])+t[0][2]*(t[1][0]*t[2][1]-t[1][1]*t[2][0]);
const detGram=Number(det3(g)),detReg=Number(det3(g.map((r,i)=>r.map((v,j)=>v+(i===j?1n:0n))))),minor=Number(det3(m.map(r=>[r[1],r[3],r[4]])));
A(detGram===8&&detReg===30&&minor===1,"exact raw compiler");
const max=59049n,r=16777216n*max,omega=r/16n,eta=r/8192n,a0=-3n*r/2n,b0=-a0;
const e=(s,t)=>r-s/16n-t,f=(s,t)=>-r+s/16n+t,a=(s,t)=>a0+s-t,b=(s,t)=>b0+s+t;
const thresholds=(x,u,t)=>[e(x,t),-f(x,t),a(x,t),-b(x,t),u];
let edges=0,adjacentFlag=0,endpointChecks=0,wholeRightHost=0;
const meshes=[];
for(let n=27n;n<=max;n*=3n){
 meshes.push(Number(n)); const d=omega/n;
 for(const t of [-eta/8n,-eta/16n,0n,eta/16n,eta/8n]){
  A(a(omega,t)<b(0n,t)&&b(0n,t)<b(omega,t),"unchanged original right-anchor host");wholeRightHost++;
  for(const anchor of [22n,24n]){
   const i=anchor*n/27n,x=i*d,v=a(x,t),u=a(x-d,t);
   A(27n*i===anchor*n&&i>0n&&i<n&&i!==4n*n/9n&&i!==5n*n/9n,"true regular existing addresses");
   A(u===v-d&&a(0n,t)<u&&u<v&&v<a(omega,t)&&b(0n,t)<b(x-d,t)&&b(x-d,t)<b(x,t)&&b(x,t)<b(omega,t),"actual arrival and right-release marks");
   A(e(0n,t)>e(x-d,t)&&e(x-d,t)>e(x,t)&&e(x,t)>f(x,t)&&f(x,t)>f(x-d,t)&&f(x-d,t)>f(0n,t),"both actual terminal-release collars");edges++;
   const L=thresholds(x,u,t),Q=thresholds(x,v,t);
   A(L.every((z,j)=>j===4?Q[j]-z===d:Q[j]===z),"cofinal endpoint flags differ ONLY in alpha");endpointChecks++;
   if(n<max){const F=thresholds(x,v-d/3n,t);A(L.every((z,j)=>j===4?F[j]-z===2n*d/3n:F[j]===z),"true adjacent cofinal relative steps");adjacentFlag++;}
  }
 }
}
console.log(JSON.stringify({detGram,detReg,minor,meshes,edges,adjacentFlag,endpointChecks,wholeRightHost},null,2));
