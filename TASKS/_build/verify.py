"""Check notebook source and results, numerical exports, Word tables and archive contents."""
import csv, base64, json, math, sys, zipfile
from pathlib import Path
import nbformat
from docx import Document
from PIL import Image
from reports import rows_for, parts, render
from build import build, here
import hashlib

def values_equal(csv_value, observed):
    if isinstance(observed,(int,float)):
        return math.isclose(float(csv_value),observed,rel_tol=1e-6,abs_tol=1e-12)
    return csv_value==str(observed)

def calculations(i,m):
    t=m["tables"]
    if i==1:
        assert len(t["trips"])==10 and all(r["Fare (Rs.)"]==30*r["Distance (km)"]+50 for r in t["trips"])
        assert len(t["loss"])==1000 and t["prediction"][-1]["Absolute error"]<0.1
        for r in t["training"]:assert abs(r["Prediction"]-12.5*r["Weight"]-r["Bias"])<0.0001
    if i==2:
        sig=lambda x:1/(1+math.exp(-x))
        assert abs(t["forward"][-1]["Sigmoid"]-sig(sig(1)-sig(.5)))<1e-7
        assert all(0<=r["Test accuracy"]<=1 for r in t["accuracy"])
    if i==3:
        assert sum(r["Parameters"] for r in t["parameters"])==109386
        assert all(len(t[f"batch_{k}_history"])==5 for k in (64,256))
        assert all(0<=r["Accuracy"]<=1 for r in t["comparison"])
    if i==4:
        for r in t["thresholds"]:
            assert sum(r[k] for k in ["TN","FN","TP","FP"])==114
            assert math.isclose(r["Recall"],r["TP"]/42)
            assert math.isclose(m["accuracy"][str(r["Cutoff"])],(r["TN"]+r["TP"])/114)
    if i==5:
        assert all(sum(r.values())==1 for r in t["one_hot"])
        assert sum(r["Parameters"] for r in t["parameters"])==275
        assert len(t["training"])==100
        assert sum(r[f"Pred {j}"] for j,r in enumerate(t["confusion"]))/36==m["accuracy"]
        for r in t["probabilities"]:
            prob=[r[f"P({k})"] for k in range(3)]
            assert abs(sum(prob)-1)<1e-5 and prob.index(max(prob))==r["Prediction"]
    if i==6:
        assert [list(r.values()) for r in t["edges"]]==[[30,30,0]]*3
        assert [list(r.values()) for r in t["pool"]]==[[6,5],[8,9]]
        assert sum(r["Parameters"] for r in t["layers"])==18816
    if i==7:
        cm=t["confusion"]
        assert sum(sum(x for x in r.values() if isinstance(x,int)) for r in cm)==10000
        assert abs(sum(r[r["Actual"]] for r in cm)/10000-t["comparison"][0]["Accuracy"])<1e-6
        assert len(t["mistakes"])==5 and all(r["Actual"]!=r["Predicted"] for r in t["mistakes"])
        assert len(t["cnn_history"])==len(t["mlp_history"])==5
        pairs=max(a[b["Actual"]]+b[a["Actual"]] for a in cm for b in cm if a!=b)
        assert str(pairs) in m["findings"]["C"]
    if i==8:
        assert len(t["columns"])==15 and all(r["Present"]+r["Missing"]==891 for r in t["columns"])
        assert m["duplicates"]==107
    if i==9:
        q1,q3,iqr,lo,hi,_,_=[r["Value"] for r in t["limits"]]
        assert math.isclose(iqr,q3-q1) and math.isclose(lo,q1-1.5*iqr) and math.isclose(hi,q3+1.5*iqr)
        assert sum(r["Rows"] for r in t["shapes"])==784 and len(t["features"])==11
    if i==10:
        assert sum(r["Total"] for r in t["counts"])==1000
        assert all(r["Normal"]==r["Fraud"] for r in t["recall"][1:])
        assert m["augmented_images"]==8
    if i==11:
        assert len(t["rules"])==10
        assert all(a["Text"][-50:]==b["Text"][:50] for a,b in zip(t["chunks"],t["chunks"][1:]))
        assert "75%" in t["retrieval"][0]["Text"]
        for r in t["retrieval"]:assert abs(r["Score"]-t["scores"][0]["Chunk "+str(r["Chunk"])])<1e-5
    if i==12:
        assert len(t["evaluation"])==5 and m["correct"]==5 and m["baseline_correct"]==2
        assert t["cutoff"][-1]["Bus query answer"]=="Unknown"

def verify(i):
    folder, ref=build(i)
    out=folder/"outputs"
    bookpath=next(folder.glob("*.ipynb"))
    book=nbformat.read(bookpath,4)
    nbformat.validate(book)
    assert [c.source for c in book.cells]==[c.source for c in ref.cells]
    cells=book.cells[1::2]
    for n,c in enumerate(cells,1):
        compile(c.source,"cell","exec")
        assert c.execution_count==n and c.outputs and not any(o.output_type=="error" for o in c.outputs)
    outputs=[o for c in cells for o in c.outputs]
    png=[base64.b64decode(o.data["image/png"]) for o in outputs if "image/png" in o.get("data",{})]
    stdout="".join(o.get("text","") for o in outputs)
    metrics=json.loads((out/"metrics.json").read_text(encoding="utf8"))
    calculations(i,metrics)
    md=(out/"RESULTS.md").read_text(encoding="utf8")
    document=Document(bookpath.with_suffix(".docx"))
    body="\n".join(p.text for p in document.paragraphs)
    for line in list(metrics["findings"].values())+[metrics["conclusion"]]:
        assert line in md and line in body and line in stdout, (i,line)
    keys=metrics["tables"]
    for key,expected in keys.items():
        with (out/f"tables/{key}.csv").open(encoding="utf8",newline="") as f:
            rows=list(csv.DictReader(f))
        assert len(rows)==len(expected)>0
        for row,e in zip(rows,expected):
            assert row.keys()==e.keys()
            for k,v in e.items():assert values_equal(row[k],v),(i,key,k,row[k],v)
    actual=[[[c.text for c in row.cells] for row in tab.rows] for tab in document.tables[1:]]
    expected=[[[render(v) for v in row] for row in rows_for(metrics,key)] for a,b,t,f in parts[i] for key in t.split()]
    assert actual==expected,(i,"report tables")
    with zipfile.ZipFile(bookpath.with_suffix(".docx")) as z:
        images=[z.read(p) for p in z.namelist() if p.startswith("word/media/")]
        assert b"Aspose" not in z.read("word/document.xml")
    figures={}
    for key in metrics["figures"]:
        path=out/f"figures/{key}.png"
        with Image.open(path) as img:
            assert min(img.size)>100
            img.verify()
        figures[key]=path.read_bytes()
    assert all(x in figures.values() for x in png)
    assert all(figures[k] in png for k in figures if k not in ("chat","check"))
    for a,b,t,f in parts[i]:
        for key in f.split():assert figures[key] in images,(i,key)
    archive=folder/(bookpath.stem+"_outputs.zip")
    with zipfile.ZipFile(archive) as z:
        assert z.testzip() is None
        files=[p for p in out.rglob("*") if p.is_file()]
        assert set(z.namelist())=={p.relative_to(folder).as_posix() for p in files}
        for p in files:assert z.read(p.relative_to(folder).as_posix())==p.read_bytes()
    print(f"{i:02}   {len(cells)} cells   {len(figures)} figures   {len(keys)} CSVs   {len(files)} archived files   PASS")
    return [i,len(cells),len(figures),len(keys),len(files)]

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Run without -O so that all checks are active")
    rows=[verify(i) for i in range(1,13)]
    with (here.parent/"verification.csv").open("w",newline="",encoding="utf8") as f:
        writer=csv.writer(f)
        writer.writerow(["Task","Executed cells","Figures","CSV tables","Archived files","Status"])
        for row in rows:writer.writerow(row+["PASS"])

