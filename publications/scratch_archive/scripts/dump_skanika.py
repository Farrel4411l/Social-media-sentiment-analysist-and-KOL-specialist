# -*- coding: utf-8 -*-
import docx

doc = docx.Document('Template_SKANIKA_2024.docx')
with open('template_skanika_dump.txt', 'w', encoding='utf-8') as f:
    f.write(f"Sections count: {len(doc.sections)}\n")
    s = doc.sections[0]
    f.write(f"Page size: {s.page_width.cm} x {s.page_height.cm} cm\n")
    f.write(f"Margins: top={s.top_margin.cm}, bottom={s.bottom_margin.cm}, left={s.left_margin.cm}, right={s.right_margin.cm} cm\n")
    f.write(f"Different first page: {s.different_first_page_header_footer}\n\n")
    
    f.write("=== HEADER ===\n")
    for p in s.header.paragraphs:
        f.write(f"  {repr(p.text)}\n")
    f.write("=== FIRST PAGE HEADER ===\n")
    for p in s.first_page_header.paragraphs:
        f.write(f"  {repr(p.text)}\n")
    f.write("=== FOOTER ===\n")
    for p in s.footer.paragraphs:
        f.write(f"  {repr(p.text)}\n")
    f.write("=== FIRST PAGE FOOTER ===\n")
    for p in s.first_page_footer.paragraphs:
        f.write(f"  {repr(p.text)}\n\n")
        
    f.write("=== BODY PARAGRAPHS ===\n")
    for i, p in enumerate(doc.paragraphs):
        f.write(f"[{i:02d}] [{p.style.name}] {p.text}\n")
