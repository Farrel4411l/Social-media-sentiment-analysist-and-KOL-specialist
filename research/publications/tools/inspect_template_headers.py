import docx

doc = docx.Document('Template_SKANIKA_2024.docx')
for s_idx, s in enumerate(doc.sections):
    print(f"--- Section {s_idx+1} ---")
    print("Different first page:", s.different_first_page_header_footer)
    for p in s.header.paragraphs:
        if p.text.strip():
            print("Header:", repr(p.text))
    for p in s.first_page_header.paragraphs:
        if p.text.strip():
            print("First Page Header:", repr(p.text))
    for p in s.footer.paragraphs:
        if p.text.strip():
            print("Footer:", repr(p.text))
    for p in s.first_page_footer.paragraphs:
        if p.text.strip():
            print("First Page Footer:", repr(p.text))
