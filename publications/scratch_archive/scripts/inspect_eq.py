import docx
doc = docx.Document('test_inline_eq.docx')
for i, p in enumerate(doc.paragraphs):
    print(f'P{i}: text="{p.text}"')
print("\nXML of P1:\n", doc.paragraphs[1]._p.xml)
