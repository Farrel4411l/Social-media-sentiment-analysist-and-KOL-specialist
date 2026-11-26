import docx
from docx.oxml import parse_xml

doc = docx.Document()
xml_test = """<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
  <m:oMathPara>
    <m:oMath>
      <m:r><m:t>x = 1</m:t></m:r>
    </m:oMath>
  </m:oMathPara>
</w:p>"""

p = parse_xml(xml_test)
doc._body._body.append(p)
doc.save("test_math.docx")
print("Saved test_math.docx successfully")
