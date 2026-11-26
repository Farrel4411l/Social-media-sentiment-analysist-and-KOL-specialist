import docx
from docx.oxml import parse_xml

doc = docx.Document()

# Equation 1: kappa = (P_o - P_e) / (1 - P_e)
eq1_omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
  <m:r><m:t>κ=</m:t></m:r>
  <m:f>
    <m:num>
      <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>o</m:t></m:r></m:sub></m:sSub>
      <m:r><m:t>−</m:t></m:r>
      <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>e</m:t></m:r></m:sub></m:sSub>
    </m:num>
    <m:den>
      <m:r><m:t>1−</m:t></m:r>
      <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>e</m:t></m:r></m:sub></m:sSub>
    </m:den>
  </m:f>
</m:oMath>"""

p = doc.add_paragraph()
p._p.append(parse_xml(eq1_omml))
doc.save("test_eq1.docx")
print("Saved test_eq1.docx successfully")
