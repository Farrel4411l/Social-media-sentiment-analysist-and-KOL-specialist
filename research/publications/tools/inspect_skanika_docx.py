import docx

doc = docx.Document('docs/SKANIKA_Manuscript_Indo.docx')
print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")

headings = [p.text for p in doc.paragraphs if p.text.startswith(('1.', '2.', '3.', '4.', 'UCAPAN', 'DAFTAR'))]
print("Headings found:", headings)

# Check last 5 paragraphs (Daftar Pustaka)
print("\nLast 5 paragraphs:")
for p in doc.paragraphs[-5:]:
    print("-", p.text[:100])
