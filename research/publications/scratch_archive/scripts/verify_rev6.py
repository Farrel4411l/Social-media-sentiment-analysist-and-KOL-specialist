import docx

doc = docx.Document("docs/6.docx")
ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}

print("=== 1. TITLE VERIFICATION ===")
print("Title:", doc.paragraphs[0].text)

print("\n=== 2. TABLE 1 REFERENCE IN PREPROCESSING ===")
for p in doc.paragraphs:
    if "Domain-Specific Slang Normalization" in p.text:
        print("P:", p.text)

print("\n=== 3. TABLE COLUMN WIDTHS IN REV 6 ===")
data_table_idx = 1
for t_idx, table in enumerate(doc.tables):
    tbl = table._tbl
    omath = tbl.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
    if len(omath) > 0:
        continue # skip equations
    
    cols = [c.get(f"{{{ns['w']}}}w") for c in tbl.findall(".//w:gridCol", ns)]
    first_row_tcW = [c.get(f"{{{ns['w']}}}w") for c in tbl.findall(".//w:tr[1]//w:tcW", ns)]
    print(f"Data Table {data_table_idx} (Tbl #{t_idx}):")
    print(f"  gridCol: {cols}")
    print(f"  first_row_tcW: {first_row_tcW}")
    data_table_idx += 1

print("\n=== 4. CONCLUSION SECTION VERIFICATION ===")
in_conclusion = False
for p in doc.paragraphs:
    if "4. CONCLUSION" in p.text:
        in_conclusion = True
    elif "ACKNOWLEDGMENTS" in p.text:
        in_conclusion = False
    if in_conclusion:
        print(f"P: {p.text[:100]}...")

print("\n=== 5. TOTAL ELEMENTS SUMMARY ===")
print(f"Total paragraphs: {len(doc.paragraphs)}")
print(f"Total tables: {len(doc.tables)}")
print(f"Total inline shapes (images): {len(doc.inline_shapes)}")
