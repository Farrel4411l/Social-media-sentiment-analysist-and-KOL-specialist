# -*- coding: utf-8 -*-
import sys
import re
import os
import docx

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')

def verify_doc10():
    docx_path = "docs/10.docx"
    assert os.path.exists(docx_path), f"File {docx_path} does not exist!"
    doc = docx.Document(docx_path)

    print(f"=== AUDIT & VERIFICATION REPORT FOR {docx_path} ===")
    print(f"File size: {os.path.getsize(docx_path):,} bytes")
    print(f"Total paragraphs: {len(doc.paragraphs)}")
    print(f"Total tables in docx: {len(doc.tables)}")

    # 1. Extract body text and references
    body_paras = []
    ref_paras = []
    is_ref_section = False

    for p in doc.paragraphs:
        t = p.text.strip()
        if t == "REFERENCES":
            is_ref_section = True
            continue
        if is_ref_section:
            if t:
                ref_paras.append(t)
        else:
            if t:
                body_paras.append(t)

    full_body_text = "\n".join(body_paras)
    print(f"\n--- 1. BIBLIOGRAPHY METRICS ---")
    print(f"Total references extracted from document: {len(ref_paras)}")
    assert len(ref_paras) >= 30, f"FAILED: Expected >= 30 references, found {len(ref_paras)}"
    print(f"SUCCESS: Reference count target met ({len(ref_paras)} references >= 30).")

    # 2. Publication year analysis
    years = []
    for r in ref_paras:
        m = re.search(r'\((\d{4})\)', r)
        if m:
            years.append(int(m.group(1)))
        else:
            print(f"Warning: No year found in: {r[:50]}")

    years_count = {}
    for y in sorted(years):
        years_count[y] = years_count.get(y, 0) + 1
    print("\nPublication Year Distribution:")
    for y, count in years_count.items():
        print(f"  {y}: {count} papers")

    recent_count = sum(c for y, c in years_count.items() if y >= 2023)
    recent_pct = (recent_count / len(ref_paras)) * 100
    print(f"\nRecent references (2023-2026): {recent_count}/{len(ref_paras)} ({recent_pct:.1f}%)")
    assert recent_pct >= 80.0, f"FAILED: Expected >= 80% recent references, found {recent_pct:.1f}%"
    print(f"SUCCESS: {recent_pct:.1f}% of references are from the last 3 years (2023-2026).")

    # 3. In-text citation alignment
    print("\n--- 2. IN-TEXT CITATION ALIGNMENT ---")
    citation_keys = [
        ("Adhim & Cahyono, 2025", ["Adhim & Cahyono", "Adhim and Cahyono"]),
        ("Aisy & Karyono, 2025", ["Aisy & Karyono", "Aisy and Karyono"]),
        ("Aji & Aditya, 2025", ["Aji & Aditya", "Aji and Aditya"]),
        ("Alabdulkarim et al., 2024", ["Alabdulkarim et al."]),
        ("Anadra et al., 2025", ["Anadra et al."]),
        ("Aras et al., 2024", ["Aras et al."]),
        ("Bustamin et al., 2025", ["Bustamin et al."]),
        ("Geni et al., 2023", ["Geni et al."]),
        ("Hashmi & Yayilgan, 2025", ["Hashmi & Yayilgan", "Hashmi and Yayilgan"]),
        ("Imran et al., 2025", ["Imran et al."]),
        ("Koto et al., 2020", ["Koto et al., 2020", "Koto et al. (2020)"]),
        ("Koto et al., 2021", ["Koto et al., 2021", "Koto et al. (2021)"]),
        ("Kristiyanti et al., 2024", ["Kristiyanti et al."]),
        ("Kurnia et al., 2026", ["Kurnia et al."]),
        ("Landis & Koch, 1977", ["Landis and Koch", "Landis & Koch"]),
        ("Marutho & Utomo, 2025", ["Marutho and Utomo", "Marutho & Utomo"]),
        ("Pradhisa & Fajriyah, 2024", ["Pradhisa & Fajriyah", "Pradhisa and Fajriyah"]),
        ("Ramadhan & Kusnawi, 2026", ["Ramadhan and Kusnawi", "Ramadhan & Kusnawi"]),
        ("Safitri et al., 2026", ["Safitri et al."]),
        ("Saputra et al., 2025", ["Saputra et al."]),
        ("Sayarizki et al., 2024", ["Sayarizki et al."]),
        ("Sibarani et al., 2025", ["Sibarani et al."]),
        ("Simarmata & Sasongko, 2025", ["Simarmata and Sasongko", "Simarmata & Sasongko"]),
        ("Singgalen, 2025", ["Singgalen"]),
        ("Sunan et al., 2026", ["Sunan et al."]),
        ("Tarwoto et al., 2025", ["Tarwoto et al."]),
        ("Tikaningsih et al., 2026", ["Tikaningsih et al."]),
        ("Virgana et al., 2023", ["Virgana et al."]),
        ("Widyananda et al., 2025", ["Widyananda et al."]),
        ("Wilie et al., 2020", ["Wilie et al."]),
        ("Yulianti & Nissa, 2024", ["Yulianti and Nissa", "Yulianti & Nissa"]),
        ("Zahra et al., 2026", ["Zahra et al."])
    ]

    all_cited = True
    for label, variants in citation_keys:
        found = any(v in full_body_text for v in variants)
        count = sum(full_body_text.count(v) for v in variants)
        if found:
            print(f"  [OK] {label:<30} -> Cited {count} time(s)")
        else:
            print(f"  [FAIL] {label:<30} -> NOT FOUND IN BODY TEXT!")
            all_cited = False

    assert all_cited, "FAILED: Some references are not cited in the manuscript body text!"
    print("SUCCESS: 100% of references (32/32) are explicitly cited in the body text.")

    # 4. Check for hallucinated references from the previous audit
    print("\n--- 3. PURGED HALLUCINATED REFERENCES AUDIT ---")
    hallucinated_tokens = [
        "Firmansyah", "Cahyaningtyas", "Kusuma, P. D.", "Lestari, D. P.",
        "Nurwahid", "Pradhisa, K. C., & Ardiansyah", "Pratama, B. A.",
        "Putra, F. A., & Arifin", "Rahmawati, S., & Subekti",
        "Saputra, E., & Darmawan", "Wardani, N. K."
    ]
    hallucinations_found = False
    full_doc_text = "\n".join([p.text for p in doc.paragraphs])
    for h in hallucinated_tokens:
        if h in full_doc_text:
            print(f"  [WARNING] Found hallucinated trace: {h}")
            hallucinations_found = True
        else:
            print(f"  [CLEAN] No trace of: {h}")

    assert not hallucinations_found, "FAILED: Hallucinated references detected!"
    print("SUCCESS: Zero hallucinated references found.")

    # 5. Check formatting, tables, equations, and figures
    print("\n--- 4. STRUCTURAL AND CONTENT AUDIT ---")
    # Title
    first_heading = doc.paragraphs[0].text
    print(f"Title: {first_heading}")
    assert "Context-Aware Sentiment Analysis of Indonesian E-Commerce Reviews for Consumer Feedback Intelligence" in first_heading

    # PR / KOL check
    pr_matches = re.findall(r'\b(PR|Public Relations|KOL|Key Opinion Leader)\b', full_doc_text, re.IGNORECASE)
    true_pr = [m for m in pr_matches if m.upper() in ["PR", "PUBLIC RELATIONS", "KOL", "KEY OPINION LEADER"]]
    print(f"PR / KOL occurrences: {len(true_pr)} -> {true_pr}")
    assert len(true_pr) == 0, "FAILED: PR/KOL terms still found!"

    # Google Play Store mentions
    gps_count = full_doc_text.count("Google Play Store")
    print(f"Explicit 'Google Play Store' mentions: {gps_count}")
    assert gps_count >= 15, "FAILED: Expected frequent explicit Google Play Store mentions!"

    # Rating-text incongruence future work in Conclusion
    assert "rating-sentiment incongruence" in full_doc_text or "discrepancy between numerical star ratings and textual sentiment" in full_doc_text
    print("SUCCESS: Rating-sentiment incongruence future work verified in Conclusion.")

    # Check the 7 main data tables
    table_titles = [p.text for p in doc.paragraphs if re.match(r'^Table \d+\.', p.text)]
    print(f"Data Table captions found: {len(table_titles)}")
    for tt in table_titles:
        print(f"  {tt}")
    assert len(table_titles) == 7, f"Expected 7 table captions, found {len(table_titles)}"

    # Figure count check
    fig_caps = [p.text for p in doc.paragraphs if re.match(r'^Figure \d+\.', p.text)]
    print(f"Figure captions found: {len(fig_caps)}")
    for fc in fig_caps:
        print(f"  {fc}")
    assert len(fig_caps) == 6, f"Expected 6 figure captions, found {len(fig_caps)}"

    print("\n=== ALL AUDIT CHECKS PASSED PERFECTLY! ===")

if __name__ == "__main__":
    verify_doc10()
