// AP-005.1 smallest full affine cubic positive control, standard Node.
const assert=(ok,...m)=>{if(!ok)throw new Error(m.join(" "));};
const det=(M)=>M.length===0?1:M[0].reduce((z,x,j)=>z+(-1)**j*x*det(M.slice(1).map(r=>r.filter((_,k)=>k!==j))),0);
const equal=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
const mul=(A,B)=>A.map(a=>[...Array(B[0].length).keys()].map(j=>a.reduce((z,x,i)=>z+x*B[i][j],0)));
const add=(A,B)=>A.map((a,i)=>a.map((x,j)=>x+B[i][j]));
const I=Array.from({length:4},(_,i)=>Array.from({length:4},(_,j)=>+(i===j)));
const id=[0,0,0], A=[5,0,0], B=[0,5,0], bases=[id,[1,0,0],[0,1,0],[0,0,1]];
const group=([x,y,z],[u,v,w])=>[x+u,y+v,z+w+x*v];
const inv=([x,y,z])=>[-x,-y,x*y-z];
const pref=(moves)=>moves.reduce((out,g)=>(out.push(group(out.at(-1),g)),out),[id]);
const target=pref([A,B,inv(A),inv(B)]), helper=pref([A,inv(A)]);
const ellCoords=([x,y,z])=>[1-x-y-z,x,y,z];
const RR=g=>bases.map(x=>ellCoords(group(x,g)));
const layers=P=>P.slice(1).map((g,j)=>RR(group(g,inv(P[j]))));
const L=layers(target), Lh=layers(helper), T=L.reduce((a,b)=>mul(b,a),I), H=Lh.reduce((a,b)=>mul(b,a),I);
const max=M=>Math.max(...M.flat().map(Math.abs));
assert(equal(target,[[0,0,0],[5,0,0],[5,5,25],[0,5,25],[0,0,25]]));
assert(equal(T,RR([0,0,25]))&&equal(H,I));
assert(T.every((row,i)=>row.every((a,j)=>(a-I[i][j])%25===0)));
assert([...L,...Lh].every(M=>det(M)===1));
assert(equal(L.map(max),[6,35,26,10])&&max(T)===26);
const section=(g,w=1)=>bases.map(x=>{const [a,b,c]=group(x,g);return [1,a,w*b,w*c];});
function derr(R,g,h,w=1){
 const F=section(g,w), G=section(h,w);
 return [...Array(16).keys()].map(row=>{const y=row>>2,k=row%4;
  return [...Array(4).keys()].map(x=>R[y][x]*(F[x][k]-G[y][k]));});
}
const expand=R=>[...Array(16).keys()].map(i=>[...Array(16).keys()].map(j=>i%4===j%4?R[i>>2][j>>2]:0));
const E=derr(RR(A),id,A), targetE=mul(expand(L.slice(1).reduce((a,b)=>mul(b,a),I)),E),
 helperE=mul(expand(RR(inv(A))),E);
assert(equal(add(targetE,mul(derr(L.slice(1).reduce((a,b)=>mul(b,a),I),A,target.at(-1)),RR(A))),derr(T,id,target.at(-1))));
assert(equal(add(helperE,mul(derr(RR(inv(A)),A,id),RR(A))),derr(I,id,id)));
const mNorm=det([[-3,0,2],[1,-3,0],[0,1,-3]]);
assert(mNorm===-25 && 25**3/(-mNorm)===625);
const hensel=(h)=>{let r=3,m=5;for(let i=1;i<h;i++){const roots=[0,1,2,3,4].map(t=>r+m*t).filter(t=>(t**3-2)%(5*m)===0);assert(roots.length===1);r=roots[0];m*=5;}return r;};
const localKernel=(M,v,p)=>M.every(row=>row.reduce((z,x,i)=>z+x*v[i],0)%p===0);
let depthCases=0;
for(const h of [1,2,3,4]){
 const m=5**h,w=(hensel(h+2)-3)/25;
 assert(Number.isInteger(w)&&w%5!==0);
 const d=derr(RR(A),id,A,w), dt=derr(T,id,target.at(-1),w);
 const et=mul(expand(L.slice(1).reduce((a,b)=>mul(b,a),I)),d),eh=mul(expand(RR(inv(A))),d);
 const vals=h<=2?[...Array(m).keys()]:[0,1,4,5,10,5**(h-2),5**(h-1),m-1];
 for(const x of vals)for(const y of vals)for(const z of vals){
  const v=[0,x,y,z],is=h=>v.every(c=>c%5**Math.max(0,h)===0);
  assert(localKernel(d,v,m)===is(h-1));
  assert(localKernel(et,v,m)===is(h-1)&&localKernel(eh,v,m)===is(h-1));
  assert(localKernel(dt,v,m)===is(h-2)); ++depthCases;
 }
}
let certCases=0;
for(const p of [31,43]){
 const roots=[...Array(p).keys()].filter(x=>(x**3-2)%p===0);assert(roots.length===3);
 for(const a of roots){
  const w=(a-3)*[...Array(p).keys()].find(x=>25*x%p===1);
  assert(w%p!==0);
  const M=derr(RR(A),id,A,w), N=derr(T,id,target.at(-1),w);
  for(const x of [...Array(p).keys()])for(const y of [...Array(p).keys()])for(const z of [...Array(p).keys()]){
   const v=[0,x,y,z],is=x===0&&y===0&&z===0;
   assert(localKernel(M,v,p)===is&&localKernel(N,v,p)===is);++certCases;
  }
 }
}
let gridCases=0;
for(let Lx=1;Lx<=6;Lx++)for(let j=-3;j<=3;j++){
 const prefix=target[2],offset=group(group(prefix,[j,0,0]),inv(prefix));
 assert(equal(offset,[j,0,-5*j]));
 let c=0;
 for(let x=-Lx;x<=Lx;x++)for(let y=-Lx;y<=Lx;y++)for(let z=-(Lx**2);z<=Lx**2;z++){
  const [a,b,d]=group([x,y,z],offset); if(Math.abs(a)<=Lx&&Math.abs(b)<=Lx&&Math.abs(d)<=Lx**2)++c;
 }
 const nx=2*Lx+1,nz=2*Lx**2+1;
 assert(c===nx*Math.max(0,nx-Math.abs(j))*Math.max(0,nz-5*Math.abs(j)));++gridCases;
}
let HenselCases=0;
for(let b=2;b<=5;b++){
 const m=5**b,r=hensel(b),r1=hensel(b+1);
 for(const helperLabel of [r,r+5**b]){
  const c=helperLabel-3, unitInv=-(r1*r1+3*r1+9);
  // Only a modular representative of q is used in this independent replay;
  // the integral coefficient in K is exactly -c(α²+3α+9).
  const q=(c*unitInv)%(5*m);
  assert(c%25===0 && q%25===0 && (q-25)%m===0);
  assert((q-25)%(5*m)===0? (r1-helperLabel)%(5*m)===0 : (r1-helperLabel)%(5*m)!==0);
  const W=pref([A,[0,q/5,0],inv(A),[0,-q/5,0]]);
  const P=layers(W).reduce((a,b)=>mul(b,a),I);
  assert(equal(P,RR([0,0,q])) && P.every((row,i)=>row.every((a,j)=>(a-T[i][j])%m===0)));
  ++HenselCases;
 }
}
console.log(JSON.stringify({depthCases,certCases,gridCases,HenselCases,denominatorNorm:625,layerMax:L.map(max),targetMax:max(T)}));