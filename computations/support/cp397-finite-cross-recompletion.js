'use strict';
/* G2720: exact finite swap certificate, no enumeration of the whole specimen. */
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n), mod=(a,m)=>(a%m+m)%m;
const abs=x=>x<0n?-x:x;
function assert(ok,msg){if(!ok)throw Error(msg);}
function inv(a,m){let [x,y,t,u]=[0n,1n,m,mod(a,m)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}assert(t===1n,'nonunit');return mod(x,m);}
const crt=ps.map(p=>{const m=p*p,n=m*m,w=Q/n;return {m,n,e:w*inv(w,n)};});
const i4=inv(4n,Q);
function sigma(z){return mod(crt.reduce((s,{m,n,e})=>{const t=mod(z,n);return s+(t%m*m+t/m)*e;},0n),Q);}
function D(b,chi){return 4n*(sigma((b-(1n+chi))*i4)-sigma((b-(2n-chi))*i4))+1n;}
const rows=[
 [307917124655683952n,[725840203541514173n,470633887614927155n],[[28770307743291561n,989394069494845162n],[327887042652572323n,126965612254395846n],[617612338155592150n,1255864465375936886n],[98036858392321370n,720331539097213701n]]],
 [124425216211847951n,[601668346038255350n,619578520880720479n],[[320989364083182229n,696875893613448907n],[102140180081384782n,378140971512674756n],[421599917690610198n,1281852130929318194n],[1050660031803648281n,563946656621968467n]]]];
function readPacket(a,b,h,k,l,t,lambda){
  const kb=k^h^l, ell=k^l;
  const u=sigma((t*b-(2n*h+2n-(l^lambda)))*i4),w=sigma((a-(2n*l+kb))*i4);
  const s=((h+k)%2n?-t:t);
  const A=[4n*u+2n*h+k,s*(4n*w+2n*l+2n-(h^lambda))];
  const H=h,K=1n-k,L=1n-l;
  const br=2n*L+2n-(H^lambda);
  const B=[4n*mod((a-(2n*H+K))*i4,Q)+2n*H+K,t*(4n*mod((t*b-br)*i4,Q)+br)];
  assert(mod(B[0],Q)===a&&mod(B[1],Q)===b&&(K^L)===ell,'literal odd/phase');
  return [A,B];
}
function delta(x,y,i,j){return -(y[0][i]-x[0][i])*(y[1][j]-x[1][j]);}
let kc=0,cc=0;
for(let chi=0n;chi<=1n;chi++){
  const [b0,g,fs]=rows[Number(chi)], bs=[b0,...g,...fs.flat()];
  assert(bs.every(b=>b>0n&&b<Q),'range');
  assert(new Set(bs.map(b=>abs(2n*b-Q))).size===11,'conjugate repeats');
  assert(D(g[1],chi)-D(g[0],chi)===4n*Q,'gross pulse');
  let F=fs.map(([m,p])=>{const z=D(p,chi)-D(m,chi);assert(z%4n===0n,'fine pulse divisor');return z/4n;});
  for(let i=0;i<4;i++)for(let j=0;j<4;j++)assert(mod(F[i],crt[j].n)===(i===j?1n:0n),'fine CRT');
  const T=(-3n*Q-D(b0,chi))/4n;assert(4n*T===-3n*Q-D(b0,chi),'base divisor');
  const rs=crt.map(({n})=>mod(T,n)),S=rs.reduce((a,r,i)=>a+r*F[i],0n),n=(T-S)/Q;
  assert(T===S+n*Q,'exact target');
  const swaps=1n+4n*(rs.reduce((a,r)=>a+r,0n)+abs(n));
  assert(swaps<=1238547n&&2n*swaps+10n<2500000n&&(Q-1n)/4n>2n*swaps+21n,'resource margin');
  for(let lambda=0n;lambda<=1n;lambda++)for(const a of [0n,1n,2n,3n,4n,5n,Q-2n,Q-1n])for(const b of bs){
    const ell=lambda^chi;
    const x=readPacket(a,b,0n,0n,ell,1n,lambda), y=readPacket(a,b,0n,1n,1n^ell,1n,lambda);
    const xm=readPacket(a,Q-b,0n,0n,ell,-1n,lambda), ym=readPacket(a,Q-b,0n,1n,1n^ell,-1n,lambda);
    assert(delta(x,y,0,0)===Q*D(b,chi)*(a%4n===1n?-3n:1n),'κ step');
    const dc=delta(x,y,1,1);assert(dc%(4n*Q)===0n&&abs(dc)<=16n*Q**2n,'c residual');
    for(let i=0;i<=1;i++)for(let j=0;j<=1;j++)assert(delta(xm,ym,i,j)===(i===j?1n:-1n)*delta(x,y,i,j),'sign-mirror correction');
    kc++;
  }
  console.log('chi='+chi,'r='+rs.join(','),'n='+n,'kappa bound='+swaps);
}
for(let lambda=0n;lambda<=1n;lambda++)for(let ell=0n;ell<=1n;ell++)for(let k=0n;k<=1n;k++)for(const w of [0n,1n,31n,Q-2n,Q-1n]){
  const h=1n^lambda,l=k^ell,L=1n-l,a=mod(4n*sigma(w)+2n*l+(k^h^l),Q);
  for(const b of (L===0n?[1n,4n,Q-1n,Q-4n]:[2n,3n,Q-2n,Q-3n])){
    const x=readPacket(a,b,h,k,l,1n,lambda),y=readPacket(a,b,h,k,l,-1n,lambda);
    const xm=readPacket(a,Q-b,h,k,l,-1n,lambda),ym=readPacket(a,Q-b,h,k,l,1n,lambda);
    assert(x[1][0]===y[1][0]&&x[1][1]-y[1][1]===2n*Q,'pure c target step');
    assert(delta(x,y,1,1)===-4n*Q*((h+k)%2n?-1n:1n)*(4n*w+2n*l+1n),'pure c normalized step');
    for(let i=0;i<=1;i++)for(let j=0;j<=1;j++)assert(delta(xm,ym,i,j)===(i===j?1n:-1n)*delta(x,y,i,j),'pure c conjugate');
    cc++;
  }
}
function permutations(x){return x.length?x.flatMap((y,i)=>permutations(x.filter((_,j)=>i!==j)).map(p=>[y,...p])):[[]];}
let zeros=0;
for(const a of permutations([0,1,2,3])){
 const overlap=a.filter((j,i)=>i>=2&&j>=2).length;
 const cross4=a.reduce((s,j,i)=>s+(2*i-3)*(2*j-3),0)/4;
 assert(Number.isInteger(cross4),'scaled four-cell dot product');
 if(overlap%2===0)assert(Math.abs(cross4)>=3,'depth-one lower bound');
 if(!cross4){zeros++;assert(overlap===1,'zero kappa requires c parity obstruction');}
}
assert(zeros===2,'two signed exchanges');
for(let lambda=0;lambda<2;lambda++){
 const good=[];
 for(let h=0;h<2;h++)for(let k=0;k<2;k++)for(let l=0;l<2;l++)if(k===2-(l^lambda)&&(k^h^l)===2-(h^lambda))good.push([h,k,l].join());
 assert(good.join(';')===[1^lambda,1,1^lambda].join(),'asymmetric zero fibre');
}
for(const p of ps)for(let a=0n;a<=4n;a++){const x=mod(-a*inv(4n,p**3n),p**3n);assert(mod(4n*(x/(p*p))+a,p)===0n,'asymmetric block overlap');}
console.log('literal swap checks:',kc,cc,'; 24 parity maps; 20 local overlap offsets');
