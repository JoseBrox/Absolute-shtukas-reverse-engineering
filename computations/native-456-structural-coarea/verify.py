import subprocess,json,re,hashlib,sys
from sympy import Matrix, Rational
def verified_blob(repo, oid):
    data=subprocess.check_output(["git","-C",repo,"cat-file","blob",oid])
    assert hashlib.sha1(b"blob "+str(len(data)).encode()+b"\x00"+data).hexdigest()==oid
    return data.decode()
if len(sys.argv)!=2: raise SystemExit("usage: python3 verify.py <git-repository>")
repo=sys.argv[1]
v0=verified_blob(repo,"a37f8c294b3911d3dfbe135bf98561765d91c36b")
new=verified_blob(repo,"a43f1c492c2e3107969ae60aadbd8613e95dc95f")
subst=re.compile(r'pinned\(\w\+"([^"]+)","([a-f0-9]{40})"\)')
v0=subst.sub(lambda m:json.dumps(verified_blob(repo,m[2])),v0)
v0=v0[v0.index("\n")+1:v0.rindex("console.log(JSON.stringify")]
extra=new.split("const extra0=String.raw\x60",1)[1].split("const flat=(v)",1)[0]
extra+=r"""
const rawPI=table.P.I.map(p=>toSlot(p,3,"p","r"));
const specs=[z.E,z.E,z.eA,z.eJ];
const XB=nodes.map(j=>big(types[j.a].M[2])), PB=nodes.map(j=>big(types[j.a].M[3]));
console.log(JSON.stringify({PC:rawPI,Ps:P0,Ws:W0,C,C8,nodes:nodes.map(j=>({sign:j.a%2,blocks:specs[j.a>>1].map(x=>[x.kind,x.A??x.mask,x.d])})),XB,PB,wp:table.P.W,up:table.P.U},(_,v)=>typeof v==="bigint"?v.toString():v));
"""
d=json.loads(subprocess.check_output(["node","-","."],input=v0+extra,text=True))
def digest(arr):
    return hashlib.sha256("\n".join(",".join(str(k) for block in v for k in block) for v in arr).encode()).hexdigest()
assert digest(d["Ps"])=="990a62090f5c444205e11db78d6a9d6a7a0350f0471e98a6b988de8f56aa582f"
assert digest(d["Ws"])=="ce0485a7b15dcb503118122f66fe32b9fc2c0eccfe7fcda952a30c0cba039d9a"
def mat(x): return Matrix([list(map(int,r)) for r in x])
def stack(a): return mat([[x for block in v for x in block] for v in a])
def g0(s,n): return Matrix.eye(n)+(1 if s==0 else -Rational(1,5))*Matrix.ones(n) if n==4 else Matrix([[1]])
def proj(g,b): return b.T*(b*g*b.T).inv()*b*g if b.rows else Matrix.zeros(g.rows)
def prep(M,p,g):
    ys=M[:,p:p+g]; ii=[a for a in range(M.rows) if any(ys[a,:])]
    for a in ii: assert sum(bool(x) for x in ys[a,:])==sum(bool(x) for x in M[a,:])
    return (ys[ii,:] if ii else Matrix.zeros(0,g)),ii
C=mat(d["C"]); C8=mat(d["C8"])
L=C*Matrix.hstack(*C8.nullspace())
assert [r for r in range(40) if any(L[r,:])]==list(range(30,36))
assert L[30:36,:]==Matrix.eye(6)[[0,4,2,1,3,5],:]
PI=stack(d["PC"]); PP=stack(d["Ps"]); WP=mat(d["wp"]); UP=mat(d["up"])
PX=[mat(v) for v in d["XB"]]; P3=[mat(v) for v in d["PB"]]
six=[]; four=[]; hostile=[]; census=0; ow=0;op=0
held={
 (15,2):("U",[-4,1,1,1,1],[0,-1,-1,3,-1],Rational(3,2)),
 (4,0):("W",[-2,3,-2,-2,3],[0,1,0,0,-1],Rational(1,2))
}
for s,node in enumerate(d["nodes"]):
    width=P3[s].cols; k=P3[s].rows
    WI=WP[:,op:op+k]*P3[s]; UI=UP[:,op:op+k]*P3[s]
    PI0=PI[:,ow:ow+width]; pp=PP[:,ow:ow+width]
    j=0
    for b,(kind,tag,g) in enumerate(node["blocks"]):
        census+=1
        G=g0(node["sign"],g)
        Ix,ii=prep(PI0,j,g); Xi,_=prep(PX[s],j,g); Wi,_=prep(WI,j,g)
        I,X,W=proj(G,Ix),proj(G,Xi),proj(G,Wi)
        Id=Matrix.eye(g); V0=pp[:,j:j+g]
        if set(ii)&set(range(30,36)):
            assert s==13 and kind=="graph" and node["sign"]==1 and len(ii)==1
            assert Ix==Matrix([[0,0,0,1]]) and V0==Matrix.zeros(26,4)
            six.append((b,ii[0]))
        leak=(Id-I)*W*(Id-X)*W*I
        if leak!=Matrix.zeros(g):
            assert leak.rank()==1
            assert s==15 and kind=="graph" and node["sign"]==1 and len(ii)==1
            assert not (set(ii)&set(range(30,36)))
            assert V0*I.T==V0 and V0.rank()==1
            four.append((b,list(Ix)))
        if (s,b) in held:
            K,cp,hp,target=held[s,b]; assert node["sign"]==1
            c=Matrix([Rational(x-cp[0],5) for x in cp[1:]])
            h=Matrix([x-hp[0] for x in hp[1:]])
            assert all(x.q==1 for x in c)
            B=Wi if K=="W" else prep(UI,j,g)[0]
            Pc=proj(G,B); Ph=proj(G,prep(P3[s],j,g)[0])
            assert Pc*c==c and Ph*h==h and Pc*h==Matrix.zeros(g,1)
            assert (h.T*G*c)[0]==0 and (h.T*G*(Id-X)*c)[0]==target
            hostile.append((K,s,b,str(target)))
        j+=g
    assert j==width
    ow+=width;op+=k
assert census==480 and ow==912 and op==456
assert six==[(5,34),(7,33),(9,30),(11,31),(21,32),(23,35)]
assert four==[(4,[1,1,1,0]),(12,[1,1,1,0]),(15,[1,0,1,1]),(20,[1,0,1,1])]
assert hostile==[("W",4,0,"1/2"),("U",15,2,"3/2")]
print("480 blocks; six slot13 absent source graphs",six)
print("four exceptional slot15 charts with pure P_I incidence",four)
print("held source-orthogonal, target-dual nonzero controls",hostile)

