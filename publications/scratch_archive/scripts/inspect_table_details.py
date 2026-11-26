import docx

doc = docx.Document("docs/5.docx")
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

for t_idx, table in enumerate(doc.tables):
    tbl = table._tbl
    omath = tbl.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    if len(omath) > 0:
        continue
    
    # Check tblCellMar (cell margins / padding)
    tblCellMar = tbl.find(".//w:tblCellMar", ns)
    mar_info = {}
    if tblCellMar is not None:
        for m in list(tblCellMar):
            mar_info[m.tag.split('}')[-1]] = m.get(f"{{{ns['w']}}}w")
            
    # Check row heights and spacing
    row_heights = []
    for r in tbl.findall("w:tr", ns):
        trH = r.find(".//w:trHeight", ns)
        if trH is not None:
            row_heights.append(trH.get(f"{{{ns['w']}}}val"))
            
    # Check paragraph spacing in cell
    first_cell_p = table.rows[0].cells[0].paragraphs[0]
    p_format = {
        'space_before': first_cell_p.paragraph_format.space_before,
        'space_after': first_cell_p.paragraph_format.space_after,
        'line_spacing': first_cell_p.paragraph_format.line_spacing,
        'font_size': first_cell_p.runs[0].font.size.pt if first_cell_p.runs and first_cell_p.runs[0].font.size else 'None'
    }
    
    print(f"Table #{t_idx}:")
    print(f"  tblCellMar: {mar_info}")
    print(f"  row_heights: {row_heights[:3]} (total {len(row_heights)})")
    print(f"  cell paragraph format: {p_format}")
