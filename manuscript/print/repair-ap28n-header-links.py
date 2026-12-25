#!/usr/bin/env python3
"""Remove only the separately checked spurious running-header links in AP28N.

Strongly pinned input artifacts; no automatic removal in any other edition.
Retains all authored body link actions, page contents, and logical destinations.
"""
import argparse, hashlib, json, pathlib, re, shutil
import fitz
PINS = ("86a1e65e66d29a3a53404e02f54d93560d101379ab4c39566823e0efc6e7cf74",
        "4e32fc8b82d80f8302666a2b96b0c6ff5e7ac0d410f2c30dda9ba1b2c5f6afab",
        "c4f5de76b60226744204d549951190f369ca9322253abdaefa91c0e9dedb1c90")
# Physical page, page xref, /Annots array xref, spurious link xref in stock .60.
CUTS = ((47,1821,33633,1822),(279,3333,33903,3334),(648,5241,34363,5242),
        (885,6438,34646,6439),(1337,8341,35077,8342),(1499,9117,35272,9118),
        (1931,11309,35764,11310),(2128,12248,35916,12249),(2278,12928,36024,12929),
        (2653,14724,36283,14725),(2880,15922,36460,15923))
OLD_HEADER = {7454,8038,9733,9830,10061,12237,13068}
AFTER = {r[-1] for r in CUTS}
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
    for a in ("input","manifest","reference","output"):
        parser.add_argument("--"+a,type=pathlib.Path,required=True)
    a=parser.parse_args()
    need((digest(a.input),digest(a.manifest),digest(a.reference))==PINS,"Exact AP28N input pins required")
    need(fitz.VersionBind=="1.26.6" and fitz.VersionFitz=="1.26.11","Unverified PDF reader")
    a.output.mkdir(exist_ok=False)
    dest=a.output/"manuscript.pdf"
    shutil.copyfile(a.input,dest)
    arrays={}
    with fitz.open(dest) as d,fitz.open(a.reference) as r:
        need(len(d)==2941 and len(r)==3004 and not d.is_repaired and not d.is_encrypted,"Unexpected stock document")
        old,ref=link_rows(d),link_rows(r)
        need(len(old)==7432 and len(ref)==7428,"Not exact rectangle counts")
        keep=[x for x in old if x[0] not in AFTER]
        need([v[1] for v in keep]==[v[1] for v in ref if v[0] not in OLD_HEADER],"Ordered authored actions differ")
        premaps={i:(t,k,xy) for i,t,k,xy in old}
        for p,page,arr,link in CUTS:
            need(d[p-1].xref==page and d.xref_get_key(page,"Annots")==("xref",f"{arr} 0 R"),"Unexpected page annotation array")
            need(d.xref_get_key(link,"Rect")==("array","[72 766.026 540 778.725]"),"Unexpected link rectangle")
            target,n,box=premaps[link]
            need(n==p-1 and target and d[p-1].get_textbox(fitz.Rect(box)).startswith("CHAPTER "),"Not a running header")
            raw=d.xref_object(arr,compressed=True); head=f"[{link} 0 R "
            need(raw.startswith(head) and re.fullmatch(r"\[(?:[1-9]\d* 0 R )*[1-9]\d* 0 R\]",raw),"Unexpected array shape")
            arrays[arr]="["+raw[len(head):]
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
        for n in {0,e.page_count-1,*[p-1 for p,*_ in CUTS],2926,2930,2932}:
            need(d[n].get_pixmap().samples==e[n].get_pixmap().samples,f"Pixels {n+1} changed")
    m=json.loads(a.manifest.read_bytes())
    need(m["outputs"]["manuscript.pdf"]==PINS[0],"Stock manifest disagrees")
    m["outputs"]["manuscript.pdf"]=digest(dest)
    m["pdf_header_link_cleanup"]={"format":1,"input_pdf_sha256":PINS[0],"input_manifest_sha256":PINS[1],
       "comparison_pdf_sha256":PINS[2],"output_pdf_sha256":digest(dest),"removed_annotation_count":len(CUTS),
       "removed_running_header_xrefs":sorted(AFTER),"script":"manuscript/print/repair-ap28n-header-links.py",
       "script_sha256":digest(__file__),"pymupdf":fitz.VersionBind,
       "verification":"Exact respective annotation arrays only; all original unrelated objects and encoded streams, authored link actions/geometry, names, outlines, metadata, and sampled pixels unchanged."}
    (a.output/"sources.json").write_text(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(dest.stat().st_size,digest(dest),digest(a.output/"sources.json"))
if __name__=="__main__":main()
