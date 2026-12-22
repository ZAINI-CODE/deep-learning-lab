"""Build self-contained notebooks and run their Python cells in order."""
from pathlib import Path
import base64, contextlib, io, os, sys, json, re, traceback
import nbformat as nb

here = Path(__file__).resolve().parent
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("TF_ENABLE_ONEDNN_OPTS", "0")
os.environ.setdefault("GRADIO_ANALYTICS_ENABLED", "False")

def build(i):
    task = f"LabTask{i:02}"
    target = here.parent / task
    target.mkdir(exist_ok=True)
    title, objective, data, labels, packages, imports, a,b,c = (here / f"{i:02}.txt").read_text(encoding="utf8").split("\n---\n")
    libs = "numpy pandas matplotlib seaborn " + packages
    start = f"task = {i}\ntitle = {title!r}\nobjective = {objective!r}\npackages = {libs.split()!r}\n"
    start += (here / "common.txt").read_text(encoding="utf8") + "\n" + imports
    start += '\nprint(title, metrics["packages"])'
    book = nb.v4.new_notebook(metadata={"kernelspec":{"name":"python3","display_name":"Python 3","language":"python"}})
    md, code = nb.v4.new_markdown_cell, nb.v4.new_code_cell
    book.cells = [md(f"# Lab Task {i:02} · {title}\n\n**Objective**  \n{objective}\n\n**Input**  \n{data}\n\n**Required libraries**  \n{', '.join(libs.split())}.\n\nRun from this task’s folder. Install missing packages from the repository requirements before starting."),code(start.strip())]
    for part, label, src in zip("ABC",labels.split("|"),[a,b,c]):
        book.cells += [md(f"## Part {part} · {label}"),code(src.strip())]
    book.cells += [md("## Save results and create the output ZIP"),code((here/"finish.txt").read_text(encoding="utf8"))]
    return target, book

def run(i):
    target, book = build(i)
    os.chdir(target)
    print("Running", target.name,flush=True)
    scope={"__name__":"__main__"}
    import matplotlib.pyplot as plt
    if i in [1,2,3,4,5,6,7,10] and "tensorflow" not in sys.modules:
        import tensorflow as tf
        tf.config.threading.set_intra_op_parallelism_threads(6)
        tf.config.threading.set_inter_op_parallelism_threads(2)
    for j,cell in enumerate(book.cells[1::2],1):
        buf=io.StringIO()
        def flush():
            if buf.tell():
                cell.outputs.append(nb.v4.new_output("stream",name="stdout",text=buf.getvalue()))
                buf.seek(0)
                buf.truncate()
        def show():
            flush()
            key=scope["metrics"]["figures"][-1]
            png=(target/"outputs"/"figures"/(key+".png")).read_bytes()
            cell.outputs.append(nb.v4.new_output("display_data",data={"image/png":base64.b64encode(png).decode()}))
        plt.show=show
        with contextlib.redirect_stdout(buf):
            exec(compile(cell.source,f"{target.name} cell {j}","exec"),scope)
        flush()
        assert cell.outputs, j
        cell.execution_count=j
        print("Cell",j,"complete",flush=True)
    nb.validate(book)
    nb.write(book,target/f"Fa-23-BSCS-530_{target.name}.ipynb")
    print(scope["conclusion"],flush=True)
    if i==12:
        scope["demo"].close()

if __name__=="__main__":
    for n in list(map(int,sys.argv[1:])) or range(1,13):
        try:
            run(n)
        except Exception:
            traceback.print_exc()
            sys.exit(1)

