"use strict";
// CP070 exact residual, affine involution and signed budget tests.
function run(){
 const assert=(x,m)=>{if(!x)throw Error(m||"failed")},mod=(x,p)=>(x%p+p)%p;
 const pow=(a,n,p)=>{let r=1;a=mod(a,p);while(n){if(n%2)r=r*a%p;a=a*a%p;n=Math.floor(n/2)}return r};
 const sig=(a,p)=>{let v=0;while(a%p===0){a/=p;v++}return (v%2)+2*Number(pow(a,(p-1)/2,p)===p-1)};
 const rank=arr=>{const b=new Map();for(let x of arr)while(x){let i=31-Math.clz32(x);if(b.has(i))x^=b.get(i);else{b.set(i,x);break}}return b.size};
 const basis=[[-1,1],[1,-1],[25585,1],[1,1290],[1290,25585],[-34,-1190],[1,-714],[-510,1]];
 const cols=basis.map(([a,b])=>[3,5,43].reduce((x,p,i)=>x+((sig(a,p)+4*sig(b,p))<<(4*i)),0));
 assert(rank(cols)===8);
 assert(sig(-714,5)===0&&sig(-714,43)===0&&sig(-714,3)===3);
 // At 3, normalized t/3=2/215 has residue 1. In toric-first basis
 // e_3 becomes e_1. Hilbert pairing with (F,I)=(1,1) equals F.
 for(let F=0;F<2;F++)for(let I=0;I<2;I++)assert((F+I+I)%2===F);
 const t=1002, A=mod((1-t)*(1-t**3),32), B=mod((1+t)*(1+t**3),32);
 assert(A===31&&B===3&&pow(5,3,32)===29);
 const bin=[1,4,6,4,1];
 const v=bin.map((x,j)=>mod(x-Number(j===0),8));
 assert(v.join(",")==="0,4,6,4,1");
 // Every possible lift of the five generator values has nonzero A^2 defect.
 for(let z=0;z<32;z++){
   const V=v.map((x,j)=>x+8*((z>>j)&1));
   const defect=V.map((x,j)=>mod((1+(-1)**(j+1))*x,16));
   assert(defect[1]===8&&defect[3]===8);
 }
 // Scalar determinant-budget minimizer; rationally independent test weights
 // are not required for this finite piecewise linear identity.
 let scalarCases=0;
 for(let r=1;r<=5;r++)for(let a=-4;a<=4;a++)for(let b=-4;b<=4;b++)for(let D=-8;D<=8;D++){
  let aa=mod(a,r),bb=mod(b,r),best=Infinity,brute=Infinity;
  for(let x of aa===0?[0]:[aa,aa-r])for(let y of bb===0?[0]:[bb,bb-r])best=Math.min(best,Math.max(0,-x)*2+Math.max(0,-y)*3+Math.max(0,D+2*x+3*y));
  for(let i=-6;i<=6;i++)for(let j=-6;j<=6;j++){
   let x=a+r*i,y=b+r*j;brute=Math.min(brute,Math.max(0,-x)*2+Math.max(0,-y)*3+Math.max(0,D+2*x+3*y));
  }assert(best===brute);scalarCases++;
 }
 return {cols,rank:rank(cols),hilbertTests:4,unitProducts:[A,B],rawMomentInvolutionDefectLifts:32,scalarCases}
}
console.log(JSON.stringify(run(),null,2));
