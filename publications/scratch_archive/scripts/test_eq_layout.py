import docx
from docx.oxml import parse_xml
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT

doc = docx.Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(3.0)
sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(4.0)
sec.right_margin = Cm(2.0)
# Printable width = 21 - 4 - 2 = 15 cm = 5.905 inches

# Test Method 1: Paragraph with tab stop at 15.0 cm (Right-aligned) and center tab stop at 7.5 cm
p1 = doc.add_paragraph()
p1.paragraph_format.tab_stops.add_tab_stop(Cm(7.5), WD_TAB_ALIGNMENT.CENTER)
p1.paragraph_format.tab_stops.add_tab_stop(Cm(15.0), WD_TAB_ALIGNMENT.RIGHT)

# XML with tabs and oMath
xml_p1 = """<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
  <w:pPr>
    <w:tabs>
      <w:tab w:val="center" w:pos="4252"/>
      <w:tab w:val="right" w:pos="8504"/>
    </w:tabs>
    <w:spacing w:before="60" w:after="60" w:line="240" w:lineRule="auto"/>
  </w:pPr>
  <w:r><w:tab/></w:r>
  <m:oMath>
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
  </m:oMath>
  <w:r><w:tab/><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="20"/></w:rPr><w:t>(1)</w:t></w:r>
</w:p>"""

doc._body._body.append(parse_xml(xml_p1))
doc.save("test_eq_layout.docx")
print("Saved test_eq_layout.docx successfully")
