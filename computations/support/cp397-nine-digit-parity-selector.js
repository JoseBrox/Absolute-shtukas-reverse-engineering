'use strict';
/* G2740: exact bit rule, orientation repair controls, and active-only lower rank witnesses. */
const ps=[7n,11n,19n,23n],Q=ps.reduce((a,p)=>a*p**4n,1n), mod=(x,m)=>(x%m+m)%m;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,m){let [x,y,t,u]=[0n,1n,m,mod(a,m)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,m);}
const i4=inv(4n,Q),cs=ps.map(p=>{const m=p*p,n=m*m,w=Q/n;return {m,n,e:w*inv(w,n)};});
function sigma(z){return mod(cs.reduce((s,{m,n,e})=>{const t=mod(z,n);return s+(t%m*m+t/m)*e;},0n),Q);}
const S=[0n,49n,64n,112n],T=128n,N=(Q-65n)/T, reflected=S.map(j=>mod(64n-j,T));
const info=S.map(j=>{const n=(Q-1n-j)/T+1n;return [n,n*j+T*n*(n-1n)/2n];});
const m=info.reduce((s,x)=>s+x[0],0n),V=info.reduce((s,x)=>s+x[1],0n),W=8n*V-(4n*Q-2n)*m;
check(m===4n*N+3n&&V===256n*N*N+353n*N+113n&&W===2n*Q,'exact selected moment');
function base(k){return k===0n?[2n,0n,1n,3n]:[0n,2n,3n,1n];}
function crep(b,r,e){return r*(4n*mod((r*b-e)*i4,Q)+e);}
function data(a,b,h,k,r,lam,ell){
 const l=k^ell,beta=2n*l+(h^ell),eB=2n*h+2n-(l^lam),eA=2n*l+2n-(h^lam);
 const u=sigma((r*b-eB)*i4),w=sigma((a-beta)*i4),s=(h^k)?-r:r;
 const kx=1n^lam^ell,F=base(kx), move=k===kx&&(h?reflected:S).includes(u%T);
 const o=F[Number(2n*(move?1n-h:h)+k)],t=move?-r:r, e=2n*((o%2n)^ell)+2n-((o/2n)^lam);
 return {c:s*(4n*w+eA),u,o,t,e,out:crep(b,t,e)};
}
for(let lam=0n;lam<2n;lam++)for(let ell=0n;ell<2n;ell++){
 const kx=1n^lam^ell,F=base(kx), delta=F[Number(kx+2n)]-F[Number(kx)],center=F.reduce((s,g,j)=>s+g*BigInt(j),0n)-9n;
 check(center===2n&&delta===-1n&&center*Q+delta*W===0n,'real cross');
 for(let h=0n;h<2n;h++){
  check(F[Number(2n*h+1n-kx)]/2n===h,'unaffected high bit');
  check(F[Number(2n*h+kx)]/2n===1n-h,'affected high bit');
 }
 for(const a of [0n,1n,Q-1n])for(const b of [0n,1n,2n,Q-1n,Q/2n]){
  const seen=new Set();
  for(let h=0n;h<2n;h++)for(let k=0n;k<2n;k++)for(const r of [-1n,1n]){
   const x=data(a,b,h,k,r,lam,ell),y=data(a,mod(-b,Q),h,k,-r,lam,ell);
   seen.add(x.o+','+x.t);
   check(mod(x.out,Q)===b&&x.o===y.o&&x.out===-y.out&&x.c===-y.c,'fibre and sign');
  }
  check(seen.size===8,'whole signed fibre');
 }
 const xs=[];
 for(let h=0n;h<2n;h++)for(const r of [-1n,1n]){
  const x=data(0n,1n,h,kx,r,lam,ell);
  if((x.o/2n)^lam)xs.push([h,x]);
 }
 check(xs.length===2&&xs[0][0]!==xs[1][0]&&xs[0][1].o===xs[1][1].o,'b1 mixed parity split');
 const [x,y]=xs.map(z=>z[1]), dg=crep(1n,1n,x.e)-crep(1n,-1n,x.e);
 check(dg%Q===0n&&mod((x.c-y.c)*dg/Q,4n)===2n,'b1 orientation pulse');
 console.log('labels',String(lam)+String(ell),'split',(x.c).toString(),(y.c).toString(),String(dg/Q));
}
check((Q-3n)/8n>Q/10n+100n,'reserve quota');
check(12n*Q*Q+80n*Q<20n*Q*Q,'initial residual bound');
check(20n*(Q/10n)*3n*Q>5n*Q*Q&&4n*(Q-20n)+1n>3n*Q,'coarse capacity');
for(const e of [1n,3n])for(const b of [0n,1n,2n,3n,Q/2n,Q-2n,Q-1n]){
 const v=mod((b-e)*i4,Q),gap=crep(b,1n,e)-crep(b,-1n,e);
 const direct=v<=(Q-e)/2n;
 check((gap===2n*Q)===direct&&gap%Q===0n,'reserve gap');
}
console.log('Q='+Q,'W='+W,'exact correction bounds checked');
function rank(rows){
 const p=1009, res=x=>(x%p+p)%p, table=new Map();
 for(const start of rows){
  const r=start.slice();
  for(let j=0;j<r.length;j++){if(!r[j])continue;
   if(table.has(j)){const q=r[j],v=table.get(j);for(let z=j;z<r.length;z++)r[z]=res(r[z]-q*v[z]);}
   else {const k=Number(inv(BigInt(r[j]),BigInt(p)));for(let z=j;z<r.length;z++)r[z]=res(k*r[z]);table.set(j,r);break;}
  }
 }
 return table.size;
}
for(let t=3;t<=8;t++){
 const U=2n**BigInt(t-2),n=Number(U),A=[];
 check((Q-1n)%U===0n,'depth lower hypotheses');
 for(let b=0n;b<=457n;b++){
  const row=Array(4*n).fill(0);
  for(let e=1n;e<=4n;e++)for(const r of [-1n,1n]){
   const u=sigma((r*b-e)*i4);
   row[Number((e-1n)*U+u%U)]++;
  }
  A.push(row);
 }
 const k=rank(A);check(k===4*n-(2+n+(n-2)/2),'active-only rank');
 console.log('depth',t,'active-only rank',k);
}
