import docx

doc = docx.Document("docs/5.docx")
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

for t_idx, table in enumerate(doc.tables):
    tbl = table._tbl
    omath = tbl.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    if len(omath) > 0:
        continue
    
    cant_splits = tbl.findall(".//w:cantSplit", ns)
    tbl_headers = tbl.findall(".//w:tblHeader", ns)
    align = tbl.find(".//w:jc", ns)
    align_val = align.get(f"{{{ns['w']}}}val") if align is not None else "default"
    
    print(f"Table #{t_idx}: cantSplit count={len(cant_splits)}, tblHeader count={len(tbl_headers)}, jc={align_val}")
