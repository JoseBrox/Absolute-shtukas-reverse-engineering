'use strict';
/* G2780 exact CRT, sample cardinality, and strict numerical guards. */
const ps=[7n,11n,19n,23n],N=ps.reduce((a,p)=>a*p,1n),P=N**2n,R=N**3n,Q=N**4n,m=961n;
const mod=(a,M)=>(a%M+M)%M;
function check(ok,msg){if(!ok)throw Error(msg);}
function inv(a,M){let [x,y,t,u]=[0n,1n,M,mod(a,M)];while(u){let q=t/u;[t,u]=[u,t-q*u];[x,y]=[y,x-q*y];}check(t===1n,'nonunit');return mod(x,M);}
const old=ps.map(p=>p**4n), e=old.map(d=>(Q/d)*inv(Q/d,d));
const beta=u=>mod(old.reduce((s,d,j)=>s+e[j]*(d*u/Q),0n),Q);
check(N===33649n&&Q===1282001840191550401n&&4n*R%m===405n,'literal escaping witness');
for(const n of [4n,5n,12n,32n,99n]){
 const g=(2n*N)**n,D=g*inv(g,m);
 check(D>=g&&D<m*g&&D%m===1n&&D%2n**n===0n&&ps.every(p=>D%p**n===0n),'positive CRT vertical scale');
 for(const u of [0n,1n,960n,961n,R-1n,R,Q-2n,Q-1n]){
  const b=beta(u),B=m*(4n*b+1n),X=4n*u+1n,Y=B+D*X;
  check(B%m===0n&&B%4n===1n&&Y%m===X%m&&Y%g===B%g,'matched-base lifts');
  old.forEach((p4,j)=>{check(Q%p4===0n&&b%p4===p4*u/Q,'individual quantizer');});
 }
}
for(const p of ps){const size=8n*Q*Q;check(size%p**8n===0n&&size%p**10n!==0n,'no cofinal uniformity on fixed sample');}
const cells=old.reduce((x,y)=>x+y,0n);
check(cells===427204n&&2n*m*m*cells*1600000n<Q,'common refinement tail bound');
check(30n*50000n<1600000n,'entropy comparison');
check(74n*10000n>33n*33n*32n*21n&&16n*1000000n<18n*18n*50000n,'pair distance exceeds .31');
check(1176n*900000n<P&&29n*30000n<900000n,'original-base G2770 numerical guard');
console.log('common partition bound',String(cells),'original escape offset',String(4n*R%m),'CRT and separation guards exact');
const cuts=[0n,Q];
for(const d of old)for(let j=1n;j<d;j++)cuts.push(j*(Q/d));
cuts.sort((a,b)=>a<b?-1:a>b?1:0);
let exactTail=0n,complete=0n;
for(let j=1;j<cuts.length;j++){const v=cuts[j]-cuts[j-1];check(v>0n,'unexpected coincident interior quantizer cuts');exactTail+=v%(m*m);complete+=v/(m*m);}
check(cuts.length-1===427201&&exactTail===258105456856n&&complete===1388167223145n,'exact quantizer refinement');
console.log('exact quantizer cells',cuts.length-1,'complete blocks',String(complete),'tail length',String(exactTail));
