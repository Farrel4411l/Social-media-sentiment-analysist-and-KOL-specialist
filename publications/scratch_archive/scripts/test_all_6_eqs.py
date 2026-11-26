import docx
from docx.oxml import parse_xml
from docx.shared import Pt

doc = docx.Document()

eqs = [
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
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
        </m:oMath>""",
        "(1)"
    ),
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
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
        </m:oMath>""",
        "(2)"
    ),
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
          <m:sSub><m:e><m:r><m:t>F</m:t></m:r></m:e><m:sub><m:r><m:t>1,Macro</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num><m:r><m:t>1</m:t></m:r></m:num>
            <m:den><m:r><m:t>C</m:t></m:r></m:den>
          </m:f>
          <m:nary>
            <m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>
            <m:sub><m:r><m:t>c=1</m:t></m:r></m:sub>
            <m:sup><m:r><m:t>C</m:t></m:r></m:sup>
            <m:e>
              <m:f>
                <m:num>
                  <m:r><m:t>2⋅</m:t></m:r>
                  <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
                  <m:r><m:t>⋅</m:t></m:r>
                  <m:sSub><m:e><m:r><m:t>R</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
                </m:num>
                <m:den>
                  <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
                  <m:r><m:t>+</m:t></m:r>
                  <m:sSub><m:e><m:r><m:t>R</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
                </m:den>
              </m:f>
            </m:e>
          </m:nary>
        </m:oMath>""",
        "(3)"
    ),
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
          <m:sSup><m:e><m:r><m:t>χ</m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num>
              <m:sSup>
                <m:e>
                  <m:d>
                    <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
                    <m:e>
                      <m:d>
                        <m:dPr><m:begChr m:val="|"/><m:endChr m:val="|"/></m:dPr>
                        <m:e>
                          <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>10</m:t></m:r></m:sub></m:sSub>
                          <m:r><m:t>−</m:t></m:r>
                          <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>01</m:t></m:r></m:sub></m:sSub>
                        </m:e>
                      </m:d>
                      <m:r><m:t>−1</m:t></m:r>
                    </m:e>
                  </m:d>
                </m:e>
                <m:sup><m:r><m:t>2</m:t></m:r></m:sup>
              </m:sSup>
            </m:num>
            <m:den>
              <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>10</m:t></m:r></m:sub></m:sSub>
              <m:r><m:t>+</m:t></m:r>
              <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>01</m:t></m:r></m:sub></m:sSub>
            </m:den>
          </m:f>
        </m:oMath>""",
        "(4)"
    ),
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
          <m:sSup><m:e><m:r><m:t>χ</m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num>
              <m:sSup>
                <m:e>
                  <m:d>
                    <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
                    <m:e>
                      <m:d>
                        <m:dPr><m:begChr m:val="|"/><m:endChr m:val="|"/></m:dPr>
                        <m:e><m:r><m:t>153−138</m:t></m:r></m:e>
                      </m:d>
                      <m:r><m:t>−1</m:t></m:r>
                    </m:e>
                  </m:d>
                </m:e>
                <m:sup><m:r><m:t>2</m:t></m:r></m:sup>
              </m:sSup>
            </m:num>
            <m:den><m:r><m:t>153+138</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num><m:sSup><m:e><m:d><m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr><m:e><m:r><m:t>14</m:t></m:r></m:e></m:d></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup></m:num>
            <m:den><m:r><m:t>291</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num><m:r><m:t>196</m:t></m:r></m:num>
            <m:den><m:r><m:t>291</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>≈0.6735</m:t></m:r>
        </m:oMath>""",
        "(5)"
    ),
    (
        """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
          <m:sSubSup>
            <m:e><m:r><m:t>χ</m:t></m:r></m:e>
            <m:sub><m:r><m:t>Neutral</m:t></m:r></m:sub>
            <m:sup><m:r><m:t>2</m:t></m:r></m:sup>
          </m:sSubSup>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num>
              <m:sSup>
                <m:e>
                  <m:d>
                    <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
                    <m:e>
                      <m:d>
                        <m:dPr><m:begChr m:val="|"/><m:endChr m:val="|"/></m:dPr>
                        <m:e><m:r><m:t>97−6</m:t></m:r></m:e>
                      </m:d>
                      <m:r><m:t>−1</m:t></m:r>
                    </m:e>
                  </m:d>
                </m:e>
                <m:sup><m:r><m:t>2</m:t></m:r></m:sup>
              </m:sSup>
            </m:num>
            <m:den><m:r><m:t>97+6</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num><m:sSup><m:e><m:d><m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr><m:e><m:r><m:t>90</m:t></m:r></m:e></m:d></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup></m:num>
            <m:den><m:r><m:t>103</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>=</m:t></m:r>
          <m:f>
            <m:num><m:r><m:t>8100</m:t></m:r></m:num>
            <m:den><m:r><m:t>103</m:t></m:r></m:den>
          </m:f>
          <m:r><m:t>≈78.64</m:t></m:r>
        </m:oMath>""",
        "(6)"
    )
]

def add_jiska_equation_table(omath_xml, eq_num):
    tbl_xml = f"""<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <w:tblPr>
        <w:tblW w:w="8494" w:type="dxa"/>
        <w:jc w:val="left"/>
        <w:tblBorders>
          <w:top w:val="nil"/>
          <w:left w:val="nil"/>
          <w:bottom w:val="nil"/>
          <w:right w:val="nil"/>
          <w:insideH w:val="nil"/>
          <w:insideV w:val="nil"/>
        </w:tblBorders>
        <w:tblLayout w:type="fixed"/>
      </w:tblPr>
      <w:tblGrid>
        <w:gridCol w:w="7900"/>
        <w:gridCol w:w="594"/>
      </w:tblGrid>
      <w:tr>
        <w:trPr>
          <w:cantSplit w:val="1"/>
          <w:trHeight w:val="450" w:hRule="atLeast"/>
        </w:trPr>
        <w:tc>
          <w:tcPr>
            <w:tcW w:w="7900" w:type="dxa"/>
            <w:vAlign w:val="center"/>
          </w:tcPr>
          <w:p>
            <w:pPr>
              <w:jc w:val="center"/>
              <w:spacing w:before="60" w:after="60" w:line="240" w:lineRule="auto"/>
            </w:pPr>
            {omath_xml}
          </w:p>
        </w:tc>
        <w:tc>
          <w:tcPr>
            <w:tcW w:w="594" w:type="dxa"/>
            <w:vAlign w:val="center"/>
          </w:tcPr>
          <w:p>
            <w:pPr>
              <w:jc w:val="right"/>
              <w:spacing w:before="60" w:after="60" w:line="240" w:lineRule="auto"/>
            </w:pPr>
            <w:r>
              <w:rPr>
                <w:rFonts w:ascii="Arial" w:hAnsi="Arial"/>
                <w:sz w:val="20"/>
              </w:rPr>
              <w:t>{eq_num}</w:t>
            </w:r>
          </w:p>
        </w:tc>
      </w:tr>
    </w:tbl>"""
    tbl_elm = parse_xml(tbl_xml)
    p_dummy = doc.add_paragraph()
    p_dummy.paragraph_format.space_before = Pt(0)
    p_dummy.paragraph_format.space_after = Pt(2)
    p_dummy._p.addprevious(tbl_elm)

for idx, (eq_xml, num) in enumerate(eqs):
    doc.add_paragraph(f"Before Equation {num}:")
    add_jiska_equation_table(eq_xml, num)
    doc.add_paragraph(f"After Equation {num}:")

doc.save("test_all_6_in_flow.docx")
print("Saved test_all_6_in_flow.docx successfully")
