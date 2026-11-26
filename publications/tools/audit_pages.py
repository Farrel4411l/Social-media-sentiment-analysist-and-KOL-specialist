import pymupdf

doc = pymupdf.open('docs/SKANIKA_Manuscript_Indo.pdf')
print(f"Total pages: {len(doc)}")

for idx, page in enumerate(doc):
    text = page.get_text()
    images = page.get_images()
    tables_found = [line for line in text.split('\n') if line.strip().startswith('Tabel ')]
    figures_found = [line for line in text.split('\n') if line.strip().startswith('Gambar ')]
    headings = [line for line in text.split('\n') if any(line.strip().startswith(h) for h in ['1. ', '2. ', '3. ', '4. ', 'UCAPAN', 'DAFTAR'])]
    
    print(f"\n================ PAGE {idx+1} ================")
    print(f"Images count: {len(images)}")
    if headings:
        print("Headings:", headings)
    if tables_found:
        print("Tables:", tables_found)
    if figures_found:
        print("Figures:", figures_found)
