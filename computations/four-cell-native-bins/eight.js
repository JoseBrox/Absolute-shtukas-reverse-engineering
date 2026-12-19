const result=(()=>{
const S=10n**39n;
const i=(a,b=a)=>[a,b], Z=i(0n), O=i(S), half=i(S/2n);
function fd(a,b){if(b<0n)return fd(-a,-b);return a>=0n?a/b:-((-a+b-1n)/b);}
const cd=(a,b)=>-fd(-a,b);
const f=(a,b=1)=>i(fd(BigInt(a)*S,BigInt(b)),cd(BigInt(a)*S,BigInt(b)));
const pl=(a,b)=>i(a[0]+b[0],a[1]+b[1]);
const ng=a=>i(-a[1],-a[0]);
const mn=(a,b)=>pl(a,ng(b));
const min2=(a,b)=>a<b?a:b,max2=(a,b)=>a>b?a:b;
function ml(a,b){const p=a.flatMap(x=>b.map(y=>x*y));return i(fd(p.reduce(min2),S),cd(p.reduce(max2),S));}
function dv(a,b){if(b[0]<=0n)throw Error('nonpositive denominator');const p=a.flatMap(x=>b.map(y=>[fd(x*S,y),cd(x*S,y)]));return i(p.map(x=>x[0]).reduce(min2),p.map(x=>x[1]).reduce(max2));}
const lo=a=>i(a[0]),hi=a=>i(a[1]), ab=a=>a[0]>=0n?a:a[1]<=0n?ng(a):i(0n,max2(-a[0],a[1]));
const minI=(a,b)=>i(min2(a[0],b[0]),min2(a[1],b[1]));
const clip=a=>i(max2(a[0],0n),min2(a[1],S));
function isq(a){if(a<=1n)return a;let s=1n<<BigInt(1+Math.ceil(a.toString(2).length/2));while(true){let k=(s+a/s)/2n;if(k>=s)return s;s=k;}}
function sqrt(a){let l=isq(a[0]*S),u=isq(a[1]*S);return i(l,u*u===a[1]*S?u:u+1n);}
function lograt(num,den){let t=f(num,den), t2=ml(t,t), term=t, ans=Z;for(let n=0;n<75;n++){ans=pl(ans,dv(term,f(2*n+1)));term=ml(term,t2);}let tail=dv(term,mn(O,t2));return ml(f(2),pl(ans,i(0n,tail[1])));}
const p=mn(O,ml(f(3,8),dv(lograt(1,2),lograt(1,3)))), k=sqrt(dv(p,mn(O,p))), sn=sqrt(ml(f(2),p));
function atanq(d){const x=f(1,d),x2=ml(x,x);let term=x,r=Z;for(let n=0;n<31;n++){const q=dv(term,f(2*n+1));r=n%2?mn(r,q):pl(r,q);term=ml(term,x2);}return pl(r,i(-dv(term,f(63))[1],0n));}
const mach=ml(f(4),mn(ml(f(4),atanq(5)),atanq(239)));
const pi=i(fd(314159n*S,100000n),cd(314160n*S,100000n));
if(!(pi[0]<mach[0]&&mach[1]<pi[1]))throw Error('Machin pi enclosure failed');
const C=dv(O,sqrt(ml(f(2),mach)));
function approx(x,which){
 let X=i(x), X2=ml(X,X), t=which?X:O, a=Z;
 for(let n=0;n<105;n++){
  a=n%2?mn(a,t):pl(a,t);
  t=which?ml(t,ml(X2,f(2*n+1,(2*n+2)*(2*n+3)))):ml(t,ml(X2,f(1,2*n+2)));
 }
 a=pl(a,i(-t[1],0n));
 return which?pl(half,ml(C,a)):ml(C,a);
}
const pCache=new Map(), FCache=new Map();
function pp(x){x=x<0n?-x:x; if(!pCache.has(x))pCache.set(x,approx(x,false));return pCache.get(x);}
function ff(x){if(x===0n)return half;if(x<0n)return mn(O,ff(-x));if(!FCache.has(x))FCache.set(x,approx(x,true));return FCache.get(x);}
function F(a){return i(ff(a[0])[0],ff(a[1])[1]);}
const phiPt=(a,b=a)=>i(pp(b)[0],pp(a)[1]);
const print=a=>a.map(x=>Number(x)/Number(S));


const data={"D":3000000000,"P0":[[55913953,28414797,17444013,10909715,6604134,3661540,1659716,392132],[28414797,27404616,22573819,17711626,13152012,8955445,5127968,1659717],[17444013,22573819,22114488,20000595,16971526,13278574,8955445,3661540],[10909715,17711626,20000595,20349195,19301197,16971526,13152012,6604134],[6604134,13152012,16971526,19301197,20349195,20000595,17711626,10909715],[3661540,8955445,13278574,16971526,20000595,22114488,22573819,17444013],[1659716,5127968,8955445,13152012,17711626,22573819,27404616,28414798],[392132,1659717,3661540,6604134,10909715,17444013,28414798,55913951]],"M3":[[44364377,84885729,51973377,32370483,19351266,10523484,4620486,817734],[358664,43295115,67362795,52776216,39097374,26507673,15025242,4620489],[358664,1492239,65984802,59643123,47033409,26193966,26507673,10625958],[358662,9517272,26824818,60688923,57544929,50555916,13198254,358662],[358661,358662,358662,46414182,60688923,59643123,52776216,20594451],[358660,358662,12733206,50555916,48675813,358662,15790041,358662],[358658,358662,358662,19091376,42169515,60233514,2629848,7835895],[358654,358659,8778678,6584781,13563771,358662,10077240,1663149]]};
const D=BigInt(data.D),M=data.M3.map(r=>r.map(BigInt)),P=data.P0.map(r=>r.map(x=>3n*BigInt(x)));
const sum=x=>x.flat(Infinity).reduce((a,b)=>a+b,0n);
const assert=b=>{if(!b)throw Error('assert')};
const H=P.map((r,i)=>r.map((v,j)=>j<4?v-M[i][j]:0n)),Q=P.map((r,i)=>r.map((v,j)=>j>=4?v-M[i][j]:0n));
let minimumCap=D;for(let i=0;i<8;i++){
 assert(sum(P[i])===D/8n&&sum(P.map(r=>r[i]))===D/8n);
 assert(sum(M.map(r=>r[i]))===D*BigInt(2*Math.min(i,7-i)+1)/64n);
 assert(sum(M[i])===2n*sum(H[i]));
 for(let j=0;j<8;j++)minimumCap=min2(minimumCap,min2(M[i][j],P[i][j]-M[i][j]));
}
assert(minimumCap*100000n>11n*D);
const Cert=[];
for(const [nm,A] of [['H',H],['M',M],['Q',Q]]){
 const total=sum(A);let g=total*D, count=0,maxY=0;
 for(let I=1;I<8;I++)for(let J=1;J<8;J++){
  const co=sum(A.map(r=>r.slice(J))), ri=sum(A.slice(I)), jo=sum(A.slice(I).map(r=>r.slice(J)));
  const gap=total*jo-ri*co;
  assert(gap>=0n);
  if(co>0n&&co<total){assert(gap*100000n>11n*total*D);++count;g=min2(g,gap);}
 }
 Cert.push([nm,count,String(g),String(total*D)]);
}
const qi=(a,b)=>i(f(a,10**9)[0],f(b,10**9)[1]);
const u1=qi(318639363,318639364),u2=qi(674489750,674489751),u3=qi(1150349380,1150349381);
for(const [q,lev] of [[u1,5],[u2,6],[u3,7]])assert(ff(q[0])[1]<f(lev,8)[0]&&ff(q[1])[0]>f(lev,8)[1]);
const cuts=[null,ng(u3),ng(u2),ng(u1),Z,u1,u2,u3,null];
const rho=sqrt(p),tau=sqrt(mn(O,p));
const CDF=(j,y)=>j===0?Z:j===8?O:clip(F(dv(mn(cuts[j],ml(rho,y)),tau)));
const out=Array.from({length:8},()=>Array.from({length:8},()=>Z));
const step=f(1,1000)[1], tau6=dv(pp(f(6)[0]),f(6))[1];
let maxEta=0n,evals=0;
for(let j=0;j<8;j++){
 const L=j===0?f(-6)[0]:cuts[j][0],R=j===7?f(6)[0]:cuts[j+1][0];
 for(let a=L;a<R;){
  const b=min2(a+step,R),m=i(fd(a+b,2n),cd(a+b,2n)),x=ab(m), mPhi=phiPt(x[0],x[1]);
  const bounds=Array.from({length:9},(_,k)=>CDF(k,m));evals++;
  for(let k=0;k<8;k++)out[k][j]=pl(out[k][j],ml(i(b-a),ml(mPhi,clip(mn(bounds[k+1],bounds[k])))));
  a=b;
 }
 // |(phi times the conditional bin probability)''| <= 3.
 // Composite midpoint error <= 3*(R-L)*h^2/24, plus endpoint and exterior allowances.
 const midErr=cd(3n*(R-L)*step*step,24n*S*S)+f(1,10**9)[1];
 for(let k=0;k<8;k++){
  out[k][j]=pl(out[k][j],i(-midErr,midErr+(j===0||j===7?tau6:0n)));
  const base=f(data.P0[k][j],10**9);
  const err=ab(mn(out[k][j],base))[1];maxEta=max2(maxEta,err);
  assert(err < f(1,500000)[0]);
 }
}
return {scale:String(S),cap:String(minimumCap),Cert,eta:String(maxEta),etaDecimal:Number(maxEta)/Number(S),evals};

})();
if(BigInt(result.eta)*1000000n>=BigInt(result.scale)) throw Error('native mass address enclosure exceeds certified tolerance');
console.log(JSON.stringify(result,null,2));
