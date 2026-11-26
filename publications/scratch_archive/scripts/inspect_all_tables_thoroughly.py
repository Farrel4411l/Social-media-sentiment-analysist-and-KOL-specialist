import docx

doc = docx.Document("docs/6.docx")
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

for t_idx, table in enumerate(doc.tables):
    tbl = table._tbl
    omath = tbl.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    if len(omath) > 0:
        continue
    
    # Preceding title
    p_prev = tbl.getprevious()
    cap = ""
    while p_prev is not None:
        t = "".join(p_prev.itertext()).strip()
        if "Table " in t:
            cap = t
            break
        p_prev = p_prev.getprevious()
        
    print(f"\n=======================================================")
    print(f"Table index {t_idx}: {cap}")
    print(f"Rows: {len(table.rows)}, Cols: {len(table.columns)}")
    cols = [c.get(f"{{{ns['w']}}}w") for c in tbl.findall(".//w:gridCol", ns)]
    print(f"GridCol: {cols}")
    for r_idx in range(min(len(table.rows), 3)):
        cells_t = [f"'{c.text.strip()[:20].encode('ascii', errors='backslashreplace').decode('ascii')}'" for c in table.rows[r_idx].cells]
        print(f"  Row {r_idx} ({len(table.rows[r_idx].cells)} cells): {cells_t}")
