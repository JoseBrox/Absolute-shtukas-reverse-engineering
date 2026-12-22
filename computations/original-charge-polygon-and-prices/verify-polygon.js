#!/usr/bin/env node
// AP26M exact finite replay: node verify-ap26m-original-charge-polygon.js
// No dependencies. Uses original P_d,Q_d,R_d, the four actual affine controls,
// the integer fan, and the explicit diagonal-corner proof witness.
const rays=[[1,0],[1,1],[0,1],[-1,1],[-1,0],[-1,-1],[0,-1],[1,-1]];
const ch=(u,v)=>[u+v,u-v,u,v],range=n=>Array.from({length:n},(_,i)=>i), cart=A=>A.reduce((L,V)=>L.flatMap(x=>V.map(y=>[...x,y])),[[]]);
const z=x=>x.reduce((s,x)=>s+x,0), t=(x,y)=>x.flatMap(a=>y.map(b=>a*b)), prod=A=>A.reduce((r,x)=>t(r,x),[1]);
let raysChecked=0,steps=0,paddingChecks=0,maskChecks=0,accepted=[];
for(let u=-20;u<=20;u++)for(let v=-20;v<=20;v++){
 let x=u,y=v;raysChecked++;
 while(x||y){let r=ch(x,y),g=rays.find(([i,j])=>ch(i,j).every((a,k)=>a>=Math.min(0,r[k])&&a<=Math.max(0,r[k])));
 if(!g)throw Error('fan');
 x-=g[0];y-=g[1];steps++;}
}
for(let m=2;m<=9;m++)for(let R=-15;R<=15;R++)for(let j of [-2,-1,1,2])for(let s=-22;s<=22;s++)for(let T=-10;T<=10;T++) {
 let Rp=R-j;
 if(Math.abs(R-s)>m||Math.abs(T)>m)continue;
 if(j>0 ? !(R>=Rp&&Rp>=T) : !(R<=Rp&&Rp<=T))continue;
 let D=j>0?Math.max(0,s-m-Rp):Math.max(0,Rp-s-m);
 let need=[R-s];
 if(D){
  if(D>Math.abs(j)||Math.abs(s)<D||Math.sign(s)!==Math.sign(j))throw Error('majority');
  for(let w=D;w<=2*D;w++){let s2=s-Math.sign(j)*w;if(Math.abs(Rp-s2)>m)throw Error('does not land');need.push(Rp-s2);}
 }else need.push(Rp-s);
 if(Math.max(...need)-Math.min(...need)>Math.abs(j)||need.some(a=>Math.abs(a)>m))throw Error('padding spread');
 paddingChecks++;
}
const shifts=cart(Array.from({length:4},()=>[-1,0,1]));
const A=[9998,9999,10001,10002];
for(let Q of shifts){
 const q=[Q[0]+Q[2]+Q[3],Q[1]+Q[2]-Q[3]];
 for(let mask=0;mask<65536;mask++){
  let s=range(4).map(j=>range(4).reduce((u,k)=>u+A[k]*(mask>>(4*j+k)&1?-1:1),0)+(j%2?-1:1)*10000*q[j>>1]);
  let ok=s.every(x=>x>=39999);
  if(ok!==(mask===0&&q.every(x=>x===0)))throw Error('affine signs');
  maskChecks++;if(ok)accepted.push(Q);
 }
}
const M=(d,a,v)=>{let [v1,v2,v3,t]=v,P=[v1,v2,v3,t,0],Q=[v3,v1+v3,v2,0,t+d*(v1+v3)];return a===-1?P:a===0?Q:P.map((x,j)=>x+Q[j]);};
const inv=(d,a,v)=>{let [u,w2,w3,x,y]=v;return a===-1?[u,w2,w3,x]:a===0?[w2-u,w3,u,y-d*w2]:[w2-w3,w2-u,u-w2+w3,x];};
const names=[],vecs=[];let preimages=0;
function add(after,select) {
 let gA=after?[...select.slice(0,2),1,1]:[1,1,1,1],gB=[],gC=after?[select[2],1,1]:[1,1,1],gD=after?[select[3],1,1]:[1,1,1], groups=[gA,gB,gC,gD];
 const pA=after?-(z(gA)): -2;
 let pads=groups.map((w,g)=>g===0?[pA===0?0:-1,pA===-2?-1:0]:g===1?[0,0]:[-1,after&&w[0]===-1?0:-1]);
 let oriented=groups.map((w,g)=>[...w,...pads[g]]), original=oriented.map((w,g)=>g<2?w.map(x=>-x):w);
 let [q1,q2,q3,q4]=original.map(z);
 if(q1+q3+q4||q2+q3-q4)throw Error('corner weighted name');
 let cv=[];
 for(let [g,W] of groups.entries()){
  for(let a of W){const v=g<2?(a===-1?[1,1]:a===0?[0,-1]:[1,0]):(a===-1?[1,0]:a===0?[0,1]:[1,1]);cv.push(v);}
  for(let d of [2,14])for(let j=0;j<oriented[g].length;j++){
   let a=original[g][j],v;
   if(j<W.length){let l=cv[cv.length-W.length+j];v=[0,0,0,...l];}
   else v=[1,0,0,0,g<2?d:0];
   if(M(d,a,inv(d,a,v)).some((x,i)=>x!==v[i]))throw Error('original inverse');
   preimages++;
  }
 }
 names.push(original.flat());vecs.push([after?-1:1,prod(cv)]);
}
add(false,[]);for(let w of cart(range(4).map(()=>[-1,0])))add(true,w);
if(vecs[0][1].some((x,i)=>vecs.reduce((s,[c,v])=>s+c*v[i],0)))throw Error('tensor neq');
let support=range(names[0].length).filter(j=>new Set(names.map(x=>x[j])).size>1).length;
if(support!==8||names.length!==17)throw Error('support');
let frac=cart([[-2,-1,0,1,2],[-2,-1,0,1,2]]).filter(([u,v])=>u+v===2&&u-v===0);
let even=frac.filter(([u,v])=>u%2===0&&v%2===0);
if(frac.length!==1||even.length!==0)throw Error('parity corner');
if([raysChecked,steps,paddingChecks,maskChecks,accepted.length,preimages].join(',')!=='1681,22960,76264,5308416,5,612')throw Error('regression counts');
console.log(JSON.stringify({raysChecked,steps,paddingChecks,maskChecks,accepted,cornerControl:{originalNames:names.length,varyingSites:support,exactIntegerPreimages:preimages,rationalScaled:frac,literalPoints:even}},null,2));

