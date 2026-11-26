import docx
from docx.oxml import parse_xml
from docx.shared import Cm, Pt
from docx.enum.text import WD_TAB_ALIGNMENT

doc = docx.Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(3.0)
sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(4.0)
sec.right_margin = Cm(2.0)

p_intro = doc.add_paragraph("This is text before equation 1:")

p_eq = doc.add_paragraph()
p_eq.paragraph_format.tab_stops.add_tab_stop(Cm(7.5), WD_TAB_ALIGNMENT.CENTER)
p_eq.paragraph_format.tab_stops.add_tab_stop(Cm(15.0), WD_TAB_ALIGNMENT.RIGHT)
p_eq.paragraph_format.space_before = Pt(6)
p_eq.paragraph_format.space_after = Pt(6)

# Add tab before math
r_tab1 = p_eq.add_run("\t")

# Add oMath
omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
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
p_eq._p.append(parse_xml(omml))

# Add tab and number after math
r_num = p_eq.add_run("\t(1)")
r_num.font.name = "Arial"
r_num.font.size = Pt(10)

p_after = doc.add_paragraph("This is text after equation 1.")

doc.save("test_inline_eq.docx")
print("Saved test_inline_eq.docx successfully")
