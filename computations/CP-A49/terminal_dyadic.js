// Exact elementary checks for the shifted terminal residual and its dyadic readout.
function terminalDyadic(){
 const assert=(b,s)=>{if(!b)throw Error(s||"assertion failed")},mod=(x,m)=>(x%m+m)%m;
 function inv(a,m){let x=mod(a,m),y=m,u=1,v=0;while(y){let q=Math.floor(x/y);[x,y]=[y,x-q*y];[u,v]=[v,u-q*v]}assert(x===1);return mod(u,m)}
 const det=([a,b,c,d])=>a*d-b*c,mi=(g,m)=>[g[3],-g[1],-g[2],g[0]].map(x=>mod(x*inv(det(g),m),m));
 const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0),mul=(A,B,m)=>A.map(r=>B[0].map((_,j)=>mod(dot(r,B.map(v=>v[j])),m)));
 function dual(g,m){const [a,b,c,d]=mi(g,m);return Array.from({length:5},(_,j)=>{let r=[1];for(let i=0;i<4;i++){let x=i<4-j?a:b,y=i<4-j?c:d,w=Array(r.length+1).fill(0);r.forEach((v,k)=>{w[k]=mod(w[k]+x*v,m);w[k+1]=mod(w[k+1]+y*v,m)});r=w}return r})}
 const rows=[[1,0,0,0,0],[0,0,0,0,1],[1,4,6,4,1],[0,4,0,0,0],[0,0,0,4,0]];
 let matrices=0;
 for(let a=1;a<16;a+=2)for(let b=0;b<16;b+=2)for(let c=0;c<16;c+=2)for(let d=1;d<16;d+=4){
  const g=[a,b,c,d],A=c/2%2,B=b/2%2,C=mod((det(g)-1)/2,2),th=A^B^C,D=dual(g,16),P=mul(rows,D,16).map((r,i)=>r.map((v,j)=>mod(v-rows[i][j],16)));
  assert(P.every(r=>r.every(x=>x%8===0)));
  const want=[[A,0],[0,B],[th,th],[C,0],[0,C]];
  assert(P.every((r,i)=>r[1]/8===want[i][0]&&r[3]/8===want[i][1]));
  const q=D.map((r,j)=>mod(r[1]+r[4]-+(j===1)-+(j===4),16)/2);
  assert(q.every(Number.isInteger)&&q[1]%2===C&&q[3]%2===A&&q[0]%2===0&&q[2]%2===0&&q[4]%2===0);
  assert(dot(rows[0],q)%8===4*A&&dot(rows[1],q)%8===0&&dot(rows[2],q)%8===4*th);
  matrices++;
 }
 function h2(a,b){let v=0,w=0;while(a%2===0){a/=2;v++}while(b%2===0){b/=2;w++}return mod((a-1)/2*((b-1)/2)+v*(b*b-1)/8+w*(a*a-1)/8,2)}
 const d1=-15,d3=-15351,D=1290;
 assert(d1*d3===9*25585);
 assert(45**2-D===15*7**2&&5117**2-32**2*25585===d3&&119**2+4**2*714===25585);
 assert(mod(d1,8)===1&&mod(d3,8)===1);
 assert(mod(119*inv(215,64),32)===1);
 const t=1002,unitOfT=t/2,unitOfA=mod((1-t)*(1-t**3)*inv(unitOfT,16),16);
 assert(unitOfA===3&&mod(unitOfT,16)===5);
 // Norm of a=8+2 sqrt(1290) is -8*49*13, and its ratio to 3/2
 // has valuation four and unit 1 modulo16.
 assert(64-4*D===-5096&&mod(-637*inv(3,16),16)===1);
 assert(mod(-3*inv(5,8),8)===1); // use odd ratio -3/5
 // Norm of beta=(4/215)*sqrt(1290)*(45+sqrt(1290)) is -2^5*3^2*7^2/43.
 assert(96*(45**2-D)===5*14112);
 // At 13, a has its simple zero on sqrt(1290)=-4, and beta is 1 there.
 assert(mod(D,13)===16%13&&mod(8+2*(-4),13)===0);
 assert(mod(4*(-4)*inv(215,13)*(45-4),13)===1);
 // At 43, 8 is a nonsquare. At 7, the two distinct norm factors vanish
 // at opposite roots, each of valuation two by its rational norm.
 assert(Array.from({length:42},(_,i)=>(i+1)**2%43).every(x=>x!==8));
 assert(mod(D,7)===2&&mod(45-3,7)===0&&mod(8+2*3,7)===0);
 assert(mod(45+3,7)!==0&&mod(8-2*3,7)!==0);
 assert(45**2-D===15*49&&-5096===-8*49*13);
 // Both relevant roots of 25585 are +/-7 modulo16.
 const roots=Array.from({length:32},(_,i)=>i).filter(x=>mod(x*x-25585,64)===0);
 assert(roots.every(x=>mod(x,16)===7||mod(x,16)===9)&&roots.length===2);
 assert(mod(2*(119+7)/4,8)===7);
 assert(h2(-714,-5)===0&&h2(-1,-5)===1&&h2(-1,10)===0&&h2(5,2)===1&&h2(10,-1)===0);
 assert(h2(10,6)===0&&h2(10,-10)===0);
 return {matrices,shiftedResidual:[d1,d3],normIdentities:[[45,1290,1,15,7],[5117,25585,32,d3,1],[119,-714,4,25585,1]],artinArgument:{t,unitOfA,norm:-5096},hilbertAwayFrom2:{3:0,5:0,7:0,13:0,43:1,infinity:1},referenceBits:{W:1,Z:1}};
}
console.log(JSON.stringify(terminalDyadic()));
