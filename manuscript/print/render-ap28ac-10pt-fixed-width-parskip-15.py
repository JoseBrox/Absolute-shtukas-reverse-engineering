#!/usr/bin/env python3
"""Render the exact AP28AC TeX-only source with a fixed-width paragraph-spacing adjustment.

Retain 10pt A4, all twelve original context-pinned provenance breaks, and
the exact inherited Z post-tag space-only trim. Use the already audited .45in vertical margin and change only the normal interparagraph skip; do not change line leading, text width, font or equation code.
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
    want_tex='28da7bdca872fbcafbb17568bc4f51d642f0b367a02116972e9fcd2b6636a569'
    want_origin='ef1dacabb48d35d27931f6aeb1de65b6153590ef5ee2e6810ad48f3647dcc2fe'
    want_guide='bb1dcbe6d78283cf16ae30bd37156c2fb00c07f1cd14999b2df6c7bfaffe2cea'
    base='91096d5285384c68cbfc1f42e9fd3db9b35a58bd'
    prior_manifest_pin='71197e914dded5953667857d7b1741b0c8840558e4769c99bb991546934c7b08'
    raw_t=subprocess.check_output(['git','-C',str(repo),'show',base+':manuscript/print/rebuild/sources.json'])
    need(digest(raw_t)==prior_manifest_pin,'Unexpected published AB placement manifest')
    prior_pins=json.loads(raw_t)
    need(prior_pins['rebuild_placement_profile']['guarded_digest_breaks']==24,'Unexpected prior placement profile')
    m_bytes=(origin/'sources.json').read_bytes(); m=json.loads(m_bytes); tex=(origin/'manuscript.tex').read_bytes()
    need(digest(m_bytes)==want_origin and digest(tex)==want_tex and 'manuscript.pdf' not in m['outputs'] and m['tex_engine'] is None,'Wrong canonical TeX-only AC')
    need(m['edition']=='rebuild' and m['navigation_baseline']==base and m['source_date_epoch']==1798269164 and m['outputs']['manuscript.tex']==want_tex,'Unrecognized source chain')
    need(m['source_digest']==digest(wire({k:m[k] for k in ('navigation_baseline','inputs','builder_sha256')})),'Source digest mismatch')
    need(digest((repo/'manuscript/print/build.py').read_bytes())==m['builder_sha256'],'Canonical builder has changed')
    need(digest((repo/'research/foundations-rebuild/GUIDE.pdf').read_bytes())==want_guide,'Guide has changed')
    need(len(m['inputs'])==622,'Source pins changed')
    for row in m['inputs']:
        f=repo/row['path']; bb=f.read_bytes(); need(len(bb)==row['bytes'] and digest(bb)==row['sha256'],row['path'])
    need(subprocess.check_output(['git','-C',str(repo),'ls-remote','--refs','origin','refs/heads/main'],text=True)==base+'\trefs/heads/main\n','Public AP28AB anchor moved')
    need(b'a4paper,textwidth=6.5in,right=1in,vmargin=0.50in' in tex,'Required geometry changed')
    mark=b'\\documentclass[\n  11pt,\n  oneside]{book}'
    replacement=b'\\documentclass[\n  10pt,\n  oneside]{book}'
    need(tex.count(mark)==1 and replacement not in tex and b'\\linespread' not in tex,'Need unique canonical book class option')
    plain=tex.replace(mark,replacement,1)
    # The eleven exact inherited occurrences and the one measured Z primary occurrence.
    # Require the exact AC line, actual local lexical context, and unique occurrence
    # of that context. No companion, other occurrence, or unmeasured passage is altered.
    guarded=(
      ('tail-safe-crossing-and-hidden-static-gain-on-true-late-w.md', 128, 142636, 7835938, 24, '7b9a5d320fa934d978f7ec1be70e29cc71674c961cb2aa68ce0329925abe5888', '44107a2ccd33115ecdc117d1c9e8c6371209bde133463c3662d636621224c5c9'),
      ('split-kernel-obstruction-at-four-original-selectors.md', 97, 145935, 8033823, 62, 'd0b14dd558af8ad98862e7b5b202bf85f3eae1e8f27524791df3b478306ef420', '574c4feb6327e0ffcd0ea18685d4322588ddaa02cba4203e5366993f84283200'),
      ('helper-credit-resource-gate-on-the-original-terminal-repair.md', 118, 152745, 8442249, 4, '40428d614ae2e135090dccd98ed812c32f81b4d2912c3d277535b8e6b3067836', 'e167ad2a1c3b5d2db432c67a6dea1a1b54680eaaf5bac2c9a179c4ff3ddaac2e'),
      ('a-single-summed-cut-and-native-certificate-for-the-original-high-repair.md', 158, 157102, 8710162, 9, 'a59a0cc8dd017b2c3d726793dceae9abc35947d1d740921dfe8d59217e19d577', 'ad266c8e8fb5bdca3530d5462a82c4a2028ad4fe5adc1789eebddbcf163f8cdb'),
      ('ordinary-rank-of-the-original-marked-summed-repair.md', 152, 157512, 8734929, 5, 'b38f1740824a2a9936553b927ef3d10c4a10f1350bc2f067d9ae29d56bcb6323', '9f076a5e152b77a88700a9629d936fc80b1e831741d7966684770681c378abd8'),
      ('quantified-earlier-support-loss-on-the-held-terminal-band.md', 117, 160451, 8916603, 2, '9b500ad2bb3129b86efe0359ecd16692b9d46f4004ae9f0710267d37935766f8', '61842067caeb59ead0d7d1d0c4133b6f94432d0b62e7ae1be96dd46991660ac2'),
      ('joint-physical-mask-debit-on-the-whole-crossed-thin-kernel.md', 125, 176781, 9899863, 2, 'fea1d507f44034ace34d8441244e7e0ffdf78893891ab1b0fb6f195366b9bd7d', '5d03e6f940bbb93d95a6fd99205fa75cdf2d0b1d80d9c5e7562df283c8d585cd'),
      ('one-last-minus-compatibility-coordinate-for-adjacent-original-pairs.md', 81, 189361, 10650231, 16, 'f3b023002c359e0574a2c3b4cc2182c7813933954786d34a88eb8a8f6df48dce', '1af1afdd2f02824dc51dae1487de8b5a3d8d64aefdf1cf0f5a265956f10e4efe'),
      ('protected-last-minus-observation-and-formal-least-lift-obstruction.md', 93, 194092, 10931540, 9, '616802c68ad15c2f4091ea829930055231bd1447c78c94a2ee015f3c8e4bbd49', '1bdb0422c17bdc606f6776b2efb492c7fd3ed442f713e5766a126f0f65a81f70'),
      ('special-cross-least-lift-on-the-nonsilent-growing-ex-graph.md', 131, 202390, 11426725, 1, 'b8b0750bb6c445c09f38b811f1317492173124c3fb8e0e45f6e0301330a28b3e', '933be50042755836276fb7a41b03b4b7e07f506dadecb03452b4d5eea3622a77'),
      ('finite-strict-held-row-on-the-native-nonsilent-graph.md', 75, 205833, 11631486, 3, 'ffa22365c1f9674bdd5a943119f480a167adef6502802f18385965527256ad59', 'e5ae8d6048e60cbc279ed1a65bbd8a58c6d309f516c764ad96d03267836cc709'),
      ('no-generic-collapse-in-the-native-four-strip-mesh.md', 124, 207394, 11723776, 4, 'c47fc3ff797b9c46f76ab48b0ff1cc814bc93bcb978d2e32dc7baeaef2e6100d', '4e5d056294a6c440e26b8f6c3a382e34238beb723b776d975cff18c9cc9656c7'),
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
    # The canonical builder already moves tag(5) outside split. Remove only
    # its residual zero-glyph trailing ASCII spaces at this guarded occurrence.
    ws_line=207256
    ws_start=11715303
    ws_count=22
    ws_context='ed7b17a0aef10ef7eb0aecb2105a74d29195ecc1996cd787bb7a18776a19efc8'
    ws_line_sha='3db3d64ded49d21b2f2ffdee7baa22f4a7ae94197efa6b959e0db46308855ce0'
    ws_old=bytes.fromhex('20202020202020202020202020202020202020202020202020265c6c65206820435c6f6d6567612f6e202e202020202020202020202020202020202020202020200a')
    newline=bytes([10])
    need(digest(ws_old)==ws_line_sha and plain[ws_start:ws_start+len(ws_old)]==ws_old,
         'Incorrect exact post-tag line')
    around=plain[ws_start-100:ws_start+164]
    need(digest(around)==ws_context and plain.count(around)==1,'Incorrect post-tag context')
    need(plain[:ws_start].count(newline)+1==ws_line and all(x<ws_start or x>=ws_start+len(ws_old) for x in points),
         'Incorrect exact post-tag location')
    ws_begin=ws_start+len(ws_old)-1-ws_count+sum(x<ws_start for x in points)*len(allow)
    need(selected[ws_begin:ws_begin+ws_count+1]==b' '*ws_count+newline,'Post-tag run no longer exact')
    untrimmed=selected
    selected=untrimmed[:ws_begin]+untrimmed[ws_begin+ws_count:]
    need(selected[:ws_begin]+b' '*ws_count+selected[ws_begin:]==untrimmed,'Post-tag exact inverse failed')
    baseline_selected_sha='dc75ae956ed3b63e05e4f2f28fe9ec8d1249c0438bea31b4a892220ba6bf31c3'
    need(digest(selected)==baseline_selected_sha,'Exact AC standard placement changed')
    prior_geo=b'a4paper,textwidth=6.5in,right=1in,vmargin=0.50in'
    next_geo=b'a4paper,textwidth=6.5in,right=1in,vmargin=0.45in'
    need(selected.count(prior_geo)==1 and next_geo not in selected,'Exact AC stock geometry token changed')
    geo_offset=selected.index(prior_geo)
    standard_selected=selected
    selected=standard_selected.replace(prior_geo,next_geo,1)
    need(selected.replace(next_geo,prior_geo,1)==standard_selected and len(selected)==len(standard_selected),
         'Vertical-only inverse failed')
    base_vertical_sha='0ea2980597e985f1d46e585fd43dac8f688ea155ff5e6db4ffc250fb3c3c17ed'
    need(digest(selected)==base_vertical_sha,'Exact AC verified vertical placement changed')
    prior_preamble=rb'\usepackage{parskip}'
    next_preamble=rb'\usepackage[skip=1.5pt plus 2pt]{parskip}'
    need(selected.count(prior_preamble)==1 and next_preamble not in selected,'Exact AC parskip package token changed')
    skip_offset=selected.index(prior_preamble)
    vertical_selected=selected
    selected=vertical_selected.replace(prior_preamble,next_preamble,1)
    need(selected.replace(next_preamble,prior_preamble,1)==vertical_selected,
         'Paragraph-only inverse failed')
    a.output.mkdir(exist_ok=False)
    with tempfile.TemporaryDirectory(prefix='xe-',dir=a.output) as w:
        stage=pathlib.Path(w); env=os.environ.copy(); env.update({'SOURCE_DATE_EPOCH':str(m['source_date_epoch']),'FORCE_SOURCE_DATE':'1','TZ':'UTC','LC_ALL':'C.UTF-8','openin_any':'p','openout_any':'p'})
        for k,name in [('TEXMFVAR','texmf-var'),('TEXMFCONFIG','texmf-config'),('TEXMFCACHE','texmf-cache'),('XDG_CACHE_HOME','xdg-cache')]:
            target=stage/name; target.mkdir(); env[k]=str(target)
        env['TEXMF']='{/usr/share/texlive/texmf-dist,/usr/share/texmf,'+env['TEXMFVAR']+'}'
        version=subprocess.check_output(['xelatex','--version'],env=env,text=True).splitlines()[0]
        need(prior_pins['tex_engine']==version,'Nonidentical engine version')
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
    result=json.loads(wire(m)); result['tex_engine']=version; result['outputs']['manuscript.pdf']=digest(pdf);result['outputs']['manuscript.tex']=digest(selected)
    result['rebuild_placement_profile']={'format':1,'change':'book class option 11pt to 10pt, standard leading, same A4 paper and 6.5in textwidth, vertical margins 0.50in to 0.45in, normal interparagraph skip 1.5pt plus 2pt, twelve inherited zero-width break sites, and the inherited exact Z post-tag trim',
        'script':'manuscript/print/render-ap28ac-10pt-fixed-width-parskip-15.py','script_sha256':digest(pathlib.Path(__file__).read_bytes()),
        'input_tex_only':True,'input_tex_sha256':want_tex,'input_manifest_sha256':want_origin,
        'exact_book_option_and_guarded_zero_width_breaks_inverse':True,'exact_10pt_before_breaks_tex_sha256':digest(plain),'guarded_digest_breaks':len(points),'unchanged_source_digest':m['source_digest'],
        'prior_public_placement_manifest_sha256':prior_manifest_pin,'prior_public_placement_commit':base}
    result['rebuild_placement_profile']['canonical_post_tag_space_trim']={'canonical_tex_line':ws_line,'canonical_line_sha256':ws_line_sha,'canonical_context_sha256':ws_context,'canonical_line_byte0':ws_start,'selected_byte0':ws_begin,'ascii_spaces_removed':ws_count,'untrimmed_selected_tex_sha256':digest(untrimmed),'inverse':'insert exactly the listed ASCII spaces at selected_byte0 before undoing inherited insertions'}
    result['rebuild_placement_profile']['vertical_only_geometry']={
        'input_standard_selected_tex_sha256':baseline_selected_sha,'byte0':geo_offset,
        'before':prior_geo.decode('ascii'),'after':next_geo.decode('ascii'),
        'inverse':'restore the exact stock geometry token at byte0 first; then use inherited spacing, break and class inverses',
        'exact_single_token_inverse_verified':True}
    result['rebuild_placement_profile']['paragraph_spacing']={
        'input_verified_vertical_tex_sha256':base_vertical_sha,'byte0':skip_offset,
        'before':prior_preamble.decode('ascii'),'after':next_preamble.decode('ascii'),
        'inverse':'restore the exact parskip package token at byte0 first; then use geometry, inherited spacing, break and class inverses',
        'exact_single_token_inverse_verified':True}
    (a.output/'manuscript.pdf').write_bytes(pdf); (a.output/'manuscript.tex').write_bytes(selected); (a.output/'sources.json').write_bytes(wire(result))
    print(len(pdf),digest(pdf),digest(selected),digest(wire(result)),flush=True)

if __name__=='__main__': main()
