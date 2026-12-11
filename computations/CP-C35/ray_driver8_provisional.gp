\\ C35 preliminary ray data, explicitly GRH-dependent until certified.
default(parisizemax,2000000000);
P=x^8-714*x^6+76041*x^4-146056554*x^2+660695616;
print("VERSION=",version());
print("FIELD=",P," DISC=",nfdisc(P));
bnf=bnfinit(P,1);
print("PROVISIONAL_CLASS8=",bnf.cyc," SIGNATURE=",bnf.sign);
modulus=[32*3*5*7*17*43,vector(bnf.r1,i,1)];
bnr=bnrinit(bnf,modulus,1,8);
print("PROVISIONAL_RAY8=",bnr.cyc," ORDER=",bnr.no);
for(i=1,6,p=[2,3,5,7,17,43][i];pp=idealprimedec(bnf,p);print("PRIME ",p," EF ",vector(#pp,j,[pp[j].e,pp[j].f])));
writebin("c35_bnf8",bnf);
writebin("c35_bnr8",bnr);
write("c35_result.txt","GRH-DEPENDENT UNTIL CERTIFIED\nFIELD=",P,"\nDISC=",bnf.disc,"\nCLASS=",bnf.cyc,"\nRAY=",bnr.cyc,"\nORDER=",bnr.no);
quit;
