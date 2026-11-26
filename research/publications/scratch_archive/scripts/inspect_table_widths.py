import docx
import xml.etree.ElementTree as ET

doc_mod = docx.Document("docs/5.docx")
doc_orig = docx.Document("docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx")

ns = {
    'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
}

print(f"Total tables in doc_mod: {len(doc_mod.tables)}")

for t_idx in range(len(doc_mod.tables)):
    tbl_mod = doc_mod.tables[t_idx]._tbl
    tbl_orig = doc_orig.tables[t_idx]._tbl if t_idx < len(doc_orig.tables) else None
    
    # Check if equation table (1 row, 2 cols, has oMath)
    omath = tbl_mod.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    if len(omath) > 0:
        continue # skip equation tables
    
    cols_mod = [c.get(f"{{{ns['w']}}}w") for c in tbl_mod.findall(".//w:gridCol", ns)]
    cols_orig = [c.get(f"{{{ns['w']}}}w") for c in tbl_orig.findall(".//w:gridCol", ns)] if tbl_orig is not None else []
    
    print(f"\n================ TABLE #{t_idx} ================")
    # Find preceding paragraph text to identify the table
    p_prev = tbl_mod.getprevious()
    title = ""
    while p_prev is not None:
        txt = "".join(p_prev.itertext()).strip()
        if "Table " in txt:
            title = txt
            break
        p_prev = p_prev.getprevious()
    print(f"Table Title: {title}")
    print(f"Col widths MOD : {cols_mod}")
    print(f"Col widths ORIG: {cols_orig}")
    
    # Check cell font sizes, alignments, and padding
    for r_idx, row in enumerate(tbl_mod.findall("w:tr", ns)[:2]): # inspect first 2 rows
        r_cells = row.findall("w:tc", ns)
        row_info = []
        for c_idx, cell in enumerate(r_cells):
            tcW = cell.find(".//w:tcW", ns)
            w_val = tcW.get(f"{{{ns['w']}}}w") if tcW is not None else "None"
            jc = cell.find(".//w:jc", ns)
            jc_val = jc.get(f"{{{ns['w']}}}val") if jc is not None else "left"
            sz = cell.find(".//w:sz", ns)
            sz_val = sz.get(f"{{{ns['w']}}}val") if sz is not None else "default"
            txt = "".join(cell.itertext()).strip().encode('ascii', errors='backslashreplace').decode('ascii')
            row_info.append(f"C{c_idx}[w={w_val}, jc={jc_val}, sz={sz_val}]: '{txt[:15]}'")
        print(f"  Row {r_idx}: {row_info}")
