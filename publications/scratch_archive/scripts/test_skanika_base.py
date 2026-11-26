# -*- coding: utf-8 -*-
import docx

doc = docx.Document('Template_SKANIKA_2024.docx')
body = doc._body._element
for c in list(body):
    if c.tag.endswith('sectPr'):
        continue
    body.remove(c)

p = doc.add_paragraph('Test Paragraph')
doc.save('test_cleared_skanika.docx')
print('Successfully saved test_cleared_skanika.docx!')

doc2 = docx.Document('test_cleared_skanika.docx')
print('Paragraphs in reloaded:', len(doc2.paragraphs))
print('Reloaded text:', doc2.paragraphs[0].text)
