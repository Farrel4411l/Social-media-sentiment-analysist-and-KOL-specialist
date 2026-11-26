import fitz  # PyMuPDF

doc = fitz.open('docs/SKANIKA_Manuscript_Indo.pdf')
print(f"Total Pages in SKANIKA PDF: {len(doc)}")

for page_num in range(len(doc)):
    page = doc[page_num]
    text = page.get_text()
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    first_few = " | ".join(lines[:3]) if lines else "EMPTY"
    last_few = " | ".join(lines[-2:]) if lines else "EMPTY"
    print(f"\n--- Page {page_num + 1} (Total lines: {len(lines)}) ---")
    print(f"Top: {first_few[:120]}")
    print(f"Bottom: {last_few[:120]}")
