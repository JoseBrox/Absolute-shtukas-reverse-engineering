// Exact finite algebra/congruence checks, no period computation or theorem proof.
function check(){
 const C=[-1n,5n,-10n,10n,-5n,1n],ms=[-2n,-1n,0n,1n,2n,3n],choose=[1n,4n,6n,4n,1n];
 const counts={finiteDifference:0,series:0,chartFamily:0,weightBounds:0};
 function assert(x,msg){if(!x)throw Error(msg)}
 const mod=(a,M)=>(a%M+M)%M;
 function inv(a,M){let x=1n,y=0n,b=M;a=mod(a,M);while(b){let q=a/b;[a,b]=[b,a%b];[x,y]=[y,x-q*y]}assert(a===1n,"inverse");return mod(x,M)}
 function pow(a,n,M){if(n<0n){a=inv(a,M);n=-n}let b=1n;for(a=mod(a,M);n;n>>=1n,a=a*a%M)if(n&1n)b=b*a%M;return b}
 const fall=(m,r)=>{let a=1n;for(let i=0;i<r;i++)a*=m-BigInt(i);return a};
 function val(a,p){if(!a)return Infinity;let n=0;while(a%p===0n){a/=p;n++}return n}
 function sigma(n){let a=0n;for(let d=1;d<=n;d++)if(n%d===0)a+=BigInt(d)**5n;return a}
 for(let j=0;j<=4;j++)for(let r=0;r<5-j;r++){assert(C.reduce((s,c,i)=>s+c*ms[i]**BigInt(j)*fall(ms[i],r),0n)===0n,"vanishing");counts.finiteDifference++}
 assert(C.reduce((s,c,i)=>s+c*ms[i]**5n,0n)===120n,"leading");counts.finiteDifference++;
 for(let i=0;i<6;i++){assert(C[i]===-C[5-i],"reflection");counts.finiteDifference++}
 for(const p of [7n,13n,17n,29n])for(let d=1;d<=5;d++)for(let a=1;a<=4;a++){
  const t=2n*p**BigInt(d),u=1n+p**BigInt(a),prec=d+a+1,M=p**BigInt(prec);
  const out=Array.from({length:3},()=>Array(5).fill(0n));
  for(let n=1;n<=2*(prec+2);n++){
   const vn=val(BigInt(n),p),pn=p**BigInt(vn),MM=M*pn;
   const pol=choose.map((b,j)=>mod(b*C.reduce((s,c,i)=>s+c*ms[i]**BigInt(j)*pow(u,BigInt(n)*ms[i],MM),0n),MM));
   const coeff=[0,1,-1].map(e=>(n%2?sigma(n):0n)+(n%2===0?96n*BigInt(e)*sigma(n/2):0n)-(n%4===0?96n*BigInt(e)*sigma(n/4):0n));
   for(let e=0;e<3;e++)for(let j=0;j<5;j++){
    const num=mod(coeff[e]*pow(t,BigInt(n),MM)*pol[j],MM);assert(num%pn===0n,"series integral");
    out[e][j]=mod(out[e][j]+num/pn*inv(BigInt(n)/pn,M),M);
   }
  }
  for(let e=0;e<3;e++)for(let j=0;j<5;j++){assert(out[e][j]===mod(j===4?120n*t*(u-1n):0n,M),"leading log");counts.series++}
 }
 for(const p of [13n,17n,29n])for(let d=2;d<=40;d++)for(const selected of [true,false]){
  const M=p**BigInt(d+3),b=p**BigInt(d),a=selected?2n*b+1n:p**BigInt(d-1)+1n,c=a+b,s=p*(p-1n);
  const U=inv(c,M),V=mod(a*U,M),Y=mod(b*pow(U,1n+s,M)+pow(V,1n+s,M),M),rho=mod(pow(U,s,M)*inv(Y,M),M);
  assert(val(mod(rho-1n,M),p)===(selected?d+1:d),"normalized ratio");counts.chartFamily++;
 }
 for(const [p,g,expT,expK] of [[2n,5n,36,54],[3n,2n,6,10],[5n,2n,2,4],[7n,3n,0,0],[11n,2n,0,0]]){
  assert([5,4,3,2].reduce((s,c,i)=>s+c*val(g**BigInt(i+1)-1n,p),0)===expT,"bottom quotient");
  assert([4,6,6,4].reduce((s,c,i)=>s+c*val(g**BigInt(i+1)-1n,p),0)===expK,"kernel");counts.weightBounds+=2;
 }
 return counts;
}
console.log(JSON.stringify(check()));
