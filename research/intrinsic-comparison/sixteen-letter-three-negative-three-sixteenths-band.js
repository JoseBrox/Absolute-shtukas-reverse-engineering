// Exact directed strip certificate. Run with Node.js.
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
 if(x[0]<0n||x[1]>3n*S/2n)throw Error('CDF Taylor range');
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

function F(x){
 if(x[0]>=0n)return cdf(x);
 if(x[1]<=0n)return s(C(1),cdf(ne(x)));
 return [s(C(1),cdf([-x[0],-x[0]]))[0],cdf([x[1],x[1]])[1]];
}
const rho=sq(rho2), minGap=(z)=>z[0];
function root(t){
 let lo=0n,hi=S,al=d(t,tau);
 const rf=x=>s(F(a(al,m(k,[x,x]))),m(C(2),s(C(1),F([x,x]))));
 if(rf(lo)[1]>=0n||rf(hi)[0]<=0n)throw Error('root outside');
 for(let i=0;i<38;i++){const x=(lo+hi)/2n,f=rf(x);if(f[0]>0n)hi=x;else if(f[1]<0n)lo=x;else throw Error('root precision');}
 return [lo,hi];
}
const H=2000n, steps=375;
const maxa=d(rat(3n,16n),tau);
function hazardPos(x){return d(density(x),s(C(1),cdf(x)));}
let hazCon=null;
for(let j=0;j<600;j++){
 const v1=rat(BigInt(j),400n),v2=rat(BigInt(j+1),400n);
 const gap=s(hazardPos(v1),m(k,hazardPos(a(m(k,v2),maxa))));
 if(gap[0]<=0n)throw Error('positive lower Q hazard '+j);
 if(hazCon===null||gap[0]<hazCon[0])hazCon=gap;
}
if(s(m(s(C(1),k),rat(3n,2n)),maxa)[0]<=0n)throw Error('positive lower Q hazard tail');
if(s(m(s(C(1),k),m(C(2),phi0)),hazCon)[0]<=0n)throw Error('positive lower Q hazard tail reserve');
console.log({improvedQHazard:give(hazCon,10)});

let ta=0n,va=x,pa=P,ra=R;
const minima={},maxima={};let passed=0;
for(let j=1;j<=steps;j++){
 const tb=-BigInt(j),tleft=rat(tb,H),tright=rat(ta,H),t=[tleft[0],tright[1]],vb=root(tleft), vv=[va[0],vb[1]];
 const az=d(t,tau), kt=m(k,t), A=s(C(1),F(az)), cb=d(density(az),tau), pp=density(t);
 const pb=m(pp,F(ne(kt)));
 const rb=m(pp,s(F(d(a(vv,m(rho,t)),tau)),F(kt)));
 const width=rat(1n,H);const dp=s(pa,m(width,pb)),dr=s(ra,m(width,rb));
 const P2=[dp[0],pa[1]],R2=[dr[0],ra[1]];
 const cc=s(C(1),A), dd=s(R2,m(quarter,cc)), nn=d(s(m(C(2),P2),cc),C(3)), ll=d(nn,dd);
 const db=s(rb,m(quarter,cb)), nb=d(s(m(C(2),pb),cb),C(3)), lb=d(s(nb,m(ll,db)),dd);
 const nu2=s(C(1),d(a(m(C(4),P2),cc),C(3))), nub=ne(d(a(m(C(4),pb),cb),C(3)));
 const dec=a(d(cb,A),d(lb,s(C(1),ll))), point=a(m(C(2),dec),d(nub,nu2));
 const g=m(rat(73n,100n),m(A,s(C(1),ll)));
 const g2=a(g,m(rat(27n,100n),a(m(A,s(C(1),ll)),m(ll,rat(13n,48n)))));
 const LB=[g2[0],g2[0]], idec=a(d(cb,A),m(d(lb,ll),s(d(A,LB),C(1))));
 const comb=a(m(C(2),idec),d(nub,nu2)), cap=d(m(A,A),nu2);
 const hazard=hazCon;
 const hazardt=s(m(s(C(1),m(k,k)),m(C(2),phi0)),m(k,ne(az)));
 const all={dec,point,g2,idec,comb,hazard,hazardt,valid:s(C(1),ll),lambdaPos:ll,lambdaPrimeNeg:ne(lb),capGood:s(C(1),cap),D:dd};
 if(Object.entries(all).filter(([x])=>x!=='point').some(([x,r])=>r[0]<=0n)){
  console.log({next:j,left:give(tleft,9),all:Object.fromEntries(Object.entries(all).map(([z,r])=>[z,give(r,10)]))});break;
 }
 for(const [z,r] of Object.entries(all)){minima[z]=minima[z]===undefined||minima[z]>r[0]?r[0]:minima[z];maxima[z]=maxima[z]===undefined||maxima[z]<r[1]?r[1]:maxima[z];}
 passed++;
 if(j===steps)console.log({pass:j,left:give(tleft,9),all:Object.fromEntries(Object.entries(minima).map(([z,s])=>[z,give([s,maxima[z]],10)]))});
 pa=dp;ra=dr;va=vb;ta=tb;
}
if(passed!==steps)throw Error('incomplete continuum coverage');
for(const [key,value] of Object.entries({dec:rat(3n,10n),g2:rat(112n,1000n),comb:rat(2n,10n),hazard:rat(1n,1000n),hazardt:rat(1n,100n),capGood:rat(18n,100n)}))
 if(minima[key]<=value[1])throw Error('insufficient uniform reserve: '+key);
console.log({passed});
