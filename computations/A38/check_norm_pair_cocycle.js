// A218: exact finite norm-pair witness; higher negative tests concern the indicated overgroup only.
function run() {
 const assert=(x,msg="assert")=>{if(!x)throw Error(msg);}, mod=(x,m)=>(x%m+m)%m, gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return Math.abs(a)}, inv=(a,m)=>{a=mod(a,m);let r=m,t=0,s=1;while(a){let q=Math.floor(r/a);[r,a]=[a,r-q*a];[t,s]=[s,t-q*s]}assert(r===1,"inverse");return mod(t,m)}, comb=(n,k)=>{if(k<0||k>n)return 0;let x=1;for(let i=1;i<=k;i++)x=x*(n-i+1)/i;return x}, mm=(g,h,m)=>[mod(g[0]*h[0]+g[1]*h[2],m),mod(g[0]*h[1]+g[1]*h[3],m),mod(g[2]*h[0]+g[3]*h[2],m),mod(g[2]*h[1]+g[3]*h[3],m)], det=(g,m)=>mod(g[0]*g[3]-g[1]*g[2],m), gi=(g,m)=>{let u=inv(det(g,m),m);return [g[3],-g[1],-g[2],g[0]].map(x=>mod(x*u,m))}, sum=x=>x.reduce((a,b)=>a+b,0), eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b), id=[1,0,0,1], zeros=n=>Array(n).fill(0);
 function D(g,m){let [a,b,c,d]=gi(g,m);return Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>mod(sum(Array.from({length:5-i},(_,s)=>{let t=j-s;return t<0||t>i?0:comb(4-i,s)*comb(i,t)*a**(4-i-s)*c**s*b**(i-t)*d**t})),m)))}
 const add=(a,b,m)=>a.map((x,i)=>mod(x+b[i],m)), sub=(a,b,m)=>a.map((x,i)=>mod(x-b[i],m)), sc=(a,n,m)=>a.map(x=>mod(n*x,m)), matv=(A,v,m)=>A.map(r=>mod(sum(r.map((x,i)=>x*v[i])),m));
 function eps(g){let [a,b,c,d]=g,q=det(g,8),sg=(c>>1)&1,u=mod(a+2*sg*b,8),s=u%4===1?1:-1;return [+[3,5].includes(q),mod((c>>1)+2*((a-1)>>1)*(1-((c>>1)&1)),4),mod((b>>1)+2*((d-1)>>1)*(1-((b>>1)&1)),4),0,0,0,mod((q-1)/2+(1-s)/2+(u-s)/4,2)]}
 const step=[2,4,4,1,1,1,2], act=(g,k,m)=>{let v=k.slice();if((g[2]>>1)&1)v[6]=k[2]-k[6];return sc(v,det(g,m),m)};
 const gens=m=>[[1,0,2,1],[m-1,0,0,1],[5,0,0,1],[1,0,0,5],[1,2,0,1]];
 // The actual frame and the signs of both quartic roots are certified at good reduction.
 const p=2857, lam=mod(96*inv(215,p),p), mu=mod(1-lam,p), A=[231,2726],B=[262,2508],ii=896;
 function ec(P,Q){if(P===null)return Q;if(Q===null)return P;let [x,y]=P,[u,v]=Q;if(x===u&&mod(y+v,p)===0)return null;let t=x===u?mod((3*x*x-2*(1+lam)*x+lam)*inv(2*y,p),p):mod((v-y)*inv(u-x,p),p);let z=mod(t*t+1+lam-x-u,p);return [z,mod(t*(x-z)-y,p)]}
 const f0=P=>mod((P[0]**2-lam)*inv(2*P[1],p),p),f1=P=>mod(((P[0]-1)**2-mu)*inv(2*P[1],p),p);
 assert(lam===625&&mod(ii*ii,p)===p-1);
 for(let [x,y] of [A,B])assert(mod(y*y-x*(x-1)*(x-lam),p)===0);
 const A4=ec(A,A),B4=ec(B,B);
 assert(eq(ec(A4,A4),[0,0])&&eq(ec(B4,B4),[1,0]));
 assert(mod(f0(ec(A,B4))*inv(f0(A),p),p)===p-ii);
 assert(mod(f1(ec(B,A4))*inv(f1(B),p),p)===ii);
 const s=mod(B4[0]-1,p);
 assert(mod(ii*f1(A),p)**2%p===mod(1-A4[0],p));
 assert(mod(mod(ii*f1(A),p)*mod(ii*f1(ec(A,B4)),p),p)===s);
 // Mod-eight phase congruences, including the nontrivial norm-pair permutation.
 let G8=[];for(let a=1;a<8;a+=2)for(let b=0;b<8;b+=2)for(let c=0;c<8;c+=2)for(let d=1;d<8;d+=4)G8.push([a,b,c,d]);
 for(let g of G8)for(let h of G8){let v=sub(eps(mm(g,h,8)),add(eps(g),act(g,eps(h),8),8),8);assert(v.every((x,j)=>x%step[j]===0),"eps")}
 // Exact witness in the actual frame (s_lambda=-1, s_mu=+1).
 const AV=[[0,0,0,0,0],[0,8,0,0,0],[0,0,0,4,0],[0,0,0,0,0],[0,0,0,0,0],[0,0,0,0,0],[0,8,0,0,0]];
 const BV=[[0,0,0,0,0],[0,0,0,0,0],[0,4,4,0,0],[0,0,0,0,0],[0,0,0,1,4]];
 const tr=(k,m)=>{k=k.map(x=>mod(x,m));assert(k.every((x,i)=>x%step[i]===0));return Array.from({length:5},(_,j)=>mod(sum(k.map((x,i)=>x/step[i]*AV[i][j])),16))};
 const pure=[1,4,6,4,1],dot=(a,b,m)=>mod(sum(a.map((x,i)=>x*b[i])),m);
 function r0(g){let b=mod(g[1],8),d=mod(g[3],8),t=d%4===1?1:-1;return mod(Math.floor(b/2/2)+(1-t)/2+(d-t)/4,2)}
 const check=(g,z)=>{let mu=eps(g)[2]%2;assert(eq(z.map(x=>x%2),[0,0,0,mu,0]));assert(z[0]%8===0&&z[4]%8===4*mu&&dot(pure,z,8)===0);assert(z[0]===0&&z[4]===4*mu&&z[1]%4===0);assert(dot(pure,z,16)/8===mod(r0(g)+eps(g)[0]+mu,2),"projected phase")};
 for(let i=0;i<7;i++){assert(eq(sc(AV[i],16/step[i],16),zeros(5)));for(let g of gens(16)){let v=zeros(7);v[i]=step[i];assert(eq(matv(D(g,16),AV[i],16),tr(act(g,v,16),16)))}check(id,AV[i])}
 let Q=[id],V=new Map([[id.join(","),zeros(5)]]),edges=0;
 for(let i=0;i<Q.length;i++){let g=Q[i],z=V.get(g.join(","));check(g,z);
  for(let j=0;j<5;j++){let h=gens(16)[j],gh=mm(g,h,16),key=gh.join(","),t=sub(add(eps(g),act(g,eps(h),16),16),eps(gh),16),w=sub(add(z,matv(D(g,16),BV[j],16),16),tr(t,16),16);
   if(!V.has(key)){V.set(key,w);Q.push(gh)}else assert(eq(V.get(key),w),"edge");edges++}
 }
 assert(Q.length===2048&&edges===10240);
 // Necessary normal-word relations at higher modulus. No sufficiency of this list
 // is needed for a negative result. Equations are over Z/M, on 60 generator values.
 function inconsistent(M,GM){
  const n=60, E=Array.from({length:n},(_,i)=>Array.from({length:n},(_,j)=>+(i===j))), av=Array.from({length:7},(_,i)=>E.slice(5*i,5*i+5)),bv=Array.from({length:5},(_,i)=>E.slice(35+5*i,40+5*i));
  const A=[],rhs=[],seen=new Set(), gg=gens(GM),ord=[GM/2,2,GM/4,GM/4,GM/2];
  const Z=()=>Array.from({length:5},()=>zeros(n));
  const ma=(x,y)=>x.map((r,i)=>add(r,y[i],M)), ms=(x,y)=>x.map((r,i)=>sub(r,y[i],M)), mul=(x,y)=>x.map(r=>Array.from({length:n},(_,j)=>mod(sum(r.map((z,i)=>z*y[i][j])),M)));
  const trans=k=>{k=k.map(x=>mod(x,GM));assert(k.every((x,i)=>x%step[i]===0));return Array.from({length:5},(_,j)=>Array.from({length:n},(_,l)=>mod(sum(k.map((x,i)=>x/step[i]*av[i][j][l])),M)))};
  function ad(rows,b=0,m=M){for(let i=0;i<rows.length;i++){let r=sc(rows[i],M/m,M),v=mod((Array.isArray(b)?b[i]:b)*M/m,M),key=r.join(",")+":"+v;if(!seen.has(key)){seen.add(key);A.push(r);rhs.push(v)}}}
  for(let i=0;i<7;i++){ad(av[i].map(r=>sc(r,GM/step[i],M)));ad(av[i],0,2);for(let g of gg){let t=zeros(7);t[i]=step[i];ad(ms(mul(D(g,M),av[i]),trans(act(g,t,GM))))}}
  for(let j=0;j<5;j++)ad(bv[j],[0,0,0,eps(gg[j])[2]%2,0],2);
  const pr=[[1,0,0,0,0],[0,0,0,0,1],pure];
  for(let v of av)ad(mul(pr,v),0,8);
  for(let j=0;j<5;j++)ad(mul(pr,bv[j]),[0,4*(eps(gg[j])[2]%2),0],8);
  const one=[id,zeros(7),Z()];
  const mult=(X,Y)=>[mm(X[0],Y[0],GM),add(X[1],act(X[0],Y[1],GM),GM),ma(X[2],mul(D(X[0],M),Y[2]))];
  const pw=gg.map((g,j)=>{let a=[one],h=[g,eps(g),bv[j]];for(let i=1;i<=ord[j];i++)a.push(mult(a[i-1],h));return a});
  const logs=new Map();let w=1;for(let i=0;i<GM/4;i++){logs.set(w,i);w=w*5%GM}
  const normal=g=>{let [a,b,c,d]=g,ai=inv(a,GM),s=+(a%4===3),i=mod(c*ai,GM)/2,j=mod(b*ai,GM)/2,u=logs.get(mod(s?-a:a,GM)),v=logs.get(mod(det(g,GM)*ai,GM));return [pw[0][i],pw[1][s],pw[2][u],pw[3][v],pw[4][j]].reduce(mult,one)};
  const rel=X=>{let Y=normal(X[0]);assert(eq(X[0],Y[0]));ad(ms(ms(X[2],Y[2]),trans(sub(X[1],Y[1],GM))))};
  for(let j=0;j<5;j++)rel(pw[j][ord[j]]);
  for(let i=1;i<5;i++)for(let j=0;j<i;j++)for(let u=1;u<ord[i];u++)for(let l=1;l<ord[j];l++)rel(mult(pw[i][u],pw[j][l]));
  let rank=0;
  for(let k=0;k<n;k++){let d=M,ii=-1,jj=-1;for(let i=k;i<A.length;i++)for(let j=k;j<n;j++){let v=A[i][j];if(v&&(v&-v)<d){d=v&-v;ii=i;jj=j;if(d===1)break}if(d===1)break}if(d===M)break;
   [A[k],A[ii]]=[A[ii],A[k]];[rhs[k],rhs[ii]]=[rhs[ii],rhs[k]];
   for(let r of A)[r[k],r[jj]]=[r[jj],r[k]];
   let v=inv(A[k][k]/d,M/d);A[k]=sc(A[k],v,M);rhs[k]=mod(rhs[k]*v,M);
   if(rhs[k]%d)return {M,GM,rank:k,contradiction:rhs[k],divisor:d,rows:A.length};
   for(let i=k+1;i<A.length;i++){let q=A[i][k]/d;if(q){assert(Number.isInteger(q));for(let j=k;j<n;j++)A[i][j]=mod(A[i][j]-q*A[k][j],M);rhs[i]=mod(rhs[i]-q*rhs[k],M)}}rank++;
  }
  let v=rhs.slice(rank).find(x=>x!==0);assert(v!==undefined,"unexpected solution");return {M,GM,rank,contradiction:v,divisor:M,rows:A.length};
 }
 // 1667,1171,1997,137 split mu; r0 at 1171 is zero, as A214.
 const primes=[1667,1171,1997,137];for(let q of primes){let sq=new Set(Array.from({length:(q-1)/2},(_,i)=>(i+1)**2%q));assert(sq.has(mod(25585,q)));if(q===1171){assert(!sq.has(2));let roots=Array.from({length:q},(_,i)=>i).filter(s=>mod(215*s*s-119,q)===0);assert(eq(roots,[402,769])&&roots.every(s=>sq.has(s*(1+s)%q)))}}
 return {frame:{slambda:-1,smu:1,normSign:1},phaseChecks:G8.length**2,vertices:Q.length,edges,representativeFrobenii:[0,1,0,0],negative:[inconsistent(32,32),inconsistent(64,64)]};
}
console.log(JSON.stringify(run(),null,2));
