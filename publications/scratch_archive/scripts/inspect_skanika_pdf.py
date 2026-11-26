# -*- coding: utf-8 -*-
import fitz # PyMuPDF if available or inspect with pdfplumber / binary regex

try:
    import fitz
    doc = fitz.open('Template_SKANIKA_2024.docx.pdf')
    print('Total pages in Template_SKANIKA_2024.docx.pdf:', len(doc))
    for i in range(min(3, len(doc))):
        print(f'=== Page {i+1} ===')
        print(doc[i].get_text()[:400])
except ImportError:
    with open('Template_SKANIKA_2024.docx.pdf', 'rb') as f:
        data = f.read()
    print('PDF bytes:', len(data))
