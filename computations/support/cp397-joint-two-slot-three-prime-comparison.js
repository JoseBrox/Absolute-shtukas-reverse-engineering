'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,w0=M-1n,w1=4n*M+2n;
assert.equal(M%31n,28n);assert.equal(w0%31n,27n);assert.equal(w1%31n,21n);
assert(19*20<21*19&&23*20>=21*19);
const det=A=>A.length===1?A[0][0]:A[0].reduce((s,v,j)=>s+(-1)**j*v*det(A.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
const samples=[
 [[0,2,0,2],[0,4,3,1],[1,2,1,-2],[2,1,1,-4],[2,-1,1,4]],
 [[0,1,0,1],[0,3,3,2],[1,1,1,-1],[2,-2,1,3],[3,-2,0,-3]]
];
function toy(k,c){
 const u=Math.floor(k/4),w=Math.floor((Math.abs(c)-1)/4);
 assert.equal(u,0);assert.equal(w,0);
 const h=(k>>1)&1,b=Math.abs(c)&1,kb=k&1,l=Math.floor((Math.abs(c)-1)/2),z=(kb+h)%2,la=h^b;
 const ep=l,fp=kb^h^l,bp=ep^la;
 return [2*ep+fp,(z?-1:1)*Math.sign(c)*(2*h+2-bp)];
}
const ds=samples.map((rows,la)=>{
 for(const [a,b,c,d] of rows){
   assert.equal(((a>>1)&1)^(Math.abs(b)&1),la);
   assert.deepEqual(toy(a,b),[c,d]);assert.equal((a+b-c-d)%2,0);
 }
 return det(rows.slice(1).map(row=>row.map((v,j)=>v-rows[0][j])));
});
assert.deepEqual(ds,[2,-2]);
const ps=[7,11,19];
const caps=[];
for(const p of [7,11,19,23,31])for(let h=1;h<=4;h++){
 const q=p**h;
 let one=0;
 for(let a=0;a<q;a++)if(ps.includes(p)?p*a%q===0:a===0)one++;
 assert.equal(one,ps.includes(p)?p:1);
 caps.push([p,h,one**2,1]);
}
const dot=(a,b)=>a.reduce((s,x,j)=>s+x*b[j],0);
const a0=[1,.5],a1=[1.5,.5],b0=[.5,.25],b1=[.75,.125];
assert.equal(dot(a0,b0)+dot(a1,b1),29/16);
assert.equal(dot(a0,b1)+dot(a1,b0),27/16);
const A=4804584757/79022710*Number(w0),C=1254014690/79022710*Number(w1),B=-2429595052/79022710*Math.sqrt(Number(w0*w1));
const lo=2*(A*C-B*B)/(A+C+Math.hypot(A-C,2*B));
const t=(5*(A+C)+Math.sqrt(25*(A+C)**2-64*A*C))/4;
assert(Math.abs(3*(A/(t-A)+C/(t-C))-2)<1e-12);
console.log(JSON.stringify({determinants:ds,caps,cost:t/lo,combinedSourceCoeff:29/16,swapCoeff:27/16,prime31:false}));
