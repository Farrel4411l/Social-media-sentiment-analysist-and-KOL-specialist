import docx

doc = docx.Document("docs/6.docx")
table5 = doc.tables[8] # index 8 is Table 5

print(f"Table 5 rows: {len(table5.rows)}, cols: {len(table5.columns)}")
for r_idx, row in enumerate(table5.rows):
    cell_texts = [f"'{c.text.strip()}'" for c in row.cells]
    print(f"Row {r_idx} ({len(row.cells)} cells): {cell_texts}")
