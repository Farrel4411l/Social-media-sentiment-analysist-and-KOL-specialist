import docx

doc1 = docx.Document("docs/5_JISKa_Manuscript_With_Conclusion_Figure.docx")
doc2 = docx.Document("docs/5.docx")

print("=== CHECKING SECTION & PAGE SETUP ===")
s1 = doc1.sections[0]
s2 = doc2.sections[0]
print("Width:", s1.page_width.cm, "vs", s2.page_width.cm)
print("Height:", s1.page_height.cm, "vs", s2.page_height.cm)
print("Top:", s1.top_margin.cm, "vs", s2.top_margin.cm)
print("Bottom:", s1.bottom_margin.cm, "vs", s2.bottom_margin.cm)
print("Left:", s1.left_margin.cm, "vs", s2.left_margin.cm)
print("Right:", s1.right_margin.cm, "vs", s2.right_margin.cm)

print("\n=== CHECKING PARAGRAPH PROPERTIES & RUN PROPERTIES ===")
for i in range(len(doc1.paragraphs)):
    p1 = doc1.paragraphs[i]
    p2 = doc2.paragraphs[i]
    
    # check alignment
    if p1.alignment != p2.alignment:
        print(f"P[{i}] alignment diff: {p1.alignment} vs {p2.alignment}")
    
    # check spacing
    sp_b1 = p1.paragraph_format.space_before
    sp_b2 = p2.paragraph_format.space_before
    sp_a1 = p1.paragraph_format.space_after
    sp_a2 = p2.paragraph_format.space_after
    if sp_b1 != sp_b2 or sp_a1 != sp_a2:
        print(f"P[{i}] spacing diff: before({sp_b1} vs {sp_b2}), after({sp_a1} vs {sp_a2})")

    # check runs
    r1_txt = [r.text for r in p1.runs]
    r2_txt = [r.text for r in p2.runs]
    if r1_txt != r2_txt:
        print(f"P[{i}] runs text diff:")
        print(f"  Orig runs: {r1_txt}")
        print(f"  Mod  runs: {r2_txt}")
    
    for j in range(min(len(p1.runs), len(p2.runs))):
        r1 = p1.runs[j]
        r2 = p2.runs[j]
        if r1.font.bold != r2.font.bold:
            print(f"P[{i}] R[{j}] bold diff: {r1.font.bold} vs {r2.font.bold} ('{r2.text}')")
        if r1.font.italic != r2.font.italic:
            print(f"P[{i}] R[{j}] italic diff: {r1.font.italic} vs {r2.font.italic} ('{r2.text}')")
        if r1.font.size != r2.font.size:
            print(f"P[{i}] R[{j}] size diff: {r1.font.size} vs {r2.font.size} ('{r2.text}')")
