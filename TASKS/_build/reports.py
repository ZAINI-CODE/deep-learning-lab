"""Build the individual LGU Word reports from executed notebooks and metrics."""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement as E
from docx.oxml.ns import qn
from PIL import Image
import json,sys, re
base=Path(__file__).resolve().parent
root=base.parent
# Each part selects an excerpt from that cell, then tables and figures from the same run.
parts={
1:[("km = tf.range",7,"trips",""),("model = keras",7,"training",""),("actual =",2,"prediction","loss")],
2:[("single =",3,"accuracy","boundaries"),("def sigmoid",7,"forward",""),("v =",2,"relu","")],
3:[("x_train = x_train",2,"samples","digits"),("def digit_model",5,"parameters",""),("for batch",7,"comparison","batch_64_curves batch_256_curves")],
4:[("y = 1",7,"classes",""),("model = keras",5,"tumour_history","tumour_curves"),("for threshold",4,"thresholds report_0.5 report_0.3","threshold_0.5 threshold_0.3")],
5:[("scaler =",5,"one_hot",""),("model = keras",4,"parameters",""),("history =",5,"probabilities","confusion")],
6:[("image =",7,"edges","edges"),("model = keras",3,"layers",""),("features =",2,"pool","check")],
7:[("cnn = keras",6,"layers",""),("for name, net",5,"comparison","cnn_curves mlp_curves"),("pairs =",4,"","confusion mistakes")],
8:[("df = sns",6,"columns summary",""),("for ax, col",5,"rates","distributions survival"),("corr =",2,"","correlation")],
9:[("clean =",7,"cleaning",""),("q1, q3",5,"limits","fares"),("train = pd.get_dummies",6,"shapes features","")],
10:[("X, y = make",5,"counts",""),("for sampler",8,"recall",""),("photo =",6,"","augmented")],
11:[("chunks =",5,"rules chunks",""),("def embed",7,"scores","similarity"),("index =",5,"retrieval","")],
12:[("template =",7,"prompt",""),("def chat",3,"","chat"),("tests =",3,"evaluation cutoff","")]}
methods={
1:"I used all ten trips in each update. I saved the same neuron after 100 and 1,000 epochs so the comparison changes only the training time.",
2:"I trained both models for 80 epochs on the same split. I drew the probability 0.5 boundary and checked a separate two-neuron example by hand.",
3:"I reshaped each image into a vector and trained the same network twice. Both runs started from the same seed and kept 10% of training images for validation.",
4:"I used an 80/20 stratified split and kept the test set fixed. I applied both cutoffs to the same predicted probabilities.",
5:"I split the records by class, standardized each feature and trained for 100 epochs. The largest of the three output probabilities selects the class.",
6:"I slid the kernel across the image without flipping it, as in a CNN. I checked the sizes in Keras and grouped the second input into four non-overlapping blocks.",
7:"I divided pixels by 255 and used the same split and batch size of 128 for both models. I counted errors in both directions for each pair of labels.",
8:"I inspected the raw data before filling gaps. For each group, the mean of the binary survival label is the fraction who survived.",
9:"I removed repeated records before the 80/20 stratified split. All estimated values, including the fare limits, came from the training rows.",
10:"I compared three logistic regressions on the same 200 test records. Only the training data changed. The image exercise uses a separate dataset.",
11:"I cut the text into overlapping windows and averaged MiniLM token vectors while excluding padding. FAISS ranks the normalized vectors by inner product.",
12:"I rebuilt the Task 11 index, retrieved three chunks and scored complete rules inside them. With retrieval off, the extractor receives no source text."}
def text(r,size=12,bold=False,face="Times New Roman"):
    r.font.name=face
    r.font.size=Pt(size)
    r.font.bold=bold
    r.font.color.rgb=RGBColor.from_string("000000")
    return r

def render(v):
    if isinstance(v,float):
        if v==int(v):return str(int(v))
        if abs(v)<0.0001:return f"{v:.3g}"
        return f"{v:.6f}".rstrip("0").rstrip(".")
    return str(v)

def addtable(doc,rows,weights=None,size=11,cover=False):
    t=doc.add_table(rows=0,cols=len(rows[0]))
    t.autofit=False
    t.alignment=1
    weights=weights or [1]*len(rows[0])
    for col,w in zip(t.columns,weights):col.width=Inches((5.8 if cover else 6.64)*w/sum(weights))
    bd=E("w:tblBorders")
    for k in ("bottom","top","left","right","insideV","insideH"):
        el=E("w:"+k)
        for key,val in (("val","single"),("sz","5"),("color","93ABA6")):el.set(qn("w:"+key),val)
        bd.append(el)
    t._tbl.tblPr.append(bd)
    for i,row in enumerate(rows):
        cells=t.add_row().cells
        for j,(cell,v) in enumerate(zip(cells,row)):
            p=cell.paragraphs[0]
            p.paragraph_format.space_before=Pt(5 if cover else 2)
            p.paragraph_format.space_after=Pt(5 if cover else 2)
            p.paragraph_format.line_spacing=1
            if isinstance(v,(float,int)):p.alignment=2
            text(p.add_run(render(v)),size,(j==0 if cover else i==0))
            bg=E("w:shd")
            bg.set(qn("w:fill"),"C6E3D9" if (j==0 if cover else i==0) else ("F1F7F5" if i%2 else "FFFFFF"))
            cell._tc.get_or_add_tcPr().append(bg)
        tr=cells[0]._tc.getparent().get_or_add_trPr()
        tr.append(E("w:cantSplit"))
        if not i and not cover:tr.append(E("w:tblHeader"))
    return t

def rows_for(m,key):
    records=m["tables"][key]
    cols=list(records[0])
    if key=="tumour_history":records=[records[i] for i in [0,4,9,14,19]]
    if key=="summary":cols=["Variable","count","mean","std","min","50%","max"]
    if key.startswith("report_"):records=records[:2]
    if key=="scores":cols=["Question","Chunk 1","Chunk 2","Chunk 3"]
    if key=="retrieval":cols=["Chunk","Score","Text"]
    if key=="comparison" and len(cols)==2:pass
    if key=="thresholds":cols=["Cutoff","TN","FP","FN","TP","Recall"]
    def val(k,v):
        if k in ["Accuracy","Test accuracy","Recall","Survival"]:return f"{v:.2%}"
        if key=="summary" and isinstance(v,float):return f"{v:.2f}"
        if key.startswith("report_") and isinstance(v,float):return round(v,3)
        if key=="scores" and isinstance(v,float):return round(v,4)
        return v
    return [cols]+[[val(k,r[k]) for k in cols] for r in records]

def report(i):
    folder=root/f"LabTask{i:02}"
    book=next(folder.glob("*.ipynb"))
    cells=json.loads(book.read_text(encoding="utf8"))["cells"]
    m=json.loads((folder/"outputs/metrics.json").read_text(encoding="utf8"))
    title,objective,data,labels=(base/f"{i:02}.txt").read_text(encoding="utf8").split("\n---\n")[:4]
    runtime = "Google Colab" if json.loads(book.read_text(encoding="utf8"))["metadata"].get("execution_host") == "Google Colab" else m["platform"]
    d=Document()
    d.core_properties.author="Muhammad Zain"
    d.core_properties.title=title
    s=d.sections[0]
    s.page_height=Inches(11.69);s.page_width=Inches(8.27)
    s.top_margin=Inches(.83);s.bottom_margin=Inches(.72)
    s.left_margin=s.right_margin=Inches(.8)
    s.header_distance=s.footer_distance=Inches(.35)
    s.different_first_page_header_footer=True
    text(s.header.paragraphs[0].add_run(f"Muhammad Zain     /     Fa-23/BSCS/530                                       Lab Task {i:02}"),10,True)
    foot=s.footer.paragraphs[0];foot.alignment=2
    text(foot.add_run("Lahore Garrison University       /       "),10)
    page=E("w:fldSimple");page.set(qn("w:instr"),"PAGE");foot._p.append(page)
    st=d.styles["Normal"];text(st)
    st.paragraph_format.space_after=Pt(5);st.paragraph_format.line_spacing=1.05
    for key in ["Heading 1","Heading 2"]:
        style=d.styles[key];text(style,15,True)
        style.paragraph_format.space_before=Pt(6);style.paragraph_format.space_after=Pt(5)
        for k in ["asciiTheme","hAnsiTheme"]:style.element.rPr.rFonts.attrib.pop(qn("w:"+k),None)
    def centered(t,sz,b,space):
        a=d.add_paragraph();a.alignment=1;a.paragraph_format.space_before=Pt(space)
        text(a.add_run(t),sz,b)
        return a
    centered("",12,False,16).add_run().add_picture(str(root.parent/"docs/images/lgu.png"),width=Inches(1.26))
    centered("LAHORE GARRISON UNIVERSITY",15,True,6)
    centered("Department of Computer Science",13,False,0)
    centered(f"LAB TASK {i:02}",15,True,17)
    centered(title,15,True,3)
    centered("Deep Learning Lab",13,False,2).runs[0].italic=True
    d.add_paragraph()
    addtable(d,[["Student name","Muhammad Zain"],["Roll number","Fa-23/BSCS/530"],["Section / semester","L / 7th"],["Course","Deep Learning Lab"],["Course instructor","Miss Farwa Khan"],["Lab task / marks available",f"{i:02} / 10"],["Execution environment",f"{runtime}, Python {m['python']}"]],[1.15,1.65],12,True)
    centered(f"Notebook and output archive\n{book.stem}.ipynb\n{book.stem}_outputs.zip",11,False,22)
    for j,(part,label,plan) in enumerate(zip("ABC",labels.split("|"),parts[i])):
        cue,count,tables,figs=plan
        if not j:
            d.add_heading("Objective",1).paragraph_format.page_break_before=True
            d.add_paragraph(objective)
            for name,desc in [("Problem. ",data),("Method. ",methods[i])]:
                p=d.add_paragraph();text(p.add_run(name),12,True);text(p.add_run(desc))
        head=d.add_heading(f"Part ({part.lower()})   {label}",1)
        if j:head.paragraph_format.page_break_before=True
        lines="".join(cells[3+2*j]["source"]).splitlines()
        begin=next(n for n,l in enumerate(lines) if l.startswith(cue))
        excerpt="\n".join(lines[begin:begin+count]).strip()
        p=d.add_paragraph()
        p.paragraph_format.space_before=Pt(4);p.paragraph_format.space_after=Pt(7)
        p.paragraph_format.line_spacing=1.05
        shade=E("w:shd");shade.set(qn("w:fill"),"EFF3F4");p._p.get_or_add_pPr().append(shade)
        text(p.add_run(excerpt),9,False,"Consolas")
        d.add_paragraph(m["findings"][part])
        for key in tables.split():
            caption={"tumour_history":"Training and validation at selected epochs","summary":"Selected descriptive statistics","cutoff":"Bus question at two score cutoffs","one_hot":"First three training labels","report_0.5":"Class report at 0.5","report_0.3":"Class report at 0.3","chunks":"Three overlapping chunks","retrieval":"Attendance search in rank order"}.get(key,key.replace("_"," ").capitalize())
            if key=="thresholds":caption="Rows use benign as negative and malignant as positive"
            p=d.add_paragraph();p.paragraph_format.space_before=Pt(4);p.paragraph_format.keep_with_next=True
            text(p.add_run(caption),12,True)
            rows=rows_for(m,key)
            widths={"rules":[1],"chunks":[1,7],"retrieval":[1,1.2,6],"evaluation":[2,1.2,3.4],"cutoff":[1,4],"scores":[3,1,1,1],"comparison":None,"features":[2,1.6,1.6],"recall":[2.2,1,1,1],"summary":[1.5,1,1,1,1,1,1],"layers":[2,1.75,1.2],"columns":[1.5,1,1,1],"cleaning":[1.5,1,1.5,1.4]}.get(key)
            addtable(d,rows,widths,10 if key in ["rules","chunks","summary","columns","retrieval","tumour_history","thresholds","report_0.5","report_0.3","training"] else 11)
        if i==4 and j==2:
            a=d.add_paragraph();a.alignment=1
            for name in figs.split():a.add_run().add_picture(str(folder/f"outputs/figures/{name}.png"),width=Inches(3.05))
            figs=""
        for name in figs.split():
            path=folder/f"outputs/figures/{name}.png"
            with Image.open(path) as im:ratio=im.width/im.height
            cap={"digits":2.33,"confusion":3.6,"mistakes":1.55,"distributions":3.25,"survival":1.9,"edges":2.1,"chat":4.0,"similarity":2.0,"check":3.6,"boundaries":2.7}.get(name,3.5)
            a=d.add_paragraph();a.alignment=1;a.paragraph_format.space_before=Pt(5)
            a.add_run().add_picture(str(path),width=Inches(min(6.5,cap*ratio)))
        if j==2:
            d.add_heading("Conclusion",2)
            d.add_paragraph(m["conclusion"])
    d.save(book.with_suffix(".docx"))
    print(folder.name,"report built")
if __name__=="__main__":
    for i in list(map(int,sys.argv[1:])) or range(1,13):report(i)

