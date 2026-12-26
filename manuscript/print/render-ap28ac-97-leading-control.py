#!/usr/bin/env python3
"""One fixed-width normal-leading AC control with an exact one-line inverse.

Shrink 12pt baselines to 11.64pt without changing type size or the verified
AC display/paragraph skips, A4 body width, margins, scientific TeX or Guide.
Input is the independently verified display-glue AC TeX/PDF/manifest.
"""
import argparse,hashlib,json,os,pathlib,re,subprocess,tempfile

def need(ok,msg):
    if not ok: raise RuntimeError(msg)

def sha(b): return hashlib.sha256(b).hexdigest()
def wire(m): return (json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()
PARENT='91096d5285384c68cbfc1f42e9fd3db9b35a58bd'
SRC='0be264c4c7e9645a6a2f87ba86bac554d328f75d8707b2f6359bbf0eebb865f6'
MAN='986d8ed296bb408326811c00cedaadda1e3001fcfc215ba3e88583d9f5287c85'
PDF='01c8ebd99db907c650dbf5162c6da4da52f0b8fca2ef82f043ec4ce2fe0422fc'
GUIDE='bb1dcbe6d78283cf16ae30bd37156c2fb00c07f1cd14999b2df6c7bfaffe2cea'
TOKEN=rb'\begin{document}'
COMMAND=(rb'\AddToHook{begindocument/end}{\linespread{0.97}\selectfont}'+b'\n')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('repo','stock','output'): p.add_argument('--'+k,type=pathlib.Path,required=True)
    a=p.parse_args(); r=a.repo.resolve(); base=a.stock.resolve(); m0=(base/'sources.json').read_bytes(); m=json.loads(m0); b=(base/'manuscript.tex').read_bytes()
    need(sha(m0)==MAN and sha(b)==SRC and sha((base/'manuscript.pdf').read_bytes())==PDF,'wrong verified stock AC pair')
    need(m['navigation_baseline']==PARENT and len(m['inputs'])==622 and m['outputs']['manuscript.tex']==SRC and m['outputs']['manuscript.pdf']==PDF,'wrong stock AC manifest')
    need(sha((r/'research/foundations-rebuild/GUIDE.pdf').read_bytes())==GUIDE,'fixed Guide changed')
    e=subprocess.check_output(['git','-C',str(r),'ls-remote','--refs','origin','refs/heads/main'],text=True,timeout=45)
    need(e==PARENT+'\trefs/heads/main\n','public AB baseline changed')
    for row in m['inputs']:
        f=(r/row['path']).read_bytes(); need(len(f)==row['bytes'] and sha(f)==row['sha256'],row['path'])
    need(b.count(TOKEN)==1 and COMMAND not in b and b.count(rb'\abovedisplayskip')==1 and b.count(rb'\belowdisplayskip')==1 and rb'\linespread' not in b,'stock source not uniquely guarded')
    j=b.index(TOKEN); out=b[:j]+COMMAND+b[j:]
    need(out[:j]+out[j+len(COMMAND):]==b and out.count(COMMAND)==1,'leading byte inverse failed')
    a.output.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='xe-',dir=a.output) as w:
        d=pathlib.Path(w); env=os.environ.copy(); env.update({'SOURCE_DATE_EPOCH':str(m['source_date_epoch']),'FORCE_SOURCE_DATE':'1','TZ':'UTC','LC_ALL':'C.UTF-8','openin_any':'p','openout_any':'p'})
        for k,name in [('TEXMFVAR','texmf-var'),('TEXMFCONFIG','texmf-config'),('TEXMFCACHE','texmf-cache'),('XDG_CACHE_HOME','xdg-cache')]:
            target=d/name;target.mkdir();env[k]=str(target)
        env['TEXMF']='{/usr/share/texlive/texmf-dist,/usr/share/texmf,'+env['TEXMFVAR']+'}'
        version=subprocess.check_output(['xelatex','--version'],env=env,text=True).splitlines()[0]; need(version==m['tex_engine'],'different XeLaTeX engine')
        (d/'manuscript.tex').write_bytes(out); prior=None
        for i in range(4):
            with (a.output/f'xelatex-pass-{i+1}.log').open('wb') as log:
                subprocess.run(['xelatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-file-line-error','manuscript.tex'],cwd=d,env=env,stdout=log,stderr=subprocess.STDOUT,check=True)
            log=(d/'manuscript.log').read_text(encoding='utf-8',errors='replace')
            need('Missing character:' not in log,'dropped glyph')
            aux=tuple(p.read_bytes() for ext in ('aux','toc','out') if (p:=d/f'manuscript.{ext}').is_file())
            if aux==prior and 'Rerun to get' not in log:break
            prior=aux
        else:raise RuntimeError('references did not stabilize')
        need(not re.search(r'(?:There were undefined references|Citation .{1,100} undefined)',log),'unresolved references')
        pdf=(d/'manuscript.pdf').read_bytes();need(pdf.startswith(b'%PDF-') and len(pdf)>500,'invalid PDF')
    m['outputs']['manuscript.tex']=sha(out);m['outputs']['manuscript.pdf']=sha(pdf)
    need(m['rebuild_placement_profile']['ordinary_display_spacing']['above_delta_pt']==-1.5,'wrong display predecessor')
    m['rebuild_placement_profile']['normal_line_leading']={
      'before_tex_sha256':SRC,'before_pdf_sha256':PDF,'before_manifest_sha256':MAN,
      'script':'manuscript/print/render-ap28ac-97-leading-control.py','script_sha256':sha(pathlib.Path(__file__).read_bytes()),
      'baseline_factor':0.97,'regular_font_size_pt':10,'verified_previous_normal_baseline_pt':12,'verified_next_normal_baseline_pt':11.64,'display_skips_untouched':True,
      'tex_insertion_byte0':j,'tex_insertion':COMMAND.decode('ascii'),'exact_single_insert_inverse_verified':True}
    for name,value in [('manuscript.pdf',pdf),('manuscript.tex',out),('sources.json',wire(m))]:(a.output/name).write_bytes(value)
    print(len(pdf),sha(pdf),sha(out),sha(wire(m)),flush=True)

if __name__=='__main__':main()
