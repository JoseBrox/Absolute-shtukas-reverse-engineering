"use strict";
const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error(JSON.stringify({got:a,expected:b}));};
const mod=(a,p)=>(a%p+p)%p;
function algebra(m,d){
 const add=([a,b],[c,e])=>[mod(a+c,m),mod(b+e,m)];
 const mul=([a,b],[c,e])=>[mod(a*c+d*b*e,m),mod(a*e+b*c,m)];
 const pow=(x,n)=>{
   let r=[1,0];for(let i=0;i<n;i++)r=mul(r,x);return r;
 };
 return {add,mul,pow};
}
const {add,mul,pow}=algebra(49,31);
eq(pow([1,1],49),[29,43]);
eq(add([1,1],[-29,-43]),[21,7]);
eq(algebra(7,3).pow([3,1],7),[3,6]);
const T=algebra(49,-1);
const delta=T.mul([7,7],[37,0]);
eq(delta,[14,14]);
const c=delta,d=T.add([-7,0],T.mul([4,0],delta));
eq(d,[0,7]);eq(T.add(T.mul([4,0],c),d.map(x=>-x)),[7,0]);
eq(algebra(7,-1).pow([0,1],7),[0,6]);
const q=49;
const residues=[];
for(let a=0;a<7;a++)for(let b=0;b<7;b++)residues.push([a,b]);
const aCount=new Set(),cCount=new Set();
for(const u of residues)for(const v of residues){
  const key=x=>x.map(y=>mod(y,7));
  if(key(v.map((x,i)=>4*u[i]-x)).every(x=>x===0))aCount.add([u,v].join(","));
  if(key(v.map((x,i)=>x-2*u[i])).every(x=>x===0))cCount.add([u,v].join(","));
}
eq([aCount.size,cCount.size],[q,q]);
console.log(JSON.stringify({wittCarry:[3,6],retainedARead:c,extendedAHiddenRead:d,oldRho:[7,0],firstCapSizes:[aCount.size,cCount.size]}));
