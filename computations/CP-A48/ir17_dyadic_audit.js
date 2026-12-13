// Exact modular certificate replay (IR17 dyadic phase and moment calculation).
function auditIR17Dyadic(){
 const assert=(b,s)=>{if(!b)throw Error(s||"assertion failed")},mod=(x,m)=>(x%m+m)%m;
 const M=1n<<128n,mask=M-1n;
 function inv(a){let x=a,y=M,u=1n,v=0n;while(y){let q=x/y;[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1n);return u&mask}
 const lambda=96n*inv(215n)&mask,vector=()=>Array(32).fill(0n);
 // An element is stored as integer power-basis coefficients / 2^d.
 function elt(a,d=0){return {a,d}}
 function c(x,d=0){let a=vector();a[0]=BigInt(x)&mask;return elt(a,d)}
 function basis(i,j){let a=vector();a[i*8+j]=1n;return elt(a)}
 const Z=basis(1,0),Xi=basis(0,1);
 function add(x,y){let d=Math.max(x.d,y.d);return elt(x.a.map((v,i)=>((v<<BigInt(d-x.d))+(y.a[i]<<BigInt(d-y.d)))&mask),d)}
 const neg=x=>elt(x.a.map(v=>-v&mask),x.d),sub=(x,y)=>add(x,neg(y));
 function mul(x,y){let a=vector();for(let i=0;i<32;i++)if(x.a[i])for(let j=0;j<32;j++)if(y.a[j]){let u=Math.floor(i/8)+Math.floor(j/8),v=i%8+j%8,k=(u%4)*8+v%8,t=x.a[i]*y.a[j];if(u>=4)t=-t;if(v>=8)t*=lambda;a[k]=(a[k]+t)&mask}return elt(a,x.d+y.d)}
 function pow(x,n){let y=c(1);while(n){if(n%2)y=mul(y,x);n=Math.floor(n/2);if(n)x=mul(x,x)}return y}
 function act(x,chi,l){let a=vector();for(let i=0;i<32;i++){let b=i%8,u=chi*Math.floor(i/8)+l*b,k=mod(u,4)*8+b,t=Math.floor(u/4)%2?-x.a[i]:x.a[i];a[k]=(a[k]+t)&mask}return elt(a,x.d)}
 function van(x,n=16){assert(x.d+n<128);let q=(1n<<BigInt(x.d+n))-1n;return x.a.every(v=>(v&q)===0n)}
 function sign(a,b){let v=[0,1].filter(j=>van(sub(a,j?neg(b):b),16));assert(v.length===1,"sign");return v[0]}
 // IR17 rational coefficient certificates, not a local field black box.
 let R=c(0,4);R.a[16]=45225832464n;R.a[20]=44950804276n;
 const coeff=[[46455742800,1116620736,12677581232,60501406208],[10487267184,49714720144,6640259808,12986292640],[6285138952,40199424184,5122072888,60615806856],[15689536960,30571404760,5345776800,56622264008],[6338162384,13408696562,67754036536,24696761926],[18913422344,40348334746,59636888602,32566033576],[61104506639,32195036509,5589804469,44847932265],[57008051963,67829321796,24459962709,58456106720]];
 let U=elt(vector(),4);for(let b=0;b<8;b++)for(let a=0;a<4;a++)U.a[a*8+b]=BigInt(coeff[b][a]);
 const mu=sub(c(1),elt([lambda,...vector().slice(1)])), mVal=9473411920n/16n,Mroot=c(mVal),x=pow(Xi,2),r=pow(Xi,4),i=pow(Z,2);
 let D=c(1);for(let k=0;k<4;k++)D=mul(D,add(c(1),mul(pow(Z,k),Xi)));
 assert(van(sub(pow(Mroot,8),mu))&&mVal%128n===53n,"M equation");
 assert(van(sub(pow(R,4),sub(c(1),r))),"R equation");
 let lhs=mul(pow(U,4),pow(R,2)),rhs=mul(mul(pow(D,2),pow(Mroot,4)),mul(add(c(1),x),add(c(1),mul(i,x))));
 assert(van(sub(lhs,rhs)),"U equation");
 const tables={};
 for(let [sf,phases] of [[1,[2,1,2,5]],[3,[2,3,6,7]]]){
   let S=[],J=[],F=[0,0,0,1];
   for(let [k,chi] of [7,5,1,1].entries()){
     let l=mod(-phases[k],8),a=act(R,chi,l),j=l%2?sign(mul(R,a),pow(Mroot,2)):sign(a,R);
     let L=mul(act(U,chi,l),pow(Mroot,chi*l)),T=pow(U,chi);
     for(let q=0;q<8;q++){let e=Math.floor(chi*(q-l)/8),f=sub(c(1),mul(pow(Z,q),Xi));L=mul(L,pow(f,Math.max(e,0)));T=mul(T,pow(f,Math.max(-e,0)))}
     S.push(sign(L,T));J.push(j);
   }
   assert(String(S)==="1,0,0,1"&&String(J)==="1,0,0,0","dyadic readout");
   const val=(a,b)=>a.reduce((s,x,k)=>s+x*b[k],0)%2;
   for(let fM of [0,1])for(let fh of [0,1]){let total=[],j=[];for(let t=0;t<4;t++){let n=+(t===0),a=phases[t]%2,J1=J[t]^(fh*(n^a));j.push(J1);total.push(F[t]^(fM*n)^S[t]^(fM*a)^J1)}assert(val(total,[1,1,0,0])===0&&val(j,[0,1,0,1])===0,"phase ambiguity")}
   tables[sf]={lambda:phases,S,J,F};
 }
 function hil(a,b){let v=0,w=0;while(a%2===0){a/=2;v++}while(b%2===0){b/=2;w++}return mod((a-1)/2*((b-1)/2)+v*(b*b-1)/8+w*(a*a-1)/8,2)}
 const c0=113,T0=33;assert(mod(5*c0*c0-357,512)===0&&mod(T0*T0-2625,512)===0);let z=mod(2*(12-10*c0+2*T0),1024);assert(z===968&&hil(z,-5)===1&&hil(-2,10)===1);
 assert([-714,30,-10,-2].every(v=>hil(v,-5)===0));
 // Audit the actual moment contraction, including the odd reference coefficient.
 let count=0;const B=Array.from({length:5},(_,i)=>Array.from({length:5},(_,j)=>i===j?[8,2,2,1,8][j]:0)),dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),choose=(n,k)=>{if(k<0||k>n)return 0;let r=1;for(let j=1;j<=k;j++)r=r*(n-j+1)/j;return r};
 const pure=(a,b)=>[0,1,2,3,4].map(j=>mod(choose(4,j)*a**(4-j)*b**j,16));
 for(let a=0;a<16;a++)for(let b=0;b<16;b++)for(let w of B){let expected=(a*b%2)===0?(a%2)*w[0]+(b%2)*w[4]+4*a*b**3*w[3]:dot(w,pure(1,1))+8*((a*b-1)/2)*w[3];assert(mod(dot(w,pure(a,b))-expected,16)===0);count++}
 for(let t=0;t<16;t++)for(let u=0;u<8;u++)for(let s of [1,3])for(let chi=1;chi<16;chi+=2){let v=[t,4*t*t,8*t**3,8*t**4,0],image=Array.from({length:5},(_,k)=>mod(v.slice(0,k+1).reduce((a,b,j)=>a+b*choose(4-j,k-j)*(2*u)**(k-j)*chi**(j+1),0)*(s===1?1:11**k),16));for(let w of B){assert(mod(dot(w,image)-t*(w[0]+4*w[1]+8*w[3]),16)===0);count++}}
 return {rootResidualValuationLowerBound:16,tables,normResidue:z,dyadicReferenceCorrection:1,etaCorrection:1,momentChecks:count,bOver4:1};
}
console.log(JSON.stringify(auditIR17Dyadic(),null,2));
