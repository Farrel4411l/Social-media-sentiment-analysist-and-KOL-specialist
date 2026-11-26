# -*- coding: utf-8 -*-
import docx
import re
import sys

# Set stdout encoding safe
sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

doc = docx.Document('docs/9.docx')
p_texts = [p.text for p in doc.paragraphs if p.text.strip()]

print('=== 1. BASIC METADATA CHECK ===')
print('Title Paragraph:', p_texts[0])
print('Submission Placeholder:', p_texts[1])

print('\n=== 2. PR / PUBLIC RELATIONS / KOL SCAN ===')
pr_matches = []
for idx, p in enumerate(p_texts):
    for bad in ['Public Relations', ' PR ', '(PR)', 'PR crisis', 'KOL', 'Key Opinion Leader']:
        if bad.lower() in p.lower():
            pr_matches.append((idx, bad, p[:100]))
if pr_matches:
    print('WARNING: Found remaining PR terms:', pr_matches)
else:
    print('SUCCESS: Zero remaining mentions of Public Relations / PR / KOL!')

print('\n=== 3. REFERENCES LIST & VERIFICATION (BAGIAN 1, 2, 5) ===')
ref_start = False
ref_list = []
for p in p_texts:
    if p.strip() == 'REFERENCES':
        ref_start = True
        continue
    if ref_start:
        ref_list.append(p.strip())

print(f'Total References: {len(ref_list)} (Expected 24)')
for idx, r in enumerate(ref_list):
    print(f'  [{idx+1}] {r[:90]}...')

# Check for any of the 11 hallucinated primary authors
hallucinated = [
    'Firmansyah, A.', 'Hidayatullah, A.', 'Kusuma, P.', 'Lestari, D.', 'Nurwahid, M.',
    'Pradhisa, K.', 'Pratama, B.', 'Putra, F. A.', 'Rahmawati, S.', 'Saputra, E.', 'Wardani, N.'
]
found_hallucinated = []
for h in hallucinated:
    for r in ref_list:
        if h.lower() in r.lower():
            found_hallucinated.append((h, r))

if found_hallucinated:
    print('ERROR: Hallucinated reference still found:', found_hallucinated)
else:
    print('SUCCESS: Zero hallucinated references in bibliography! (All 11 successfully removed)')

print('\n=== 4. IN-TEXT CITATIONS VERIFICATION ===')
body_text = ' '.join(p_texts[:p_texts.index('REFERENCES')])
missing_citations = []
for r in ref_list:
    author_part = r.split('(')[0].strip()
    first_author = author_part.split(',')[0].strip()
    if first_author.lower() not in body_text.lower():
        missing_citations.append(first_author)

if missing_citations:
    print('WARNING: Authors missing from body text:', missing_citations)
else:
    print('SUCCESS: All 24 reference first-authors are explicitly cited in the body text!')

print('\n=== 5. TABLE 2 DATA CONSISTENCY (BAGIAN 4 POIN 1) ===')
t2 = None
for t in doc.tables:
    if len(t.rows) == 7 and len(t.columns) == 7:
        if 'Platform / Store' in t.rows[0].cells[0].text:
            t2 = t
            break

if t2:
    for row in t2.rows:
        row_vals = [c.text.strip() for c in row.cells]
        print('  ' + ' | '.join(row_vals))

print('\n=== 6. TABLE 4 SAMPLE SIZES (BAGIAN 4 POIN 2) ===')
t4 = None
for t in doc.tables:
    if len(t.rows) == 13 and len(t.columns) == 6:
        t4 = t
        break

if t4:
    for idx in [1, 2, 3, 7, 8, 9]:
        print(f'  Row {idx}: {t4.rows[idx].cells[0].text} | {t4.rows[idx].cells[1].text} | {t4.rows[idx].cells[4].text}')

print('\n=== 7. EQUATION 2 HAT SYMBOL CHECK ===')
for t in doc.tables:
    if len(t.columns) == 2 and len(t.rows) == 1:
        if t.rows[0].cells[1].text.strip() == '(2)':
            cell_xml = t.rows[0].cells[0]._tc.xml
            has_hat = ('<m:acc>' in cell_xml and '<m:chr m:val="̂"/>' in cell_xml)
            has_sub = ('<m:sSub>' in cell_xml)
            print(f'Equation (2): Has Accent Hat={has_hat}, Has Subscript={has_sub}')
            break

print('\n=== 8. FIGURE 4 & 5 CAPTIONS ===')
for p in p_texts:
    if p.startswith('Figure 4.') or p.startswith('Figure 5.') or p.startswith('Figure 6.'):
        print('  ' + p)
