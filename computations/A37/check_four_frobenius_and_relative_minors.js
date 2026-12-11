// CP-A37 exact finite checks; run with node. No global cocycle is computed.
function check(){
 const mod=(a,m)=>(a%m+m)%m,comb=(n,k)=>{if(k<0||k>n)return 0;let z=1;for(let i=1;i<=k;i++)z=z*(n-i+1)/i;return z;};
 const col=(a,b,c,d,j)=>Array.from({length:5},(_,i)=>{let v=0;for(let t=0;t<=4-j;t++){const u=i-t;if(u>=0&&u<=j)v+=comb(4-j,t)*comb(j,u)*a**(4-j-t)*c**t*b**(j-u)*d**u;}return mod(v,16);});
 const pure=(a,c)=>col(a,0,c,1,0),add=(v,w)=>v.map((x,i)=>mod(x+w[i],16)),unit=i=>Array.from({length:5},(_,j)=>+(j===i)),eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),assert=(ok,msg)=>{if(!ok)throw Error(msg);};
 let count=0;
 for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
  const l=c/2%2,m=b/2%2,s=(a-1)/2%2;
  const x=pure(a,c),y=pure(b,d),u=pure(a+b,c+d),xy=col(a,b,c,d,1);
  assert(eq(x,add(unit(0),[0,8*l,8*l,0,0])),"x fourth");
  assert(eq(y,add(unit(4),[0,0,8*m,8*m,0])),"y fourth");
  assert(eq(u,add([1,4,6,4,1],[0,8*(s^l^m),0,8*(s^l^m),0])),"sum fourth");
  assert(eq(xy.map(v=>v%4),[2*m,1+2*s,2*l,0,0]),"odd column");
  const det=mod(a*d-b*c,16);let inv=1;while(mod(inv*det,16)!==1)inv+=2;
  const D=Array.from({length:5},(_,j)=>col(mod(inv*d,16),mod(-inv*b,16),mod(-inv*c,16),mod(inv*a,16),j));
  for(const k of [3,4]){
   const residual=D.map((v,j)=>mod(v[k]-+(k===j),4)/2);
   assert(eq(residual,[0,0,0,k===3?s:l,0]),"torsion residue");
   const q=[0,4,6,4,0];q[0]=q[4]=1;
   const tr=(v)=>mod(v[k]-unit(k)[k]*(k===0?1:0),16);
   const shift=(v,w)=>mod(v[k]-w[k],16)/8;
   const a0=shift(D[0],unit(0)),b0=shift(D[4],unit(4));
   const u0=shift(D[0].map((_,i)=>mod(D.reduce((z,v,j)=>z+v[i]*q[j],0),16)),q);
   assert(eq([a0,b0,u0],k===3?[0,m,s^l^m]:[0,0,0]),"torsion pure digits");
  }
  count++;
 }
 const hil=(a,b)=>{let r=0,s=0;while(a%2===0){a/=2;r++}while(b%2===0){b/=2;s++}return mod((a-1)/2*((b-1)/2)+r*(b*b-1)/8+s*(a*a-1)/8,2);};
 const U=[-1,2,3,5,7,17,43],targets=[-10,-5,10,2].map(b=>U.map(a=>hil(a,b))),ps=[1667,1171,1997,137];
 assert(eq(targets,[[1,1,0,1,1,0,0],[1,1,1,0,1,0,1],[0,1,1,1,0,0,1],[0,0,1,1,0,0,1]]),"Hilbert rows");
 assert(hil(2,-5)===1&&[hil(10,-10),hil(-1,10),hil(10,10),hil(-10,-5),hil(25585,2)].every(x=>x===0),"ambiguities");
 assert((-714)*(-1)*1290*25585===153510**2,"squareclass shift");
 assert(eq(Array.from({length:32},(_,i)=>i).filter(i=>i%4===1&&mod(215*i*i-119,32)===0),[1,17]),"dyadic roots");
 for(let i=0;i<ps.length;i++){
  const p=ps[i];for(let j=2;j*j<=p;j++)assert(p%j!==0,"prime");
  const sq=new Set(Array.from({length:(p-1)/2},(_,i)=>(i+1)**2%p));
  assert(eq(U.map(a=>+!sq.has(mod(a,p))),targets[i]),"Frobenius signature");
  const s=Array.from({length:p},(_,i)=>i).filter(t=>mod(215*t*t-119,p)===0);
  assert(s.length===2,"mu splits");
  if(p===1171){assert(eq(s,[402,769]),"root");assert(s.every(t=>sq.has(t*(1+t)%p)),"norm torsor Frobenius");}
 }
 for(let e=0;e<2;e++)for(let f=0;f<2;f++)assert(mod(4*(e+f)+8*e*f-4*(e^f),16)===0,"binary carry cancellation");
 const val=n=>{if(n===0)return Infinity;let t=0;while(n%2===0){n/=2;t++;}return t;};
 let minors=0;
 for(let a=1;a<16;a+=2)for(let b=0;b<16;b++)for(let c=0;c<16;c++)for(let d=0;d<16;d++){
  assert(Math.min(val(32*b),val(32*d),val(32*(a*d-2*b*c)))===5+Math.min(val(b),val(d)),"normalized minors");
  assert(Math.min(val(256*b),val(64*d),val(512*(a*d-2*b*c)))===Math.min(8+val(b),6+val(d)),"original minors");
  minors++;
 }
 return {matrices:count,hilbertRows:targets,frobeniusPrimes:ps,normTorsorAt1171:0,minorCases:minors};
}
console.log(JSON.stringify(check(),null,2));
