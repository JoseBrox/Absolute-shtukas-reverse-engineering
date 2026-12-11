\\ C35: bounded calibration only; no local Artin evaluation claimed.
default(parisizemax, 2000000000);
P8=polresultant(y^4-119*215^3,(x-y)^2-430*y*(215^2+y^2),y);
P16=polresultant(y^2-1290,subst(P8,x,x-y),y);
if(poldegree(P16)!=16 || !polisirreducible(P16),error("field polynomial"));
print("VERSION=",version());
P=polredabs(P16);
print("P=",P);
print("DISCR=",nfdisc(P));
bnf=bnfinit(P,1);
print("CLASS=",bnf.cyc);
if(!bnfcertify(bnf),error("certification failed"));
print("CERTIFIED=1");
modulus=[32*3*5*7*17*43,vector(bnf.r1,i,1)];
bnr=bnrinit(bnf,modulus,1,8);
print("RAY8=",bnr.cyc);
quit;
