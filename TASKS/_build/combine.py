"""Combine all task reports without changing their tables or image bytes."""
from pathlib import Path
from copy import deepcopy
from io import BytesIO
from docx import Document
from docx.oxml.ns import qn

root = Path(__file__).resolve().parents[2]
paths = sorted((root / "TASKS").glob("LabTask??/*.docx"))
assert len(paths) == 12
doc = Document(paths[0])
body = doc._element.body
doc.core_properties.title = "Deep Learning Lab – Tasks 01 to 12"
doc.sections[0].header.paragraphs[0].runs[0].text = "Muhammad Zain     /     Fa-23/BSCS/530                                    Deep Learning Lab"
for index, path in enumerate(paths[1:], 2):
    source = Document(path)
    source.paragraphs[0].paragraph_format.page_break_before = True
    for item in list(source._element.body)[:-1]:
        element = deepcopy(item)
        for node in element.xpath(".//a:blip"):
            image = source.part.related_parts[node.get(qn("r:embed"))].blob
            rid, _ = doc.part.get_or_add_image(BytesIO(image))
            node.set(qn("r:embed"), rid)
        body.insert(len(body)-1, element)
for i, node in enumerate(body.xpath(".//wp:docPr"),1):
    node.set("id", str(i))
target = root / "All Lab Reports.docx"
doc.save(target)
merged = Document(target)
assert [p.text for p in merged.paragraphs] == [p.text for path in paths for p in Document(path).paragraphs]
assert sum(bool(p.paragraph_format.page_break_before) for p in merged.paragraphs)==47
assert len(merged.inline_shapes)==sum(len(Document(p).inline_shapes) for p in paths)
print(len(merged.tables), "tables and",len(merged.inline_shapes),"images")

