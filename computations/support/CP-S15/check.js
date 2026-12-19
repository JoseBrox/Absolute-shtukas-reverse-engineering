const result = (function run(){
 const assert=(x,msg)=>{if(!x)throw Error(msg)};
 const mod=(a,m)=>(a%m+m)%m;
 const gcd=(a,b)=>{while(b){let c=a%b;a=b;b=c}return a};
 const tuples=(n,s)=>{let a=[[]];for(let i=0;i<s;i++)a=a.flatMap(x=>Array.from({length:n},(_,j)=>[...x,j]));return a};
 const sum=a=>a.reduce((x,y)=>x+y,0);
 const ct={ringSpan:0,retraction:0,originalComparisons:0,coefficientDescent:0,shiftProjection:0,auxiliaryTerms:0,gradedEntries:0,finalCoordinates:0,sharpResidual:0,cyclicSupports:0,FourierCoefficients:0,cancellationPositions:0};
 let seed=127;
 const rnd=n=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n};
 const cases=[];
 for(const [p,N,D,L,s,allGrades,alphaPower] of [[2,2,1,5,3,false,0],[2,4,2,7,3,false,0],[3,3,3,5,3,false,0],[5,5,10,7,3,false,0],[2,4,2,11,3,true,1],[2,2,1,5,4,false,0]]){
   const h=gcd(N,D),U=BigInt(1+p), P=BigInt(p);
   const mods=Array.from({length:N},(_,i)=>P**BigInt(Math.max(0,Math.ceil((L-i)/N))));
   const norm=(a,m)=>(a%m+m)%m;
   const zero=()=>Array(N).fill(0n);
   function mono(i,a=1n){const z=zero();if(i<L)z[i%N]=norm(a*P**BigInt(Math.floor(i/N)),mods[i%N]);return z}
   const one=mono(0);
   const zq=a=>a.every(x=>x===0n);
   const eq=(a,b)=>a.every((x,i)=>x===b[i]);
   const add=(a,b)=>a.map((x,i)=>norm(x+b[i],mods[i]));
   const neg=a=>a.map((x,i)=>norm(-x,mods[i]));
   const mul=(a,b)=>{const z=zero();for(let i=0;i<N;i++)if(a[i])for(let j=0;j<N;j++)if(b[j]){let t=i+j,k=t%N;z[k]+=a[i]*b[j]*(t>=N?P:1n)}return z.map((x,i)=>norm(x,mods[i]))};
   const prod=a=>a.reduce(mul,one);
   const eps=a=>a.map((x,i)=>i%h===0?x:0n);
   const gr=(a,d)=>a.map((x,i)=>i===mod(d,N)?x:0n);
   const grades=a=>a.map((x,i)=>x?i:-1).filter(i=>i>=0);
   function inverse(a){let oldr=a,r=mods[0],x=1n,y=0n;while(r){let q=oldr/r;[oldr,r]=[r,oldr-q*r];[x,y]=[y,x-q*y]}assert(oldr===1n,"unit");return mono(0,x)}
   function expand(a,j){let v=zero();for(let i=j;i<N;i+=h)v[i-j]=norm(a[i],mods[i-j]);return v}
   function random(){let a=zero();for(let t=0;t<3;t++){let i=rnd(L);a=add(a,mono(i,BigInt(rnd(2*p+1)-p)))}return a}
   for(let z=0;z<80;z++){
     let a=random(),x=eps(random());let recon=zero();
     for(let j=0;j<h;j++){const v=expand(a,j);assert(eq(eps(v),v),"S span");recon=add(recon,mul(mono(j),v))}
     assert(eq(recon,a),"coefficient span");ct.ringSpan++;
     assert(eq(eps(mul(x,a)),mul(x,eps(a))),"linear retraction");ct.retraction++;
   }
   const M=N*N;
   const sg=Array.from({length:s},(_,i)=>Array.from({length:M},(_,j)=>mod((i===s-1?-1:1)*D*Math.floor(j/N)*(j%N),N)));
   const tg=Array.from({length:s},(_,i)=>[0,allGrades?mod(i+1,N):mod((i+1)*h,N)]);
   const input=tuples(N,s-1),support=[];
   for(let j=0;j<N;j++)for(const a of input){let v=sum(a);support.push({x:[...a.map(z=>j*N+z),j*N+v%N],u:U**BigInt(j*Math.floor(v/N))})}
   const outputs=tuples(2,s),D_Y=outputs.length;
   const empty=()=>outputs.map(()=>zero());
   const matzero=()=>Array.from({length:2},()=>Array.from({length:M},zero));
   function restrict(F){
     let out=empty();
     for(const {x,u} of support)for(let l=0;l<D_Y;l++){
       let y=outputs[l],terms=F.map((m,i)=>m[y[i]][x[i]]);
       if(terms.some(zq))continue;
       out[l]=add(out[l],mul(mono(0,u),prod(terms)));
     }
     return out;
   }
   const addT=(a,b)=>a.map((z,i)=>add(z,b[i]));
   const scaleT=(a,z)=>a.map(x=>mul(x,z));
   const eqT=(a,b)=>a.every((z,i)=>eq(z,b[i]));
   const project=T=>T.map((z,l)=>gr(z,-sum(outputs[l].map((j,i)=>tg[i][j]))));
   let maps=[Array.from({length:s},()=>Array.from({length:2},()=>Array.from({length:M},random)))];
   let P0=restrict(maps[0]),Y=project(P0);
   // Ensure a nonzero, primitive grade-zero target.
   Y[0]=one;
   for(let l=0;l<D_Y;l++){
     const delta=add(Y[l],neg(P0[l]));if(zq(delta))continue;
     let F=Array.from({length:s},matzero);for(let i=0;i<s;i++)F[i][outputs[l][i]][0]=i===0?delta:one;
     maps.push(F);
   }
   const alpha=mono(alphaPower*N);
   maps=maps.map(F=>F.map((m,i)=>i===0?m.map(row=>row.map(a=>mul(alpha,a))):m));
   let J=maps.length;const wanted=scaleT(Y,alpha);
   assert(eqT(maps.map(restrict).reduce(addT,empty()),wanted),"original comparison");ct.originalComparisons++;
   if(!allGrades){
     let blocks=[];
     for(const F of maps)for(const js of tuples(h,s-1)){
       const Q=F.map((m,i)=>m.map(row=>row.map(a=>i<s-1?expand(a,js[i]):eps(mul(mono(sum(js)),a)))));
       if(Q.some(m=>m.every(row=>row.every(zq))))continue;
       blocks.push(Q);
     }
     assert(blocks.length<=h**(s-1)*J,"descent copies");
     assert(eqT(blocks.map(restrict).reduce(addT,empty()),wanted),"actual nonflat descent");ct.coefficientDescent++;
     maps=blocks;
   }
   let shifts=(allGrades?Array.from({length:N},(_,i)=>i):Array.from({length:N/h},(_,i)=>i*h));
   let combos=tuples(shifts.length,s-1).map(a=>a.map(i=>shifts[i])).map(a=>[...a,mod(-sum(a),N)]);
   let C=s-Math.ceil(s/h),Bstar=allGrades?Math.ceil(h*C/N):0;
   let out=Array.from({length:D_Y*D_Y},zero),projSum=empty(),auxCount=0;
   for(const F of maps)for(const ds of combos){
     let Q=F.map((m,i)=>m.map((row,j)=>row.map((a,x)=>gr(a,ds[i]+sg[i][x]-tg[i][j]))));
     if(Q.some(m=>m.every(row=>row.every(zq))))continue;
     let R=restrict(Q);projSum=addT(projSum,R);
     for(let l=0;l<D_Y;l++){
       let t=Y[l];if(zq(t))continue;
       const e=outputs[l].map((j,i)=>tg[i][j]);
       let td=grades(t);assert(td.length===1&&mod(td[0]+sum(e),N)===0,"pure grade");
       let a=e.map((g,i)=>mod(ds[i]+g+(i===0?td[0]:0),N));
       let de=a.map(x=>mod(-x,h));
       de[0]+=N*Bstar-sum(de);
       assert(de.every(x=>x>=0),"residual nonnegative");
       let ag=a.map((x,i)=>mod(x+de[i],N));assert(ag.every(x=>x%h===0)&&mod(sum(ag),N)===0,"auxiliary grades");
       let ix=ag.slice(0,-1).map(x=>Array.from({length:N},(_,i)=>i).find(i=>mod(D*i,N)===x));
       assert(ix.every(x=>x!==undefined),"unit tuple exists");
       let ii=sum(ix);ix.push(ii%N);
       let src=ix.map(x=>N+x),u=U**BigInt(Math.floor(ii/N));
       assert(src.every((x,i)=>sg[i][x]===ag[i]),"actual auxiliary basis");
       let coeff=e.map((_,i)=>mul(mono(de[i]),i===0?mul(t,inverse(u)):one));
       // Check actual homogeneous entries of the Kronecker maps.
       for(let i=0;i<s;i++)for(let j=0;j<2;j++)for(let x=0;x<M;x++){
         let v=mul(Q[i][j][x],coeff[i]);if(zq(v))continue;
         assert(grades(v).every(g=>mod(g+tg[i][j]+e[i]-sg[i][x]-sg[i][src[i]],N)===0),"graded amplified map entry");ct.gradedEntries++;
       }
       let aux=mul(mono(0,u),prod(coeff));
       assert(eq(aux,mul(mono(N*Bstar),t)),"auxiliary scalar");
       for(let j=0;j<D_Y;j++)out[j*D_Y+l]=add(out[j*D_Y+l],mul(R[j],aux));
       ct.auxiliaryTerms++;auxCount++;
     }
   }
   assert(eqT(projSum,wanted),"shift projection");ct.shiftProjection++;
   assert(auxCount<=N**(s-1)*D_Y*J,"uniform copies");
   let expected=wanted.flatMap(x=>Y.map(y=>mul(mono(N*Bstar),mul(x,y))));
   assert(eqT(out,expected),"native final equality");ct.finalCoordinates+=out.length;
   assert(!out.every(zq),"survival");
   cases.push({p,N,D,h,L,s,allGrades,originalCopies:J,constructedBlocks:auxCount,extraBaseExponent:Bstar});
 }
 // Sharp uniform residual scalar.
 for(let N=2;N<=24;N++)for(let h=1;h<=N;h++)if(N%h===0)for(let s=2;s<=7;s++){
   let M=h*(s-Math.ceil(s/h)), rem=M;
   let a=Array.from({length:s},()=>{let x=Math.min(rem,h-1);rem-=x;return x});
   assert(rem===0&&sum(a)===M,"sharp capacity");let e=a.map(x=>mod(-x,N));e[0]=mod(e[0]+M,N);
   assert(mod(sum(e),N)===0&&e.every((x,i)=>mod(-x,h)===a[i]),"sharp target grades");
   assert(N*Math.ceil(M/N)>=M&&(M===0||N*(Math.ceil(M/N)-1)<M),"sharp original-base scalar");ct.sharpResidual++;
 }
 // Cyclic p^a orbit argument for incomplete blocks, plus known equality examples.
 for(const p of [2,3,5,7])for(let a=1;a<=3;a++){
   let P=p**a;
   if(P>100)continue;
   for(let step=1;step<P;step++){
     let orbit=P/gcd(step,P);
     assert(orbit>=p,"nontrivial support orbit");ct.cyclicSupports++;
   }
 }
 // Exact Fourier full diagonal example, X^q for Z/2 in original monomial basis.
 let fourier=[];
 for(let q=1;q<=3;q++){
   const words=tuples(2,q),d=2**q;const ch=(x,y)=>(sum(x.map((a,i)=>a*y[i]))%2?-1:1);
   let count=0;
   for(let i=0;i<d;i++)for(let j=0;j<d;j++)for(let k=0;k<d;k++){
     let v=0;
     for(let a=0;a<d;a++)for(let b=0;b<d;b++){
       const out=words[a].map((x,t)=>x^words[b][t]);
       v+=ch(words[i],words[a])*ch(words[j],words[b])*ch(words[k],out);
     }
     assert(v===(i===j&&j===k?d*d:0),"Fourier comparison");
     ct.FourierCoefficients++;
     if(i!==j||j!==k)count++;
   }
   const b=d*d,K=1, canc=d*count;
   // For q=3 evaluate the elementary pressure bound at x=1/2 exactly.
   if(q===3){let B0=54;assert(2*K*B0*canc>=b*b-K*B0*b,"cancellation graph lower bound")}
   assert(canc===d*(d**3-d),"off-diagonal cancellation count");
   ct.cancellationPositions+=canc;fourier.push({q,targetSize:b,originalBaseScalar:String(d*d),selectedValuationClasses:1,cancellationPositions:canc});
 }
 return {method:"exact truncated monic ring BigInt arithmetic, explicit nonaligned maps and blockwise Kronecker comparisons; arbitrary sample units (not numerical Tate periods); exact Fourier check",counts:ct,cases,fourier};
})();
console.log(JSON.stringify(result,null,2));
