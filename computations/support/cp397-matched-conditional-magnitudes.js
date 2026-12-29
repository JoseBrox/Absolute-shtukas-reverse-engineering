'use strict';
/* G2800: actual quantile cells, block permutation, full-label recovery and exact bounds. */
const ps=[7n,11n,19n,23n],N=ps.reduce((a,p)=>a*p,1n),Q=N**4n,m=841n,mod=(a,M)=>(a%M+M)%M;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,M){let [x,y,t,u]=[0n,1n,M,mod(a,M)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,M);}
const old=ps.map(p=>p**4n), crt=old.map(d=>(Q/d)*inv(Q/d,d));
const beta=u=>mod(old.reduce((s,d,j)=>s+crt[j]*(d*u/Q),0n),Q);
const cuts=[0n,Q];
for(const d of old)for(let j=1n;j<d;j++)cuts.push(j*(Q/d));
cuts.sort((a,b)=>a<b?-1:a>b?1:0);
let tail=0n,complete=0n;
for(let j=1;j<cuts.length;j++){const v=cuts[j]-cuts[j-1];check(v>0n,'disjoint cut points');tail+=v%m;complete+=v/m;}
check(cuts.length-1===427201&&2n*427201n*(m-1n)*1000000000n<Q,'exact cells and bad mass bound');
check(41n**2n+1n===2n*m&&2n*41n%29n!==0n,'degree-one split branch');
function cell(x){let l=0,r=cuts.length-1;while(r-l>1){let j=(l+r)>>1;if(cuts[j]<=x)l=j;else r=j;}const t=x-cuts[l],i=t/m,start=cuts[l]+i*m;return {r:t%m,start,good:start+m<=cuts[l+1]};}
function swap(u,w){const a=cell(u),b=cell(w);return a.good&&b.good?[a.start+b.r,b.start+a.r]:[u,w];}
function base(u,w,h,k,l,lam,s){
 let a=4n*beta(u)+2n*h+k,b=4n*beta(w)+2n*l+2n-(h^lam),g=4n*Q;
 a+=g*mod((1n-a)*inv(g,m),m);b+=g*mod(-b*inv(g,m),m);
 return [a,s*b];
}
for(const n of [4n,5n,13n]){
 const g=(2n*N)**n,D=g*(m+inv(g,m));check(D>16n*m*Q&&D%m===1n&&ps.every(p=>D%p**n===0n),'cofinal scale');
 for(const u of [0n,1n,m-1n,m,cuts[1]-1n,cuts[1],Q-2n,Q-1n])
 for(const w of [0n,2n,m+3n,cuts[2]-1n,cuts[2],Q-1n])
 for(let h=0n;h<2n;h++)for(let k=0n;k<2n;k++)for(const s of [-1n,1n]){
  const ell=1n,lam=0n,l=k^ell,B=base(u,w,h,k,l,lam,s),[u1,w1]=swap(u,w);
  check(swap(u1,w1).join()===String(u)+','+String(w),'literal involution');
  check(B.join()===base(u1,w1,h,k,l,lam,s).join(),'fixed low actor');
  const K=u+Q*w+Q*Q*(2n*h+k),L=m*K+mod(cell(u).r-1n,m),A=1n+D*L;
  const x=A*B[0],y=A*B[1],bx=x%D,by=s*mod(s*y,D);
  check(bx===B[0]&&by===B[1]&&(x/bx-1n)/D/m===K,'full sample-key recovery');
  check(mod(x+41n*y,m)===cell(u).r&&mod(x-41n*y,m)===cell(u).r,'either active branch residue');
  if(cell(u).good&&cell(w).good)check(cell(u1).r===cell(w).r,'actual selector exchange');
 }
}
check(37n*10000n**2n>336n*3318n**2n&&16n*3n<49n,'strict >.331 separation');
console.log('quantile intervals',cuts.length-1,'complete m-blocks',String(complete),'exact scalar tail',String(tail));
console.log('base-fixed involution, full-key recovery, two branch guards and strict bounds exact');
const Imax=Q*Q,H=(Imax-1n)/4n;
check(4n*H+1n===Imax&&(4n*m*m+1n)*1000000000n<Imax,'joint base sizes and tail');
for(let g=0n;g<4n;g++)for(const I of [0n,1n,2n,3n,4n,5n,4n*m*m-2n,Imax-2n,Imax-1n]){
 if(I===0n)continue;
 const f=(I-1n)/4n,j=(I-1n)%4n,J=1n+g*H+f,I1=1n+4n*f+(j^1n);
 check(J>0n&&J<Imax&&(I1-1n)/4n===f, 'fixed joint ordinal');
 const a=(f%(m*m))%m,b=(f%(m*m))/m;
 const sel=(j,x,y)=>(j%2n===0n?x:y);
 check(sel(j^1n,a,b)===sel(j,b,a),'active selector flips exactly');
}
console.log('joint CRT variant: four preimages per nonzero ordinal, reserved zeros, exact tail bound checked');
const local=ps.map(p=>p**8n);
check(local.every(M=>(M-1n)%4n===0n),'balanced nonzero four-block counts');
const reserveUpper=local.reduce((s,M)=>s+Imax/M,0n);
check(5000000n*(reserveUpper+4n*m*m)<Imax,'proper-subset variant reserve and tail');
check(16n*24n*10000n**2n<5000000n*88n**2n,'proper-subset variant strict separation bound');
console.log('uniform every proper old subset: exact four-colour and reserve guards checked');
check((m+4n*m*m)*10n**20n<Imax,'first reserve comparator error');
check((reserveUpper+m+4n*m*m)*5000000n<Imax,'second reserve comparator error');
check(1443n*10000n**2n>12800n*3357n**2n,'sharper norm comparison');
check(4n*24n*10n**8n<5000000n*44n**2n&&4n*55n*10n**10n<10n**20n,'one-sided entropy errors');
console.log('one-sided reserved-atom comparison also gives strict >.331');
