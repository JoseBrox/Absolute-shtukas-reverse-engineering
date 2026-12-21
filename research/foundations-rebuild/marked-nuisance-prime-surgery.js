"use strict";
// Exact arithmetic control for changing the paid native (y,z) column basis.
// Standalone: node marked-nuisance-prime-surgery.js
// Re-extract native alpha,beta through the released full checker:
// node marked-nuisance-prime-surgery.js CUT46.js CHAIN45.js ROBUST42.js ASSIGN41.js native-directory
// Exact coefficients of the released word (3,42), recovered with CUT46's source-pinned support hook.
const pinned=[8654811938473821702571605901167350485596912635532954012573332493060205590539180240350982521162332197498266946169469648971122977941332252747293956363542338324555968223824890940478618460315472958324308758184716329671563332640630532675419250699308810495854931122136549048914105894860971933716182572628405530272603190717620663431136689091948100588747906684863141021740931176789n,-285608793969636116184862994738522566024698116972587482414919972270986784487792947931582423198356962517442809223592498416047058272063964340660700559996897164710346951386221401035794409190410607624702189020095638879161589977140807578288835273077190746363212727030506118614165494530412073812634024896737382498995905293681481893227510740034287319428680920600483653717450728828107n];
const need=(b,s)=>{if(!b)throw Error(s);};
const abs=x=>x<0n?-x:x;
const mod=(x,m)=>(x%m+m)%m;
function gcd(a,b){while(b)[a,b]=[b,a%b];return abs(a);}
function inv(a,n){
 if(n===1n)return 0n;let c=mod(a,n),d=n,x=1n,y=0n;
 while(d){const q=c/d;[c,d]=[d,c-q*d];[x,y]=[y,x-q*y];}
 need(c===1n,'nonunit Bezout modulus');return mod(x,n);
}
function val(x,p){
 if(!x)return Infinity;let n=0;while(x%p===0n){x/=p;n++;}return n;
}
function surgery(alpha,beta,M){
 need(alpha!==0n&&gcd(alpha,beta)===1n&&gcd(beta,M)===1n,'wrong native/good clock arithmetic');
 const u=inv(beta,abs(alpha)*M), v=(u*beta-1n)/alpha;
 need(u*beta-v*alpha===1n&&v%M===0n,'wrong integral change');
 return [u,v];
}
function extract(args){
 const fs=require('node:fs'), {createHash}=require('node:crypto'), [cut,...rest]=args;
 const s=fs.readFileSync(cut,'utf8');
 need(createHash('sha256').update(s).digest('hex')==='003dfc5a691448a9cb62f7bf65e59f77324bc58f3091a7086c8ec5fb7e656706','CUT46 source digest');
 const mark='hostileSeven:{word:[se.slot,se.idx],gcdTail:';
 need(s.split(mark).length===2,'CUT46 data hook');
 const out=[];
 new Function('require','process','console',s.replace(mark,
   'hostileSeven:{word:[se.slot,se.idx],support:se.supp.map(([i,x])=>[i,String(x)]),gcdTail:').slice(s.indexOf('\n')+1))
   (require,{argv:[null,null,...rest]},{log:x=>out.push(x)});
 need(out.length===1,'unexpected CUT46 output');
 const row=JSON.parse(out[0]).cut46.hostileSeven;
 need(String(row.word)==='3,42'&&row.support.map(x=>x[0]).join()==='156,162,301,302,303','wrong physical row');
 need(row.support.slice(0,3).every(x=>x[1]==='1')&&row.gcdTail==='7','unexpected primitive tail data');
 const A=BigInt(row.support[3][1]),B=BigInt(row.support[4][1]);
 need(A%7n===0n&&B%7n===0n&&mod(A/7n,343n)===9n&&mod(B/7n,343n)===145n,'wrong exact cut');
 return [A/7n,B/7n];
}
function local(alpha,beta){
 let cases=0,terminalCases=0,badProbes=0,transitionWitnesses=0,splitWitnesses=0;
 const summary=[];
 for(let D=0;D<=3;D++){
  const [u,v]=surgery(alpha,beta,7n**BigInt(D)),rv=val(v,7n);
  summary.push({D,uMod343:String(mod(u,343n)),vMod343:String(mod(v,343n)),v7:rv,determinant:String(u*beta-v*alpha)});
  for(let h=1;h<=3;h++){
   const Q=7**h, QQ=BigInt(Q), U=Number(mod(u,QQ)),V=Number(mod(v,QQ)),A=Number(mod(alpha,QQ)),B=Number(mod(beta,QQ));
   const Y=(H,W)=>(B*H-V*W+Q*Q)%Q,Z=(H,W)=>(U*W-A*H+Q*Q)%Q;
   const H0=(y,z)=>(U*y+V*z)%Q;
   for(let H=0;H<Q;H++)for(let W=0;W<Q;W++){
    const y=Y(H,W),z=Z(H,W);
    const old=(7*y)%Q===0&&(7*z)%Q===0,new0=(7*H)%Q===0&&(7*W)%Q===0;
    need(old===new0&&H0(y,z)===H,'terminal determinant-one fibres');
   }
   terminalCases++;
   for(let k=0;k<=h;k++)for(const d of [0,1,2,Infinity]){
     const K=7**k,delta=d===Infinity?0:2*(7**d), L=Math.max(0,k-d), L0=Math.max(0,k-d-1);
     let actualOld=0,actualNew=0,primOld=0,primNew=0, rawEq=true,primEq=true;
     for(let H=0;H<Q;H++)for(let W=0;W<Q;W++){
       const y=Y(H,W), z=Z(H,W);
       const rawOld=7*y%Q===0&&7*delta*W%K===0,rawNew=7*H%Q===0&&7*delta*W%K===0;
       const po=y===0&&delta*z%K===0,pn=H===0&&delta*W%K===0;
       actualOld+=+rawOld;actualNew+=+rawNew;primOld+=+po;primNew+=+pn;
       if(rawOld!==rawNew)rawEq=false;if(po!==pn)primEq=false;
     }
     need(rawEq===(rv>=h-1-L0)&&primEq===(rv>=h-L),'sharp shared-clock bound');
     need(actualOld===actualNew&&primOld===primNew&&actualNew===primNew*7**(1+Number(k>d)),'same prefix normalized defect');
     if(!primEq){
       const y=0,z=7**L;
       need(z<Q&&delta*z%K===0&&H0(y,z)!==0,'actual labelled primitive separator');
       badProbes++;
     }
     if(rv<h){
       // Actual old primitive split witness on same two tags: y=(0,0), z=(1-delta,1).
       const z0=(1-delta+Q*Q)%Q,z1=1;
       need((z0+(delta-1)*z1)%Q===0&&H0(0,z1)!==0,'actual labelled split free probe');
       splitWitnesses++;
     }
     if(h>D&&k===h&&d<=D){
       need(rawEq&&primEq,'full cut-clock exact transport beyond D');transitionWitnesses++;
     }
     cases++;
   }
  }
 }
 return {cases,terminalCases,badProbes,transitionWitnesses,splitWitnesses,summary};
}
function nuisance(alpha,beta){
 const primes=[2n,3n,5n,7n,11n,29n,61n,2903n,6269n],rows=[];
 for(const p of primes) {
  const b=val(beta,p);
  for(let h=1;h<=5;h++){
   const d=val(7n,p),old=Math.min(h,d+b)-Math.min(h,d),next=Math.min(h,d)-Math.min(h,d);
   need(next===0&&old>=0,'wrong combined active factor clipping');
  }
  if(b>0){
   const [u,v]=surgery(alpha,beta,1n);
   need(v%p!==0n&&p!==7n&&u*beta-v*alpha===1n,'old uncut named (0,1) at nuisance layer');
   rows.push([String(p),b,String(mod(v,p))]);
  }
 }
 return rows;
}
function pack(A,B){
 need(mod(A,343n)===9n&&mod(B,343n)===145n&&abs(B)>1n,'pinned residue class');
 return {alpha:String(A),beta:String(B),nuisanceListed:nuisance(A,B),local:local(A,B)};
}
function main(args){
 let reextracted=false;
 if(args.length){
  need(args.length===5,'use all five native replay paths');
  const actual=extract(args);
  need(actual.every((x,i)=>x===pinned[i]),'exact pinned full coefficients differ');reextracted=true;
 }
 for(const p of [2903n,6269n]){
  for(let i=2n;i*i<=p;i++)need(p%i!==0n,'listed nuisance not prime');
  need(val(pinned[1],p)===1,'wrong actual nuisance exponent');
 }
 const {alpha,beta,...r}=pack(...pinned), [u,v]=surgery(...pinned,2n**5n*7n**3n);
 need(v%(2n**5n*7n**3n)===0n&&u*pinned[1]-v*pinned[0]===1n,'combined labelled moduli');
 const slim={sizes:[alpha.length,beta.startsWith('-')?beta.length-1:beta.length],...r,reextracted};
 // Residue-consistent synthetic controls, not reconstructions of the physical beta.
 return {native:slim,controls:[pack(9n,145n),pack(9n,488n)]};
}
if(typeof require!=='undefined'&&require.main===module)process.stdout.write(JSON.stringify(main(process.argv.slice(2)),null,2)+'\n');
