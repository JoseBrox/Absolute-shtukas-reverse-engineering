// AP175: refine AP167 by the transported p^-1 Frobenius coinvariant presentation.
// AP167's exact modular Smith and kernel routines retained.
// The group matrices are the prescribed tame Kummer models. Smith/kernel
// method follows RA176/RA180 (credit E); the inertia basis and bound are AP167.
"use strict";
const assert=(x,msg="assertion")=>{if(!x)throw Error(msg)};
const mod=(a,m)=>(a%m+m)%m;
function vp(a,l){if(a===0n)return Infinity;let n=0;while(a%l===0n){a/=l;n++}return n}
function inv(a,m){let b=m,u=1n,v=0n;a=mod(a,m);while(b){let q=a/b;[a,b]=[b,a-q*b];[u,v]=[v,u-q*v]}assert(a===1n);return mod(u,m)}
function bin(n,k){let z=1n;for(let i=1;i<=k;i++)z=z*BigInt(n+1-i)/BigInt(i);return z}
function comps(k,n){if(n===1)return[[k]];let out=[];for(let j=0;j<=k;j++)for(let v of comps(k-j,n-1))out.push([j,...v]);return out}
function mat(bas,chi,c,M){let pos=new Map(bas.map((v,i)=>[v.join(),i])),d=bas.length,A=Array.from({length:d},()=>Array(d).fill(0n));for(let j=0;j<d;j++){let[b,x,y,z]=bas[j];for(let i=0;i<=x;i++)for(let h=0;h<=y;h++)for(let l=0;l<=z;l++){
let r=pos.get([b+x-i+y-h+z-l,i,h,l].join());if(r===undefined)continue;A[r][j]=mod(A[r][j]+chi**BigInt(b+1)*bin(x,i)*bin(y,h)*bin(z,l)*c[0]**BigInt(x-i)*c[1]**BigInt(y-h)*c[2]**BigInt(z-l),M)}}return A.map((r,i)=>r.map((v,j)=>mod(v-BigInt(i===j),M)))}
function smith(A,l,n,ker=false){const M=l**BigInt(n),R=A.length,d=A[0].length,V=ker?Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>BigInt(i===j))):null;
A=A.map(r=>r.map(x=>mod(x,M)));let vals=[];
for(let s=0;s<Math.min(R,d);s++){let a=n,rr=-1,cc=-1;outer:for(let i=s;i<R;i++)for(let j=s;j<d;j++){let v=vp(A[i][j],l);if(v<a){a=v;rr=i;cc=j;if(!a)break outer}}
if(rr<0)break;[A[s],A[rr]]=[A[rr],A[s]];for(let r of A)[r[s],r[cc]]=[r[cc],r[s]];if(V)for(let r of V)[r[s],r[cc]]=[r[cc],r[s]];
let z=l**BigInt(a),u=inv(A[s][s]/z,M);A[s]=A[s].map(x=>mod(x*u,M));assert(A[s][s]===z);
for(let i=s+1;i<R;i++){assert(A[i][s]%z===0n);let c=A[i][s]/z;if(c)for(let j=s;j<d;j++)A[i][j]=mod(A[i][j]-c*A[s][j],M)}
for(let j=s+1;j<d;j++){assert(A[s][j]%z===0n);let c=A[s][j]/z;if(c){for(let i=s;i<R;i++)A[i][j]=mod(A[i][j]-c*A[i][s],M);if(V)for(let r of V)r[j]=mod(r[j]-c*r[s],M)}}vals.push(a)}
return{vals,V}}
function kernel(A,l,n){let M=l**BigInt(n),d=A[0].length,{vals,V}=smith(A,l,n,true),out=[];for(let j=0;j<d;j++){let a=j<vals.length?vals[j]:n;if(!a)continue;let v=V.map(r=>mod(r[j]*l**BigInt(n-a),M));assert(A.every(r=>mod(r.reduce((s,x,i)=>s+x*v[i],0n),M)===0n));out.push(v)}return{out,len:vals.reduce((s,x)=>s+x,0)+(d-vals.length)*n}}
function image(cols,d,l,n){if(!cols.length)return 0;return smith(Array.from({length:d},(_,i)=>cols.map(c=>c[i])),l,n).vals.reduce((s,a)=>s+n-a,0)}
function test(p,l,k,t,s,f){
 const U=comps(k,4).filter(v=>v.slice(1).filter(x=>x>0).length<2);
 const B=comps(k,4).filter(v=>v.slice(1).filter(x=>x>0).length<2||k-v[0]<=t);
 const Q=B.filter(v=>v.slice(1).filter(x=>x>0).length>=2);
 const idx=Q.map(v=>B.findIndex(w=>w.join()==v.join()));
 const a=Math.max(...s.map(x=>vp(x,l)))+Math.max(...Array.from({length:k},(_,i)=>vp(BigInt(i+1),l)));
 const el=[Math.min(...s.map(x=>vp(x,l))),...s.flatMap(x=>Array.from({length:k-1},(_,i)=>vp(x*BigInt(i+2),l)))].sort((a,b)=>a-b);
 assert(el[el.length-1]===a);
 const nI=a+1,MI=l**BigInt(nI);
 const el2=smith(mat(U,1n,s,MI),l,nI).vals.sort((a,b)=>a-b);assert(el.join()===el2.join(),"exact inertia Smith");
 let n=Array.from({length:k+1},(_,i)=>vp(p**BigInt(i+1)-1n,l)).reduce((x,y)=>x+y,0);
 // Exact C_I/(p^-1 F-1)C_I in ordinary monomial coordinates.
 const low=U.filter(v=>v[0]>0),li=low.map(v=>U.findIndex(w=>w.join()==v.join()));
 const I=mat(U,1n,s,MI),F0=mat(low,p,f,MI),ip=inv(p,MI);
 const pres=li.map((ii,j)=>I[ii].concat(F0[j].map((x,z)=>mod(ip*(x+BigInt(j===z))-BigInt(j===z),MI))));
 const sf=smith(pres,l,nI).vals;
 assert(sf.length===low.length&&sf.every(x=>x<=a),"finite coinvariant rank");
 const cl=sf.reduce((x,y)=>x+y,0),ce=Math.max(0,...sf);
 const bottom=Math.min(...s.map(x=>vp(x,l)),vp(p**BigInt(k)-1n,l));
 let gl=bottom,ge=bottom;
 for(let j=1;j<k;j++){const v=s.map(x=>Math.min(vp(x*BigInt(j+1),l),vp(p**BigInt(k-j)-1n,l)));gl+=v.reduce((x,y)=>x+y,0);ge+=Math.max(...v);}
 ge=Math.min(a,ge);
 assert(cl<=gl&&ce<=ge,"Frobenius grade bounds");
 if(!n)return{p:String(p),l:String(l),k,t,a,exps:[],cl,ce,gl,ge};
 const M=l**BigInt(n),gens=[[1n,s],[p,f]],J=kernel(gens.flatMap(([chi,c])=>mat(B,chi,c,M)),l,n),K=kernel(gens.flatMap(([chi,c])=>mat(Q,chi,c,M)),l,n),im=J.out.map(v=>idx.map(i=>v[i])),il=image(im,Q.length,l,n);
 assert(image(J.out,B.length,l,n)===J.len&&image(K.out,Q.length,l,n)===K.len);
 let lens=[];for(let e=0;e<=n;e++)lens.push(image(im.concat(K.out.map(v=>v.map(x=>mod(x*l**BigInt(e),M)))),Q.length,l,n)-il);
 assert(lens[0]===K.len-il&&lens[n]===0);
 let exps=[];for(let e=1;e<=n;e++)for(let j=0;j<lens[e-1]-2*lens[e]+(lens[e+1]||0);j++)exps.push(e);
 assert(exps.reduce((s,a)=>s+a,0)===lens[0]);
 assert(exps.every(x=>x<=a),"phase-independent exponent");
 assert(lens[0]<=el.reduce((s,x)=>s+x,0),"phase-independent length");
 assert(lens[0]<=cl&&exps.every(x=>x<=ce),"exact refined carrying");
 return{p:String(p),l:String(l),k,t,a,exps,oldLength:el.reduce((x,y)=>x+y,0),cl,ce,gl,ge};
}
let out=[];
for(let p of [3n,5n,7n,17n,43n])for(let t of [2,3,4])out.push(test(p,2n,4,t,[2n,2n*p,4n],[0n,0n,(p===5n||p===17n)?(p-1n)/2n:0n]));
for(let [p,d] of [[17n,4n],[257n,64n]])out.push(test(p,2n,4,4,[2n*d,2n*p*d,2n*(d+1n)],[0n,0n,0n]));
for(let [p,l,k,d,f] of [[7n,3n,4,1n,[1n,2n,2n]],[31n,5n,4,5n,[1n,7n,9n]],[11n,5n,2,2n,[0n,1n,2n]],[13n,3n,6,3n,[2n,8n,4n]],[2n,3n,4,1n,[0n,1n,0n]]])
  out.push(test(p,l,k,k,p===2n?[2n*d,2n*(2n*d+4n),2n*(d+1n)]:[2n*d,2n*p*d,2n*(d+1n)],f));
console.log(JSON.stringify(out,null,2));