import docx
from docx.oxml import parse_xml
from docx.shared import Cm, Pt, Inches
from docx.enum.text import WD_TAB_ALIGNMENT, WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = docx.Document()
sec = doc.sections[0]
sec.page_width = Cm(21.0)
sec.page_height = Cm(29.7)
sec.top_margin = Cm(3.0)
sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(4.0)
sec.right_margin = Cm(2.0)
# Printable width = 15 cm = 5.905 in

# Approach 1: Paragraph with tabs (Center at 7.5cm, Right at 15.0cm)
p_intro1 = doc.add_paragraph("Approach 1 (Paragraph with tabs):")
p_eq1 = doc.add_paragraph()
p_eq1.paragraph_format.tab_stops.add_tab_stop(Cm(7.5), WD_TAB_ALIGNMENT.CENTER)
p_eq1.paragraph_format.tab_stops.add_tab_stop(Cm(15.0), WD_TAB_ALIGNMENT.RIGHT)
p_eq1.paragraph_format.space_before = Pt(6)
p_eq1.paragraph_format.space_after = Pt(6)
p_eq1.add_run("\t")
omml1 = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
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
p_eq1._p.append(parse_xml(omml1))
r_n1 = p_eq1.add_run("\t(1)")
r_n1.font.name = "Arial"
r_n1.font.size = Pt(10)

# Approach 2: A 2-column table with NO borders, Cell 1 has oMath centered, Cell 2 has (2) right-aligned
p_intro2 = doc.add_paragraph("Approach 2 (2-column table without borders):")
table = doc.add_table(rows=1, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False
table.columns[0].width = Cm(13.5)
table.columns[1].width = Cm(1.5)

c1 = table.cell(0, 0)
p_c1 = c1.paragraphs[0]
p_c1.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_c1.paragraph_format.space_before = Pt(4)
p_c1.paragraph_format.space_after = Pt(4)
omml2 = """<m:oMathPara xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
  <m:oMath>
    <m:sSub><m:e><m:r><m:t>L</m:t></m:r></m:e><m:sub><m:r><m:t>CWCE</m:t></m:r></m:sub></m:sSub>
    <m:r><m:t>=−</m:t></m:r>
    <m:nary>
      <m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>
      <m:sub><m:r><m:t>i=1</m:t></m:r></m:sub>
      <m:sup><m:r><m:t>C</m:t></m:r></m:sup>
      <m:e>
        <m:sSub><m:e><m:r><m:t>w</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub>
        <m:r><m:t>⋅</m:t></m:r>
        <m:sSub><m:e><m:r><m:t>y</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub>
        <m:r><m:t>log</m:t></m:r>
        <m:d>
          <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
          <m:e>
            <m:acc>
              <m:accPr><m:chr m:val="̂"/></m:accPr>
              <m:e><m:sSub><m:e><m:r><m:t>y</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub></m:e>
            </m:acc>
          </m:e>
        </m:d>
      </m:e>
    </m:nary>
  </m:oMath>
</m:oMathPara>"""
p_c1._p.append(parse_xml(omml2))

c2 = table.cell(0, 1)
p_c2 = c2.paragraphs[0]
p_c2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p_c2.paragraph_format.space_before = Pt(8)
p_c2.paragraph_format.space_after = Pt(4)
r_n2 = p_c2.add_run("(2)")
r_n2.font.name = "Arial"
r_n2.font.size = Pt(10)

doc.save("test_approaches.docx")
print("Saved test_approaches.docx")
