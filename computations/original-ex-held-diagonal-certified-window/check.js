"use strict";
const ok=(o,m)=>{if(!o)throw Error(m);};
const dot=(r,s)=>r.reduce((n,x,i)=>n+x*s[i],0);
const gram=(M,a)=>M.map((r,i)=>M.map((s,j)=>dot(r,s)+a*Number(i===j)));
const de2=M=>M[0][0]*M[1][1]-M[0][1]*M[1][0];
const de3=M=>M[0][0]*de2([[M[1][1],M[1][2]],[M[2][1],M[2][2]]])-M[0][1]*de2([[M[1][0],M[1][2]],[M[2][0],M[2][2]]])+M[0][2]*de2([[M[1][0],M[1][1]],[M[2][0],M[2][1]]]);
const A=[[1,-1,0,0],[1,0,-1,-1]];
const M=[[1,-1,0,0,0,0],[1,0,-1,-1,0,0],[1,0,0,0,1,1]];
ok(de2(gram(A,0))===5&&de2(gram(A,1))===11,"first block Gram");
ok(de3(gram(M,0))===12&&de3(gram(M,1))===39,"stacked Gram");
ok(de2(A.map(r=>[r[1],r[2]]))===1&&de3(M.map(r=>[r[1],r[2],r[4]]))===1,"unit bases");
ok(429n*2n**15n===14057472n&&14057472n<3n**15n,"conservative p=3 threshold");
ok(120n**2n===14400n&&14400n<3n**9n,"ordered p=3 threshold");
ok(8*81*3===1944&&8*81*15/2===4860,"eighth of lower J mass");
const omegaD=2048n; // exact illustrative allowed omega/r
const r=27n*omegaD, om=27n, s0=21n,s=22n,v0=24n;
let endpoints=0;
for(const th of [-1n,0n,1n]){
  const a=x=>-3n*r/2n+x-th,b=x=>3n*r/2n+x+th; // units omega/27, origin a0
  const f=4n*r+s/16n+th; // illustrative terminal offset only for gap, not physical value
  ok(a(s)-a(s0)===1n&&b(om)-b(s)===5n,"frozen observer stripes");
  ok(a(s0)<a(s)&&a(s)<a(v0)&&a(v0)<b(s)&&b(s)<b(om)&&b(om)<f,"literal earlier order");
  ok(a(s)<-r/8n&&b(s)>r/8n,"central witness inside actual whole zero");
  endpoints++;
}
let br=0, caps=0, tails=0;
for(let d=0;d<=12;d++)for(let m=0;m<=7;m++)for(let e=0;e<=7;e++)
for(let d0=0;d0<=12;d0++)for(let n=0;n<=7;n++)for(let f=0;f<=7;f++){
  // Synthetic one-sided missing/excess variations of the two cap lengths.
  const a=Math.max(0,d-m)+e, b=Math.max(0,d0-n)+f;
  const est=a-b,trueD=d-d0;
  ok(est-e-n<=trueD&&trueD<=est+m+f,"one error of each type, either direction");
  br++;
}
for(let a=0;a<=9;a++)for(let b=0;b<=9;b++)for(let c=0;c<=a;c++)for(let d=0;d<=b;d++){
  const small=[c,d],big=[a,b]; // type of cyclic primary subobject/quotient
  const ch=(es,k,h)=>es.reduce((s,j)=>s+Math.min(h,Math.max(0,j-k)),0);
  for(let k=1;k<=8;k++)for(let h=1;h<=k;h++){
    ok(ch(small,k,h)<=ch(big,k,h),"missing layer contraction");
    ok(ch(small,k-h,h)<=ch(big,k-h,h),"excess layer contraction");
    caps++;tails+=2;
  }
}
console.log(JSON.stringify({matrixDeterminants:4,unitChecks:2,thresholdChecks:3,endpoints,oneSidedBrackets:br,adaptiveCapCases:caps,adaptiveLayerChecks:tails,
  scope:"exact scalar, aperture and synthetic error controls only; no native finite weight observed"},null,2));
