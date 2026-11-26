import docx
doc = docx.Document('Template JISKa 2025-ENG.docx')
for i in range(48, min(56, len(doc.paragraphs))):
    p = doc.paragraphs[i]
    print(f"P{i}: text='{p.text}'")
    if 'oMath' in p._p.xml:
        print("  CONTAINS oMath!")
        print(p._p.xml)
