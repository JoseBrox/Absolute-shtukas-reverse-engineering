// RA217–219: exact diagnostics only, not a syntomic cohomology implementation.
// Run node research/relative-addition-geometry/check_e33_trace_and_true_cups.js
function verify(){
 const ok=(x,m)=>{if(!x)throw Error(m)};
 const vp=x=>{if(x===0)return Infinity;let t=0;while(x%5===0){x/=5;t++}return t};
 let depths=0,norms=0,coeff=0,conormals=0,roots=0;
 for(let n=1;n<=6;n++){const M=5**n;for(let N=1;N<=n;N++){const L=5**N,g=M/L;for(let v of [1,2,5,Math.floor(5*L/4),Math.floor(5*L/4)+1,M,M+2,2*M-1]){
 if(4*v<=5*L)continue;
 let x=v;
 for(let t=0;t<N;t++){const depth=x-t*L;ok(4*depth>5*L,"root threshold");ok(4*(depth-L)>L,"exp root threshold");ok((5*x-(t+1)*L)-depth===4*x-L,"recurrence");x*=5;depths++;}
 if(v>M&&g>=5)ok(4*v>5*L,"excluded visible window");
 }}}
 function det(a){let b=a.map(row=>row.slice()),d=1n,sgn=1n;for(let k=0;k<b.length-1;k++){let j=k;while(j<b.length&&b[j][k]===0n)j++;if(j===b.length)return 0n;if(j!==k){[b[j],b[k]]=[b[k],b[j]];sgn=-sgn;}let p=b[k][k];for(let i=k+1;i<b.length;i++)for(let j=k+1;j<b.length;j++)b[i][j]=(b[i][j]*p-b[i][k]*b[k][j])/d;d=p;for(let i=k+1;i<b.length;i++)b[i][k]=0n;}return sgn*b.at(-1).at(-1);}
 for(let a=-4;a<=4;a++)for(let b=-3;b<=3;b++){let C=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>BigInt(i===j)));for(let i=0;i<4;i++)C[i+1][i]-=BigInt(b);C[0][4]-=BigInt(a*b);ok(det(C)===1n-BigInt(a)*BigInt(b)**5n,"monic norm");norms++;}
 const choose=(n,j)=>[1,2,3,4].slice(0,j).reduce((a,_,i)=>a*(n-i)/(i+1),1);
 for(let N1=2;N1<=5;N1++)for(let N2=1;N2<N1;N2++){
 const L1=5**N1,L2=5**N2,k=L1/L2;
 for(let l of [1,2,3,4,6,7,9,13])for(let j=1;j<=4;j++){
 const C=choose(4,j)*(2*l)**(4-j);
 for(let a=0;a<k;a+=Math.max(1,Math.floor(k/7)))for(let b=0;b<k;b+=Math.max(1,Math.floor(k/11))){
 let A=BigInt(a),B=BigInt(b),P=BigInt(L2),K=BigInt(k),L=BigInt(L1);
 let lhs=BigInt(C)*((A+P*B)**BigInt(j)-A**BigInt(j)), rhs=0n;
 for(let m=1;m<=j;m++)rhs+=BigInt(C*choose(j,m))*P**BigInt(m-1)*A**BigInt(j-m)*B**BigInt(m);
 ok((lhs-P*(rhs%K))%L===0n,"coefficient inclusion");coeff++;
 }
 const factorial=[1,1,2,6,24][j-1];ok((C*j*factorial*4**j)%5!==0,"mod 5 unit divided conormal");conormals++;
 }}
 for(let n=1;n<=5;n++){let M=5**n;
 for(let v of [1,2,5,Math.floor(M/4),Math.floor(M/4)+1,M,M+2,2*M]){if(v===0)continue;
 let x=v;for(let N=1;N<=4;N++){x=Math.min(5*x,M+x);const L=5**N;
 let min=Infinity, count=0;for(let j=1;j<=L;j++){let val=M*(N-vp(j))+j*v;if(val<min){min=val;count=1;}else if(val===min)count++;}
 ok(min===x&&count===1,"binomial strict minimum");roots++;
 }}}
 return {depths,norms,coeff,conormals,roots,total:depths+norms+coeff+conormals+roots};
}
console.log(JSON.stringify(verify()));
