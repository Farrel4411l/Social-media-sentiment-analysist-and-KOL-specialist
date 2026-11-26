# -*- coding: utf-8 -*-
import docx
import re

doc = docx.Document('docs/7.docx')

print('=== 1. PARAGRAPHS & TITLE CHECK ===')
p_texts = [p.text for p in doc.paragraphs if p.text.strip()]
print('Total non-empty paragraphs:', len(p_texts))
print('Title Paragraph:', p_texts[0])

print('\n=== 2. PR / PUBLIC RELATIONS / KOL SCAN ===')
pr_matches = []
for idx, p in enumerate(p_texts):
    for bad in ['Public Relations', ' PR ', '(PR)', 'PR crisis', 'KOL', 'Key Opinion Leader']:
        if bad.lower() in p.lower():
            pr_matches.append((idx, bad, p[:120]))
if pr_matches:
    print('WARNING: Found remaining PR terms:', len(pr_matches))
    for m in pr_matches:
        print(f'  P#{m[0]} [{m[1]}]: {m[2]}')
else:
    print('SUCCESS: Zero remaining mentions of Public Relations / PR / KOL!')

print('\n=== 3. GOOGLE PLAY STORE OCCURRENCES ===')
gps_count = sum(1 for p in p_texts if 'google play' in p.lower())
print('Paragraphs containing Google Play:', gps_count)

print('\n=== 4. TABLES STRUCTURE & COLUMN WIDTHS ===')
data_tables = []
eq_tables = []
for t_idx, t in enumerate(doc.tables):
    n_rows = len(t.rows)
    n_cols = len(t.columns)
    if n_cols == 2 and n_rows == 1:
        eq_tables.append((t_idx, n_rows, n_cols))
    else:
        tblGrid = t._tbl.find(docx.oxml.ns.qn('w:tblGrid'))
        grid_widths = []
        if tblGrid is not None:
            grid_widths = [int(col.get(docx.oxml.ns.qn('w:w'))) for col in tblGrid]
        data_tables.append((t_idx, n_rows, n_cols, grid_widths, t.rows[0].cells[0].text[:30]))

print(f'Found {len(data_tables)} data tables and {len(eq_tables)} equation tables.')
for idx, dt in enumerate(data_tables):
    print(f'Table {idx+1} (Doc Table #{dt[0]}): {dt[1]} rows x {dt[2]} cols | Grid widths: {dt[3]} | Total width: {sum(dt[3])} dxa ({sum(dt[3])/567.0:.2f} cm) | First cell: {dt[4]}')

print('\n=== 5. EQUATION TABLES ===')
for idx, eq in enumerate(eq_tables):
    t = doc.tables[eq[0]]
    eq_num = t.rows[0].cells[1].text.strip()
    has_math = ('<m:oMath' in t.rows[0].cells[0]._tc.xml)
    print(f'Eq #{idx+1}: Number={eq_num}, Has OMML Math={has_math}')

print('\n=== 6. REFERENCES COUNT & PUBLICATION YEARS ===')
ref_start = False
ref_list = []
for p in p_texts:
    if p.strip() == 'REFERENCES':
        ref_start = True
        continue
    if ref_start:
        ref_list.append(p.strip())

print('Total references count:', len(ref_list))
oldest_year = 9999
newest_year = 0
for ref in ref_list:
    match = re.search(r'\((\d{4})\)', ref)
    if match:
        year = int(match.group(1))
        if year < oldest_year: oldest_year = year
        if year > newest_year: newest_year = year

print(f'Reference publication years range: {oldest_year} - {newest_year}')

# Check citations in body
body_text = ' '.join(p_texts[:p_texts.index('REFERENCES')])
print('\n=== 7. IN-TEXT CITATIONS VERIFICATION ===')
missing_citations = []
for r in ref_list:
    author_part = r.split('(')[0].strip()
    first_author = author_part.split(',')[0].strip()
    if first_author.lower() not in body_text.lower():
        missing_citations.append(first_author)

if missing_citations:
    print('WARNING: Authors missing from body text:', missing_citations)
else:
    print('SUCCESS: All 34 reference first-authors are explicitly cited in the body text!')
