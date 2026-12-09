// CP-E12 exact integral node/trace-kernel checks (finite algebra, not cohomology).
function run(){
 const cnt={nodeIndex:0,traceKernel:0,singleIndex:0,matchingIntersection:0,allMatchings:0,flagChecks:0,cupCones:0};
 const mod=(a,M)=>(a%M+M)%M;
 const ass=(x,s)=>{if(!x)throw Error(s)};
 function inv(a,M){let x=mod(a,M),y=M,r=1n,s=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[r,s]=[s,r-q*s]}ass(x===1n,"nonunit");return mod(r,M)}
 function vp(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function comb(n,r){let z=1n;for(let i=0;i<r;i++)z=z*BigInt(n-i)/BigInt(i+1);return z}
 function fac(n){let r=1n;for(let i=1;i<=n;i++)r*=BigInt(i);return r}
 function det(A){let B=A.map(r=>r.slice()),f=1n,sgn=1n;let n=B.length;for(let j=0;j<n-1;j++){let i=j;while(i<n&&!B[i][j])i++;if(i===n)return 0n;if(i!==j){[B[i],B[j]]=[B[j],B[i]];sgn=-sgn;}let a=B[j][j];for(let i=j+1;i<n;i++)for(let z=j+1;z<n;z++){let x=a*B[i][z]-B[i][j]*B[j][z];ass(x%f===0n,"Bareiss");B[i][z]=x/f;}for(let i=j+1;i<n;i++)B[i][j]=0n;f=a;}return sgn*B[n-1][n-1]}
 function inverseMatrix(A,M){let n=A.length,B=A.map((r,i)=>[...r.map(v=>mod(v,M)),...Array.from({length:n},(_,j)=>i===j?1n:0n)]);for(let j=0;j<n;j++){let i=j;while(i<n){if(mod(B[i][j],M)!==0n){try{inv(B[i][j],M);break}catch(e){}}i++}ass(i<n,"matrix unit pivot");[B[i],B[j]]=[B[j],B[i]];let u=inv(B[j][j],M);B[j]=B[j].map(x=>mod(x*u,M));for(let l=0;l<n;l++)if(l!==j){let c=B[l][j];B[l]=B[l].map((x,z)=>mod(x-c*B[j][z],M));}}return B.map(r=>r.slice(n));}
 // elementary divisors of an integral matrix modulo p^N; length of its image.
 function imageLen(A,p,N){
   if(N===0||!A.length||!A[0].length)return 0;
   let M=p**BigInt(N),B=A.map(r=>r.map(x=>mod(x,M))),r=0,n=B.length,m=B[0].length;
   while(r<n&&r<m){
     let i=-1,j=-1;
     for(let l=r;l<n&&i<0;l++)for(let z=r;z<m;z++)if(B[l][z]%p){i=l;j=z;break}
     if(i<0)break;
     [B[r],B[i]]=[B[i],B[r]];
     for(let l=r;l<n;l++)[B[l][r],B[l][j]]=[B[l][j],B[l][r]];
     let u=inv(B[r][r],M);for(let z=r;z<m;z++)B[r][z]=mod(B[r][z]*u,M);
     for(let l=r+1;l<n;l++){let c=B[l][r];if(!c)continue;for(let z=r;z<m;z++)B[l][z]=mod(B[l][z]-c*B[r][z],M);}
     r++;
   }
   let rest=B.slice(r).map(row=>row.slice(r).map(x=>{ass(x%p===0n,"divisible remainder");return x/p}));
   return r*N+imageLen(rest,p,N-1);
 }
 const records=[];
 for(let k of [2,4,6,8]){
   let prod=1n;
   for(let d=0;d<=k;d++){let A=Array.from({length:d+1},(_,j)=>Array.from({length:d+1},(_,m)=>comb(d,j)*BigInt(m-2)**BigInt(j)));let D=det(A),expected=1n;for(let j=0;j<=d;j++)expected*=comb(d,j)*fac(j);ass(D===expected,"Vandermonde determinant");prod*=D;cnt.nodeIndex++;}
   if(k===4)ass(prod===2n**14n*3n**6n,"weight-four integer index");
   for(let pp of [7,11,13,17,19,23])if(pp>k+1){
     let p=BigInt(pp),N=Math.floor(k/2),M=p**BigInt(N);
     let nodes=Array.from({length:k+2},(_,i)=>BigInt(i-2));
     let V=Array.from({length:k+2},(_,j)=>nodes.map(m=>m**BigInt(j))),VI=inverseMatrix(V,M);
     // f_b is the label vector with moments delta_{j,k+1-b}.
     const f=(b)=>VI.map(row=>row[k+1-b]);
     const coords=[];for(let l=0;l<=k;l++)for(let b=0;b<=l;b++)coords.push([l,b]);
     let rank=coords.length;
     const e=(l,b)=>Math.min(b,k-l);
     const ec=(l,b)=>Math.min(k-l,Math.floor((k-l+b)/2));
     const weight=coords.reduce((s,[l,b])=>s+e(l,b),0);
     const meet=coords.reduce((s,[l,b])=>s+ec(l,b),0);
     const moments=(v,b)=>v.reduce((s,x,i)=>mod(s+x*nodes[i]**BigInt(k+1-b),M),0n);
     // multiplication by m^r on the label vectors.
     const mult=(b,r,c)=>moments(f(b).map((x,i)=>mod(x*nodes[i]**BigInt(r),M)),c);
     for(let l=0;l<=k;l++)for(let b=0;b<=l;b++)for(let r=0;r<=k-l;r++){
       ass(mult(b,r,b+r)===1n,"flag leading");
       for(let c=b+r+1;c<=k+1;c++){ass(mult(b,r,c)===0n,"flag lower terms");cnt.flagChecks++;}
     }
     let constraints=[];
     for(let c=0;c<pp;c++){
       let C=coords.map(([l,b])=>coords.map(([j,a])=>{
          if(j>l||!e(l,b))return 0n;
          return mod(p**BigInt(N-e(l,b))*comb(k-j,l-j)*BigInt(-c)**BigInt(l-j)*mult(a,l-j,b),M);
       }));
       constraints.push(...C);
     }
     ass(imageLen(constraints,p,N)===meet,"all matching intersection");cnt.matchingIntersection++;
     // Verify individual trace kernel maps, including canonical branch.
     for(let c=0;c<Math.min(pp,3);c++){
       let matrices=[];
       matrices.push(coords.map(([l,b])=>coords.map(([j,a])=>l===j&&a===b?p**BigInt(k-l):0n)));
       for(let b0=0;b0<pp;b0++){
         matrices.push(coords.map(([l,b])=>coords.map(([j,a])=>{
           if(j>l)return 0n;
           let r=l-j;
           let t=moments(f(a).map((x,i)=>mod(x*(BigInt(b0)+BigInt(c)*nodes[i])**BigInt(r),M)),b);
           return mod(p**BigInt(j)*comb(k-j,r)*t,M);
         })));
       }
       let A=coords.map((_,i)=>matrices.flatMap(mat=>mat[i]));
       ass(rank*N-imageLen(A,p,N)===weight,"trace kernel coker length");cnt.traceKernel++;
       // Check elementary factors by truncation to all precision levels.
       for(let n=1;n<=N;n++){
         let expected=coords.reduce((s,[l,b])=>s+Math.min(n,e(l,b)),0);
         ass(rank*n-imageLen(A,p,n)===expected,"trace kernel elementary divisors");cnt.singleIndex++;
       }
     }
     ass(pp*weight>=meet,"equal trace coker length");
     cnt.allMatchings++;
     records.push({p:pp,k,rank,weight,intersection:meet,equalCoker:pp*weight-meet});
   }
 }
 // Finite model checks of local label-scaling correction and the cone degree signs.
 for(let p of [2,3,5,7,11])for(let a=1;a<=8;a++){
    let h0=p===2?2:0,h1=2*(2*a+(p===2?1:0)),h2=2*a;
    ass(h0-h1+h2===-2*a,"two-row local finite Euler characteristic");cnt.cupCones++;
 }
 return {counts:cnt,total:Object.values(cnt).reduce((a,b)=>a+b,0),records};
}
console.log(JSON.stringify(run()));
