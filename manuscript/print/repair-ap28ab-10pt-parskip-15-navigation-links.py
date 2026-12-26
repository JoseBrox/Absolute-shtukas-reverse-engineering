#!/usr/bin/env python3
"""Remove only the separately checked spurious running-header or footer links in AP28AB .45in 10pt 1.5pt paragraph-layout fixed-width A4.

Strongly pinned input artifacts; no automatic removal in any other edition.
Retains all authored body link actions, page contents, and logical destinations.
"""
import argparse, hashlib, json, pathlib, re, shutil
import fitz
PINS = ("68eb3dcbbdc99abeba1a6f94f64d6b0926c5b55919f5e0f5b58bc0436a1594de",
        "8ac12c6e1820fec1ad412d3cbb1d83a976fc85d674c589f387fb9b9a36ebb64c")
# Physical page, page xref, /Annots array xref, and non-body fragment xref.
CUTS = ((271, 3536, 32112, 3537), (304, 3695, 32153, 3696), (612, 5592, 32604, 5593), (1219, 8591, 33385, 8592), (1246, 8730, 33422, 8731), (1752, 11528, 33980, 11529), (1998, 12823, 34205, 12824))
AFTER = {r[-1] for r in CUTS}
PINNED_HEADER_BYTES = {
    3537: ('d0f0dea198a8abb1ae47f34ae1807258bf279d71202e0bdf16689381a73a12da', '6e437ae7c3c2f63df30a8b0ec6ee821e5d6310f857c6987f96875d27b1eed60f'),
    3696: ('3b543adc0c0a11d29c25bb9d701df524ffa3816478ee7f5613f7170f08fc66ae', '6d9b5b6fb69cd1acb5b05e664979d8508ff675db2135427d5897be054dc7d7d5'),
    5593: ('22978361479d78a4a9fdf29e0a70b18177ebf0fbd64c9884e162dd60a68d96a9', '90f742b64d956a4ac1553d0a3788ffa3a87e0712b7f89ea0500458b8f09d8388'),
    8592: ('94b567b9b9aa2d4c03ffef0e603bfc7be40732a7db05ee4c1071473ce4bf412d', '72d7d11871aa0251730d48528965f0590cdc4ed844cf80d00f9f66cebae507ad'),
    8731: ('e36932138019a0f4b182327b3c2aa1bcc1421ae2df6cd567d28f3b8b349e580e', '639b75b032dc0e32c110b499265896fe2d8a6a9052cd15efcc5dfd13f40e333b'),
    11529: ('248c3672b4113e81cec727d2fe759c4d121dfbb7cfab2aff42756c917d994621', '2fc055856f750c3076035ee9228bfb1de82e26cb9206a3c50315b62efd0ee658'),
    12824: ('e3c4537de0c09e7ca637c432246d539af340acd312cea4e0b447b321c05cf061', 'a2dff2c3e01596b7b6a28f8a18f64fe26aba458e7b8713588200d90d24c041fc'),
}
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
    need((digest(a.input),digest(a.manifest))==PINS,"Exact AP28AB .45in 10pt 1.5pt paragraph-layout fixed-width A4 input pins required")
    need(fitz.VersionBind=="1.26.6" and fitz.VersionFitz=="1.26.11","Unverified PDF reader")
    a.output.mkdir(exist_ok=False)
    dest=a.output/"manuscript.pdf"
    shutil.copyfile(a.input,dest)
    arrays={}
    with fitz.open(dest) as d:
        need(len(d)==2303 and not d.is_repaired and not d.is_encrypted,"Unexpected stock document")
        old=link_rows(d)
        need(len(old)==7702,"Not exact rectangle counts")
        keep=[x for x in old if x[0] not in AFTER]
        need(len(keep)==7695,"Unexpected link coverage")
        premaps={i:(t,k,xy) for i,t,k,xy in old}
        for p,page,arr,link in CUTS:
            need(d[p-1].xref==page and d.xref_get_key(page,"Annots")==("xref",f"{arr} 0 R"),"Unexpected page annotation array")
            footer=link==FOOTER
            rect="[275.394 13.267 303.157 25.966]" if footer else "[55.276 825.14 523.276 836.738]"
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
                 and 30<premaps[j][2][1]<815 for j in brackets),"Not an exact continuation")
            raw=d.xref_object(arr,compressed=True)
            need(tuple(hashlib.sha256(t.encode()).hexdigest() for t in (raw,action[1]))==PINNED_HEADER_BYTES[link],
                 "Unexpected exact running-header array or action")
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
        for n in {0,e.page_count-1,*[p-1 for p,*_ in CUTS],2290,2291,2292,2293,2294,2295,2296,2297,2298,2299,2300,2301}:
            need(d[n].get_pixmap().samples==e[n].get_pixmap().samples,f"Pixels {n+1} changed")
    m=json.loads(a.manifest.read_bytes())
    need(m["outputs"]["manuscript.pdf"]==PINS[0],"Stock manifest disagrees")
    m["outputs"]["manuscript.pdf"]=digest(dest)
    m["pdf_header_link_cleanup"]={"format":1,"input_pdf_sha256":PINS[0],"input_manifest_sha256":PINS[1],
       "output_pdf_sha256":digest(dest),"removed_annotation_count":len(CUTS),
       "removed_running_header_xrefs":sorted(AFTER-{FOOTER}),"removed_running_footer_xrefs":[],"script":"manuscript/print/repair-ap28ab-10pt-parskip-15-navigation-links.py",
       "script_sha256":digest(__file__),"pymupdf":fitz.VersionBind,
       "verification":"Exact respective annotation arrays only; all original unrelated objects and encoded streams, authored link actions/geometry, names, outlines, metadata, and sampled pixels unchanged."}
    (a.output/"sources.json").write_text(json.dumps(m,ensure_ascii=False,sort_keys=True,indent=2)+"\n",encoding="utf-8")
    print(dest.stat().st_size,digest(dest),digest(a.output/"sources.json"))
if __name__=="__main__":main()
