
function auditCommonScoreReading() {
 const mask=".....1.......3.......1..3..1............3..331.......1.......3..1......13.13...3.1.........33.31.1.........1..311......13.13...33...3.....3.....13.11......33.1331.11......33...1...31....3.....1..11.31..............................1.......3.3..1..31................31..3....1.......3.......1.......3.......1..........3........1.1..31...3...11......33.13...11......33.13.....1.13.31...31...31.13......313..1.........133...3.........311...13.13.13...3..3.......1.......133...........1.311...........................";
 const q=14n,pstar=2221n,b=1n-2n*pstar;
 const W=["LL","HL","LK","HK","MH","KH","MM","KM"];
 const P=[
  [[14n,0n,0n,0n],[0n,14n,0n,4n],[0n,0n,14n,7n],[0n,0n,0n,14n]],
  [[196n,56n,98n,0n],[0n,2n,0n,0n],[0n,0n,7n,0n],[0n,0n,0n,14n]]
 ];
 const need=(x,msg)=>{if(!x)throw Error(msg);};
 const abs=x=>x<0n?-x:x;
 function gcd(a,b){a=abs(a);b=abs(b);while(b)[a,b]=[b,a%b];return a;}
 const tp=(v,w)=>v.flatMap(x=>w.map(y=>x*y));
 const TP=(A,B)=>A.flatMap(a=>B.map(b=>tp(a,b)));
 const letter=(name,band)=>({L:[1n,0n],M:[0n,1n],H:[7n,2n],K:[2n,7n*(band?b:1n)]})[name];
 const plain=(name,s)=>s?tp(letter(name[1],0),letter(name[0],1)):tp(letter(name[0],0),letter(name[1],1));
 function inTarget(A,x){
  const u=Array(A.length).fill(0n);
  for(let i=A.length-1;i>=0;i--){
   let y=x[i];for(let j=i+1;j<A.length;j++)y-=A[i][j]*u[j];
   need(y%A[i][i]===0n,"raw coordinate division");u[i]=y/A[i][i];
  }
  return u;
 }
 const assigned=[...mask].flatMap((mark,i)=>mark==="."?[]:[i]);
 need(mask.length===512&&assigned.length===128,"fixed original block mask");
 const sheets=[1,3], row=63n, ram=[0n,0n], captures=[], projected=[];
 let retained=0;
 for(const i of assigned) {
  const ws=[W[i&7],W[i>>3&7],W[i>>6]], k=[...ws.join("")].filter(c=>c==="L"||c==="M").length;
  if(k<5)continue;retained++;
  const raw=sheets.map(s=>{
   const B=ws.reduce((a,_,j)=>TP(a,P[s>>j&1]),[[1n]]);
   const v=ws.reduce((a,w,j)=>tp(a,plain(w,s>>j&1)),[q**BigInt(k)]);
   const c=inTarget(B,v.map(x=>x*q**6n)); // the actual full raw target contains q^6 of its carrier
   const m=q**6n/c.reduce(gcd,q**6n); // least integer making the original occurrence admissible
   need(c.every(z=>(z*m)%(q**6n)===0n),"pure occurrence does not lie in the same full raw target");
   return {read:v[Number(row)],m};
  });
  for(let j=0;j<2;j++)ram[j]=gcd(ram[j],raw[j].m*raw[j].read);
  if(raw.every(({read})=>read===0n))continue;
  const pair=i===436?[-1n,0n]:i===439?[1n,1n]:null;
  need(pair&&k===5&&raw.every(({m})=>m===1n),"unexpected surviving original occurrence");
  const a=raw.map(({read},j)=>read*pair[j]/q**5n);
  captures.push({i,ws,read:raw.map(({read})=>String(read/q**5n)),pair:pair.map(String)});
  projected.push(a);
 }
 need(retained===14&&captures.length===2&&ram.every(a=>a===q**5n),"literal filtered raw target is not q^5 Z^2");
 const [[a,b0],[c,d]]=projected, index=abs(a*d-b0*c);
 need(gcd(gcd(a,b0),gcd(c,d))===1n&&index===62174n,"relative Smith claim");
 let p=4441n;for(let j=2n;j*j<=p;j++)need(p%j!==0n,"last asserted factor is not prime");
 need(index===2n*7n*p,"bad exact index factorization");
 return {retained,captures,projectedRaw:ram.map(String),relativeSmith:["1",String(index)]};
}
console.log(JSON.stringify(auditCommonScoreReading(),null,2));
