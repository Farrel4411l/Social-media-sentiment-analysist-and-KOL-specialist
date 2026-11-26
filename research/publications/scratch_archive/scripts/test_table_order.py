import docx
from docx.oxml import parse_xml

doc = docx.Document()
p1 = doc.add_paragraph("Paragraph 1 before table")

tbl_xml = """<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
  <w:tblPr><w:tblW w:w="8494" w:type="dxa"/></w:tblPr>
  <w:tr><w:tc><w:p><w:r><w:t>Table content</w:t></w:r></w:p></w:tc></w:tr>
</w:tbl>"""
tbl_elm = parse_xml(tbl_xml)

p_dummy = doc.add_paragraph()
p_dummy._p.addprevious(tbl_elm)

p2 = doc.add_paragraph("Paragraph 2 after table")

doc.save("test_table_order.docx")
print("Saved test_table_order.docx")

# Verify order in body
doc_check = docx.Document("test_table_order.docx")
for child in doc_check._body._body:
    tag = child.tag.split("}")[-1]
    text = child.text if hasattr(child, 'text') else ''
    print(f"Child tag: {tag}")
