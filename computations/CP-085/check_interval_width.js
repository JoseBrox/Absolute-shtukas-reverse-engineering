// CP-085 independent finite-field check: interval barcode width minimum and rank-one criterion.
// Integer modular arithmetic and exact cross multiplication of rational slopes.
// Run node computations/CP-085/check_interval_width.js
function run() {
 const mod=(a,p)=>(a%p+p)%p;
 const inv=(a,p)=>{for(let x=1;x<p;x++)if(mod(a*x,p)===1)return x;throw Error("zero divisor")};
 const assert=(b,s)=>{if(!b)throw Error(s)};
 function rank(A,p) { if(!A.length||!A[0].length)return 0;let B=A.map(r=>r.map(v=>mod(v,p))),k=0;for(let j=0;j<B[0].length&&k<B.length;j++){let i=B.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[B[k],B[i]]=[B[i],B[k]];let u=inv(B[k][j],p);B[k]=B[k].map(a=>mod(a*u,p));for(i=k+1;i<B.length;i++){let c=B[i][j];B[i]=B[i].map((v,j)=>mod(v-c*B[k][j],p))}k++}return k}
 function* subsets(n,r,start=0,prefix=[]){if(!r){yield prefix;return}for(let i=start;i<=n-r;i++)yield*subsets(n,r-1,i+1,prefix.concat(i))}
 function* spaces(d,r,p){for(let J of subsets(d,r)){let A=Array.from({length:r},(_,i)=>Array.from({length:d},(_,j)=>+(J[i]===j))),cells=[];for(let i=0;i<r;i++)for(let j=J[i]+1;j<d;j++)if(!J.includes(j))cells.push([i,j]);for(let k=0;k<p**cells.length;k++){let x=k;for(let [i,j] of cells){A[i][j]=x%p;x=Math.floor(x/p)}yield A.map(r=>r.slice())}}}
 function dimInt(K,l,h,p){if(l>h||!K.length)return 0;return K.length-rank(K.map(row=>row.filter((_,i)=>i<l||i>h)),p)}
 function barcode(K,w,p){let d=w.length,out=[];for(let l=0;l<d;l++)for(let h=l;h<d;h++){let n=dimInt(K,l,h,p)-dimInt(K,l+1,h,p)-dimInt(K,l,h-1,p)+dimInt(K,l+1,h-1,p);assert(n>=0,"barcode multiplicity");for(let j=0;j<n;j++)out.push(w[h]-w[l])}assert(out.length===K.length,"barcode rank");return out.sort((a,b)=>a-b)}
 function width(K,w,p){if(!K.length)return 0;let v=0;for(let i=1;i<w.length;i++)v+=(w[i]-w[i-1])*(K.length-dimInt(K,0,i-1,p)-dimInt(K,i,w.length-1,p));return v}
 function mul(A,B,p){return A.map(row=>B[0].map((_,j)=>mod(row.reduce((s,v,i)=>s+v*B[i][j],0),p)))}
 function minFrac(a,b){return a===null||b[0]*a[1]<a[0]*b[1]?b:a}
 let stats={ambientSpaces:0,subspaces:0,minimumChecks:0,twoRowFamilies:0,subsetCriterionCases:0,repeatedCoefficientCases:0};
 for(let p of [2,3])for(let d=1;d<=4;d++)for(let r=1;r<=d;r++)for(let K of spaces(d,r,p)){
   let w=Array.from({length:d},(_,i)=>i*i+i);let B=barcode(K,w,p);assert(B.reduce((a,b)=>a+b,0)===width(K,w,p),"full width");stats.ambientSpaces++;
   for(let j=1;j<=r;j++){let m=Infinity;for(let U0 of spaces(r,j,p)){let U=mul(U0,K,p);let s=width(U,w,p);assert(s>=B.slice(0,j).reduce((a,b)=>a+b,0),"lower bound");m=Math.min(m,s);stats.subspaces++}
     assert(m===B.slice(0,j).reduce((a,b)=>a+b,0),"attainment");stats.minimumChecks++}
 }
 // Exhaustive subspaces for each chosen two-row family. F5,d4 uses a
 // deterministic stride-five subset of its coefficient choices.
 for(let p of [2,3,5])for(let d=2;d<=4;d++){
   let all=Array.from({length:d-1},(_,i)=>Array.from(spaces(d,i+1,p))).flat();
   let a=Array(d).fill(1),choices=(p-1)**d;
   for(let code=0;code<choices;code+=(p===5&&d===4?5:1)){
     let x=code,b=Array.from({length:d},()=>{let v=1+x%(p-1);x=Math.floor(x/(p-1));return v});
     let kernels=[[],[],[],[]];
     for(let r=1;r<=d;r++)for(let U of (r===d?[Array.from({length:d},(_,i)=>Array.from({length:d},(_,j)=>+(i===j)))]:all.filter(u=>u.length===r))){
       let mask=0;for(let j=0;j<2;j++)if(U.every(row=>mod(row.reduce((s,v,i)=>s+v*(j?b[i]:a[i]),0),p)===0))mask|=1<<j;
       for(let s=0;s<4;s++)if((mask&s)===s&&U.length>(kernels[s][0]?.length??0))kernels[s]=[U];
     }
     let repeated=new Set(b).size<d;if(repeated)stats.repeatedCoefficientCases++;
     for(let w of [Array.from({length:d},(_,i)=>i),Array.from({length:d},(_,i)=>i*i),Array.from({length:d},(_,i)=>Math.floor(i/2))])for(let [a1,a2] of [[1,1],[1,3],[2,5]]){
       let brute=null;
       for(let U of all){let cost=0;for(let j=0;j<2;j++)if(U.some(row=>mod(row.reduce((s,v,i)=>s+v*(j?b[i]:a[i]),0),p)!==0))cost+=j?a2:a1;
         brute=minFrac(brute,[width(U,w,p)+cost,U.length]);
       }
       let predicted=null;
       for(let mask=0;mask<4;mask++){let K=kernels[mask][0]||[], B=barcode(K,w,p),cost=(mask&1?0:a1)+(mask&2?0:a2);for(let r=1;r<=Math.min(d-1,B.length);r++)predicted=minFrac(predicted,[B.slice(0,r).reduce((s,v)=>s+v,0)+cost,r])}
       assert(brute[0]*predicted[1]===predicted[0]*brute[1],"subset criterion");stats.subsetCriterionCases++;
     }
     stats.twoRowFamilies++;
   }
 }
 return stats;
}
console.log(JSON.stringify(run(),null,2));
