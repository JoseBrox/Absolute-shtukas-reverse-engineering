#!/usr/bin/env python3
"""AP28T only: an isolated standard 10pt class-size control from the exact canonical .50 A4 source.

Does not alter proof sources, canonical output, the Guide, or the native edition.
Only runs if the exact stock lossless transport candidate already exceeds the cap.
Canonical proof sources are unchanged. The resulting PDF requires separate all-page physical/navigation and transport QA.
"""
import argparse,hashlib,json,os,pathlib,re,subprocess,tempfile

def digest(b): return hashlib.sha256(b).hexdigest()
def need(condition,reason):
    if not condition: raise RuntimeError(reason)
def wire(x): return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('repo','stock-measurement','output'): p.add_argument('--'+key,type=pathlib.Path,required=True)
    a=p.parse_args(); repo=a.repo.resolve(); origin=repo/'manuscript/print/rebuild'
    want_pdf='ec5e159213a21c2e1c8ac1533c8ab27520a65a05972a867f130ea00a1a9db6e5'
    want_tex='56548e27a3d1877c716a33d068fcaf2da8d5991971d0dacef2ed5dd701f37bf6'
    want_origin='c7d29e22ccec586a1717efe2d74eb93d86e06f678051b43342bce5425c276238'
    want_guide='3088ab49c9fb08a117339cb6a6ec4502d3533944104f1d33f87c93ecad0376b6'
    base='6ae95adc19e0a76d038f3dac640a7ef2c4f09616'
    mpath,n,pdfsha,mansha=a.stock_measurement.read_text().split(); measured=pathlib.Path(mpath); n=int(n)
    need(n>12575000,'Stock pack already fits upload cap')
    raw_pdf=(measured/'manuscript.pdf').read_bytes(); raw_m=(measured/'sources.json').read_bytes()
    need(len(raw_pdf)==n and digest(raw_pdf)==pdfsha and digest(raw_m)==mansha,'Inconsistent stock size/custody')
    stock=json.loads(raw_m); need(stock['navigation_baseline']==base and stock['outputs']['manuscript.tex']==want_tex and stock['outputs']['manuscript.pdf']==pdfsha,'Wrong stock edition')
    m_bytes=(origin/'sources.json').read_bytes(); m=json.loads(m_bytes); tex=(origin/'manuscript.tex').read_bytes()
    need(digest(m_bytes)==want_origin and digest(tex)==want_tex and digest((origin/'manuscript.pdf').read_bytes())==want_pdf,'Wrong canonical raw T')
    need(m['edition']=='rebuild' and m['navigation_baseline']==base and m['source_date_epoch']==1798250008 and m['outputs']['manuscript.tex']==want_tex and m['outputs']['manuscript.pdf']==want_pdf,'Unrecognized source chain')
    need(m['source_digest']==digest(wire({k:m[k] for k in ('navigation_baseline','inputs','builder_sha256')})),'Source digest mismatch')
    need(digest((repo/'manuscript/print/build.py').read_bytes())==m['builder_sha256'],'Canonical builder has changed')
    need(digest((repo/'research/foundations-rebuild/GUIDE.pdf').read_bytes())==want_guide,'Guide has changed')
    need(len(m['inputs'])==598 and m['inputs']==stock['inputs'],'Source pins changed')
    for row in m['inputs']:
        f=repo/row['path']; bb=f.read_bytes(); need(len(bb)==row['bytes'] and digest(bb)==row['sha256'],row['path'])
    need(subprocess.check_output(['git','-C',str(repo),'ls-remote','--refs','origin','refs/heads/main'],text=True)==base+'\trefs/heads/main\n','Public AP28Q anchor moved')
    need(b'a4paper,textwidth=6.5in,right=1in,vmargin=0.50in' in tex,'Required geometry changed')
    mark=b'\\documentclass[\n  11pt,\n  oneside]{book}'
    replacement=b'\\documentclass[\n  10pt,\n  oneside]{book}'
    need(tex.count(mark)==1 and replacement not in tex and b'\\linespread' not in tex,'Need unique canonical book class option')
    selected=tex.replace(mark,replacement,1)
    need(selected.replace(replacement,mark,1)==tex,'10pt class option not the sole TeX difference')
    a.output.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='xe-',dir=a.output) as w:
        stage=pathlib.Path(w); env=os.environ.copy(); env.update({'SOURCE_DATE_EPOCH':str(m['source_date_epoch']),'FORCE_SOURCE_DATE':'1','TZ':'UTC','LC_ALL':'C.UTF-8','openin_any':'p','openout_any':'p'})
        for k,name in [('TEXMFVAR','texmf-var'),('TEXMFCONFIG','texmf-config'),('TEXMFCACHE','texmf-cache'),('XDG_CACHE_HOME','xdg-cache')]:
            target=stage/name; target.mkdir(); env[k]=str(target)
        env['TEXMF']='{/usr/share/texlive/texmf-dist,/usr/share/texmf,'+env['TEXMFVAR']+'}'
        version=subprocess.check_output(['xelatex','--version'],env=env,text=True).splitlines()[0]
        need(m['tex_engine']==version,'Nonidentical engine version')
        (stage/'manuscript.tex').write_bytes(selected); prior=None
        for i in range(4):
            with (a.output/f'xelatex-pass-{i+1}.log').open('wb') as log:
                subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','manuscript.tex'],cwd=stage,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
            log=(stage/'manuscript.log').read_text(encoding='utf-8',errors='replace')
            need('Missing character:' not in log,'Dropped glyph in alternate class size')
            aux=tuple(p.read_bytes() for ext in ('aux','toc','out') if (p:=stage/f'manuscript.{ext}').is_file())
            if aux==prior and 'Rerun to get' not in log: break
            prior=aux
        else: raise RuntimeError('LaTeX cross-references did not stabilize')
        need(not re.search(r'(?:There were undefined references|Citation .{1,100} undefined)',log),'Unresolved TeX reference')
        pdf=(stage/'manuscript.pdf').read_bytes(); need(pdf.startswith(b'%PDF-') and len(pdf)>500,'Invalid PDF')
    result=json.loads(wire(m)); result['outputs']['manuscript.pdf']=digest(pdf);result['outputs']['manuscript.tex']=digest(selected)
    result['rebuild_placement_profile']={'format':1,'change':'one book class option 11pt to 10pt with standard class leading, same exact A4 page width and margins',
        'script':'manuscript/print/render-ap28t-10pt-control.py','script_sha256':digest(pathlib.Path(__file__).read_bytes()),
        'input_pdf_sha256':want_pdf,'input_tex_sha256':want_tex,'input_manifest_sha256':want_origin,
        'exact_single_book_option_inverse':True,'unchanged_source_digest':m['source_digest'],
        'stock_pack_pdf_sha256':pdfsha,'stock_pack_manifest_sha256':mansha,'stock_pack_size':n}
    (a.output/'manuscript.pdf').write_bytes(pdf); (a.output/'manuscript.tex').write_bytes(selected); (a.output/'sources.json').write_bytes(wire(result))
    print(len(pdf),digest(pdf),digest(selected),digest(wire(result)),flush=True)

if __name__=='__main__': main()
