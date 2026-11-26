import docx
doc = docx.Document('Template JISKa 2025-ENG.docx')
t = doc.tables[1]
with open('template_eq_table.xml', 'w', encoding='utf-8') as f:
    f.write(t._tbl.xml)
print("Saved template_eq_table.xml")
