import docx
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()
table = doc.add_table(rows=2, cols=3)

col_widths_dxa = [2835, 2835, 2835]

tbl = table._tbl
tblGrid = tbl.find(qn('w:tblGrid'))
if tblGrid is not None:
    tbl.remove(tblGrid)
tblGrid = parse_xml(f'<w:tblGrid {nsdecls("w")}/>')
for w in col_widths_dxa:
    col_elm = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{w}"/>')
    tblGrid.append(col_elm)

tblPr = tbl.find(qn('w:tblPr'))
if tblPr is not None:
    tblPr.addnext(tblGrid)
else:
    tbl.insert(0, tblGrid)

for row in table.rows:
    for idx, cell in enumerate(row.cells):
        if idx < len(col_widths_dxa):
            w_dxa = col_widths_dxa[idx]
            tcPr = cell._tc.get_or_add_tcPr()
            for child in list(tcPr):
                if child.tag.endswith('tcW'):
                    tcPr.remove(child)
            tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>')
            tcPr.append(tcW)

doc.save("test_table_widths.docx")
d2 = docx.Document("test_table_widths.docx")
cols = [c.get(f"{{{nsdecls('w').split('=')[1].strip('\"')}}}w") for c in d2.tables[0]._tbl.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}gridCol")]
print("Grid cols in saved doc:", cols)
tcWs = [c.get(f"{{{nsdecls('w').split('=')[1].strip('\"')}}}w") for c in d2.tables[0]._tbl.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tcW")]
print("tcW values in saved doc:", tcWs)
