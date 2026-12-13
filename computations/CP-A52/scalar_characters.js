// Independent exact replay of IR16/IR17 odd phase and mask computation.
// Inputs: IR79, 328e472550620b4750ca10b53ce7845e4556503f.
function scalarCharacters() {
  const assert=(b,s)=>{if(!b)throw Error(s||"assertion failed")};
  const mod=(a,m)=>(a%m+m)%m;
  function pow(a,n,m){a=mod(a,m);let r=1;while(n>0){if(n%2)r=r*a%m;a=a*a%m;n=Math.floor(n/2)}return r}
  function inv(a,m){let x=mod(a,m),y=m,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1,"inverse");return mod(u,m)}
  const det=g=>g[0]*g[3]-g[1]*g[2],mm=(g,h,m)=>[g[0]*h[0]+g[1]*h[2],g[0]*h[1]+g[1]*h[3],g[2]*h[0]+g[3]*h[2],g[2]*h[1]+g[3]*h[3]].map(x=>mod(x,m));
  function mi(g,m){return [g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g),m),m))}
  function* group(m){for(let a=1;a<m;a+=2)for(let b=0;b<m;b+=2)for(let c=0;c<m;c+=2)for(let d=1;d<m;d+=4)yield[a,b,c,d]}
  const gens=[[1,0,2,1],[31,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]], ct=g=>+(mod(det(g),8)===3||mod(det(g),8)===5);
  const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0), eye=n=>Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), mul=(A,B,m)=>A.map(r=>B[0].map((_,j)=>mod(dot(r,B.map(v=>v[j])),m)));
  function dual(g,m){const [a,b,c,d]=mi(g,m);return Array.from({length:5},(_,j)=>{let r=[1];for(let i=0;i<4;i++){let x=i<4-j?a:b,y=i<4-j?c:d,rr=Array(r.length+1).fill(0);r.forEach((v,k)=>{rr[k]=mod(rr[k]+x*v,m);rr[k+1]=mod(rr[k+1]+y*v,m)});r=rr}return r})}
  const rows=[[1,0,0,0,0],[0,0,0,0,1],[1,4,6,4,1],[0,4,0,0,0],[0,0,0,4,0]];
  // F_{2857^2}, encoded by a+2857*b for a+b sqrt(5).
  const p0=2857, enc=(a,b=0)=>mod(a,p0)+p0*mod(b,p0), dec=x=>[x%p0,Math.floor(x/p0)], plus=(x,y)=>{let[a,b]=dec(x),[c,d]=dec(y);return enc(a+c,b+d)}, neg=x=>{let[a,b]=dec(x);return enc(-a,-b)}, sub=(x,y)=>plus(x,neg(y)), times=(x,y)=>{let[a,b]=dec(x),[c,d]=dec(y);return enc(a*c+5*b*d,a*d+b*c)}, sq=x=>times(x,x);
  function fp(x,n){if(n<0)return fp(fp(x,p0*p0-2),-n);let r=1;while(n){if(n%2)r=times(r,x);x=sq(x);n=Math.floor(n/2)}return r}
  const div=(x,y)=>{assert(y!==0);return times(x,fp(y,p0*p0-2))}, prod=(...xs)=>xs.reduce(times,1);
  const lam=div(96,215),mu=sub(1,lam),zeta=1133,ii=896;
  assert(pow(5,(p0-1)/2,p0)===p0-1&&sq(zeta)===ii&&sq(ii)===p0-1);
  function add(P,Q){if(!P)return Q;if(!Q)return P;let[x,y]=P,[u,v]=Q;if(x===u&&plus(y,v)===0)return null;let s=x===u?div(plus(sub(prod(3,x,x),prod(2,plus(1,lam),x)),lam),prod(2,y)):div(sub(v,y),sub(u,x));let X=sub(sub(plus(sq(s),plus(1,lam)),x),u);return[X,sub(times(s,sub(x,X)),y)]}
  const A16=[enc(2721,503),enc(505,762)],B16=[enc(2112,735),enc(533,2118)],dbl=P=>add(P,P),eq=(a,b)=>String(a)===String(b);
  assert(eq(dbl(A16),[231,2726])&&eq(dbl(B16),[262,2508]));
  function multiples(P){let r=[null];for(let k=1;k<16;k++)r.push(add(r[k-1],P));assert(add(r[15],P)===null);return r}
  const aa=multiples(A16),bb=multiples(B16),point=(a,b)=>add(aa[mod(a,16)],bb[mod(b,16)]);
  const f0=P=>div(sub(sq(P[0]),lam),prod(2,P[1])),f1=P=>div(sub(sq(sub(P[0],1)),mu),prod(2,P[1]));
  function roots(P,Q,z){
    let A=dbl(P),B=dbl(Q),r=dbl(A)[0],s=sub(dbl(B)[0],1),i=sq(z),sqrt2=plus(z,fp(z,-1)),x=f0(A),y=f1(B);
    assert(sq(r)===lam&&sq(s)===mu&&sq(sqrt2)===2);
    function chain(a8,a16,a1,b1,u){assert(sq(a8)===b1&&plus(prod(2,a8),a1)===fp(plus(1,u),4));let v=div(sub(plus(plus(a16,a1),div(b1,a16)),fp(plus(1,u),4)),prod(2,sq(plus(1,u))));assert(sq(v)===prod(2,u,plus(1,sq(u))));return v}
    const ax=P=>div(sq(plus(neg(P[0]),r)),neg(P[0])), bx=P=>{let X=sub(P[0],1);return div(sq(sub(X,s)),X)};
    let u=neg(times(i,x)), v=chain(ax(A),ax(P),sub(plus(1,sq(r)),times(6,r)),neg(prod(4,r,sq(sub(1,r)))),u);
    let L=div(prod(fp(z,3),sqrt2,i,f1(A)),v);
    assert(div(bx(B),prod(2,plus(1,s)))===y);
    let w=chain(bx(B),bx(Q),plus(plus(1,sq(s)),times(6,s)),prod(4,s,sq(plus(1,s))),y), M=div(w,times(sqrt2,f0(B)));
    let h=times(i,f1(A)), hp=div(sq(y),h), xi=fp(L,-1);
    let fl=div(sub(sq(sub(P[0],lam)),times(lam,sub(lam,1))),times(2,P[1]));
    let W=div(prod(y,z,sub(plus(1,x),h),plus(1,times(i,x)),fl),prod(sqrt2,xi,sub(1,h),h,hp));
    assert(sq(L)===fp(x,-1)&&fp(L,8)===fp(lam,-1)&&sq(M)===y&&fp(M,8)===mu);
    assert(sq(W)===prod(hp,plus(1,x),plus(1,times(i,x))));
    return {L,M,h,hp,W,x,y,xi,r,s}
  }
  const base=roots(A16,B16,zeta),logs8=new Map(Array.from({length:8},(_,k)=>[fp(zeta,k),k])),logs4=new Map(Array.from({length:4},(_,k)=>[fp(ii,k),k])), phases=new Map;
  let defectChecks=0;
  for(let g of group(16)){
    let [a,b,c,d]=g,chi=mod(det(g),8),R=roots(point(a,c),point(b,d),fp(zeta,chi)),l=logs8.get(div(R.L,base.L)),m=logs8.get(div(R.M,base.M)),j=mod((d-1)/4+ct(g),2),A=c/2%2,B=b/2%2,C=mod((det(g)-1)/2,2),a0=mod((a*a-1)/8,2),u=mod(-l,4);
    assert(Number.isInteger(l)&&Number.isInteger(m));
    assert(div(A?R.hp:R.h,base.h)===(j?p0-1:1),"transfer sign");
    let divisor=prod(fp(base.W,chi),fp(base.y,-chi*u));
    for(let k=0;k<4;k++)divisor=times(divisor,fp(sub(1,prod(fp(ii,k),base.x)),-Math.floor(chi*(k-u)/4)));
    let S=mod(chi*logs4.get(div(R.W,divisor))+u*m,4);
    assert(S%2===mod(j+B,2),"S parity");
    assert(mod(a*b/2-det(g)*m-4*a0,8)===0);
    let Lg=mod(((d-b)*(a-c)**3-1)/2,8);
    assert(mod(Lg-det(g)*(-3*(det(g)-1)/2-l-m)-4*(a0+(l-A)/2+C),8)===0);
    const D=dual(g,64),P=mul(rows,D,64);
    for(let [jh,th,mh] of [[1,0,0],[0,1,0],[0,0,1]]){
      const bh=mh%2,Y=[0,4*jh,4*jh,mh+4*th,4*bh],expected=[32*A*bh,-4*b*a**3*(mh+4*th)+32*B*jh,8*Lg*mh+32*mod(C+A+B,2)*(jh+th),4*(4*(det(g)-1)*jh+8*A*jh-4*det(g)*A*mh),4*((det(g)-1)*(mh+4*th)+8*(a0*bh+B*jh+A*bh))];
      for(let k=0;k<5;k++){assert(mod(dot(P[k],Y)-dot(rows[k],Y)-expected[k],64)===0,"defect");defectChecks++}
    }
    phases.set(String(g),{l,m,j,S});
  }
  const phase=g=>phases.get(String(g.map(x=>mod(x,16))));
  for(let g of group(16))for(let h of gens){let x=phase(g),y=phase(h),z=phase(mm(g,h,16));assert(mod(z.S-x.S-y.S+det(g)*x.l*y.m,4)===0,"Steinberg law")}
  assert(eq(gens.map(g=>phase(g).S),[0,0,1,0,3]));
  // Check all mod-32 matrices against the closed A45 reference recurrence.
  function low(g){let {m,j,S}=phase(g),B=g[1]/2%2;return [0,-4*m*m,8*((3*m*m-m)/2+3*S+2*j-2*B),-16*j,4*m].map(x=>mod(x,32))}
  function ref(g){let {m,j}=phase(g),B=g[1]/2%2;return [0,mod(-4*m*m-16*B,32),mod(low(g)[2]-16*ct(g),32),mod(-16*j-16*ct(g),32),mod(4*m-16*ct(g),32)]}
  // The fifth component includes chi15=chi30+chi2, with chi30 set zero.
  let edgeCount=0;
  for(let g of group(32)){let D=dual(g,32),def=mul(rows,D,32).map((r,i)=>mod(r[3]-rows[i][3],32));for(let h of gens){let a=ref(g),b=ref(h),c=ref(mm(g,h,32));assert(c.every((x,i)=>mod(x-a[i]-b[i]-def[i]*(h[1]/2%4),32)===0),"old projection law");edgeCount++}}
  for(let [i,g] of gens.entries()){
    let a=ref(g),B=g[1]/2%2,r0=mod(Math.floor(g[1]/4)+(g[3]-1)/4,2);
    let expected=[0,12*B,8*mod(r0+ct(g),2)+16*(i===3?1:0),16*(i===3?1:0),4*(g[1]/2%4)+16*(i===3?1:0)];
    assert(a.every((x,k)=>mod(x-expected[k],32)===0),"A45 generator");
  }

const fL=P=>div(sub(sq(sub(P[0],lam)),times(lam,sub(lam,1))),times(2,P[1]));
let vals=[],n=0;
for(let g of group(16)){
 let [a,b,c,d]=g,chi=det(g),C=mod((chi-1)/2,2);
 if(c%8||mod(a*a,16)!==1||b/2%2!==C)continue;
 let P=point(a,c),Q=point(b,d),R=roots(P,Q,fp(zeta,mod(chi,8))),p=phase(g);
 let U=mod(c/8,2),V=mod((a*a*d**4-1)/16,2);
 let X=dbl(A16)[0];assert(dbl(P)[0]===X);
 let chars=[C,ct(g),mod((3*(chi-1)-p.l)/4,2)];
 for(let fn of [f0,f1,fL]){let w=div(fn(P),fn(A16));assert(w===1||w===p0-1);chars.push(+(w!==1))}
 assert(chars[2]===0||chars[2]===1);
 vals.push([chars,U,V]);n++;
}
assert(n===128);
let out={};for(let k of [1,2])out[k]=Array.from({length:64},(_,i)=>i).filter(i=>vals.every(v=>v[0].reduce((z,x,j)=>z^(((i>>j)&1)*x),0)===v[k]));
return {n,out,example:vals.slice(0,12),rootSquares:[sq(f0(A16)),sq(f1(A16)),sq(fL(A16))]};
}
console.log(JSON.stringify(scalarCharacters()));
