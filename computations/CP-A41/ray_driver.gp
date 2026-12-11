\\ A41 continuation: unexecuted PARI/GP 2.17+ first ray-class stage.
\\ This does not evaluate the scalar pairing or construct the required local decomposition maps.
P8 = polresultant(y^4 - 119*215^3, (x-y)^2 - 430*y*(215^2+y^2), y);
P16 = polresultant(y^2-1290, subst(P8,x,x-y), y);
if(poldegree(P16)!=16 || !polisirreducible(P16), error("degree/irreducibility"));
P = polredabs(P16);
print("original polynomial: ",P16);
print("reduced polynomial: ",P);
bnf = bnfinit(P,1);
if(!bnfcertify(bnf), error("class group not certified"));
modulus = [32*3*5*7*17*43, vector(bnf.r1,i,1)];
bnr = bnrinit(bnf,modulus,1,8);
print("exponent-8 narrow ray class quotient: ",bnr.cyc);
\\ Optional expensive continuation: construct relative class-field equations.
\\ equations = bnrclassfield(bnr);
\\ Must next match actual embeddings and local Artin maps in the scalar cochain problem.
