// Run with Node. Exact rational checks for uniform constants, not a sampled integration.
function Q(a,b=1){return [BigInt(a),BigInt(b)];}
const mul=([a,b],[c,d])=>[a*c,b*d], add=([a,b],[c,d])=>[a*d+b*c,b*d],
      sub=([a,b],[c,d])=>[a*d-b*c,b*d], div=([a,b],[c,d])=>[a*d,b*c],
      pow=([a,b],n)=>[a**BigInt(n),b**BigInt(n)];
const gt=([a,b],[c,d])=>a*d>b*c;
let n=0;
function ck(x,label){n++; if(!x)throw Error(label);}
const one=Q(1);
ck(gt(Q(7,44),pow(Q(39,100),2)),"phi(0) lower from pi<22/7");
ck(!gt(Q(4,25),pow(Q(2,5),2)),"phi(0) upper from pi>25/8");
let exp1=one,trm=one;
for(let i=1;i<=4;i++){trm=div(trm,Q(i));exp1=add(exp1,trm);}
const tail1=mul(div(trm,Q(5)),Q(6,5));
ck(gt(Q(11,4),add(exp1,tail1)),"Euler e upper");
ck(gt(Q(2),pow(Q(7,5),2)),"sqrt2 lower");
const kL=[Q(2,3),Q(39,100),Q(4,11),Q(7,5)].reduce(mul);
ck(gt(kL,Q(13,100)),"Mills k lower");
const lowerCut=sub(one,mul(Q(4,3),add(Q(1,2),mul(Q(2,5),Q(1,4)))));
ck(!gt(Q(1,5),lowerCut),"mixed first tails");
const lowerSecond=sub(Q(1,2),mul(Q(4,5),Q(1,4)));
ck(!gt(Q(3,10),lowerSecond),"mixed second tails");
const atMostRetained=Q(1,2000);
ck(gt(sub(one,atMostRetained),Q(999,1000)),"residual mass");
ck(gt(sub(lowerCut,atMostRetained),Q(199,1000)),"p tails");
ck(gt(sub(lowerSecond,atMostRetained),Q(299,1000)),"q tails");
const qQlower=[Q(2),Q(7,20),Q(39,100),sub(one,mul(pow(Q(7,20),2),Q(1,2)))].reduce(mul);
ck(gt(qQlower,Q(1,4)),"positive quarter column");
const z=div(add(Q(13,4),mul(Q(636,1000),Q(7,20))),Q(772,1000));
ck(gt(z,Q(449,100)),"normal argument");
ck(gt(mul(pow(Q(449,100),2),Q(1,2)),Q(10)),"normal exponent");
let exp2=one;trm=one;
for(let i=1;i<=6;i++){trm=mul(trm,Q(2,i));exp2=add(exp2,trm);}
ck(gt(exp2,Q(73,10))&&gt(pow(Q(73,10),5),Q(20000)),"Euler e^10 lower");
const H=[Q(4),Q(2,5),Q(100,449),Q(1,20000)].reduce(mul);
ck(!gt(H,Q(8,449000)) && !gt(Q(8,449000),H) && gt(H,Q(1,100000)),"uniform h bound");
const lhs=[Q(13,100),Q(1,500),Q(999,1000),Q(199,1000),Q(299,1000)].reduce(mul);
const rhs=mul(Q(4,5),H);
ck(gt(sub(lhs,rhs),Q(1,1000000)),"final strict margin");
console.log({exactRationalChecks:n});