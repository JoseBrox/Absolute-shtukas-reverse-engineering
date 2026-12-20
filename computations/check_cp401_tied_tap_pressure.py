"""Reconstruct six original CP401 stages and replay the matched-marginal witness."""
from hashlib import sha1
from pathlib import Path
from runpy import run_path

here = Path(__file__).resolve().parent
pins = {
    "check_upper_two_word_joint_record.py": "873ce4a745343b873b3dadd9e5a6d718f9db5a34",
    "check_multi_grade_selective_window.py": "4bb4399077ba7ce2fb785cee675fd13afeb17bc4",
    "check_active_descriptor_transport_atlas.py": "7101287e6943cf2f86b7bb314af30b3888cd6d57",
}
for f,digest in pins.items():
    raw=(here/f).read_bytes()
    assert sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()==digest,f
A=run_path(str(here/"check_multi_grade_selective_window.py"))
def matching(a,b,c,d):
    return frozenset((frozenset((a,b)),frozenset((c,d))))
M01,M02=matching(0,1,2,3),matching(0,2,1,3)
F=[(M01,(0,1),2,(-1,1)),(M01,(0,2),3,(-1,1)),(M01,(0,3),1,(1,-1)),
   (M01,(1,3),2,(1,1)),(M02,(0,2),1,(1,-1)),(M02,(2,3),1,(-1,1))]
expect={(0,1):"x0",(0,2):"xx",(1,0):"xx",(2,0):"00"}
assert [sum(d[0]==s for d in A["tags"]) for s in range(4)]==[6]*4
for d in A["tags"]:
    ps=[]
    for f in F:
        g,l=A["absolute"](d,*f)
        r=A["read"](g,l,A["right"],False)
        assert r==A["read"](g,l,A["top"],True)==A["expected"](d,*f,"upper")
        ps.append(r)
    zero=set().union(*(z for _,z,_ in ps))
    tied={x for _,_,x in ps if x is not None}
    alive=all(x for x,_,_ in ps) and not zero&tied
    if d[0] in (0,1):
        assert alive
    for (i,j),want in expect.items():
        if d[0]==i:
            assert "".join(
                "0" if (j,k) in zero or ((j,k) in tied and not alive) else
                "x" if (j,k) in tied else "f" for k in (0,1)
            )==want

def aggregate(high,low):
    view={0}
    taps=1
    for a,b in zip(high,low):
        taps*=len({(x%(2**a),x%(2**b)) for x in range(8)})
        keep=[x for x in range(8) if x%(2**a)==x%(2**b)==0]
        view={(old+x)%8 for old in view for x in keep}
    return view,taps
zero=(0,)*6
high=(0,1,2,1,1,1)
X,_=aggregate(zero,zero)
for low,size in [((0,2,1,1,1,1),8),((1,0,2,1,1,1),4)]:
    Y,taps=aggregate(high,low)
    image={((x+2*y)%4,2*x%8) for x in X for y in Y}
    assert taps==128
    assert {v[0] for v in image}==set(range(4))
    assert {v[1] for v in image}=={0,2,4,6}
    assert len(image)==size
print("Six original stages verified; same tap entropy and output marginals, joint sizes 8 and 4.")
