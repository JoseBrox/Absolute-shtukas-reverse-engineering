
function must(b,m){if(!b)throw Error(m)}
function v(a,p){if(!a)return Infinity;let t=0;while(a%p===0){a/=p;t++}return t}
function mod(a,n){return ((a%n)+n)%n}
function divides(a,n){return mod(a,n)===0}
function gcd(a,b){return b?gcd(b,a%b):Math.abs(a)}
let uniform=0,evenOkay=0,nzSmith=0;
for(let h=1;h<=6;h++){
 const q=2**h,u=q/2;
 for(let W=-8;W<=8;W++)for(let w=-8;w<=8;w++){
   let bad=false;for(let H=0;H<q;H++)if(divides(W*u+w*H,q))bad=true;
   must(!bad === (W%2!==0&&w%q===0),'fixed uniform');
   let carry=divides((W+w)*u,q);
   must(!carry === ((W+w)%2!==0),'carried uniform');
   uniform++;
 }
}
for(let W=-8;W<=8;W++)for(let w=-8;w<=8;w++){
 let g=gcd(2,gcd(W,w));
 if(w)must((2*Math.abs(w)/g)%g===0,'residual Smith divisibility');
 if((W+w)%2!==0) {let S=W+w;for(let x=-5;x<=5;x++)must(S*x+(S-1)/2*(-2*x)===x,'integer x inverse');evenOkay++}
 nzSmith++;
}
let mixed=0,witnesses=0;
for(let p of [2,3,5])for(let e0=0;e0<=2;e0++)for(let e1=0;e1<=2;e1++)for(let e2=0;e2<=2;e2++){
 const e=[e0,e1,e2],N=p**2,ec=e.map(j=>p**j),emin=Math.min(...e),T=[];
 for(let a=0;a<N;a++)for(let b=0;b<N;b++)for(let c=0;c<N;c++){
  const t=[a,b,c],x=mod(a+b+c,N),f=t.map(v=>mod(v-x,N));
  if(f.every((v,i)=>divides(v,ec[i])))T.push([t,x]);
 }
 for(let z=0;z<=2;z++)for(let k=0;k<=2;k++){
  const Z=p**z,K=p**k;
  for(let W=-2;W<=2;W++)for(let w=-2;w<=2;w++){
   const possible=new Uint8Array(N), tp=[new Uint8Array(N),new Uint8Array(N),new Uint8Array(N)];
   for(let [t,x] of T){
    let yes=false;for(let H=0;H<N;H+=K){if(divides(W*x+w*H,Z)){yes=true;break}}
    if(yes){possible[x]=1;t.forEach((v,i)=>tp[i][v]=1);witnesses++}
   }
   const M=Math.min(z,k+v(w,p)), ex=Math.max(0,emin-v(2,p),M-v(W,p)), modulus=p**ex;
   for(let x=0;x<N;x++)must(Boolean(possible[x])===divides(x,modulus),'mixed x p'+p+e+z+k+W+w);
   for(let i=0;i<3;i++){
    const et=Math.min(ex, Math.max(e[i], Math.min(...e.filter((_,k)=>k!==i))));
    for(let t=0;t<N;t++)must(Boolean(tp[i][t])===divides(t,p**et),'mixed t p'+p+e+z+k+W+w+i);
   }
   mixed++;
  }
 }
}
must((6+2*1)%4===0&&(6-2)%4===0&&(3*6)%4===2,'explicit mod4');
console.log({uniform,mixed,witnesses,nzSmith,evenOkay});
