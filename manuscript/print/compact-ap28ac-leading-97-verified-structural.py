#!/usr/bin/env python3
"""One fixed exact-input lossless order-only measurement on AC .97 fourth.

Two established exact orderings and predictor 15; no page content, direct
object, names, clipping, or mathematical text can be changed by this step.
A result larger than the transport limit remains private.
"""
import argparse,hashlib,json,pathlib,runpy
sha=lambda x:hashlib.sha256(x).hexdigest()
need=lambda k,msg: None if k else (_ for _ in ()).throw(RuntimeError(msg))
PINS=('e0f3514ab23b611b979eb7745017fb0f128a61a999cf566cd2c00cba1f8d8f85','a6a4968545a85d794f210e74a34f20576b6450952a0ebfb5d1067873a282fc6d','a17ec460a5f4a13318b2cd93103990c949a598874c22a10b8d87bf09e7b131fa')

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ('repo','fourth','out'): p.add_argument('--'+k,type=pathlib.Path,required=True)
 a=p.parse_args(); paths=a.repo.resolve()/'manuscript/print'; core=(paths/'compact-rebuild-pdf-structural.py').read_bytes(); extra=paths/'compact-rebuild-pdf-structural-extra.py'
 need(sha(core)=='9e6ce685c9db87f197d0f327d30a41ffff0ef3de8cedd0464cc7f3d3318f46db','Unexpected structural core')
 need(sha(extra.read_bytes())=='0855d2cdc9f3ecf317975c0ee6fbd64fc84ecd4e8eeb693aef12ab1c58fc6965','Unexpected structural supplement')
 pdf,man,t=((a.fourth/n).read_bytes() for n in ('manuscript.pdf','sources.json','manuscript.tex'))
 need(tuple(map(sha,(pdf,man,t)))==PINS,'Only exact 0.97 fourth-pass AC input permitted')
 helper=runpy.run_path(str(extra))['run_core']; gl=helper.__globals__;gl['dependencies']()
 m,v2=gl['parse_manifest'](man,pdf,{'manuscript.tex':t},PINS[1],PINS[0]);need(m['navigation_baseline']=='91096d5285384c68cbfc1f42e9fd3db9b35a58bd' and len(m['inputs'])==622 and v2['verification']['page_count']==2257,'edition mismatch')
 native=gl['select']; scores=[]
 def choose(data,orders,objs,qr,build,z,rounds):
  keys={n:qr(obj) for n,obj in objs.items()}
  def typ(obj):
   if b'/Subtype/Link' in obj: return (0,b'/S/URI' in obj)
   if obj.startswith(b'['): return (1, b' R' in obj)
   if b'/Type/Page/' in obj or b'/Type/Pages/' in obj: return (2,)
   if b'/Font' in obj[:24]: return (3,)
   return (4,)
  variants={'type-keys1-id':sorted(objs,key=lambda n:(typ(objs[n]),keys[n][:1],n)), 'keys2-id':sorted(objs,key=lambda n:(keys[n][:2],n))}
  outer=None;codec=gl['zopfli_encoder'](z,(6,18))
  for name,ordering in variants.items():
   blob,p,x=build(ordering,compression=codec,pred=15);scores.append((len(blob),name,15))
   if outer is None or len(blob)<len(outer[1]):outer=((name,15,'min(libdeflate12,zopfli6,zopfli18)'),blob,p,x)
  return (outer[0],outer[1]),{'objstm_payload_bytes':outer[2],'xref_payload_bytes':outer[3]}
 gl['select']=choose
 try: b,info,verification=helper(core,pdf,v2,(6,18))
 finally:gl['select']=native
 need(len(b)<len(pdf),'no measured gain; preserve exact fourth'); print(json.dumps({'measurements':scores,'pdf_sha256':sha(b),'bytes':len(b),'within_limit':len(b)<=12575000,'config':info},sort_keys=True),flush=True)
 m['outputs']['manuscript.pdf']=sha(b)
 m['pdf_compaction']['structural_object_streams_search']={'format':1,'input_bytes':len(pdf),'input_pdf_sha256':PINS[0],'input_manifest_sha256':PINS[1],'output_pdf_sha256':sha(b),'output_bytes':len(b),'config':info,'measurements':scores,'verification':verification,'script':'manuscript/print/compact-ap28ac-leading-97-verified-structural.py','script_sha256':sha(pathlib.Path(__file__).read_bytes()),'structural_core_sha256':sha(core),'structural_supplement_sha256':sha(extra.read_bytes())}
 a.out.mkdir(exist_ok=False)
 out=(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 for n,blob in [('manuscript.pdf',b),('manuscript.tex',t),('sources.json',out)]: (a.out/n).write_bytes(blob)
 print(len(b),sha(b),sha(out),flush=True)
if __name__=='__main__':main()
