import docx

doc = docx.Document('docs/SKANIKA_Manuscript_Indo.docx')
for i, t in enumerate(doc.tables):
    rows = len(t.rows)
    cols = len(t.columns)
    first_cell = t.rows[0].cells[0].text.strip().replace('\n', ' ')[:60]
    print(f"Table {i+1}: {rows}x{cols} | {first_cell}")
