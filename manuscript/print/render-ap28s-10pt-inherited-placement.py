#!/usr/bin/env python3
"""Reproduce the AP28T 10pt placement policy on exact AP28S scientific text.

Stock AP28S 11pt reintroduces historical edge excursions already addressed by
the published AP28T layout. This isolated renderer changes book class size
and the twenty already-audited zero-width opportunities on ten source lines.
It requires independent full physical, navigation and transport QA.
"""
import argparse,hashlib,json,os,pathlib,re,subprocess,tempfile

def digest(b): return hashlib.sha256(b).hexdigest()
def need(condition,reason):
    if not condition: raise RuntimeError(reason)
def wire(x): return (json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('repo','output'): p.add_argument('--'+key,type=pathlib.Path,required=True)
    a=p.parse_args(); repo=a.repo.resolve(); origin=repo/'manuscript/print/rebuild'
    want_pdf='9dd19dc3c315e3af6b67a01d1f851ef17531e7a3741d4f214fd7583edac5c28d'
    want_tex='ee6add77f962c76fd54a296e760b16b01d3b69c4614e46c4337e1fce048555fb'
    want_origin='d93d0181e3309f1db6725d3ad7c836e9dee59eedcbb5e5208745c7653f75166e'
    want_guide='94175a2e926f49ccfa8b16b7b00cfe2575ee02d07869a39b5273edf6a8393fae'
    base='abf40365cf5a411584e4bb207e07c36df5b489e4'
    prior_manifest_pin='ee9eaf6d1cb4bd03b85a72d25b78fa75b90bb0b4e6f7a3e0da17ad8ab0035295'
    raw_t=subprocess.check_output(['git','-C',str(repo),'show',base+':manuscript/print/rebuild/sources.json'])
    need(digest(raw_t)==prior_manifest_pin,'Unexpected published T placement manifest')
    prior_pins=json.loads(raw_t)
    need(prior_pins['rebuild_placement_profile']['guarded_digest_breaks']==20,'Unexpected prior placement profile')
    m_bytes=(origin/'sources.json').read_bytes(); m=json.loads(m_bytes); tex=(origin/'manuscript.tex').read_bytes()
    need(digest(m_bytes)==want_origin and digest(tex)==want_tex and digest((origin/'manuscript.pdf').read_bytes())==want_pdf,'Wrong canonical raw T')
    need(m['edition']=='rebuild' and m['navigation_baseline']==base and m['source_date_epoch']==1798253376 and m['outputs']['manuscript.tex']==want_tex and m['outputs']['manuscript.pdf']==want_pdf,'Unrecognized source chain')
    need(m['source_digest']==digest(wire({k:m[k] for k in ('navigation_baseline','inputs','builder_sha256')})),'Source digest mismatch')
    need(digest((repo/'manuscript/print/build.py').read_bytes())==m['builder_sha256'],'Canonical builder has changed')
    need(digest((repo/'research/foundations-rebuild/GUIDE.pdf').read_bytes())==want_guide,'Guide has changed')
    need(len(m['inputs'])==601,'Source pins changed')
    for row in m['inputs']:
        f=repo/row['path']; bb=f.read_bytes(); need(len(bb)==row['bytes'] and digest(bb)==row['sha256'],row['path'])
    need(subprocess.check_output(['git','-C',str(repo),'ls-remote','--refs','origin','refs/heads/main'],text=True)==base+'\trefs/heads/main\n','Public AP28T anchor moved')
    need(b'a4paper,textwidth=6.5in,right=1in,vmargin=0.50in' in tex,'Required geometry changed')
    mark=b'\\documentclass[\n  11pt,\n  oneside]{book}'
    replacement=b'\\documentclass[\n  10pt,\n  oneside]{book}'
    need(tex.count(mark)==1 and replacement not in tex and b'\\linespread' not in tex,'Need unique canonical book class option')
    plain=tex.replace(mark,replacement,1)
    # The prior published placement already restores these ten original lines.
    # Require the exact S line, actual local lexical context, and unique occurrence
    # of that context. Never apply this to all appearances or a new proof line.
    guarded=(
      ('tail-safe-crossing-and-hidden-static-gain-on-true-late-w.md', 128, 142536, 7829874, 24, '7b9a5d320fa934d978f7ec1be70e29cc71674c961cb2aa68ce0329925abe5888', '44107a2ccd33115ecdc117d1c9e8c6371209bde133463c3662d636621224c5c9'),
      ('split-kernel-obstruction-at-four-original-selectors.md', 97, 145835, 8027759, 59, 'd0b14dd558af8ad98862e7b5b202bf85f3eae1e8f27524791df3b478306ef420', '574c4feb6327e0ffcd0ea18685d4322588ddaa02cba4203e5366993f84283200'),
      ('helper-credit-resource-gate-on-the-original-terminal-repair.md', 118, 152645, 8436185, 4, '40428d614ae2e135090dccd98ed812c32f81b4d2912c3d277535b8e6b3067836', 'e167ad2a1c3b5d2db432c67a6dea1a1b54680eaaf5bac2c9a179c4ff3ddaac2e'),
      ('a-single-summed-cut-and-native-certificate-for-the-original-high-repair.md', 158, 157002, 8704098, 9, 'a59a0cc8dd017b2c3d726793dceae9abc35947d1d740921dfe8d59217e19d577', 'ad266c8e8fb5bdca3530d5462a82c4a2028ad4fe5adc1789eebddbcf163f8cdb'),
      ('ordinary-rank-of-the-original-marked-summed-repair.md', 152, 157412, 8728865, 5, 'b38f1740824a2a9936553b927ef3d10c4a10f1350bc2f067d9ae29d56bcb6323', '9f076a5e152b77a88700a9629d936fc80b1e831741d7966684770681c378abd8'),
      ('quantified-earlier-support-loss-on-the-held-terminal-band.md', 117, 160351, 8910539, 2, '9b500ad2bb3129b86efe0359ecd16692b9d46f4004ae9f0710267d37935766f8', '61842067caeb59ead0d7d1d0c4133b6f94432d0b62e7ae1be96dd46991660ac2'),
      ('joint-physical-mask-debit-on-the-whole-crossed-thin-kernel.md', 125, 176681, 9893799, 2, 'fea1d507f44034ace34d8441244e7e0ffdf78893891ab1b0fb6f195366b9bd7d', '5d03e6f940bbb93d95a6fd99205fa75cdf2d0b1d80d9c5e7562df283c8d585cd'),
      ('one-last-minus-compatibility-coordinate-for-adjacent-original-pairs.md', 81, 189261, 10644167, 16, 'f3b023002c359e0574a2c3b4cc2182c7813933954786d34a88eb8a8f6df48dce', '1af1afdd2f02824dc51dae1487de8b5a3d8d64aefdf1cf0f5a265956f10e4efe'),
      ('protected-last-minus-observation-and-formal-least-lift-obstruction.md', 93, 193992, 10925476, 9, '616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49', '1bdb0422c17bdc606f6776b2efb492c7fd3ed442f713e5766a126f0f65a81f70'),
      ('special-cross-least-lift-on-the-nonsilent-growing-ex-graph.md', 131, 202290, 11420661, 1, 'b8b0750bb6c445c09f38b811f1317492173124c3fb8e0e45f6e0301330a28b3e', '933be50042755836276fb7a41b03b4b7e07f506dadecb03452b4d5eea3622a77'),
    )
    allow=rb'\allowbreak{}'; points=[]
    for name,src_line,tex_line,offset,occurrences,hexd,context in guarded:
        h=hexd.encode(); source=repo/'research/foundations-rebuild'/name
        need(len(h)==64 and h in source.read_bytes().splitlines()[src_line-1],str(source))
        need(plain[offset:offset+64]==h and plain.count(h)==occurrences and plain[:offset].count(b'\n')+1==tex_line,'Unrecognized exact TeX identifier occurrence')
        around=plain[offset-100:offset+164]
        need(digest(around)==context and plain.count(around)==1,'Original lexical context changed')
        points.extend((offset+32,offset+48))
    points.sort(); selected=plain; inverse=[]
    for k,j in enumerate(points):
        pos=j+k*len(allow); selected=selected[:pos]+allow+selected[pos:]; inverse.append(pos)
    restored=selected
    for pos in reversed(inverse):
        need(restored[pos:pos+len(allow)]==allow,'Nonexact typesetting inverse');restored=restored[:pos]+restored[pos+len(allow):]
    need(restored==plain and restored.replace(replacement,mark,1)==tex,'Other TeX content changed')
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
    result['rebuild_placement_profile']={'format':1,'change':'book class option 11pt to 10pt, standard leading, same A4 sizing, two zero-width break opportunities at ten precisely pinned inline identifiers',
        'script':'manuscript/print/render-ap28s-10pt-inherited-placement.py','script_sha256':digest(pathlib.Path(__file__).read_bytes()),
        'input_pdf_sha256':want_pdf,'input_tex_sha256':want_tex,'input_manifest_sha256':want_origin,
        'exact_book_option_and_guarded_zero_width_breaks_inverse':True,'exact_10pt_before_breaks_tex_sha256':digest(plain),'guarded_digest_breaks':len(points),'unchanged_source_digest':m['source_digest'],
        'prior_public_placement_manifest_sha256':prior_manifest_pin,'prior_public_placement_commit':base}
    (a.output/'manuscript.pdf').write_bytes(pdf); (a.output/'manuscript.tex').write_bytes(selected); (a.output/'sources.json').write_bytes(wire(result))
    print(len(pdf),digest(pdf),digest(selected),digest(wire(result)),flush=True)

if __name__=='__main__': main()
