#!/usr/bin/env python3
"""One exact, bounded AC page-stream encoding pass; no decoded bytes change.

Preserves all original nonpage object bytes and every object identity. Only
smaller verified Zopfli page encodings and their direct Length tokens are
adopted. The xref is recalculated from literal offsets, preserving all object
stream entries. The exact predecessor is a private post-structural AC pair.
"""
import argparse,concurrent.futures,ctypes as C,ctypes.util,hashlib,json,pathlib,re,runpy,subprocess,tempfile,zlib
import fitz
sha=lambda x:hashlib.sha256(x).hexdigest()
PINS=('61bbe6e511e9132a076016dac0be8583fd1c647a1fc3ea36a969fa7cf40bcb96','a717f70e5b7449733274b0b67d439393cbfa51c9cfda14b667ef91f5589b2233','a17ec460a5f4a13318b2cd93103990c949a598874c22a10b8d87bf09e7b131fa')
CAP=12575000
class Opt(C.Structure):
 _fields_=[(x,C.c_int) for x in ('verbose','verbose_more','numiterations','blocksplitting','blocksplittinglast','blocksplittingmax')]
def integers(s):
 assert re.fullmatch(r'\[[\s0-9]+\]',s);return [int(x) for x in re.findall(r'\d+',s)]
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ('repo','source','output'):p.add_argument('--'+k,type=pathlib.Path,required=True)
 a=p.parse_args();d0=a.source.resolve();path=a.repo.resolve()/'manuscript/print/compact-rebuild-pdf-structural-extra.py'; p0,m0,t0=((d0/n).read_bytes() for n in ('manuscript.pdf','sources.json','manuscript.tex'));assert tuple(map(sha,(p0,m0,t0)))==PINS
 assert not a.output.exists() and not a.output.is_symlink() and sha(path.read_bytes())=='0855d2cdc9f3ecf317975c0ee6fbd64fc84ecd4e8eeb693aef12ab1c58fc6965'
 dep=runpy.run_path(str(path));dep['dependencies']();m=json.loads(m0); assert m['navigation_baseline']=='91096d5285384c68cbfc1f42e9fd3db9b35a58bd' and len(m['inputs'])==622
 old=m['pdf_compaction']['structural_object_streams_search'];assert old['output_pdf_sha256']==PINS[0] and old['output_bytes']==len(p0) and old['config']['xref_predictor']==15
 d=fitz.open(stream=p0,filetype='pdf'); assert not d.is_repaired and not d.is_encrypted and len(d)==2257
 xoff=int(re.search(rb'startxref\s+(\d+)\s+%%EOF\s*$',p0)[1]); xid=int(re.match(rb'(\d+) 0 obj',p0[xoff:])[1]);assert xid==d.xref_length()-1
 keys=set(d.xref_get_keys(xid)); assert keys=={'Type','Info','Root','ID','Size','W','Index','DecodeParms','Length','Filter'} and set(d.xref_get_keys(-1))==keys
 assert all(d.xref_get_key(xid,k)==d.xref_get_key(-1,k) for k in keys)
 assert d.xref_get_key(xid,'Type')==('name','/XRef') and d.xref_get_key(xid,'Filter')==('name','/FlateDecode')
 assert re.sub(r'\s+','',d.xref_get_key(xid,'DecodeParms')[1])=='<</Predictor15/Columns5>>' and integers(d.xref_get_key(xid,'W')[1])==[1,3,1]
 n=xid+1;assert integers(d.xref_get_key(xid,'Index')[1])==[0,n];xr=d.xref_stream(xid);assert len(xr)==5*n
 entries=[(xr[k],int.from_bytes(xr[k+1:k+4],'big'),xr[k+4]) for k in range(0,len(xr),5)];assert entries[xid]==(1,xoff,0) and all(t in (0,1,2) for t,_,_ in entries)
 direct=sorted((off,i) for i,(t,off,gen) in enumerate(entries) if t==1);assert all(entries[i][2]==0 for _,i in direct) and direct[-1]==(xoff,xid)
 pageids=[(page.number,tuple(page.get_contents())) for page in d];assert all(len(ids)==1 for _,ids in pageids); ids={ids[0] for _,ids in pageids};assert len(ids)==2257 and ids <= {i for _,i in direct[:-1]}
 chunk={i:p0[off:end] for (off,i),(end,_) in zip(direct,direct[1:])}; assert len(chunk)==len(direct)-1
 tasks=[]
 for i in sorted(ids):
  b=chunk[i]; x=b.index(b'\nstream\n')+len(b'\nstream\n'); h=b[:x]; match=re.fullmatch(rb'\d+ 0 obj\s*<</Length (\d+)/Filter/FlateDecode>>\s*stream\n',h); assert match
  assert d.xref_get_key(i,'DecodeParms')==('null','null') and d.xref_get_key(i,'Length')[0]=='int'
  k=int(match[1]);assert k==int(d.xref_get_key(i,'Length')[1]);raw=b[x:x+k]; suffix=b[x+k:]; assert re.fullmatch(rb'\s*endstream\s*endobj\s*',suffix)
  assert raw==d.xref_stream_raw(i); decoded=d.xref_stream(i);assert zlib.decompress(raw)==decoded
  tasks.append((i,h,match.span(1),raw,suffix,decoded))
 lib=C.CDLL(str(dep['ZOPFLI']));lib.ZopfliInitOptions.argtypes=[C.POINTER(Opt)];lib.ZopfliInitOptions.restype=None;lib.ZopfliCompress.argtypes=[C.POINTER(Opt),C.c_int,C.c_char_p,C.c_size_t,C.POINTER(C.c_void_p),C.POINTER(C.c_size_t)];lib.ZopfliCompress.restype=None
 cf=C.CDLL(None).free;cf.argtypes=[C.c_void_p];cf.restype=None
 def pack(buf,it):
  p=C.c_void_p();size=C.c_size_t();opts=Opt();lib.ZopfliInitOptions(C.byref(opts));opts.numiterations=it
  lib.ZopfliCompress(C.byref(opts),1,buf,len(buf),C.byref(p),C.byref(size))
  try:assert p.value and size.value; got=C.string_at(p,size.value)
  finally:cf(p)
  assert zlib.decompress(got)==buf;return got
 def optimize(row):
  i,h,(a,b),raw,suffix,decoded=row; out=pack(decoded,50)
  if len(out)>=len(raw):return i,None,0
  nextchunk=h[:a]+str(len(out)).encode()+h[b:]+out+suffix
  return i,nextchunk,len(chunk[i])-len(nextchunk)
 changes={};saving=0
 # Put each real page compression in the work queue once. The result order is deterministic.
 with concurrent.futures.ThreadPoolExecutor(8) as pool:
  for i,b,s in pool.map(optimize,tasks):
   if b is not None:assert s>0;changes[i]=b;saving+=s
  print('verified changed page streams',len(changes),'exact direct bytes saved',saving,flush=True)
 out=bytearray(p0[:direct[0][0]]); tx=entries.copy()
 for _,i in direct[:-1]:
  tx[i]=(1,len(out),0);out.extend(changes.get(i,chunk[i]))
 nextx=len(out);tx[xid]=(1,nextx,0); assert nextx<1<<24
 rows=b''.join(bytes((t,))+off.to_bytes(3,'big')+bytes((gen,)) for t,off,gen in tx)
 xc=pack(dep['adaptive_rows'](rows,5),18)
 oldxref=p0[xoff:]; header=oldxref[:oldxref.index(b'\nstream\n')+len(b'\nstream\n')]; h=re.search(rb'/Length (\d+)/Filter/FlateDecode',header);assert h and int(h[1])==len(d.xref_stream_raw(xid));a1,b1=h.span(1)
 out.extend(header[:a1]+str(len(xc)).encode()+header[b1:]+xc+b'\nendstream\nendobj\n\nstartxref\n'+str(nextx).encode()+b'\n%%EOF\n');out=bytes(out)
 assert len(out)<len(p0); r=fitz.open(stream=out,filetype='pdf');assert not r.is_repaired and not r.is_encrypted and r.page_count==d.page_count and r.xref_stream(xid)==rows
 assert r.metadata==d.metadata and r.get_toc(simple=False)==d.get_toc(simple=False) and r.resolve_names()==d.resolve_names()
 assert d.xref_get_key(-1,'ID')==r.xref_get_key(-1,'ID')
 for i in range(1,xid):
  if i not in changes:
   assert d.xref_object(i,compressed=True)==r.xref_object(i,compressed=True),i
   if d.xref_is_stream(i):assert d.xref_stream_raw(i)==r.xref_stream_raw(i),i
  else:
   assert d.xref_stream(i)==r.xref_stream(i) and set(d.xref_get_keys(i))==set(r.xref_get_keys(i)),i
   for key in set(d.xref_get_keys(i))-{'Length'}:assert d.xref_get_key(i,key)==r.xref_get_key(i,key),i
 for j,(aa,bb) in enumerate(zip(d,r,strict=True)):
  assert aa.read_contents()==bb.read_contents() and aa.rect==bb.rect and aa.get_links()==bb.get_links() and aa.get_fonts(full=True)==bb.get_fonts(full=True),j
  if j%53==0 or j>=len(d)-12:assert aa.get_pixmap().samples==bb.get_pixmap().samples,j
 with tempfile.TemporaryDirectory() as w:
  w=pathlib.Path(w);(w/'old.pdf').write_bytes(p0);(w/'new.pdf').write_bytes(out)
  for cmd in (['pdftotext','-layout'],['pdfinfo','-dests']):
   args=['-'] if cmd[0]=='pdftotext' else []
   b0,b1=(subprocess.check_output([*cmd,str(w/(x+'.pdf')),*args]) for x in ('old','new'));assert b0==b1,cmd
 sz=len(out);print('full independent lossless reader PASS',sz,'bytes; fits cap:',sz<=CAP,'sha256',sha(out),flush=True)
 m['outputs']['manuscript.pdf']=sha(out);m['pdf_compaction']['ac_exact_page_flate']={'format':1,'input_bytes':len(p0),'input_pdf_sha256':PINS[0],'input_manifest_sha256':PINS[1],'output_bytes':sz,'output_pdf_sha256':sha(out),'transport_limit':CAP,'changed_page_streams':len(changes),'direct_bytes_saved':saving,'page_zopfli_iterations':50,'xref_zopfli_iterations':18,'xref_predictor':15,'script':'manuscript/print/compact-ap28ac-97-page-streams-exact.py','script_sha256':sha(pathlib.Path(__file__).read_bytes()),'all_decoded_streams_equal':True,'all_nonpage_object_definitions_and_encoded_streams_exact_except_xref':True,'verification':'All pages, boxes, fonts, literal ordered actions, destinations, metadata, bookmarks, complete Poppler outputs and sampled rendered pixels exact.'}
 a.output.mkdir(exist_ok=False);mm=(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
 for n,b in [('manuscript.pdf',out),('manuscript.tex',t0),('sources.json',mm)]: (a.output/n).write_bytes(b)
 print(sz,sha(out),sha(mm),flush=True)
if __name__=='__main__':main()
