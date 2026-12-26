#!/usr/bin/env python3
"""AP28AB verified 1.5pt paragraph edition only: search structural ordering without modifying any body object.

Usage: compact-ap28ab-verified-structural-ordering.py --repo REPO --fourth DIR --ordinary-fifth DIR --out DIR
Both predecessor artifact pairs are exactly pinned. This is not a lossy formatter.
"""
import argparse,hashlib,json,pathlib,re,runpy,shutil
S=hashlib.sha256
sha=lambda x:S(x).hexdigest()
need=lambda k,msg: None if k else (_ for _ in ()).throw(RuntimeError(msg))
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ('repo','fourth','ordinary-fifth','out'): p.add_argument('--'+k,type=pathlib.Path,required=True)
 a=p.parse_args(); repo=a.repo.resolve(); scripts=repo/'manuscript/print'; core=(scripts/'compact-rebuild-pdf-structural.py').read_bytes(); extra=scripts/'compact-rebuild-pdf-structural-extra.py'
 need(sha(core)=='9e6ce685c9db87f197d0f327d30a41ffff0ef3de8cedd0464cc7f3d3318f46db','Unexpected structural core')
 need(sha(extra.read_bytes())=='0855d2cdc9f3ecf317975c0ee6fbd64fc84ecd4e8eeb693aef12ab1c58fc6965','Unexpected structural supplement')
 pdf=(a.fourth/'manuscript.pdf').read_bytes(); manifest=(a.fourth/'sources.json').read_bytes(); t=(a.fourth/'manuscript.tex').read_bytes()
 fourth=('b0f7aab7e7d7971565bf3de2c3ee8698fa4869104aa6ac780056b38a5d365eb6','65ef4bc4aa76c882edf80d3621436440ef9ca07f0f4ef7c3c98a7dfeda94d343')
 prior=('85efb060285c359b3415f68832e5e5b3987ac4df649100736494d3e154cc47d4','7a1cebf79444982beaf09b0ee7619188c80a50c584221dc251717c5e20ddf614')
 need((sha(pdf),sha(manifest))==fourth,'Unexpected fourth-pass pair')
 need(tuple(sha((a.ordinary_fifth/n).read_bytes()) for n in ('manuscript.pdf','sources.json'))==prior,'Unexpected opt18 control pair')
 need(sha(t)=='d7d87bb6e8c78f3c170df2d53cf5bc99dfcd9374c03a5bbe9508659de7d8b856','Unexpected TeX')
 m=json.loads(manifest); g=runpy.run_path(str(extra))['run_core']
 global0=g.__globals__; global0['dependencies']()
 key='structural_object_streams'; need(m['navigation_baseline']=='f44a0d757cd30b9b92acadb8079e4c01ddb887a7' and len(m['inputs'])==620, 'Unexpected edition')
 need(m['outputs']['manuscript.pdf']==fourth[0] and m['outputs']['manuscript.tex']==sha(t),'Fourth manifest mismatch')
 v2=m['pdf_compaction'][key]; native_select=global0['select']; order_receipts=[]
 def choose(data,orders,objs,qr,build,z,rounds):
  keys={n:qr(obj) for n,obj in objs.items()}
  # Stable grouping by actual dictionary signature, keeping locality by object ID.
  variants={'id':sorted(objs)}
  for k in range(1,10): variants[f'keys{k}-id']=sorted(objs,key=lambda n:(keys[n][:k],n))
  for span in (512,1024,2048,4096,8192):
   for k in (1,2,3,4):
    variants[f'keys{k}-local{span}']=sorted(objs,key=lambda n:(keys[n][:k],n//span,keys[n][k:],n))
  for n in ('raw','shape','keys','keyshape'): variants[n]=orders[n]
  # Separate field groups to exploit repeated GoTo/URI and tree node dictionaries,
  # while retaining the original literal encoded bytes and object identities.
  def typ(obj):
   if b'/Subtype/Link' in obj: return (0,b'/S/URI' in obj)
   if obj.startswith(b'['): return (1, b' R' in obj)
   if b'/Type/Page/' in obj or b'/Type/Pages/' in obj: return (2,)
   if b'/Font' in obj[:24]: return (3,)
   return (4,)
  for k in (1,2,3,5): variants[f'type-keys{k}-id']=sorted(objs,key=lambda n:(typ(objs[n]),keys[n][:k],n))
  for name in ('keys2-id','shape','keyshape','type-keys2-id'):
   for span in (256,512,1024):
    baseline=variants[name]; blocks=[baseline[i:i+span] for i in range(0,len(baseline),span)]
    variants[f'{name}-within{span}-id']=[n for block in blocks for n in sorted(block)]
  scores=[]
  for name,seq in variants.items():
   for pred in (12,15):
    blob,p,x=build(seq,pred=pred)
    scores.append((len(blob),name,pred)); del blob
  scores.sort(); order_receipts.extend(scores[:12]); best=None
  # Try the three best distinct byte-order and predictor pairs, plus the stock
  # winning order as a measured control, with the established lossless codecs.
  chosen=[(n,p) for _,n,p in scores[:3]]
  if ('keys2-id',15) not in chosen: chosen.append(('keys2-id',15))
  codec=global0['zopfli_encoder'](z,(6,18))
  for name,pred in chosen:
   blob,p,x=build(variants[name],compression=codec,pred=pred)
   order_receipts.append((len(blob),name,pred,'zopfli6,18'))
   if best is None or len(blob)<len(best[1]):best=((name,pred,'min(libdeflate12,zopfli6,zopfli18)'),blob,p,x)
  return (best[0],best[1]),{'objstm_payload_bytes':best[2],'xref_payload_bytes':best[3]}
 global0['select']=choose
 try: b,info,verified=g(core,pdf,v2,(6,18))
 finally: global0['select']=native_select
 print(json.dumps({'size':len(b),'sha256':sha(b),'config':info,'measurements':order_receipts},sort_keys=True),flush=True)
 need(len(b)<12581460,'No gain over exact opt18 control')
 need(len(b)<=12575000,'Smaller result remains above connector safe threshold')
 m['outputs']['manuscript.pdf']=sha(b)
 m['pdf_compaction']['structural_object_streams_search']={'format':1,'input_bytes':len(pdf),'input_pdf_sha256':fourth[0],'input_manifest_sha256':fourth[1],
    'control_pdf_sha256':prior[0],'control_manifest_sha256':prior[1],
    'output_pdf_sha256':sha(b),'output_bytes':len(b),'config':info,'verification':verified,
    'script':'manuscript/print/compact-ap28ab-verified-structural-ordering.py','script_sha256':sha(pathlib.Path(__file__).read_bytes()),
    'structural_core_sha256':sha(core),'structural_supplement_sha256':sha(extra.read_bytes())}
 a.out.mkdir(exist_ok=False); (a.out/'manuscript.pdf').write_bytes(b); (a.out/'manuscript.tex').write_bytes(t)
 out=(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode(); (a.out/'sources.json').write_bytes(out)
 print(len(b),sha(b),sha(out),flush=True)
if __name__=='__main__':main()
