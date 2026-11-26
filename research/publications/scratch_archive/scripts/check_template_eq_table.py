import docx
doc = docx.Document('Template JISKa 2025-ENG.docx')
t = doc.tables[1]
print("Table 1 XML:\n", t._tbl.xml)
