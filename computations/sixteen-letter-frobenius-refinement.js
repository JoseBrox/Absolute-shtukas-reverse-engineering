"use strict";
const A=(x,msg)=>{if(!x)throw Error(msg);};
const e=(i)=>Array.from({length:5},(_,j)=>BigInt(i===j));
const sum=(u,v,k=1n)=>u.map((x,j)=>x+k*v[j]);
const d=(u,v)=>u.reduce((z,x,j)=>z+x*v[j],0n);
const det3=M=>M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
 -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
 +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]);
const J=[sum(e(0),e(1)),sum(e(2),e(3))];
for(const [i,x] of [[0,sum(e(3),e(4))],[1,sum(e(1),e(4))]]){
 const [a,b,c]=J.concat([x]),G=[a,b,c].map(u=>[a,b,c].map(v=>d(u,v)));
 A(det3(G)===6n&&d(a,a)===2n&&d(b,b)===2n&&d(c,c)===2n,"absolute true Frobenius calibration");
 // The three rows 0, 2 and 4 read the actual original three labels integrally.
 A(det3([0,2,4].map(t=>[a[t],b[t],c[t]]))===1n,"primitive submodule");
 for(const s of [-1n,1n]){
  let k=sum(b,a,s);
  const K=d(k,k)*d(c,c)-d(k,c)**2n;
  A(K===7n&&2n*K===14n,"exact branches and section ratio 7/3");
 }
 // q41 kernel is exactly c; multiply the 2-by-2 Schur complement by 2.
 const q31=[a,b].map(u=>[a,b].map(v=>2n*d(u,v)-d(u,c)*d(v,c)));
 A(q31[0][0]===BigInt(i===0?4:3)&&q31[1][1]===BigInt(i===0?3:4)&&
   q31[0][1]===0n&&q31[1][0]===0n,"common quotient exact metric");
 const tensorNormSquared=q31[0][0]**2n; // ||u0||^2=4 cancels denominator 2^2.
 A(tensorNormSquared===BigInt(i===0?16:9),"actual marked tensor refinement");
 let count=0,minNumer=999999n;
 for(let s=-10n;s<=10n;s++)for(let t=-10n;t<=10n;t++){
  const k=sum(b,a,s),l=sum(c,a,t);
  const det=d(k,k)*d(l,l)-d(k,l)**2n;
  if(2n*det<minNumer)minNumer=2n*det;
  if(d(a,k)===0n&&d(a,l)===0n)count++;
 }
 A(count===(i===0?1:0)&&minNumer===BigInt(i===0?6:8),"local graph minima");
}
console.log({q40NormSquared:"6/7",q40SectionRatioSquared:"7/3",q41GramDiagonals:[["2","3/2"],["3/2","2"]],actualTensorNormSquared:[16,9]});
{
 const X=[sum(e(0),e(1)),sum(e(2),e(1),-1n),sum(e(3),e(2),-1n)];
 const G=X.map(x=>X.map(y=>d(x,y)));
 A(det3(G)===4n&&det3([0,2,3].map(i=>X.map(x=>x[i])))===1n,"A3 primitive coefficient realization");
 let r40=99n,w40=[];
 for(let s=-8n;s<=8n;s++)for(let t=-8n;t<=8n;t++){
  const k=sum(X[1],X[0],s),l=sum(X[2],X[0],t);
  const K=d(k,k)*d(l,l)-d(k,l)**2n;
  A(K===(2n*s+t-1n)**2n+2n+2n*t*t,"A3 q40 exact formula");
  if(K<r40){r40=K;w40=[];}
  if(K===r40)w40.push(s+":"+t);
 }
 A(r40===3n&&w40.join()==="0:0,1:0","A3 q40 min");
 let r41=99n;
 for(let a=-4n;a<=4n;a++)for(let b=-4n;b<=4n;b++){
  const n=4n*a*a+4n*a*b+3n*b*b;
  for(let x=-3n;x<=3n;x++)for(let y=-3n;y<=3n;y++)for(let z=-3n;z<=3n;z++){
   if(a*y+b*z!==1n)continue;
   const k=sum(sum(X[0].map(c=>c*x),X[1],y),X[2],z);
   const v=n*d(k,k);
   if(v<r41)r41=v;
  }
 }
 A(r41===6n,"A3 q41 squared distortion min 3/2");
 console.log({A3MinSquaredDistortion:["3/2","3/2","1"]});
}