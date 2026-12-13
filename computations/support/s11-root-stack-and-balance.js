function run(){
 const mod=(a,m)=>(a%m+m)%m, gcd=(a,b)=>{while(b){[a,b]=[b,a%b]}return a},ck=(x,m)=>{if(!x)throw Error(m)};
 let root=0,grade=0,profiles=0,moments=0,gini=0;
 for(let M of [5,25,125])for(let L=5;L<=M;L*=5)for(let d of [1,5,2])for(let l=1;l<2*M;l++){
  let g=M/L,v=d*l,h=g*gcd(L,v),j=gcd(M,v);
  ck(h===gcd(M,g*v)&&h%j===0,"residual root order");
  let kc=0,kd=0;while(mod(h-g*v*kc,M)!==0)kc++;while(mod(j-v*kd,M)!==0)kd++;
  ck(mod(v*(g*kc-kd*h/j),M)===0,"root map unit invariant");
  ck(mod(g*v*kc*(M/h),M)===0&&mod(v*kd*(M/j),M)===0,"root divisor power unit");
  let grades=new Set(Array.from({length:M/h},(_,i)=>mod(-g*v*i,M)));
  ck(grades.size===M/h&&[...grades].every(x=>x%h===0),"torsor grade support");
  grade+=grades.size;root++;
 }
 for(let p of [2,3,5,7,11,13,17,19])for(let a=1;p**a<=500;a++)for(let delta of [0,1]){
  const M=p**a,N=BigInt(M),P=BigInt(p),D=N*(P-1n),R=BigInt(a+delta);
  let x=[],s=0n;
  for(let j=0;j<M;j++){
   if(j){let q=j,w=1n;while(q%p===0){q/=p;w*=P} s+=w;}
   let y=BigInt(delta*j)*(P-1n)+P*s;
   let t=j,k=0,z=0n,pk=1n;
   while(k<a){z+=BigInt(t%p)*pk*(BigInt(k)*(P-1n)+P+BigInt(delta)*(P-1n));t=Math.floor(t/p);k++;pk*=P;}
   ck(y===z,"digit profile");x.push(y);profiles++;
  }
  let max=x[M-1],s2=0n,s4=0n,num=0n;
  ck(max===D*R-BigInt(delta)*(P-1n),"max profile");
  for(let j=0;j<M;j++){
   ck(x[j]+x[M-1-j]===max,"mirror");
   let z=2n*x[j]-max;s2+=z*z;s4+=z*z*z*z;num+=BigInt(2*j-M+1)*x[j];
  }
  ck(4n*s2>=N*D*D*R*R&&s2<=N*D*D*R*R,"variance range");
  ck(N*s4<=3n*s2*s2,"sub-Gaussian fourth moment");moments+=3;
  // Gini numerator (q=1) equals the digit covariance formula.
  let f=0n,pk=1n;for(let t=0;t<a;t++){f+=pk*pk*(BigInt(t)*(P-1n)+P+BigInt(delta)*(P-1n));pk*=P;}
  ck(6n*num===N*(P*P-1n)*f,"q=1 Gini identity");
  if(M<=50){let direct=0n;for(let i=0;i<M;i++)for(let j=0;j<i;j++)direct+=x[i]-x[j];ck(direct===num,"q=1 pair enumeration");}
  gini++;
 }
 return {root,grade,profiles,moments,gini,total:root+grade+profiles+moments+gini};
}
console.log(JSON.stringify(run(),null,2));
