import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_cover_letter_skanika():
    doc = docx.Document()
    
    # Page setup - A4, 2.54 cm margins
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
    def add_p(text="", bold=False, italic=False, size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, font_name="Times New Roman"):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if text:
            r = p.add_run(text)
            r.font.name = font_name
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.italic = italic
        return p

    # Sender Info
    p = add_p("Jakarta, 12 November 2026", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12)
    
    p = add_p("Hal: Pengajuan Naskah Artikel Ilmiah Orisinal\nLampiran: 1 (satu) Berkas Naskah Lengkap", bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=14)
    
    # Recipient
    p = add_p("Kepada Yth.\nDewan Redaksi / Editor-in-Chief\nSKANIKA: Sistem Komputer dan Teknik Informatika\nUniversitas Buddhi Dharma, Tangerang, Indonesia", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12)
    
    # Salutation
    add_p("Dengan hormat,", space_after=8)
    
    # Intro
    p = add_p()
    p.add_run("Bersama surat ini, kami bermaksud mengajukan naskah artikel ilmiah orisinal kami yang berjudul ")
    r_title = p.add_run("“Analisis Sentimen Berbasis Konteks Menggunakan IndoBERT pada Ulasan E-Commerce untuk Intelijensi Umpan Balik Konsumen”")
    r_title.bold = True
    p.add_run(" untuk dipertimbangkan agar dapat dipublikasikan pada ")
    p.add_run("SKANIKA: Sistem Komputer dan Teknik Informatika").bold = True
    p.add_run(".")
    
    # Background & Novelty
    p = add_p()
    p.add_run("Penelitian ini dilatarbelakangi oleh tingginya urgensi otomatisasi ")
    p.add_run("Consumer Feedback Intelligence").italic = True
    p.add_run(" dalam ekosistem lokapasar digital Indonesia, di mana ulasan konsumen kerap didominasi oleh bahasa gaul/slang, negasi ganda, serta ketimpangan kelas ekstrem yang memicu fenomena ")
    p.add_run("Neutral Collapse").italic = True
    p.add_run(" (hilangnya umpan balik netral yang konstruktif ke kelas mayoritas). Untuk mengatasi persoalan tersebut, riset ini menguji dan membandingkan secara komprehensif performa model ensemble pohon klasikal (Random Forest dan XGBoost berbasis TF-IDF dan SMOTE) berhadapan dengan arsitektur Transformer mutakhir (IndoBERT dan IndoBERTweet) dengan optimasi pembobotan ")
    p.add_run("Class-Weighted Cross-Entropy Loss").italic = True
    p.add_run(".")

    # Highlights
    add_p("Poin-poin kontribusi utama (*Key Highlights*) dari penelitian ini mencakup:", bold=True, space_after=4)
    
    bullets = [
        ("Kurasi Korpus Multi-Vendor Berskala Riil: ", "Mengumpulkan 16.000 ulasan dari 4 lokapasar terkemuka (Tokopedia, Shopee, Lazada, Bukalapak) yang dikurasi secara ketat menjadi 12.777 ulasan bersih menggunakan kamus normalisasi 150+ slang lokal dan validasi kesepakatan anotator (Cohen's Kappa κ = 0,8662)."),
        ("Resolusi Masalah Ketimpangan Kelas Netral: ", "IndoBERT berhasil mendongkrak F1-Score kelas netral minoritas hingga 40,73% (dan IndoBERTweet hingga 42,23%), melonjak signifikan dibandingkan model pohon Random Forest (7,31%) dan XGBoost (18,39%)."),
        ("Analisis Kritis Sintesis SMOTE pada Teks: ", "Membuktikan secara empiris bahwa interpolasi vektor sintetis SMOTE pada ruang dimensi tinggi TF-IDF menurunkan akurasi XGBoost sebesar 3,28% akibat distorsi batas keputusan leksikal."),
        ("Validasi Signifikansi Statistik & Rekomendasi Industri: ", "Uji signifikansi McNemar mengonfirmasi keunggulan prediktif IndoBERT secara mutlak (χ² = 78,64, p < 0,0001), dilengkapi analisis galat linguistik (litotes, sarkasme, rating incongruence) dan arsitektur integrasi Sistem Pendukung Keputusan (DSS) operasional.")
    ]
    for b_title, b_desc in bullets:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.25)
        p_b.paragraph_format.space_before = Pt(2)
        p_b.paragraph_format.space_after = Pt(4)
        p_b.paragraph_format.line_spacing = 1.15
        r_bt = p_b.add_run("• " + b_title)
        r_bt.bold = True
        p_b.add_run(b_desc)

    # Compliance statement
    p = add_p()
    p.add_run("Kami menegaskan bahwa naskah ini adalah karya ilmiah orisinal, bebas dari plagiarisme, belum pernah diterbitkan sebelumnya, dan saat ini tidak sedang dalam proses telaah atau pertimbangan pada jurnal/konferensi lain manapun. Seluruh penulis telah membaca dan menyetujui versi akhir naskah serta bersedia mematuhi seluruh kode etik publikasi yang ditetapkan oleh redaksi SKANIKA.")

    p = add_p()
    p.add_run("Naskah telah disusun secara cermat mengikuti Pedoman Penulisan ")
    p.add_run("Template SKANIKA 2024").bold = True
    p.add_run(" dengan panjang tepat 10 halaman, menggunakan format 1 kolom, sitasi numerik standar IEEE (termasuk referensi silang ke publikasi SKANIKA relevan), dan tabel berstandar akademik.")

    # Closing
    add_p("Besar harapan kami artikel ini dapat dinilai sesuai dengan ruang lingkup keilmuan SKANIKA dan diterima untuk dipublikasikan. Atas perhatian, waktu, dan kerja sama Bapak/Ibu Dewan Redaksi, kami menyampaikan terima kasih yang sebesar-besarnya.", space_after=14)

    # Signature Block
    add_p("Hormat kami,\nAtas nama seluruh penulis,", space_after=18)
    
    p_sig = add_p("Muhammad Farrel Haidar", bold=True, space_after=1)
    p_aff = add_p("Penulis Pertama / Peneliti Utama\nProgram Studi Informatika, Fakultas Ilmu Komputer\nInstitut Bisnis dan Informatika Kwik Kian Gie, Jakarta\nEmail: muhammadfarrelhaidar@gmail.com", space_after=10)

    p_sig2 = add_p("Muhammad Akbar Maulana, S.Kom., M.Kom.", bold=True, space_after=1)
    p_aff2 = add_p("Penulis Korespondensi (Corresponding Author)\nKetua Program Studi Informatika, Institut Bisnis dan Informatika Kwik Kian Gie\nEmail: muhammad.maulana@kwikkiangie.ac.id", space_after=0)

    out_path = r'c:\Users\Farrel\Documents\cobapenelitianpart4\docs\Cover_Letter_SKANIKA_Indo.docx'
    doc.save(out_path)
    print(f"Created: {out_path}")

def create_cover_letter_jiska():
    doc = docx.Document()
    
    # Page setup - A4, 2.54 cm margins
    for s in doc.sections:
        s.page_width = Inches(8.27)
        s.page_height = Inches(11.69)
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        
    def add_p(text="", bold=False, italic=False, size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_before=0, space_after=6, font_name="Times New Roman"):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if text:
            r = p.add_run(text)
            r.font.name = font_name
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.italic = italic
        return p

    # Sender Info
    add_p("Jakarta, November 12, 2026", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12)
    
    add_p("Subject: Submission of Original Research Article\nEnclosure: Complete Manuscript", bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=14)
    
    # Recipient
    add_p("To:\nThe Editorial Board / Editor-in-Chief\nJISKa (Jurnal Informatika Sunan Kalijaga)\nFaculty of Science and Technology, UIN Sunan Kalijaga Yogyakarta, Indonesia", align=WD_ALIGN_PARAGRAPH.LEFT, space_after=12)
    
    # Salutation
    add_p("Dear Editor-in-Chief and Esteemed Editorial Board Members,", space_after=8)
    
    # Intro
    p = add_p()
    p.add_run("We are pleased to submit our original research manuscript entitled ")
    r_title = p.add_run("“Context-Aware Sentiment Analysis of Indonesian E-Commerce Reviews for Consumer Feedback Intelligence”")
    r_title.bold = True
    p.add_run(" for consideration for publication as an Original Research Article in ")
    p.add_run("JISKa (Jurnal Informatika Sunan Kalijaga)").bold = True
    p.add_run(".")
    
    # Background & Novelty
    p = add_p()
    p.add_run("Customer reviews on digital retail marketplaces represent an indispensable asset for enterprise decision support and customer service escalation. However, automated sentiment mining in low-resource and vernacular languages such as colloquial Indonesian is severely hampered by pervasive slang, double negations, rhetorical contrastive shifts, and acute class imbalance. The latter frequently induces a destructive ")
    p.add_run("“Neutral Collapse”").italic = True
    p.add_run(" phenomenon, where actionable, constructive neutral feedback is misclassified into majority sentiment polarities. This study addresses these challenges through a rigorous empirical benchmark comparing traditional tree-based ensemble models (Random Forest and XGBoost with TF-IDF and SMOTE) against fine-tuned bidirectional contextual Transformers (IndoBERT and IndoBERTweet) integrated with class-weighted cross-entropy loss.")

    # Highlights
    add_p("The primary scientific contributions and findings of this study include:", bold=True, space_after=4)
    
    bullets = [
        ("Curated Multi-Vendor Corpus: ", "A real-world dataset comprising 16,000 raw reviews scraped from four major Indonesian platforms (Tokopedia, Shopee, Lazada, Bukalapak) was rigorously cleansed into 12,777 entries with a domain-specific 150+ slang normalizer and verified inter-annotator agreement (Cohen's Kappa κ = 0.8662)."),
        ("Overcoming the Neutral Collapse: ", "Fine-tuned IndoBERT achieved an overall accuracy of 65.26%, Macro-F1 of 61.76%, and ROC-AUC of 0.8055, resurrecting minority neutral F1-score to 40.73% (and IndoBERTweet to 42.23%), dramatically outperforming Random Forest (7.31%) and XGBoost (18.39%)."),
        ("Empirical Critique of SMOTE in Text NLP: ", "We demonstrate that applying synthetic minority oversampling (SMOTE) to high-dimensional TF-IDF vectors degrades XGBoost accuracy by 3.28% due to interpolation noise across sparse lexical boundaries."),
        ("Rigorous Statistical Significance & Decision Support Architecture: ", "McNemar's test confirms IndoBERT's statistical superiority over classical baselines (χ² = 78.64, p < 0.0001). Furthermore, the paper provides a qualitative taxonomy of linguistic errors (litotes, sarcasm, rating incongruence) and a scalable Decision Support System (DSS) framework for automated service ticket triage.")
    ]
    for b_title, b_desc in bullets:
        p_b = doc.add_paragraph()
        p_b.paragraph_format.left_indent = Inches(0.25)
        p_b.paragraph_format.space_before = Pt(2)
        p_b.paragraph_format.space_after = Pt(4)
        p_b.paragraph_format.line_spacing = 1.15
        r_bt = p_b.add_run("• " + b_title)
        r_bt.bold = True
        p_b.add_run(b_desc)

    # Compliance statement
    p = add_p()
    p.add_run("We confirm that this manuscript represents original work, is free of plagiarism, has not been published elsewhere, and is not currently under consideration by any other journal or conference. All authors have reviewed and approved the manuscript, and have contributed significantly to the research design, implementation, and manuscript preparation.")

    p = add_p()
    p.add_run("The paper has been thoroughly formatted according to the ")
    p.add_run("Template JISKa 2025").bold = True
    p.add_run(" guidelines, featuring high-resolution 300 DPI figures, academic three-line bordered tables, and 32 contemporary, fully verified references formatted in IEEE style.")

    # Closing
    add_p("We believe this manuscript closely aligns with JISKa's scope in Artificial Intelligence, Natural Language Processing, and Applied Information Systems. Thank you very much for your time, consideration, and the coordination of the peer-review process.", space_after=14)

    # Signature Block
    add_p("Sincerely yours,\nOn behalf of all authors,", space_after=18)
    
    add_p("Muhammad Farrel Haidar", bold=True, space_after=1)
    add_p("Lead Author & Primary Researcher\nDepartment of Informatics, Faculty of Computer Science\nInstitut Bisnis dan Informatika Kwik Kian Gie, Jakarta, Indonesia\nEmail: muhammadfarrelhaidar@gmail.com", space_after=10)

    add_p("Muhammad Akbar Maulana, M.Kom.", bold=True, space_after=1)
    add_p("Corresponding Author\nHead of Informatics Department, Institut Bisnis dan Informatika Kwik Kian Gie\nEmail: muhammad.maulana@kwikkiangie.ac.id", space_after=0)

    out_path = r'c:\Users\Farrel\Documents\cobapenelitianpart4\docs\Cover_Letter_JISKa_ENG.docx'
    doc.save(out_path)
    print(f"Created: {out_path}")

create_cover_letter_skanika()
create_cover_letter_jiska()
