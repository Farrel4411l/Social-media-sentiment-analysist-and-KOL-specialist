import docx
import difflib

doc_orig = docx.Document("docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx")
doc_mod = docx.Document("docs/5.docx")

print("=== CHECKING ALL PARAGRAPHS FOR TEXT OR FORMATTING DIFFERENCES ===")
diff_count = 0
for i in range(len(doc_orig.paragraphs)):
    p1 = doc_orig.paragraphs[i]
    p2 = doc_mod.paragraphs[i]
    t1 = p1.text.strip()
    t2 = p2.text.strip()
    
    if t1 != t2:
        diff_count += 1
        print(f"\n--- [DIFF #{diff_count}] Paragraph {i} ---")
        print(f"ORIGINAL:\n{t1}\n")
        print(f"MODIFIED:\n{t2}\n")
        matcher = difflib.ndiff([t1], [t2])
        for line in matcher:
            print(f"NDIFF: {line}")

print(f"\nTotal text diffs found across all paragraphs: {diff_count}")

# Check runs for highlight or color differences (e.g. did lecturer highlight text or change color?)
print("\n=== CHECKING FOR HIGHLIGHTS OR FONT COLOR CHANGES ===")
for i, p in enumerate(doc_mod.paragraphs):
    for j, r in enumerate(p.runs):
        font = r.font
        highlight = font.highlight_color
        color = font.color.rgb if font.color else None
        if highlight is not None:
            print(f"Paragraph {i}, Run {j} HIGHLIGHT: {highlight} -> '{r.text}'")
        if color is not None and str(color) != '000000':
            print(f"Paragraph {i}, Run {j} COLOR: {color} -> '{r.text}'")

# Check tables for any differences in text or formatting
print("\n=== CHECKING TABLES ===")
for t_idx, (t1, t2) in enumerate(zip(doc_orig.tables, doc_mod.tables)):
    t1_txt = [[c.text.strip() for c in row.cells] for row in t1.rows]
    t2_txt = [[c.text.strip() for c in row.cells] for row in t2.rows]
    if t1_txt != t2_txt:
        print(f"Table {t_idx} difference detected!")
        for r_idx in range(len(t1_txt)):
            if t1_txt[r_idx] != t2_txt[r_idx]:
                print(f"  Row {r_idx}:")
                print(f"    ORIG: {t1_txt[r_idx]}")
                print(f"    MOD:  {t2_txt[r_idx]}")

# Check images or other body elements
print("\n=== CHECKING BODY ELEMENTS COUNT & TYPES ===")
print("Orig body elements:", len(doc_orig._body._body))
print("Mod body elements:", len(doc_mod._body._body))
