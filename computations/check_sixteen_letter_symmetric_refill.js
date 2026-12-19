// Standalone outward certificate for the symmetric refill and its scope.
// Rechecks the main covariance certificate and proves two deliberately
// non-preserved observable laws in normalized units h=1.
// Run with Node.js. No modules or external input.
//
// On anchor-positive, E[P b3] uses the
// b2/b3-symmetric conditional centroid; on anchor-negative it vanishes.
// For D=a+b, E[P D^2] = 2 E[a R b] + E[R b^2]. The conditional b^2
// centroid over [z_l,z_r] is 1+8(z_l phi(z_l)-z_r phi(z_r)).
// The two Gaussian-preserving Bernoulli mixtures scale these moments.
function certified(){
const D=10n**26n;
const loDiv=(a,b)=>{if(b<0n)return loDiv(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b)};
const hiDiv=(a,b)=>-loDiv(-a,b);
const min=xs=>xs.reduce((a,b)=>a<b?a:b),max=xs=>xs.reduce((a,b)=>a>b?a:b);
const Q=(a,b=1)=>[loDiv(BigInt(a)*D,BigInt(b)),hiDiv(BigInt(a)*D,BigInt(b))];
const add=(A,B)=>[A[0]+B[0],A[1]+B[1]],neg=A=>[-A[1],-A[0]],sub=(A,B)=>add(A,neg(B));
const mul=(A,B)=>{const a=A.flatMap(x=>B.map(y=>x*y));return [loDiv(min(a),D),hiDiv(max(a),D)]};
const scale=(A,n,d=1)=>mul(A,Q(n,d));
const divide=(A,B)=>{if(B[0]<=0n)throw Error('division'); const a=A.flatMap(x=>B.map(y=>[loDiv(x*D,y),hiDiv(x*D,y)]));return[min(a.map(x=>x[0])),max(a.map(x=>x[1]))];};
const isqrt=a=>{if(a<0n)throw Error('sqrt');if(!a)return 0n;let x=1n<<BigInt((a.toString(2).length+1)>>1);for(;;){let y=(x+a/x)>>1n;if(y>=x)return x;x=y;}};
const sqrt=A=>{if(A[0]<0n)throw Error('sqrt interval');const a=isqrt(A[0]*D),b=isqrt(A[1]*D);return[a,b*b===A[1]*D?b:b+1n];};
const maxabs=A=>max([A[1],-A[0]]);
const logPos=(u,N=48)=>{const t=Q(u-1,u+1),t2=mul(t,t);let p=t,R=Q(0);for(let j=0;j<N;j++){R=add(R,scale(p,2,2*j+1));p=mul(p,t2)}const er=divide(scale(p,2,2*N+1),sub(Q(1),t2));return[R[0],R[1]+er[1]];};
const arc=(q,N=30)=>{const t=Q(1,q),t2=neg(mul(t,t));let p=t,R=Q(0);for(let j=0;j<N;j++){R=add(R,scale(p,1,2*j+1));p=mul(p,t2);}const e=maxabs(scale(p,1,2*N+1));return[R[0]-e,R[1]+e];};
const pi=sub(scale(arc(5),16),scale(arc(239),4));
const nconst=divide(Q(1),sqrt(scale(pi,2)));
const hw=(X,cdf)=>{const halfneg=scale(mul(X,X),-1,2);let T=cdf?X:Q(1),R=Q(0);for(let j=0;j<44;j++){R=add(R,T);T=cdf?scale(mul(T,halfneg),2*j+1,(j+1)*(2*j+3)):scale(mul(T,halfneg),1,j+1);}
const e=maxabs(T);const val=mul(nconst,[R[0]-e,R[1]+e]);return cdf?add(Q(1,2),val):val;};
const N=512,table=Array(N+1),quant=Array(N+1);table[0]=table[N]=Q(0);table[N/2]=nconst;quant[N/2]=Q(0);
for(let i=1;i<N/2;i++){
 const x=Q(i,N),den=1000000;let a=-3*den,b=0;
 if(!(hw(Q(a,den),true)[1]<x[0]&&hw(Q(b,den),true)[0]>x[1]))throw Error('quantile endpoint');
 while(b-a>1){const m=Math.trunc((a+b)/2),z=hw(Q(m,den),true);if(z[1]<x[0])a=m;else if(z[0]>x[1])b=m;else throw Error('unresolved quantile cut');}
 const fl=hw(Q(a,den),false),fr=hw(Q(b,den),false);
 table[i]=table[N-i]=[fl[0],fr[1]];
 quant[i]=[Q(a,den)[0],Q(b,den)[1]];quant[N-i]=neg(quant[i]);
}
const s=sub(Q(2),scale(divide(logPos(3),logPos(2)),3,4));
const mu=scale(nconst,2),c0=scale(mu,-2,3),v=add(Q(1,2),divide(Q(5,3),pi)),k=divide(s,v),q=scale(sub(s,divide(mul(s,s),v)),1,2);
const th=sqrt(Q(2)),bins=Array.from({length:8},(_,j)=>scale(sub(table[64*j],table[64*(j+1)]),8)),as=Array.from({length:8},(_,j)=>scale(sub(table[256+32*j],table[256+32*(j+1)]),16));
function trial(t){
 let cv=Q(0),cd=Q(0),cab=Q(0),cb2=Q(0);
 const psi=j=>j===0||j===512?Q(0):mul(quant[j],table[j]);
 const second=Array.from({length:8},(_,j)=>add(Q(1),scale(sub(psi(64*j),psi(64*(j+1))),8)));
 const fs=bins.map(z=>mul(z,sqrt(q)));
 for(const a of as){let cells=[];
  for(let i=0;i<8;i++)for(let j=i;j<8;j++)for(let f=0;f<8;f++){
   const L=scale(add(bins[i],bins[j]),1,2),mi=i>=4?add(a,bins[i]):c0,mj=j>=4?add(a,bins[j]):c0;
   const C=add(scale(mul(k,add(mi,mj)),1,2),fs[f]),K=sub(L,mul(t,C)),once=cells.length;
   cells.push({key:K[0]+K[1],once,w:i===j?1:2,L,C,LC:scale(add(second[i],second[j]),1,2)});
  }
  cells.sort((x,y)=>x.key<y.key?-1:x.key>y.key?1:x.once-y.once);
  let u=0;for(const {w,L,C,LC} of cells){const z=sub(table[u],table[u+w]);cv=add(cv,mul(L,z));cd=add(cd,mul(C,z));cab=add(cab,mul(a,mul(L,z)));cb2=add(cb2,mul(LC,z));u+=w;}
 }
 const sd=sqrt(add(Q(1),mul(mul(t,t),q)));
 return {L:divide(add(scale(cv,1,8),divide(Q(1),sd)),scale(th,2)),M:divide(sub(scale(cd,1,8),divide(mul(t,q),sd)),scale(th,2)),
 spectator: divide(scale(cv,1,8),scale(th,2)),
 third:divide(add(sub(scale(cab,1,8),divide(scale(nconst,2),sd)),scale(cb2,1,16)),th)
 };
}
const a=trial(Q(17,25)),b=trial(Q(19,25));
if(!(a.M[0]>0n&&b.M[1]<0n))throw Error('bracketing');
const w=divide(neg(b.M),sub(a.M,b.M)),L=add(mul(w,a.L),mul(sub(Q(1),w),b.L));
if(!(L[0]>Q(1,2)[1]))throw Error('no certified gap');
const dd=10n**12n;
const show=x=>{const a=x<0n?-x:x;return (x<0n?"-":"")+String(a/dd)+"."+String(a%dd).padStart(12,"0");};
const fmt=A=>[show(loDiv(A[0]*dd,D)),show(hiDiv(A[1]*dd,D))];
const shrink=divide(Q(1,2),L);
const mix=x=>mul(shrink,add(mul(w,a[x]),mul(sub(Q(1),w),b[x])));
const third=mix("third"),spectator=mix("spectator");
if(!(third[1]<0n)||!(spectator[0]>0n))throw Error("scope witnesses not certified");
return{quantileBrackets:255,grid:8,conditionalGroups:8*8*9/2*8,trials:[{L:fmt(a.L),M:fmt(a.M)},{L:fmt(b.L),M:fmt(b.M)}],mixture:fmt(w),combinedL:fmt(L),CovPb3:fmt(spectator),EPD12squared:fmt(third)};
}
console.log(JSON.stringify(certified(), null, 2));
