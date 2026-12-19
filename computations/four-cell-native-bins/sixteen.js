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
 for(let n=0;n<130;n++){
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


const data={"D":3000000000,"P0":[[22610110,11655921,7805544,5576363,4100572,3054793,2283311,1699690,1251309,903989,634440,426227,267471,149513,66244,14503],[11655921,9992001,8227698,6805193,5634829,4653819,3820501,3106214,2490501,1958334,1498460,1102412,763936,478796,245141,66244],[7805544,8227698,7529919,6738504,5960114,5220563,4526243,3877577,3273055,2710666,2188468,1704855,1258733,849751,478796,149514],[5576363,6805193,6738504,6397688,5947167,5445975,4921121,4386684,3850624,3317668,2790695,2271427,1760752,1258733,763936,267470],[4100572,5634829,5960114,5947167,5764843,5480648,5128475,4727539,4289498,3821612,3328246,2811536,2271427,1704855,1102412,426227],[3054793,4653819,5220563,5445975,5480648,5388349,5202407,4942173,4619390,4241026,3810545,3328246,2790695,2188468,1498460,634443],[2283311,3820501,4526243,4921121,5128475,5202407,5171663,5052836,4855533,4584615,4241026,3821612,3317668,2710666,1958334,903989],[1699690,3106214,3877577,4386684,4727539,4942173,5052836,5071861,5005517,4855533,4619390,4289498,3850624,3273055,2490501,1251308],[1251309,2490501,3273055,3850624,4289498,4619390,4855533,5005517,5071861,5052836,4942173,4727539,4386684,3877577,3106214,1699689],[903989,1958334,2710666,3317668,3821612,4241026,4584615,4855533,5052836,5171663,5202407,5128475,4921121,4526243,3820501,2283311],[634440,1498460,2188468,2790695,3328246,3810545,4241026,4619390,4942173,5202407,5388349,5480648,5445975,5220563,4653819,3054796],[426227,1102412,1704855,2271427,2811536,3328246,3821612,4289498,4727539,5128475,5480648,5764843,5947167,5960114,5634829,4100572],[267471,763936,1258733,1760752,2271427,2790695,3317668,3850624,4386684,4921121,5445975,5947167,6397688,6738504,6805193,5576362],[149513,478796,849751,1258733,1704855,2188468,2710666,3273055,3877577,4526243,5220563,5960114,6738504,7529919,8227698,7805545],[66244,245141,478796,763936,1102412,1498460,1958334,2490501,3106214,3820501,4653819,5634829,6805193,8227698,9992001,11655921],[14503,66244,149514,267470,426227,634443,903989,1251308,1699689,2283311,3054796,4100572,5576362,7805545,11655921,22610106]],"M3":[[11237208,29253291,23394876,16707336,12279960,9142626,6828180,5077314,3729273,2690214,1881564,1256928,780657,418083,176976,21756],[21752,5598396,24661341,20393826,16882734,13939704,8451903,9296886,7449750,5853246,4473624,3285483,2270052,1414632,713667,176976],[21750,21756,8312760,20193756,17858586,15639936,13556976,11610978,9797412,8110242,6543648,5092812,3754446,2527500,1414632,426786],[21760,21756,21756,19171308,17819745,16316169,9703308,13138296,11530116,9931248,8350332,6792528,5260500,3754446,2270052,780654],[21749,21756,21756,4813467,17272776,16420188,13482714,14160864,11572647,11443080,9962982,8412852,6792528,5092812,3285483,1256928],[21751,21756,21756,21756,16420188,8826753,15585468,14804766,13836414,12701322,11409882,9962982,8350332,6543648,4473624,1881576],[21749,21756,21756,21756,4132584,12897636,15493236,15136752,14544846,13732092,12701322,6297417,9931248,8110242,5853246,2227254],[21751,21756,1963722,534012,2628138,14804766,15136752,7724715,14994798,3491124,13836414,12846738,8035872,9797412,5656494,21756],[21746,21756,21756,21756,21756,8086623,14544846,14994798,15193830,15136752,21756,14160864,13138296,5285181,21756,1649016],[21750,21756,21756,21756,21756,12701322,1536228,12978561,15136752,15493236,15585468,15363672,14741607,21756,21756,21756],[21748,21756,21756,21756,21756,21756,12046464,13836414,12909582,15585468,15210318,11740293,1456905,3681324,21756,21756],[21745,21756,21756,21756,21756,21756,7232730,11583354,14160864,15363672,16420188,21756,2562732,3256881,9887202,21756],[21748,21756,21756,21756,21756,21756,9518847,11530116,4939797,14741607,7530093,21756,21756,6764325,108273,21756],[21745,21756,21756,21756,21756,21756,7880820,9084513,11610978,21756,1089600,6486699,2269056,21756,109077,2786526],[176967,21756,21756,21756,21756,21756,1221642,7204320,9296886,8026935,3867297,21756,1870287,1335918,1046982,21756],[21831,21735,21735,21741,21747,21747,123636,3618603,5077305,21756,21762,3704214,794976,567834,95274,380742]],"q":[1573106846,3186393639,4887764111,6744897501,8871465590,11503493803,15341205443]};
const D=BigInt(data.D),M=data.M3.map(r=>r.map(BigInt)),P=data.P0.map(r=>r.map(x=>3n*BigInt(x))),N=16,m=N/2;
const sum=x=>x.flat(Infinity).reduce((a,b)=>a+b,0n);
const assert=b=>{if(!b)throw Error('assert')};
const H=P.map((r,i)=>r.map((v,j)=>j<m?v-M[i][j]:0n)),Q=P.map((r,i)=>r.map((v,j)=>j>=m?v-M[i][j]:0n));
let minimumCap=D;for(let i=0;i<N;i++){
 assert(sum(P[i])===D/BigInt(N)&&sum(P.map(r=>r[i]))===D/BigInt(N));
 assert(sum(M.map(r=>r[i]))===D*BigInt(2*Math.min(i,N-1-i)+1)/BigInt(N*N));
 assert(sum(M[i])===2n*sum(H[i]));
 for(let j=0;j<N;j++)minimumCap=min2(minimumCap,min2(M[i][j],P[i][j]-M[i][j]));
}
assert(minimumCap*1000000n>7n*D);
const Cert=[];
for(const [nm,A] of [['H',H],['M',M],['Q',Q]]){
 const total=sum(A);let g=total*D, count=0;
 for(let I=1;I<N;I++)for(let J=1;J<N;J++){
  const co=sum(A.map(r=>r.slice(J))), ri=sum(A.slice(I)), jo=sum(A.slice(I).map(r=>r.slice(J)));
  const gap=total*jo-ri*co;
  assert(gap>=0n);
  if(co>0n&&co<total){assert(gap*1000000n>7n*total*D);++count;g=min2(g,gap);}
 }
 Cert.push([nm,count,String(g),String(total*D)]);
}
const pos=data.q.map(a=>i(f(a,10**10)[0],f(a+1,10**10)[1]));
for(let j=0;j<pos.length;j++)assert(ff(pos[j][0])[1]<f(m+j+1,N)[0]&&ff(pos[j][1])[0]>f(m+j+1,N)[1]);
const cuts=[null,...pos.slice().reverse().map(ng),Z,...pos,null];
const rho=sqrt(p),tau=sqrt(mn(O,p));
const CDF=(j,y)=>j===0?Z:j===N?O:clip(F(dv(mn(cuts[j],ml(rho,y)),tau)));
const out=Array.from({length:N},()=>Array.from({length:N},()=>Z));
const step=f(1,100)[1], tau6=dv(pp(f(6)[0]),f(6))[1];
function evalf(y){
 const x=ab(y), ph=phiPt(x[0],x[1]), F=Array.from({length:N+1},(_,k)=>CDF(k,y));
 return Array.from({length:N},(_,k)=>ml(ph,clip(mn(F[k+1],F[k]))));
}
let maxEta=0n,evals=0;
for(let j=0;j<N;j++){
 const L=j===0?f(-6)[0]:cuts[j][0],R=j===N-1?f(6)[0]:cuts[j+1][0];
 let Fa=evalf(i(L));evals++;
 for(let a=L;a<R;){
  const b=min2(a+step,R),m=i(fd(a+b,2n),cd(a+b,2n));
  const Fm=evalf(m), Fb=evalf(i(b));evals+=2;
  for(let k=0;k<N;k++)out[k][j]=pl(out[k][j],ml(dv(i(b-a),f(6)),pl(pl(Fa[k],Fb[k]),ml(f(4),Fm[k]))));
  a=b;Fa=Fb;
 }
 // Safe Simpson error from exactness on cubics and fourth derivative bound 40.
 const errBase=cd(40n*(R-L)*step**4n,192n*S**4n)+f(1,10**10)[1];
 for(let k=0;k<N;k++){
  out[k][j]=pl(out[k][j],i(-errBase,errBase+(j===0||j===N-1?tau6:0n)));
  const base=f(data.P0[k][j],10**9);
  const err=ab(mn(out[k][j],base))[1];maxEta=max2(maxEta,err);
  assert(err < f(1,20000000)[0]);
 }
}
return {scale:String(S),cap:String(minimumCap),Cert,eta:String(maxEta),etaDecimal:Number(maxEta)/Number(S),evals};

})();
if(BigInt(result.eta)*20000000n>=BigInt(result.scale)) throw Error('native mass address enclosure exceeds certified tolerance');
console.log(JSON.stringify(result,null,2));
