'use strict';
/* G2790 arithmetic: a degree-one branch, cofinal scales, and strict norm bounds. */
const q=1000033n,m=q*q,r=177514507293n,N=33649n,Q=N**4n;
const ps=[7n,11n,19n,23n],mod=(x,a)=>(x%a+a)%a;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,M){let [x,y,t,u]=[0n,1n,M,mod(a,M)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,M);}
for(let d=2n;d*d<=q;d++)check(q%d!==0n,'q primality');
check(q%4n===1n&&r%q===649529n&&(r*r+1n)/m===31509320650n&&(r*r+1n)%m===0n&&2n*r%q!==0n,'split branch');
const margin=2n*Q*q-700000n*(m*q+2n*Q);
check(margin===69216413949457727026466n&&margin>0n,'TV upper');
const rem=Q%m;
check(rem===232273542788n&&4n*rem*(m-rem)<=m*m,'exact modular residue deviation');
check(37n*5000n**2n>336n*1659n**2n&&16n*43n*10000n**2n<700000n*314n**2n,'strict norm minus error');
for(const n of [4n,6n,12n,30n,77n]){
 const g=(2n*N)**n,D=g*inv(g,m);
 check(D>=g&&D%m===1n&&D%2n**n===0n&&ps.every(p=>D%p**n===0n),'cofinal CRT scale');
 for(const w of [0n,1n,m-1n,m,Q-1n])for(const u of [0n,1n,m-1n,Q-1n])for(const sign of [-1n,1n]){
  const y=w%m,s=1n+D*mod(y-1n,m), k=4n*u+1n,c=sign*(4n*w+1n);
  const a=s*k,b=s*c;
  check(s>0n&&s%m===y&&s%g===1n&&a*c===b*k,'preserved projective slope and old caps');
  check(mod(a+r*b,m)===mod(y*(k+r*c),m),'active branch product');
  check(mod(a-r*b,m)===mod(y*(k-r*c),m),'conjugate branch product');
 }
}
console.log('split prime',String(q),'branch root',String(r),'TV margin',String(margin));
console.log('old congruences, literal slope, both active branch evaluations, and strict >.30 bound checked');
const L=q*(q-1n), t0=Q%m, t1=Q%L;
check(L===1000065001056n&&t1===514167844993n,'unit selector block');
check(1700000n*(t0+t1)<Q&&380000n*((t0+t1)*q+2n*Q)<Q*q,'unit selector coupling bounds');
check(44n*10000n**2n<1700000n*51n**2n&&42n*100000n**2n<380000n*1052n**2n&&(2n*(510n+1052n))<3130n,'unit selector entropy error');
for(const j of [0n,1n,q-2n,q-1n,L-2n,L-1n]){
 const y=q*(j/(q-1n))+1n+j%(q-1n);
 check(y>=1n&&y<m&&y%q!==0n,'unit selector enumeration');
}
console.log('unit-valued multiplier variant and separation guards checked');
check(8n*Q<(2n*N)**4n,'original signed representatives recovered from residue at D_n');
