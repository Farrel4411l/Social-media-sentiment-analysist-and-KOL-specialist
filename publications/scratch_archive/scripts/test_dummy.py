import docx
from docx.oxml import parse_xml

doc = docx.Document()
doc.add_paragraph('Line before')
tbl_xml = '<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:tr><w:tc><w:p><w:r><w:t>Table</w:t></w:r></w:p></w:tc></w:tr></w:tbl>'
tbl_elm = parse_xml(tbl_xml)
p_dummy = doc.add_paragraph()
p_dummy._p.addprevious(tbl_elm)
p_dummy._p.getparent().remove(p_dummy._p)
doc.add_paragraph('Line after')
doc.save('test_dummy_clean.docx')

d2 = docx.Document('test_dummy_clean.docx')
for i, el in enumerate(d2._body._body):
    tag = el.tag.split('}')[-1]
    txt = getattr(el, 'text', '') or ''
    print(f'{i}: {tag} -> {txt.strip()}')
