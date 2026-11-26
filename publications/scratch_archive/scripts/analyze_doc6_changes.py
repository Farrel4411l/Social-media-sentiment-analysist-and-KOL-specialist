import docx
import zipfile
import xml.etree.ElementTree as ET
import difflib

orig_path = "docs/6_JISKa_Manuscript_Refined_Conclusion_And_Tables.docx"
mod_path = "docs/6.docx"

print("======================================================================")
print("1. CHECKING ZIP PARTS, COMMENTS, TRACK CHANGES, AND METADATA")
print("======================================================================")
with zipfile.ZipFile(mod_path, 'r') as z:
    file_list = z.namelist()
    print("Files in docx zip:", [f for f in file_list if any(k in f for k in ["comment", "track", "people", "core", "app"])])
    
    # Comments
    if "word/comments.xml" in file_list:
        root_c = ET.fromstring(z.read("word/comments.xml"))
        print("\n[COMMENTS FOUND]")
        for c in root_c.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}comment"):
            author = c.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}author", "Unknown")
            date = c.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}date", "")
            texts = [t.text for t in c.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t") if t.text]
            print(f"  Comment by {author} ({date}): {' '.join(texts)}")
    else:
        print("No word/comments.xml found.")

    # Track Changes
    doc_xml = z.read("word/document.xml")
    root_doc = ET.fromstring(doc_xml)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    insertions = root_doc.findall(".//w:ins", ns)
    deletions = root_doc.findall(".//w:del", ns)
    print(f"\n[TRACK CHANGES] Insertions: {len(insertions)}, Deletions: {len(deletions)}")
    for ins in insertions:
        author = ins.get(f"{{{ns['w']}}}author", "Unknown")
        txt = ''.join([t.text for t in ins.findall(".//w:t", ns) if t.text])
        print(f"  [INS by {author}]: {repr(txt)}")
    for dl in deletions:
        author = dl.get(f"{{{ns['w']}}}author", "Unknown")
        txt = ''.join([t.text for t in dl.findall(".//w:delText", ns) if t.text])
        print(f"  [DEL by {author}]: {repr(txt)}")

print("\n======================================================================")
print("2. PARAGRAPH-BY-PARAGRAPH TEXT DIFFERENCES")
print("======================================================================")
d_orig = docx.Document(orig_path)
d_mod = docx.Document(mod_path)

p_orig = [p.text.strip() for p in d_orig.paragraphs]
p_mod = [p.text.strip() for p in d_mod.paragraphs]

print(f"Paragraph counts: Orig={len(p_orig)}, Mod={len(p_mod)}")

differ = difflib.SequenceMatcher(None, p_orig, p_mod)
diff_num = 0
for tag, i1, i2, j1, j2 in differ.get_opcodes():
    if tag != 'equal':
        diff_num += 1
        print(f"\n--- [DIFF #{diff_num}] Tag: {tag.upper()} ---")
        if tag in ('replace', 'delete'):
            print(f"ORIGINAL (lines {i1}..{i2}):")
            for idx in range(i1, i2):
                txt = p_orig[idx].encode('ascii', errors='backslashreplace').decode('ascii')
                print(f"  [{idx}]: {repr(txt)}")
        if tag in ('replace', 'insert'):
            print(f"MODIFIED (lines {j1}..{j2}):")
            for jdx in range(j1, j2):
                txt = p_mod[jdx].encode('ascii', errors='backslashreplace').decode('ascii')
                print(f"  [{jdx}]: {repr(txt)}")

print("\n======================================================================")
print("3. TABLE-BY-TABLE COMPARISON (DIMENSIONS, WIDTHS, TEXT, BORDERS)")
print("======================================================================")
print(f"Total tables: Orig={len(d_orig.tables)}, Mod={len(d_mod.tables)}")

for idx in range(max(len(d_orig.tables), len(d_mod.tables))):
    if idx < len(d_orig.tables) and idx < len(d_mod.tables):
        t1 = d_orig.tables[idx]._tbl
        t2 = d_mod.tables[idx]._tbl
        
        # Check if equation table
        omath = t2.findall(".//{http://schemas.openxmlformats.org/officeDocument/2006/math}oMath")
        if len(omath) > 0:
            continue
            
        cols1 = [c.get(f"{{{ns['w']}}}w") for c in t1.findall(".//w:gridCol", ns)]
        cols2 = [c.get(f"{{{ns['w']}}}w") for c in t2.findall(".//w:gridCol", ns)]
        
        txt1 = " ".join([cell.text.strip() for row in d_orig.tables[idx].rows for cell in row.cells])
        txt2 = " ".join([cell.text.strip() for row in d_mod.tables[idx].rows for cell in row.cells])
        
        dim1 = (len(d_orig.tables[idx].rows), len(d_orig.tables[idx].columns))
        dim2 = (len(d_mod.tables[idx].rows), len(d_mod.tables[idx].columns))
        
        # Preceding heading/title
        p_prev = t2.getprevious()
        caption = ""
        while p_prev is not None:
            t_str = "".join(p_prev.itertext()).strip()
            if "Table " in t_str:
                caption = t_str
                break
            p_prev = p_prev.getprevious()
            
        print(f"\n--- TABLE AT INDEX {idx}: {caption[:60]} ---")
        print(f"  Dimensions: Orig={dim1} vs Mod={dim2}")
        print(f"  GridCol Orig: {cols1}")
        print(f"  GridCol Mod : {cols2}")
        if cols1 != cols2:
            print("  >>> GRID COLUMNS MODIFIED! <<<")
            
        # Check cell tcW differences in first row
        tcW1 = [c.get(f"{{{ns['w']}}}w") for c in t1.findall(".//w:tr[1]//w:tcW", ns)]
        tcW2 = [c.get(f"{{{ns['w']}}}w") for c in t2.findall(".//w:tr[1]//w:tcW", ns)]
        if tcW1 != tcW2:
            print(f"  tcW Orig: {tcW1}")
            print(f"  tcW Mod : {tcW2}")
            
        if txt1 != txt2:
            print("  >>> TABLE CONTENT MODIFIED! <<<")
            sm = difflib.SequenceMatcher(None, txt1.split(), txt2.split())
            for op, a1, a2, b1, b2 in sm.get_opcodes():
                if op != 'equal':
                    o_str = ' '.join(txt1.split()[a1:a2]).encode('ascii', errors='backslashreplace').decode('ascii')
                    m_str = ' '.join(txt2.split()[b1:b2]).encode('ascii', errors='backslashreplace').decode('ascii')
                    print(f"    {op}: orig={o_str} -> mod={m_str}")
        else:
            print("  Table content identical.")
            
        # Check row heights and cell margins
        trH_mod = [r.get(f"{{{ns['w']}}}val") for r in t2.findall(".//w:trHeight", ns)]
        if trH_mod:
            print(f"  Row heights found in Mod: {trH_mod}")

print("\n======================================================================")
print("4. CHECKING RUN HIGHLIGHTS, COLORS, AND NOTES ACROSS DOCUMENT")
print("======================================================================")
for i, p in enumerate(d_mod.paragraphs):
    for j, r in enumerate(p.runs):
        if r.font.highlight_color is not None:
            print(f"P[{i}] R[{j}] HIGHLIGHT ({r.font.highlight_color}): '{r.text}'")
        if r.font.color and r.font.color.rgb and str(r.font.color.rgb) != '000000':
            print(f"P[{i}] R[{j}] COLOR ({r.font.color.rgb}): '{r.text}'")
