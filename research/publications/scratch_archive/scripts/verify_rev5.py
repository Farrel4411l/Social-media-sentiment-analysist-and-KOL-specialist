import docx

doc = docx.Document("docs/5.docx")

body_elements = doc._body._body
print(f"Total top-level body elements: {len(body_elements)}")

tables = []
eq_tables = []
figures = []
for idx, child in enumerate(body_elements):
    tag = child.tag.split("}")[-1]
    if tag == "tbl":
        omath = child.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
        if len(omath) > 0:
            eq_num = ""
            for r in child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t"):
                if r.text and ("(" in r.text or ")" in r.text):
                    eq_num = r.text
            eq_tables.append((idx, eq_num))
        else:
            rows = child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tr")
            cols = child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}gridCol")
            tables.append((idx, len(rows), len(cols)))
    elif tag == "p":
        txt = child.text if hasattr(child, 'text') else ''
        # Check if caption
        for run in child.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}r"):
            t = run.find(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t")
            if t is not None and t.text and t.text.startswith("Figure "):
                figures.append((idx, child.text[:80]))

print("\n--- ALL FIGURES DETECTED ---")
for idx, cap in figures:
    print(f"Index [{idx}]: {cap}...")

print(f"\nTotal figures found in captions: {len(figures)}")
print(f"Total inline shapes (images): {len(doc.inline_shapes)}")
print(f"Total equation tables: {len(eq_tables)}")
print(f"Total data tables: {len(tables)}")

# Check Conclusion paragraphs
print("\n--- CONCLUSION SECTION ELEMENTS ---")
in_conclusion = False
for idx, child in enumerate(body_elements):
    tag = child.tag.split("}")[-1]
    if tag == "p":
        p = docx.text.paragraph.Paragraph(child, doc)
        if "4. CONCLUSION" in p.text:
            in_conclusion = True
        elif "ACKNOWLEDGMENTS" in p.text:
            in_conclusion = False
        if in_conclusion:
            imgs = child.findall(".//{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}inline")
            print(f"[{idx}] P ({len(imgs)} img): {p.text[:75]}...")
    elif tag == "tbl" and in_conclusion:
        print(f"[{idx}] TBL in conclusion")
