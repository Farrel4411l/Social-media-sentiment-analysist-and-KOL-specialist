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

# Printable width = 15 cm = 8504 dxa (twips). Center is at 7.5 cm = 4252 dxa.
equations = [
    # Eq 1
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
    # Eq 2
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
    # Eq 3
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
    # Eq 4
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
    # Eq 5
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
    # Eq 6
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

for omml_xml, num in equations:
    p_xml = f"""<w:p xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <w:pPr>
        <w:tabs>
          <w:tab w:val="center" w:pos="4252"/>
          <w:tab w:val="right" w:pos="8504"/>
        </w:tabs>
        <w:spacing w:before="120" w:after="120" w:line="240" w:lineRule="auto"/>
      </w:pPr>
      <w:r><w:tab/></w:r>
      {omml_xml}
      <w:r><w:tab/><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:sz w:val="20"/></w:rPr><w:t>{num}</w:t></w:r>
    </w:p>"""
    doc._body._body.append(parse_xml(p_xml))

doc.save("test_all_omml_equations.docx")
print("Saved test_all_omml_equations.docx successfully")
