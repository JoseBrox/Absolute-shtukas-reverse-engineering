#!/usr/bin/env python3
"""Remove only the separately checked spurious running-header or footer links in AP28P fixed-width A4.

Strongly pinned input artifacts; no automatic removal in any other edition.
Retains all authored body link actions, page contents, and logical destinations.
"""
import argparse, hashlib, json, pathlib, re, shutil
import fitz
PINS = ("03a718aae48fe4568964c2fcba62333a7f4d8918ff80c675d2dd0cbdb9da2a15",
        "6ce53144828429bae035bec288ddd5371a55d91986bc4ecd2581ce26df0d38c3")
# Physical page, page xref, /Annots array xref, and non-body fragment xref.
CUTS = ((49,2125,33068,2126),(1168,7690,34379,7691),(1272,8214,34500,8215),
        (1735,10556,35053,10557),(2077,12255,35356,12256),
        (2765,15776,35888,15795),(2766,15798,35890,15799))
AFTER = {r[-1] for r in CUTS}
FOOTER = 15795
COMPOUND_HEADER = 15799
ADDRESSES = {FOOTER:(15794,15800),COMPOUND_HEADER:(15794,15800)}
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
    need((digest(a.input),digest(a.manifest))==PINS,"Exact AP28P fixed-width A4 input pins required")
    need(fitz.VersionBind=="1.26.6" and fitz.VersionFitz=="1.26.11","Unverified PDF reader")
    a.output.mkdir(exist_ok=False)
    dest=a.output/"manuscript.pdf"
    shutil.copyfile(a.input,dest)
    arrays={}
    with fitz.open(dest) as d:
        need(len(d)==2768 and not d.is_repaired and not d.is_encrypted,"Unexpected stock document")
        old=link_rows(d)
        need(len(old)==7493,"Not exact rectangle counts")
        keep=[x for x in old if x[0] not in AFTER]
        need(len(keep)==7486,"Unexpected link coverage")
        premaps={i:(t,k,xy) for i,t,k,xy in old}
        for p,page,arr,link in CUTS:
            need(d[p-1].xref==page and d.xref_get_key(page,"Annots")==("xref",f"{arr} 0 R"),"Unexpected page annotation array")
            footer=link==FOOTER
            rect="[275.394 13.267 303.157 25.966]" if footer else "[55.276 815.916 523.276 828.615]"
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
        for n in {0,e.page_count-1,*[p-1 for p,*_ in CUTS],2754,2756,2759}:
            need(d[n].get_pixmap().samples==e[n].get_pixmap().samples,f"Pixels {n+1} changed")
    m=json.loads(a.manifest.read_bytes())
    need(m["outputs"]["manuscript.pdf"]==PINS[0],"Stock manifest disagrees")
    m["outputs"]["manuscript.pdf"]=digest(dest)
    m["pdf_header_link_cleanup"]={"format":1,"input_pdf_sha256":PINS[0],"input_manifest_sha256":PINS[1],
       "output_pdf_sha256":digest(dest),"removed_annotation_count":len(CUTS),
       "removed_running_header_xrefs":sorted(AFTER-{FOOTER}),"removed_running_footer_xrefs":[FOOTER],"script":"manuscript/print/repair-ap28p-a4-navigation-links.py",
       "script_sha256":digest(__file__),"pymupdf":fitz.VersionBind,
       "verification":"Exact respective annotation arrays only; all original unrelated objects and encoded streams, authored link actions/geometry, names, outlines, metadata, and sampled pixels unchanged."}
    (a.output/"sources.json").write_text(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(dest.stat().st_size,digest(dest),digest(a.output/"sources.json"))
if __name__=="__main__":main()
