// CP088: aligned-lattice matching, exact finite pressure controls and strict-transition schedule.
function run(){
 const assert=(b,m)=>{if(!b)throw Error(m)};
 const le=(x,y)=>x.every((v,i)=>v<=y[i]);
 const add=(x,y)=>x.map((v,i)=>v+y[i]);
 const dot=(x,y)=>x.reduce((s,v,i)=>s+v*y[i],0);
 function words(a,n){let w=[Array(a[0].length).fill(0)];for(let j=0;j<n;j++)w=w.flatMap(x=>a.map(y=>add(x,y)));return w}
 function match(a,b,c=1,C=0){let B=Array.from({length:c},()=>b).flat(),to=Array(B.length).fill(-1);
  function dfs(i,seen){for(let j=0;j<B.length;j++)if(!seen[j]&&le(B[j],a[i].map(x=>x+C))){seen[j]=true;if(to[j]<0||dfs(to[j],seen)){to[j]=i;return true}}return false}
  for(let i=0;i<a.length;i++)if(!dfs(i,Array(B.length).fill(false)))return false;return true;
 }
 function rank2(B,r,s){if(r===1)return B.some(x=>x);let x=B.slice(0,s),y=B.slice(s);return x.some(t=>t)&&y.some(t=>t)&&!x.every((t,i)=>t===y[i]);}
 const V=Array.from({length:9},(_,i)=>[Math.floor(i/3)-1,(i%3)-1]);
 let out={exactMatching:0,binaryMatrixChecks:0,wordFactorizations:0,thresholdChecks:0,commonMinimum:0,oddObstruction:0,actualGraphMoments:0,precisionSchedule:0,shallowFailure:0};
 for(let a of V)for(let b of V)for(let c of V)for(let d of V){let A=[a,b],B=[c,d],m=match(A,B);let possible=false;for(let bits=0;bits<16;bits++){let z=Array.from({length:4},(_,j)=>(bits>>j)&1);out.binaryMatrixChecks++;if(z.some((x,k)=>x&&!le(B[k%2],A[Math.floor(k/2)])))continue;if(rank2(z,2,2))possible=true}assert(m===possible,"rank/matching");out.exactMatching++}
 // Build actual joint moment inequalities by Jensen: source is integer coordinatewise rounded mean of two target letters.
 // No numerical pressure sampling is used to infer domination.
 for(let a of V)for(let b of V){let A=[a.map((x,j)=>Math.ceil((x+b[j])/2))],B=[a,b],C=Math.max(...a.map((x,i)=>Math.abs(x-b[i])));
 for(let n=1;n<=6;n++){let aa=words(A,n),bb=words(B,n);assert(match(aa,bb,1,C),"rounded mean");out.wordFactorizations++;if(le(a,b)||le(b,a)){assert(match(aa,bb,1,0),"common minimum");out.commonMinimum++}}}
 // Two source letters, target four: each source rounded mean of one pair.
 for(let z=0;z<80;z++){let B=Array.from({length:4},(_,i)=>V[(z*(i+1)+i*i+3*i)%9]);let A=[0,2].map(i=>B[i].map((x,j)=>Math.ceil((x+B[i+1][j])/2)));let C=3*Math.max(...[0,1].map(j=>Math.max(...B.map(x=>x[j]))-Math.min(...B.map(x=>x[j]))));for(let n=1;n<=4;n++){let aa=words(A,n),bb=words(B,n);let groups=new Map();for(let x of aa){let k=x.join(",");groups.set(k,(groups.get(k)||0)+1)}for(let [x,v] of groups){let y=x.split(",").map(Number).map(a=>a+C);let cnt=bb.filter(w=>le(w,y)).length;assert(cnt>0&&BigInt(v)<=BigInt(cnt)*BigInt(n+1)**20n,"cumulative bound");out.thresholdChecks++}assert(match(aa,bb,1,C),"joint Jensen family");out.wordFactorizations++}}
 for(let n=1;n<=7;n++){let aa=words([[1,1]],n),bb=words([[0,2],[2,0]],n);assert(match(aa,bb,1,0)===(n%2===0),"parity");assert(match(aa,bb,1,1),"clearing");out.oddObstruction++}
 // RA209: (g-1)/g + q^(d*g)/g monotone for g|G.
 for(let M of [5,25,125,625])for(let g=1;g<=M;g*=5)for(let G=g;G<=M;G*=5)for(let d of [1,2,5])for(let qnum of [1n,2n,3n,4n,5n]){let den=5n,exp=BigInt(d*G),a=BigInt(g),b=BigInt(G);
 let left=b*((a-1n)*den**exp+qnum**BigInt(d*g)*den**BigInt(d*(G-g)));
 let right=a*((b-1n)*den**exp+qnum**exp);
 assert(left<=right,"actual pressure");out.actualGraphMoments++}
 for(let n=2;n<=12;n++){let M=5n**BigInt(n);for(let N1=1;N1<n;N1++)for(let N2=1;N2<N1;N2++){let h=5n**BigInt(n-N1),m=5n**BigInt(n-N2),s=N1-N2,P=N1;
 for(let v of [1n,2n,5n,17n,123n,M+1n]){let C=M*BigInt(s)+v*(m-h),min=(...x)=>x.reduce((a,b)=>a<b?a:b);
 let t=min(M*BigInt(P),M*BigInt(n-N1)+v*(h-1n),v+M*BigInt(P-s));
 if(N1>=2*N2){assert(C>=t,"doubling schedule");out.precisionSchedule++}
 if(s<N2&&n-N1>=s+1&&v<=5n**BigInt(N2)){assert(C<t,"shallow narrow jump");out.shallowFailure++}
 }}}
 return out;
}
console.log(JSON.stringify(run(),null,2));
