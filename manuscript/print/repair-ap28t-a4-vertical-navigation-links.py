#!/usr/bin/env python3
"""Remove only the separately checked spurious running-header or footer links in AP28T .50 fixed-width A4.

Strongly pinned input artifacts; no automatic removal in any other edition.
Retains all authored body link actions, page contents, and logical destinations.
"""
import argparse, hashlib, json, pathlib, re, shutil
import fitz
PINS = ("ec5e159213a21c2e1c8ac1533c8ab27520a65a05972a867f130ea00a1a9db6e5",
        "c7d29e22ccec586a1717efe2d74eb93d86e06f678051b43342bce5425c276238")
# Physical page, page xref, /Annots array xref, and non-body fragment xref.
CUTS = ((659,5462,33854,5463),(1211,7971,34448,7972),(1271,8272,34519,8273),
        (1450,9168,34734,9169),(1577,9789,34886,9790),
        (2438,14118,35638,14119),(2629,15168,35796,15169))
AFTER = {r[-1] for r in CUTS}
FOOTER = COMPOUND_HEADER = -1
ADDRESSES = {}
def digest(p):
    return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
def need(c,reason):
    if not c: raise RuntimeError(reason)
def link_rows(d):
    return [(g["xref"],g.get("uri",g.get("nameddest")),p.number,tuple(g["from"]))
            for p in d for g in p.get_links()]
def stable_names(d):
    return {k:(v.get("zoom"),"to" in v) for k,v in d.resolve_names().items()
            if not re.fullmatch(r"page\.\d+",k)}
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for a in ("input","manifest","output"):
        parser.add_argument("--"+a,type=pathlib.Path,required=True)
    a=parser.parse_args()
    need((digest(a.input),digest(a.manifest))==PINS,"Exact AP28T .50 fixed-width A4 input pins required")
    need(fitz.VersionBind=="1.26.6" and fitz.VersionFitz=="1.26.11","Unverified PDF reader")
    a.output.mkdir(exist_ok=False)
    dest=a.output/"manuscript.pdf"
    shutil.copyfile(a.input,dest)
    arrays={}
    with fitz.open(dest) as d:
        need(len(d)==2738 and not d.is_repaired and not d.is_encrypted,"Unexpected stock document")
        old=link_rows(d)
        need(len(old)==7564,"Not exact rectangle counts")
        keep=[x for x in old if x[0] not in AFTER]
        need(len(keep)==7557,"Unexpected link coverage")
        premaps={i:(t,k,xy) for i,t,k,xy in old}
        for p,page,arr,link in CUTS:
            need(d[p-1].xref==page and d.xref_get_key(page,"Annots")==("xref",f"{arr} 0 R"),"Unexpected page annotation array")
            footer=link==FOOTER
            rect="[275.394 13.267 303.157 25.966]" if footer else "[55.276 823.116 523.276 835.815]"
            need(d.xref_get_key(link,"Rect")==("array",rect),"Unexpected link rectangle")
            target,n,box=premaps[link]
            label=d[p-1].get_textbox(fitz.Rect(box)).strip()
            need(n==p-1 and target and (label.isdecimal() if footer else label.startswith("CHAPTER ")),
                 "Not a running foot/header")
            if link in ADDRESSES:
                brackets=ADDRESSES[link]
                positions=[i for i,x in enumerate(old) if x[0] in (*brackets,FOOTER,COMPOUND_HEADER)]
                need(len(positions)==4 and positions==list(range(positions[0],positions[0]+4))
                     and [old[i][0] for i in positions]==[brackets[0],FOOTER,COMPOUND_HEADER,brackets[1]],
                     "Unverified compound footer and header adjacency")
            else:
                prev,here=d[p-2].get_links(),d[p-1].get_links()
                need(len(here)>1 and bool(prev) and here[0]["xref"]==link,"Missing body brackets")
                brackets=(prev[-1]["xref"],here[1]["xref"])
            action=d.xref_get_key(link,"A")
            need(action[0]=="dict" and all(d.xref_get_key(j,"A")==action
                 and 35<premaps[j][2][1]<800 for j in brackets),"Not an exact continuation")
            raw=d.xref_object(arr,compressed=True)
            need(re.fullmatch(r"\[(?:[1-9]\d* 0 R )*[1-9]\d* 0 R\]",raw),"Unexpected array shape")
            refs=re.findall(r"([1-9]\d*) 0 R",raw)
            need(refs.count(str(link))==1 and refs[-1 if footer else 0]==str(link),"Unexpected fragment position")
            arrays[arr]="["+" ".join(r+" 0 R" for r in refs if r!=str(link))+"]"
            d.update_object(arr,arrays[arr])
        need(d.can_save_incrementally(),"Cannot preserve original PDF object bytes")
        original_id=d.xref_get_key(-1,"ID")
        d.save(dest,incremental=True,no_new_id=True,encryption=fitz.PDF_ENCRYPT_KEEP)
    with fitz.open(a.input) as d,fitz.open(dest) as e:
        need(d.page_count==e.page_count and not e.is_repaired and not e.is_encrypted,"Unexpected output PDF")
        need(d.metadata==e.metadata and d.get_toc(simple=False)==e.get_toc(simple=False),"Reader metadata or outlines changed")
        need(d.resolve_names()==e.resolve_names() and stable_names(d)==stable_names(e),"Named destination changed")
        need(original_id==e.xref_get_key(-1,"ID"),"PDF trailer identifier changed")
        need(link_rows(e)==keep,"Body annotations or their geometry changed")
        for i in range(1,d.xref_length()):
            if i in arrays:
                need(e.xref_object(i,compressed=True)==arrays[i],f"Annotation array {i} not exact")
                continue
            need(d.xref_object(i,compressed=True)==e.xref_object(i,compressed=True),f"Unrelated object {i} changed")
            if d.xref_is_stream(i):
                need(d.xref_stream_raw(i)==e.xref_stream_raw(i),f"Encoded stream {i} changed")
        for n in {0,e.page_count-1,*[p-1 for p,*_ in CUTS],2723,2728,2730}:
            need(d[n].get_pixmap().samples==e[n].get_pixmap().samples,f"Pixels {n+1} changed")
    m=json.loads(a.manifest.read_bytes())
    need(m["outputs"]["manuscript.pdf"]==PINS[0],"Stock manifest disagrees")
    m["outputs"]["manuscript.pdf"]=digest(dest)
    m["pdf_header_link_cleanup"]={"format":1,"input_pdf_sha256":PINS[0],"input_manifest_sha256":PINS[1],
       "output_pdf_sha256":digest(dest),"removed_annotation_count":len(CUTS),
       "removed_running_header_xrefs":sorted(AFTER-{FOOTER}),"removed_running_footer_xrefs":[],"script":"manuscript/print/repair-ap28t-a4-vertical-navigation-links.py",
       "script_sha256":digest(__file__),"pymupdf":fitz.VersionBind,
       "verification":"Exact respective annotation arrays only; all original unrelated objects and encoded streams, authored link actions/geometry, names, outlines, metadata, and sampled pixels unchanged."}
    (a.output/"sources.json").write_text(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(dest.stat().st_size,digest(dest),digest(a.output/"sources.json"))
if __name__=="__main__":main()
