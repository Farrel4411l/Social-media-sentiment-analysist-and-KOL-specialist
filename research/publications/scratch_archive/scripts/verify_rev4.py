import docx

doc = docx.Document("docs/4.docx")

body_elements = doc._body._body
print(f"Total top-level body elements: {len(body_elements)}")

tables = []
eq_tables = []
for idx, child in enumerate(body_elements):
    tag = child.tag.split("}")[-1]
    if tag == "tbl":
        # Check if it's an equation table or data table
        rows = child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tr")
        cols = child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}gridCol")
        omath = child.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
        
        # Get preceding text and succeeding text
        prev_txt = ""
        next_txt = ""
        if idx > 0 and body_elements[idx-1].tag.endswith("p"):
            p_prev = docx.text.paragraph.Paragraph(body_elements[idx-1], doc)
            prev_txt = p_prev.text[:60]
        if idx < len(body_elements) - 1 and body_elements[idx+1].tag.endswith("p"):
            p_next = docx.text.paragraph.Paragraph(body_elements[idx+1], doc)
            next_txt = p_next.text[:60]
            
        if len(omath) > 0:
            # Equation table
            eq_num = ""
            for r in child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
                if r.text and ("(" in r.text or ")" in r.text):
                    eq_num = r.text
            eq_tables.append((idx, eq_num, prev_txt, next_txt))
        else:
            tables.append((idx, len(rows), len(cols), prev_txt))

print("\n--- EQUATION TABLES DETECTED ---")
for idx, num, prev_t, next_t in eq_tables:
    print(f"Index [{idx}]: Eq {num}")
    print(f"   Preceded by: '{prev_t}...'")
    print(f"   Followed by: '{next_t}...'")

print(f"\nTotal equation tables: {len(eq_tables)}")

print("\n--- DATA TABLES DETECTED ---")
for idx, r, c, prev_t in tables:
    print(f"Index [{idx}]: Table with {r} rows, {c} cols. Preceded by: '{prev_t}...'")

print(f"\nTotal data tables: {len(tables)}")

# Check images
images = doc.inline_shapes
print(f"\nTotal inline images: {len(images)}")

# Check last 5 paragraphs
print("\n--- LAST 5 PARAGRAPHS (Verifying references are at the end, not equations) ---")
paras = doc.paragraphs
for p in paras[-5:]:
    print(f"P: {p.text[:90]}...")
