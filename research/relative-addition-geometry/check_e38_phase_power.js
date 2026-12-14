// RA232–235: exact algebra, coefficient and chain-model checks; no syntomic simulation.
// node research/relative-addition-geometry/check_e38_phase_power.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const p=5n,pow=(a,b)=>a**BigInt(b);
 let schedule=0,bar=0,bin=0,contact=0,filtration=0,paths=0,polynomial=0;
 let firstOld=null,firstNew=null,firstPhaseGain=null,oldCount=0,directCount=0,newCount=0,broadCount=0;
 for(let n=3;n<=24;n++)for(let N2=1;N2<n-1;N2++)for(let N1=N2+1;N1<n;N1++){
   const s=N1-N2,nu=n-N1,e=n-N2,t=Math.floor(nu/2);
   const B=2*(e-t)+3,old=2*e+4,direct=2*e+3;
   ok(s>=1&&nu>=1&&e===s+nu,"strict indexing");
   ok(nu-t>=Math.max(1,t),"integral boundary factor");
   ok(B<=direct&&direct<old,"improved cost");
   for(let j=0;j<nu;j++)if(nu-j>=Math.max(1,j))ok(B<=2*(e-j)+3,"optimal permitted phase power");
   schedule++;
   const item={n,N2,N1,s,nu,t,B};
   if(N2>=old){oldCount++;if(!firstOld)firstOld=item;}
   if(N2>=direct)directCount++;
   if(N2>=B){newCount++;if(!firstNew)firstNew=item;if(N2<direct&&!firstPhaseGain)firstPhaseGain=item;ok(N2>s,"not a broad schedule");}
   if(N2<=s){broadCount++;ok(N2<B,"broad not certified");}
 }
 ok(firstOld.n===10&&firstNew.n===9&&firstNew.N2===7&&firstNew.N1===8,"first schedule");
 // Actual monic powers and the bar maps: r^M=5,V^M=a (sample a=3).
 // Monomial object [rExponent,VExponent,XExponents,TExponent,scalar].
 const eq=(x,y)=>x[0]===y[0]&&x[1]===y[1]&&x[2].length===y[2].length&&x[2].every((v,i)=>v===y[2][i])&&x[3]===y[3]&&x[4]===y[4];
 const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2].map((v,i)=>v+b[2][i]),a[3]+b[3],a[4]*b[4]];
 const reduce=(M,g,d,u,m)=>{let [r,V,x,T,c]=m;let q=x.reduce((s,j)=>s+Math.floor(j/g),0);r+=q*g*d;V+=q*g*u;return [r%M,V%M,x.map(j=>j%g),T%g,c*pow(5n,Math.floor(r/M))*pow(3n,Math.floor(V/M))];};
 for(let [M,G,H] of [[125,25,5],[625,125,5],[625,125,25],[3125,625,25]]){
  const g=G/H;
  for(let v of [1,2,5])if(G*v<=M)for(let extra of [0,1,3]){
    const d=H*v+extra;
    const rs=m=>reduce(M,g,d,H,m), rt=m=>reduce(M,G,v,1,m);
    const rawmap=m=>[m[0]+extra*m[2].reduce((x,y)=>x+y,0),m[1],m[2].map(j=>H*j),H*m[3],m[4]];
    const map=m=>rt(rawmap(m));
    const ev=(m,d,u,second)=>[m[0]+d*m[2].reduce((a,b)=>a+b,0),m[1]+u*m[2].reduce((a,b)=>a+b,0),[],m[3]+(second?m[2].reduce((a,b)=>a+b,0):0),m[4]];
    const words=[];
    for(let i of [0,1,g-1])for(let j of [0,1,g-1])words.push([2,3,[i,j],i,1n]);
    for(let a of words){
      for(let b of words){ok(eq(map(rs(add(a,b))),rt(add(map(a),map(b)))),"bar multiplication and wrap");bar++;}
      for(let second of [false,true]){
       ok(eq(map(rs(ev(a,d,H,second))),rt(ev(map(a),v,1,second))),"bar projection compatibility");bar++;
      }
    }
  }
 }
 for(let t=0;t<=5;t++){
   const H=5**t;let c=1n;
   for(let j=0;j<=H;j++){
    const a=(j%2?-1n:1n)*c - (j===0?1n:j===H?-1n:0n);
    ok(a%5n===0n,"U^H correction divisible by 5");bin++;
    if(j<H)c=c*BigInt(H-j)/BigInt(j+1);
   }
   for(let v of [1,2,5])for(let s of [1,2,3])for(let nu of [Math.max(1,t),Math.max(1,2*t),Math.max(1,2*t+1)]){
     const n=1+s+nu,M=5**n,G=5**(s+nu);
     if(G*v>M||H>5**nu)continue;
     ok(M-1>=H*v,"5-principal unit DS term killed by annihilator");
     if(t>0)ok((H*v)%5===0,"powered contact DS symbol zero");
     bin++;
   }
 }
 for(let w of [1,2,3]){let z=0;for(let a=0;a<w;a++)z+=a+1;ok(z===w*(w+1)/2,"revised filtration bound");filtration++;}
 for(let G of [25,125,625])for(let H of [5,25])if(G/H>=5)for(let v of [1,2,5]){
   const g=G/H,M=5*G;
   for(let d of [1,v,H*v-1,H*v,H*v+1,2*H*v]){
     let depth=Math.max(0,G*v-g*d);
     ok((g*d>=G*v)===(d>=H*v),"minimal contact");
     for(let q of [0,Math.max(0,depth-1),depth,depth+1,M]){
      ok((Math.min(M,q+g*d)>=G*v)===(q>=depth),"scaled Hodge condition");contact++;
     }
   }
 }
 // Chain model with nontrivial integral target boundary and nonzero
 // commutation homotopy: X=[a], Y,Z,H=[b], all in degrees 0,1.
 // u=2, v=3, f_h^1=k(3+b l), f_w^1=2k, K^1=2k l.
 // lambda^0=(a/b) times the first two multipliers.
 for(let B=1;B<=5;B++)for(let D=1;D<=B;D++)for(let N2=B;N2<=B+2;N2++)for(let s=1;s<=4;s++){
   const a=pow(p,B),b=pow(p,D),L=pow(p,N2),k=pow(p,s),c=k*L;
   const d=(y)=>[b*y[0],b*y[1],2n*y[0]-3n*y[1]];
   const d1=(y)=>2n*y[0]-3n*y[1]-b*y[2];
   for(let l of [1n,2n])for(let p0 of [1n,2n,3n])for(let sh of [0n,1n]){
     const f1=[k*(3n+b*l),2n*k,2n*k*l];
     const fp=f1.map(t=>t*p0);
     const f0=q=>[a/b*f1[0]*q,a/b*f1[1]*q];
     ok(d(f0(1n)).every((x,i)=>x===a*f1[i]),"chain square with K");
     let y=[k*sh,2n*k*sh],dy=d(y);
     ok(p0%a!==0n&&p0%k!==0n,"nontrivial source");
     ok(dy.every((u,i)=>(fp[i]-u)%k===0n),"relative cycle");
     let w=fp.map((u,i)=>(u-dy[i])/k);
     ok(d1(w)===0n&&(w[0]%b!==0n||w[1]%b!==0n),"target boundary nontrivial in model");
     const q=L*p0/a,fq=f0(q),z=y.map((u,i)=>L*u-fq[i]),dz=d(z);
     ok(dz.every((u,i)=>u===-c*w[i]),"joint correction Bockstein");
     ok(z.every((u,i)=>u===L*y[i]-fq[i]),"fiber boundary");paths+=6;
   }
 }
 for(let N2 of [1,2,3])for(let s of [1,2,3]){
  const L=pow(p,N2),k=pow(p,s),c=k*L;
  for(let b of [0n,1n,3n,12n])for(let delta of [0n,1n,4n,k-1n])for(let j=1;j<=4;j++){
    let bin=1n,sum=0n;
    for(let m=1;m<=j;m++){bin=bin*BigInt(j-m+1)/BigInt(m);sum+=bin*L**BigInt(m-1)*b**BigInt(j-m)*delta**BigInt(m-1);}
    let b2=b+L*delta,Dj=0n;
    for(let i=0;i<j;i++)Dj+=b2**BigInt(i)*b**BigInt(j-1-i);
    ok(sum===Dj,"relative polynomial identity");ok((L*delta*sum-(b2**BigInt(j)-b**BigInt(j)))%c===0n,"true inclusion");polynomial+=2;
  }
 }
 return {schedule,bar,bin,contact,filtration,paths,polynomial,total:schedule+bar+bin+contact+filtration+paths+polynomial,oldCount,directCount,newCount,broadCount,firstOld,firstNew,firstPhaseGain}
}
console.log(JSON.stringify(verify()));
