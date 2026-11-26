import docx
doc = docx.Document('Template JISKa 2025-ENG.docx')
print('Total tables in template:', len(doc.tables))
for i, t in enumerate(doc.tables):
    print(f'Table {i}: rows={len(t.rows)}, cols={len(t.columns)}')
    for r in t.rows:
        print('  row:', [c.text.strip() for c in r.cells])
