import docx
import difflib
import zipfile
import xml.etree.ElementTree as ET

doc_orig_path = "docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx"
doc_mod_path = "docs/5.docx"

print("--- 1. CHECKING FOR TRACK CHANGES AND COMMENTS IN ZIP ARCHIVE ---")
with zipfile.ZipFile(doc_mod_path, 'r') as z:
    file_list = z.namelist()
    print("Files in docx zip:", [f for f in file_list if "comment" in f or "track" in f or "people" in f or "document" in f])
    
    # Check comments.xml
    if "word/comments.xml" in file_list:
        comments_xml = z.read("word/comments.xml")
        root = ET.fromstring(comments_xml)
        print("\nCOMMENTS FOUND:")
        for c in root.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}comment"):
            author = c.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}author", "Unknown")
            date = c.get("{http://schemas.openxmlformats.org/wordprocessingml/2006/main}date", "")
            texts = [t.text for t in c.findall(".//{http://schemas.openxmlformats.org/wordprocessingml/2006/main}t") if t.text]
            print(f"[{author} ({date})]: {' '.join(texts)}")
    else:
        print("No word/comments.xml found.")

    # Check track changes (ins/del) in word/document.xml
    doc_xml = z.read("word/document.xml")
    root_doc = ET.fromstring(doc_xml)
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    insertions = root_doc.findall(".//w:ins", ns)
    deletions = root_doc.findall(".//w:del", ns)
    print(f"\nTrack Changes: {len(insertions)} insertions, {len(deletions)} deletions found.")
    for ins in insertions:
        author = ins.get(f"{{{ns['w']}}}author", "Unknown")
        date = ins.get(f"{{{ns['w']}}}date", "")
        txt = ''.join([t.text for t in ins.findall(".//w:t", ns) if t.text])
        print(f"  [INS by {author} ({date})]: {txt}")
    for dl in deletions:
        author = dl.get(f"{{{ns['w']}}}author", "Unknown")
        date = dl.get(f"{{{ns['w']}}}date", "")
        txt = ''.join([t.text for t in dl.findall(".//w:delText", ns) if t.text])
        print(f"  [DEL by {author} ({date})]: {txt}")

print("\n--- 2. PARAGRAPH-BY-PARAGRAPH TEXT COMPARISON ---")
doc_orig = docx.Document(doc_orig_path)
doc_mod = docx.Document(doc_mod_path)

p_orig = [p.text for p in doc_orig.paragraphs]
p_mod = [p.text for p in doc_mod.paragraphs]

print(f"Total paragraphs in original: {len(p_orig)}")
print(f"Total paragraphs in modified: {len(p_mod)}")

# Let's perform a diff
differ = difflib.SequenceMatcher(None, p_orig, p_mod)
for tag, i1, i2, j1, j2 in differ.get_opcodes():
    if tag != 'equal':
        print(f"\n--- OP: {tag.upper()} (orig[{i1}:{i2}] vs mod[{j1}:{j2}]) ---")
        if tag in ('replace', 'delete'):
            print("ORIGINAL:")
            for idx in range(i1, i2):
                print(f"  [{idx}]: {p_orig[idx][:120]}...")
        if tag in ('replace', 'insert'):
            print("MODIFIED:")
            for jdx in range(j1, j2):
                print(f"  [{jdx}]: {p_mod[jdx][:120]}...")

print("\n--- 3. TABLE-BY-TABLE COMPARISON ---")
print(f"Total tables in original: {len(doc_orig.tables)}")
print(f"Total tables in modified: {len(doc_mod.tables)}")
for idx in range(max(len(doc_orig.tables), len(doc_mod.tables))):
    if idx < len(doc_orig.tables) and idx < len(doc_mod.tables):
        t_orig = doc_orig.tables[idx]
        t_mod = doc_mod.tables[idx]
        r_orig = len(t_orig.rows)
        r_mod = len(t_mod.rows)
        c_orig = len(t_orig.columns)
        c_mod = len(t_mod.columns)
        if (r_orig, c_orig) != (r_mod, c_mod):
            print(f"Table {idx} dimension changed: ({r_orig}x{c_orig}) -> ({r_mod}x{c_mod})")
        # Sample text check
        txt_orig = " ".join([cell.text.strip() for row in t_orig.rows for cell in row.cells])
        txt_mod = " ".join([cell.text.strip() for row in t_mod.rows for cell in row.cells])
        if txt_orig != txt_mod:
            print(f"Table {idx} content changed!")
            sm = difflib.SequenceMatcher(None, txt_orig.split(), txt_mod.split())
            diffs = [f"{tag}: orig={txt_orig.split()[i1:i2]} mod={txt_mod.split()[j1:j2]}" for tag, i1, i2, j1, j2 in sm.get_opcodes() if tag != 'equal']
            for d in diffs[:5]:
                print(f"   Diff: {d}")
    elif idx >= len(doc_orig.tables):
        print(f"Table {idx} added in modified!")
    else:
        print(f"Table {idx} removed in modified!")
