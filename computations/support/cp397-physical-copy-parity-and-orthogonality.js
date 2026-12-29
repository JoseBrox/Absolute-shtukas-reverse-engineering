'use strict';
const assert=require('node:assert/strict');
const M=4n*7n**4n*11n**4n*19n**4n*23n**4n,Q=M/4n,L=M/(19n**4n),R=19n**4n;
const halfLabel=M*M/2n;
assert.equal((halfLabel*(M*M-1n)/24n)%2n,1n);
const diag=2n*M*M*(M-1n)*(2n*M-1n)/6n,target=M*M*(M-1n)**2n/2n;
assert.equal(diag%16n,0n);
assert.equal(target%16n,8n);
assert.equal((diag/2n)%16n,8n);
assert.equal((target/2n)%16n,4n);
function bitMap(h,k,l,s){return [l,k^h^l,h,((k+h)&1)?-s:s];}
const bits=[0,1], sign=[-1,1];
const triples=bits.flatMap(h=>bits.flatMap(k=>bits.flatMap(l=>sign.map(s=>[h,k,l,s]))));
let walsh=0;
for(const a of triples){
 const [h,k,l,s]=a,[j,m,n,t]=bitMap(...a);
 assert.deepEqual(bitMap(j,m,n,t),a);
 assert.deepEqual(bitMap(h,k,l,-s),[j,m,n,-t]);
 assert.equal(k^h,m^j);
 walsh+=(4*h+2*k-3)*(4*j+2*m-3);
}
assert.equal(walsh,0);
function decode(k,c){const u=Math.floor(k/4),offset=k%4,h=offset>>1,b=Math.abs(c)%2,l=Math.floor((Math.abs(c)-1)%4/2);return [u,Math.floor((Math.abs(c)-1)/4),h,offset&1,l,Math.sign(c),h^b];}
function encode(u,w,h,k,l,s,la){return [4*u+2*h+k,s*(4*w+2*l+2-(h^la))];}
const sigma=x=>3*(x%3)+Math.floor(x/3);
function f(k,c){
 const [u,w,h,kb,l,s,la]=decode(k,c),[a,b,d,e]=bitMap(h,kb,l,s);
 return encode(sigma(w),sigma(u),a,b,d,e,la);
}
const ToyM=36;
const means=[0,1].map(la=>{
 let nk=0,sum=0,cpp=0,mix0=0,mix1=0,flips=0;
 for(let k=0;k<ToyM;k++)for(let c=-ToyM;c<=ToyM;c++)if(c&&decode(k,c)[6]===la){
  assert.deepEqual(encode(...decode(k,c)),[k,c]);
  const [a,b]=f(k,c);
  assert.deepEqual(f(a,b),[k,c]);assert.deepEqual(f(k,-c),[a,-b]);
  assert.equal(decode(a,b)[6],la);
  assert.equal((k+(Math.abs(c)%2))%2,(a+(Math.abs(b)%2))%2);
  if(k%2!==a%2){flips++;assert.notEqual(Math.abs(c)%2,Math.abs(b)%2);}
  nk++;sum+=(2*k-ToyM+1)*(2*a-ToyM+1);cpp+=c*b;mix0+=(2*k-ToyM+1)*b;mix1+=(2*a-ToyM+1)*c;
 }
 assert.equal(nk,ToyM*ToyM);assert.equal(flips,nk/2);
 assert.deepEqual([sum,cpp,mix0,mix1],[0,0,0,0]);
 return [nk,flips];
});
console.log(JSON.stringify({M:String(M),L:String(L),R:String(R),lowerAbsCov:['4',String(M*M)],corrBounds:[Number(L*L-1n)/Number(M*M-1n), Number((L-1n)*(L-2n))/Number(2n*(M+1n)*(2n*M+1n))],toyMeans:means}));
