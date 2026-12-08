// Exact integer checks of CP-046 identities; not regulator or cohomology computations.
function checkCp046(){
 const mod=(a,m)=>((a%m)+m)%m, gcd=(a,b)=>b?gcd(b,a%b):Math.abs(a);
 const factor=n=>{let a=[];for(let p=2;p*p<=n;p++){let k=0;while(n%p===0){n/=p;k++}if(k)a.push([p,k])}if(n>1)a.push([n,1]);return a};
 const rad=n=>factor(n).filter(([p,k])=>p!==2||k>4).reduce((a,[p])=>a*p,1);
 const assert=b=>{if(!b)throw Error("check failed")};
 let crt=0,one=0,prime=0,path=0,chart=0,scale=0,poly=0,trace=0;
 for(let a=1;a<=60;a++)for(let b=1;b<=60;b++)if(gcd(a,b)===1&&a+b>32){
 const s=Math.min(a,b),c=a+b,P=rad(s),B=rad(Math.max(a,b)),C=rad(c),R=P*B*C;
 const d2=factor(a*b*c).find(([p])=>p===2)[1],A=s*(d2===1?2:1);
 assert(gcd(A,B*C)===1);assert(B>1&&C>1);
 if(P===1){assert(R===B*C);one++;continue}
 let t=mod(-A*P,B);while(mod(t-A*P,C))t+=B;
 assert(mod(t+A*P,B)===0&&mod(t-A*P,C)===0);
 assert(P*B*C===R);assert(gcd(P,B*C)===1);crt++;
 }
 for(let p=167;p<=1500;p++)if(factor(p).length===1&&factor(p)[0][0]===p){
 let c=2*p+1;for(const [q,d] of factor(c)){assert(q!==p&&q!==2&&mod(4*d,p)!==0);prime++}}
 const det=(x,y)=>x[0]*y[1]-x[1]*y[0],mul=(x,y)=>[x[0]+y[0],x[1]+y[1],x[2]+y[2]+det(x,y)];
 const hm=(x,y)=>[x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[1]*y[0]-x[0]*y[1]];
 const f=(x,b)=>[b*x[1],-b*x[0],-b*b*x[2]];
 const eq=(x,y)=>x.every((v,i)=>v===y[i]);
 let pts=[];for(let a=-2;a<=2;a++)for(let b=-2;b<=2;b++)for(let z=-1;z<=1;z++)pts.push([a,b,z]);
 for(const x of pts)for(let b=-2;b<=2;b++){
 for(const y of pts){assert(eq(f(mul(x,y),b),hm(f(x,b),f(y,b))));path++}
 const [u,v,w]=f(x,b);
 assert(eq(f([x[1],x[0],-x[2]],b),[-v,-u,-w]));chart++;
 assert(eq(f([-x[0],x[1]-x[0],-x[2]],b),[u+v,-v,-w]));chart++;
 for(const l of [-2,-1,0,1,2]){assert(eq(f(x,l*b),[l*u,l*v,l*l*w]));scale++}
 }
 assert(eq(mul(mul([1,0,0],[0,1,0]),[-1,-1,0]),[0,0,1]));
 for(const p of [3,5,7,11,13,17,19,23])for(let k=1;k<p;k++){
 let v=1;for(let j=0;j<=k;j++){assert(mod(v,p)!==0);poly++;v=v*(k-j)/(j+1)}
 for(let i=0;i<=k;i++)for(let j=i+1;j<=k;j++){assert(mod(j-i,p)!==0);poly++}
 }
 for(const d of [2,3,6,7,10,14,-1,-2]){
 const times=(x,y)=>[x[0]*y[0]+d*x[1]*y[1],x[0]*y[1]+x[1]*y[0]];
 for(const sign of [-1,1]){
 const u=times([1,0],[0,sign]),v=times([0,1],[1,0]);
 assert(eq([u[0]+v[0],u[1]+v[1]],[0,sign===1?2:0]));trace++;
 }}
 return {CRT_rank_two:crt,CRT_rank_one:one,tame_nonzero:prime,path_law:path,chart_covariance:chart,raw_dilation:scale,modular_polynomial_factors:poly,quadratic_trace_dual:trace}
}
console.log(JSON.stringify(checkCp046(),null,2));
