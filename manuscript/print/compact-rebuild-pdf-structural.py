#!/usr/bin/env python3
"""Lossless structural compaction for the exact shipped equation-first PDF shape.

Default is read-only. Repack only PDF Object Streams and Cross Reference structure.
Run with standard CPython (not -O), PyMuPDF, libdeflate and Poppler tools.
An output, if expressly requested, is created exclusively after all comparisons pass.
Do not use on encrypted/signed/incremental/nonconforming PDFs.
"""
import argparse, collections, ctypes as ct, ctypes.util as cu, fitz, hashlib
import pathlib, re, subprocess, zlib
if not __debug__:
 raise RuntimeError('Byte guards require Python without optimization')
ap=argparse.ArgumentParser(description=__doc__)
ins=ap.add_mutually_exclusive_group(required=True)
ins.add_argument('--source',type=pathlib.Path)
ins.add_argument('--git-file',help='exact commit:path, read only')
ap.add_argument('--repo',type=pathlib.Path,help='repository location required with --git-file; optional output guard')
ap.add_argument('--expected-sha',required=True)
ap.add_argument('--output',type=pathlib.Path,help='optional fresh approved private output outside --repo')
args=ap.parse_args()
sha=lambda b:hashlib.sha256(b).hexdigest()
if args.git_file:
 if args.repo is None or re.fullmatch(r'[0-9a-f]{40}:[^\n]+',args.git_file) is None:
  raise ValueError('Use --repo with a full commit and path')
 data=subprocess.check_output(['git','-C',str(args.repo),'show',args.git_file])
else:
 data=args.source.read_bytes()
if sha(data)!=args.expected_sha:
 raise ValueError('The source SHA-256 disagrees')
d=fitz.open(stream=data,filetype='pdf')
assert d.is_pdf and not d.is_repaired and not d.is_encrypted
if args.output is not None:
 target=args.output.resolve()
 assert not args.output.exists() and not args.output.is_symlink()
 assert args.repo is None or not target.is_relative_to(args.repo.resolve())
 assert args.source is None or target!=args.source.resolve()
rawlib=ct.CDLL(cu.find_library('deflate'))
alloc=rawlib.libdeflate_alloc_compressor; alloc.argtypes=[ct.c_int]; alloc.restype=ct.c_void_p
free=rawlib.libdeflate_free_compressor; free.argtypes=[ct.c_void_p]
bd=rawlib.libdeflate_zlib_compress_bound;bd.argtypes=[ct.c_void_p,ct.c_size_t];bd.restype=ct.c_size_t
cf=rawlib.libdeflate_zlib_compress;cf.argtypes=[ct.c_void_p,ct.c_char_p,ct.c_size_t,ct.c_void_p,ct.c_size_t];cf.restype=ct.c_size_t
ctx=alloc(12)
if not ctx:
 raise RuntimeError('libdeflate level-12 context allocation failed')
def z(s):
 buff=ct.create_string_buffer(bd(ctx,len(s)));n=cf(ctx,s,len(s),buff,len(buff))
 out=buff.raw[:n];assert zlib.decompress(out)==s
 return out
def key(obj,k):
 return d.xref_get_key(obj,k)[1]
def listints(s):
 assert re.fullmatch(r'\[[\s0-9]+\]',s),s
 return [int(x) for x in re.findall(r'\d+',s)]
ptr=int(re.search(rb'startxref\s+(\d+)\s+%%EOF\s*$',data)[1])
xref=int(re.match(rb'(\d+) 0 obj',data[ptr:])[1])
assert xref==d.xref_length()-1 and key(xref,'Type')=='/XRef' and key(xref,'Prev')=='null' and key(xref,'Encrypt')=='null'
required_xref={'Type','Info','Root','ID','Size','W','Index','Length','Filter'}
allowed_xref=required_xref | {'DecodeParms'}
xrefkeys=set(d.xref_get_keys(xref))
trailerkeys=set(d.xref_get_keys(-1))
assert required_xref <= xrefkeys <= allowed_xref,(xrefkeys-required_xref,required_xref-xrefkeys)
assert trailerkeys==xrefkeys,(trailerkeys,xrefkeys)
assert all(d.xref_get_key(-1,k)==d.xref_get_key(xref,k) for k in xrefkeys)
assert d.xref_get_key(xref,'Info')[0]==d.xref_get_key(xref,'Root')[0]=='xref'
assert d.xref_get_key(xref,'ID')[0]=='array' and re.fullmatch(r'\[\s*<[0-9a-fA-F]+>\s*<[0-9a-fA-F]+>\s*\]',key(xref,'ID'))
assert d.xref_get_key(xref,'Filter')==('name','/FlateDecode')
assert d.xref_get_key(xref,'DecodeParms')==('null','null')
assert d.xref_get_key(xref,'Length')[0]=='int'
assert len(d.xref_stream_raw(xref))==int(key(xref,'Length'))
# Treat any signature, official validation field, or associated/file trust
# marker as outside this narrow reproducible writer. Conservative false
# positives from ancillary dictionary strings also stop the release.
forbidden_names={'AcroForm','Sig','SigFlags','SigRef','DocTimeStamp','ByteRange',
                 'DSS','VRI','Perms','DocMDP','FieldMDP','UR','UR3',
                 'AF','AFRelationship','AssociatedFiles','EmbeddedFiles',
                 'EmbeddedFile','EF','Collection','Encrypt','EncryptMetadata',
                 'Legal','Requirements','Cert','Trust','XRefStm'}
def pdf_name(escaped):
 return re.sub(r'#([\da-fA-F]{2})',lambda m:chr(int(m[1],16)),escaped)
for i in range(1,xref):
 definition=d.xref_object(i,compressed=True)
 names=(pdf_name(m) for m in re.findall(r'/([^\s()<>\[\]{}/%]+)',definition))
 found=forbidden_names.intersection(names)
 assert not found,('signed/associated/trust object outside structural writer',i,sorted(found))
ws=listints(key(xref,'W'));assert ws==[1,4,1],ws
sz=int(key(xref,'Size')); assert listints(key(xref,'Index'))==[0,sz] and sz==d.xref_length()
rawxref=d.xref_stream(xref); w=sum(ws); assert len(rawxref)==sz*w
xs=[tuple(int.from_bytes(rawxref[i*w+a:i*w+b],'big') for a,b in [(0,1),(1,5),(5,6)]) for i in range(sz)]
assert xs[xref]==(1,ptr,0)
objs={}; order=[]; streams=[]
for i in range(1,sz):
 if key(i,'Type')!='/ObjStm': continue
 required_os={'Type','First','N','Length','Filter'}
 allowed_os=required_os | {'Extends','DecodeParms'}
 oskeys=set(d.xref_get_keys(i))
 assert required_os <= oskeys <= allowed_os,(i,oskeys-required_os,required_os-oskeys)
 assert d.xref_get_key(i,'Extends')==d.xref_get_key(i,'DecodeParms')==('null','null')
 assert d.xref_get_key(i,'Filter')==('name','/FlateDecode')
 assert all(d.xref_get_key(i,k)[0]=='int' for k in ('First','N','Length'))
 assert len(d.xref_stream_raw(i))==int(key(i,'Length'))
 streams.append(i)
 first,n=int(key(i,'First')),int(key(i,'N'))
 dec=d.xref_stream(i)
 assert 0<first<len(dec) and 1<=n<=256
 head=list(map(int,dec[:first].split()))
 assert len(head)==2*n
 pairs=list(zip(head[::2],head[1::2]))
 assert pairs[0][1]==0
 for j,(num,start) in enumerate(pairs):
  end=pairs[j+1][1] if j+1<n else len(dec)-first
  assert start<end and xs[num]==(2,i,j) and num not in objs
  b=dec[first+start:first+end]
  objs[num]=b
  order.append(num)
assert len(objs)==sum(t==2 for t,*_ in xs)
assert all(t in (0,1,2) for t,_,_ in xs)
print('Strict xref/trailer and ObjStm allowlists, direct lengths, source generation and no signature/association/trust markers passed',flush=True)
raw=[(p,i) for i,(t,p,g) in enumerate(xs) if t==1]
assert all(xs[i][2]==0 for _,i in raw)
raw.sort()
assert raw[-1]==(ptr,xref)
chunks={}
for (p,i),(end,_) in zip(raw,raw[1:]):
 if i in streams:continue
 assert data[p:p+len(str(i))+6]==f'{i} 0 obj'.encode()
 chunks[i]=data[p:end]
header=data[:raw[0][0]]
trailer=' '.join('/'+k+' '+key(xref,k) for k in ('Info','Root','ID'))
card=[int(key(i,'N')) for i in streams]
print('base',len(data),sha(data),d.page_count,len(objs),len(streams),collections.Counter(card),sum(map(len,chunks.values())),flush=True)
def stream_obj(num,dictionary,packed):
 return f'{num} 0 obj\n<<{dictionary}/Length {len(packed)}/Filter/FlateDecode>>\nstream\n'.encode()+packed+b'\nendstream\nendobj\n'
def normalize(b):
 return re.sub(rb'[-+]?\d+(?:\.\d+)?',b'#',b)
def qr(b):
 return tuple(re.findall(rb'/[A-Za-z#]+(?=[\s/<>\[\]()\d+\-.]|$)',b[:400]))[:9]
orders={
 'original':order,
 'id': sorted(objs),
 'raw': sorted(objs,key=lambda n:objs[n]),
 'shape': sorted(objs,key=lambda n:(normalize(objs[n][:300]),n)),
 'keys': sorted(objs,key=lambda n:(qr(objs[n]),n)),
 'keyshape':sorted(objs,key=lambda n:(qr(objs[n]),normalize(objs[n][:180]),n)),
}
def predictor(rowstr,w):
 prev=bytes(w); out=bytearray()
 for i in range(0,len(rowstr),w):
  cur=rowstr[i:i+w]
  out.append(2);out.extend(((x-y)&255 for x,y in zip(cur,prev)));prev=cur
 return bytes(out)
def build(order,compression=z,pred=False,card=card):
 assert sum(card)==len(order) and max(card)<=256
 out=bytearray(header); tx=xs.copy()
 for i,b in chunks.items():
  tx[i]=(1,len(out),0);out.extend(b)
 cursor=0;szblocks=0
 for i,n in zip(streams,card,strict=True):
  p0=0; tails=[]; heads=[]
  group=order[cursor:cursor+n];cursor+=n
  for j,orn in enumerate(group):
   raw=objs[orn]; heads.append(f'{orn} {p0} '.encode()); tails.append(raw); tails.append(b'\n');p0+=len(raw)+1;tx[orn]=(2,i,j)
  head=b''.join(heads)+b'\n'; payload=head+b''.join(tails)
  packed=compression(payload); tx[i]=(1,len(out),0); szblocks+=len(packed)
  out.extend(stream_obj(i,f'/Type/ObjStm/N {n}/First {len(head)}',packed))
 xoff=len(out);tx[xref]=(1,xoff,0)
 w2=max(3,(max(p for t,p,g in tx).bit_length()+7)//8)
 newraw=b''.join(bytes([t])+p.to_bytes(w2,'big')+bytes([g]) for t,p,g in tx)
 if pred:
  xc=compression(predictor(newraw,2+w2))
  dp=f'/DecodeParms<</Predictor 12/Columns {2+w2}>>'
 else: xc=compression(newraw);dp=''
 dic=f'/Type/XRef/{trailer[1:]}/Size {sz}/W[1 {w2} 1]/Index[0 {sz}]'+dp
 out.extend(stream_obj(xref,dic,xc))
 out.extend(f'\nstartxref\n{xoff}\n%%EOF\n'.encode())
 return bytes(out),szblocks,len(xc)
best=(None,data)
for k,o in orders.items():
 for pred in (False,True):
  blob,b,x=build(o,pred=pred)
  print(k,pred,len(blob),b,x,sha(blob),flush=True)
  chk=fitz.open(stream=blob,filetype='pdf')
  assert not chk.is_repaired and chk.page_count==d.page_count,(k,pred,chk.is_repaired,chk.page_count)
  chk.close()
  if len(blob)<len(best[1]):best=((k,pred),blob)
blob=best[1]; print('winner',best[0],len(blob),sha(blob),flush=True)
out=fitz.open(stream=blob,filetype='pdf')
for n in range(1,sz):
 if n in streams or n==xref:continue
 assert d.xref_object(n,compressed=True)==out.xref_object(n,compressed=True),n
 if n in chunks and d.xref_is_stream(n):
  assert d.xref_stream_raw(n)==out.xref_stream_raw(n),n
print('ALL nonstructural object definitions and encoded streams EXACT',flush=True)
assert d.metadata==out.metadata and d.get_toc(simple=False)==out.get_toc(simple=False)
for p,q in zip(d,out,strict=True):
 assert p.read_contents()==q.read_contents()
 assert (p.rect,p.cropbox,p.mediabox,p.rotation)==(q.rect,q.cropbox,q.mediabox,q.rotation)
 assert p.get_links()==q.get_links()
 assert p.get_fonts(full=True)==q.get_fonts(full=True)
 if p.number%104==0 or p.number>=d.page_count-5:
  assert p.get_pixmap(matrix=fitz.Matrix(.65,.65)).samples==q.get_pixmap(matrix=fitz.Matrix(.65,.65)).samples,p.number
for cmd in (['pdfinfo','-dests','-'],['pdftotext','-layout','-','-']):
 a=subprocess.run(cmd,input=data,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 b=subprocess.run(cmd,input=blob,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
 assert not a.stderr and not b.stderr and a.stdout==b.stdout,(cmd,a.stderr,b.stderr)
 print('independent tool equality',cmd[0],len(a.stdout),sha(a.stdout),flush=True)
print('Lossless exhaustively validated: whole object graph, raw independent streams, pages, fonts, links, metadata/bookmarks, destinations, layout text and sampled pixels',flush=True)

free(ctx)
if args.output is not None:
 if len(blob)>=len(data):
  raise RuntimeError('Structural packing did not reduce the document')
 with args.output.open('xb') as f:
  f.write(blob)
 assert args.output.stat().st_size==len(blob) and sha(args.output.read_bytes())==sha(blob)
 print('Wrote and reread validated private candidate',args.output,flush=True)
