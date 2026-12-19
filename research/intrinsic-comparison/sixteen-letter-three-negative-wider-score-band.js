// Exact directed cutoff-band bounds. Run with Node.js.
const S=10n**42n;
const floor=(a,b)=>{if(b<0n)return floor(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b)};
const ceil=(a,b)=>-floor(-a,b), rat=(a,b=1n)=>[floor(a*S,b),ceil(a*S,b)];
const C=n=>rat(BigInt(n)), a=(x,y)=>[x[0]+y[0],x[1]+y[1]], ne=x=>[-x[1],-x[0]], s=(x,y)=>a(x,ne(y));
const lo=z=>z.reduce((x,y)=>x<y?x:y),hi=z=>z.reduce((x,y)=>x>y?x:y);
const m=(x,y)=>{const z=x.flatMap(i=>y.map(j=>i*j));return [floor(lo(z),S),ceil(hi(z),S)]};
const d=(x,y)=>{if(y[0]<=0n&&y[1]>=0n)throw Error('zero denom');const pairs=x.flatMap(i=>y.map(j=>[i*S,j]));return [lo(pairs.map(([i,j])=>floor(i,j))),hi(pairs.map(([i,j])=>ceil(i,j)))]};
const pw=(x,n)=>{let r=C(1);for(let i=0;i<n;i++)r=m(r,x);return r};
function isqrt(n){let a=1n;while(a*a<=n)a*=2n;let l=a/2n,h=a;while(h-l>1n){let m=(l+h)/2n;if(m*m<=n)l=m;else h=m}return l}
const sq=x=>[isqrt(x[0]*S),isqrt(x[1]*S)+1n];
function atan(x){
 let tot=C(0),N=40;
 for(let j=0;j<N;j++) {let z=d(pw(x,2*j+1),C(2*j+1));tot=a(tot,j%2?ne(z):z);}
 return [tot[0],tot[1]+d(pw(x,2*N+1),C(2*N+1))[1]];
}
function log(t){
 let tot=C(0),N=80;
 for(let j=0;j<N;j++)tot=a(tot,d(m(C(2),pw(t,2*j+1)),C(2*j+1)));
 return [tot[0],tot[1]+d(m(C(2),pw(t,2*N+1)),s(C(1),m(t,t)))[1]];
}
const pi=s(m(C(16),atan(rat(1n,5n))),m(C(4),atan(rat(1n,239n))));
const phi0=d(C(1),sq(m(C(2),pi)));
const rho2=s(C(1),d(m(C(3),log(rat(1n,2n))),m(C(8),log(rat(1n,3n)))));
const tau=sq(s(C(1),rho2)), k=d(sq(rho2),tau), half=rat(1n,2n), quarter=rat(1n,4n);
const fact=[1n];for(let j=1;j<=16;j++)fact.push(fact[j-1]*BigInt(j));
function cdf(x){
 let tot=C(0),N=14;
 for(let j=0;j<N;j++){
  const z=m(pw(x,2*j+1),rat(1n,(2n**BigInt(j))*fact[j]*BigInt(2*j+1)));
  tot=a(tot,j%2?ne(z):z);
 }
 return a(half,m(phi0,[tot[0],tot[1]+m(pw(x,2*N+1),rat(1n,2n**BigInt(N)*fact[N]*BigInt(2*N+1)))[1]]));
}
function rootf(x){return s(cdf(m(k,x)),m(C(2),s(C(1),cdf(x))))};
let x0=0n,x1=S;
for(let i=0;i<75;i++){
const x=(x0+x1)/2n,f=rootf([x,x]);if(f[0]>0n)x1=x;else if(f[1]<0n)x0=x;else throw Error('bracketing not resolved');
}
const x=[x0,x1];
function intprod(N){
 let acc=C(0);
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++){
  const z=m(m(pw(k,2*j+1),pw(x,2*i+2*j+2)),rat(1n,2n**BigInt(i+j)*fact[i]*fact[j]*BigInt(2*j+1)*BigInt(2*i+2*j+2)));
  acc=a(acc,(i+j)%2?ne(z):z);
 }
 return acc;
}
const tail=s(C(1),cdf(x)), rp=[intprod(9)[0],intprod(10)[1]];
const R=a(a(m(half,s(cdf(x),half)),m(m(phi0,phi0),rp)),m(tail,tail));
const P=a(quarter,d(s(d(pi,C(4)),atan(d(s(C(1),k),a(C(1),k)))),m(C(2),pi)));
const cp=d(phi0,tau), Pp=m(phi0,half), Rp=m(phi0,s(cdf(d(x,tau)),half));
const I=d(s(m(C(2),P),m(quarter,half)),C(3));
const N=s(I,m(quarter,half)),D=s(R,m(quarter,half)), lam=d(N,D);
const Np=d(s(m(C(2),Pp),cp),C(3)), Dp=s(Rp,m(quarter,cp));
const lamp=d(s(Np,m(lam,Dp)),D);
const nu=s(C(1),d(a(m(C(4),P),half),C(3))), nup=ne(d(a(m(C(4),Pp),cp),C(3)));
const L=a(d(cp,half),d(lamp,s(C(1),lam))), margin=a(m(C(2),L),d(nup,nu));
const give=(x,n=18)=>{const u=S/10n**BigInt(n);return [floor(x[0],u).toString(),ceil(x[1],u).toString()]};
console.log(Object.fromEntries(Object.entries({rho2,tau,k,x,P,R,I,D,lam,lamp,nu,L,margin,cp,Pp,Rp}).map(([key,z])=>[key,give(z)])));

function density(x){
 const z=m(half,m(x,x));let total=C(0),N=14;
 for(let j=0;j<N;j++){
  const y=m(pw(z,j),rat(1n,fact[j]));
  total=a(total,j%2?ne(y):y);
 }
 return m(phi0,[total[0],total[1]+m(pw(z,N),rat(1n,fact[N]))[1]]);
}
const t=[rat(-1n,3000n)[0],0n], vv=[rat(4575n,10000n)[0],rat(4580n,10000n)[1]];
const rho=sq(rho2), az=d(t,tau), kt=m(k,t);
const phase=d(a(vv,m(rho,t)),tau);
const hu=d(density(a(az,m(k,vv))),tau);
const vp=ne(d(hu,a(m(k,density(a(az,m(k,vv)))),m(C(2),density(vv)))));
const phit=density(t), dzt=density(kt), dphase=density(phase);
const bracket=s(cdf(phase),s(C(1),cdf(ne(kt))));
const pb=m(phit,cdf(ne(kt)));
const pbb=ne(a(m(t,pb),m(m(phit,dzt),k)));
const rb=m(phit,bracket);
const rbb=a(ne(m(t,rb)),m(phit,s(m(dphase,d(a(vp,rho),tau)),m(dzt,k))));
const cc=s(C(1),cdf(ne(az))), cb=d(density(az),tau), cbb=ne(d(m(t,cb),m(tau,tau)));
const db=s(rb,m(quarter,cb)), dbb=s(rbb,m(quarter,cbb));
const nb=d(s(m(C(2),pb),cb),C(3)), nbb=d(s(m(C(2),pbb),cbb),C(3));
const dd=a(D,m(t,db)), nn=a(N,m(t,nb)), ll=d(nn,dd);
const lb=d(s(nb,m(ll,db)),dd), lbb=d(s(s(nbb,m(C(2),m(lb,db))),m(ll,dbb)),dd);
const survival=s(C(1),cc), nub=ne(d(a(m(C(4),pb),cb),C(3))), nubb=ne(d(a(m(C(4),pbb),cbb),C(3))), nuw=a(nu,m(t,nub));
const dec=a(d(cb,survival),d(lb,s(C(1),ll))), decb=a(a(d(cbb,survival),pw(d(cb,survival),2)),a(d(lbb,s(C(1),ll)),pw(d(lb,s(C(1),ll),2),2)));
const M=a(m(C(2),dec),d(nub,nuw)), Mb=a(m(C(2),decb),s(d(nubb,nuw),pw(d(nub,nuw),2)));
if (lb[1]>=0n || ll[0]<=0n || ll[1]>=S) throw Error('allocation sign');
if (decb[0]<=0n || dec[0]<=rat(606n,1000n)[1]) throw Error('negative mixed decay');
if (Mb[1]>=rat(2129n,1000n)[0] || Mb[0]<=0n) throw Error('margin derivative');
if (s(margin,rat(2129n,3000000n))[0]<=rat(107n,10000n)[1]) throw Error('margin not > .0107');
console.log(Object.fromEntries(Object.entries({t,vv,vp,pbb,rbb,cbb,db,dbb,nb,nbb,dd,nn,ll,lb,lbb,nuw,nub,dec,decb,M,Mb}).map(([key,z])=>[key,give(z,12)])));
