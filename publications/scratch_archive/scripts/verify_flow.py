import docx

doc = docx.Document("test_all_6_in_flow.docx")
for i, child in enumerate(doc._body._body):
    tag = child.tag.split("}")[-1]
    if tag == "tbl":
        print(f"[{i}] TABLE (Equation)")
    elif tag == "p":
        txt = child.text.strip() if hasattr(child, 'text') else ''
        if txt:
            print(f"[{i}] P: '{txt}'")
