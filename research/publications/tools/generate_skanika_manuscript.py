# -*- coding: utf-8 -*-
"""
Generator Naskah Jurnal SKANIKA (Bahasa Indonesia)
Format: SKANIKA: Sistem Komputer dan Teknik Informatika (E-ISSN: 2721-4788)
Target Panjang: 10 - 12 Halaman (A4, TNR 10/11 pt, Margin 3-3-3-3 cm, IEEE Citation Style)
Output:
  - docs/SKANIKA_Manuscript_Indo.docx
  - docs/SKANIKA_Manuscript_Indo.pdf
"""

import os
import shutil
import subprocess
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def build_skanika_manuscript():
    template_path = "Template_SKANIKA_2024.docx"
    if os.path.exists(template_path):
        print(f"Loading official SKANIKA template base from: {template_path}")
        doc = docx.Document(template_path)
        body = doc._body._element
        for c in list(body):
            if c.tag.endswith('sectPr'):
                continue
            body.remove(c)
    else:
        doc = docx.Document()

    # Page setup - A4, SKANIKA margins: 3.0 cm on all 4 sides
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(3.0)
    section.bottom_margin = Cm(3.0)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(3.0)

    # Configure Header & Footer
    # Header: SKANIKA journal details
    header = section.header
    header.is_linked_to_previous = False
    if len(header.paragraphs) >= 2:
        p0 = header.paragraphs[0]
        p0.text = "SKANIKA: Sistem Komputer dan Teknik Informatika"
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p0.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            r.font.italic = True
        p1 = header.paragraphs[1]
        p1.text = "Volume xx, Nomor xx, Bulan Tahun, Halaman 999-999                                               E-ISSN: 2721-4788"
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p1.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            r.font.italic = True
        while len(header.paragraphs) > 2:
            p_rem = header.paragraphs[-1]._p
            p_rem.getparent().remove(p_rem)
    else:
        p_hdr = header.paragraphs[0] if len(header.paragraphs) > 0 else header.add_paragraph()
        p_hdr.text = "SKANIKA: Sistem Komputer dan Teknik Informatika\nVolume xx, Nomor xx, Bulan Tahun, Halaman 999-999                                               E-ISSN: 2721-4788"
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p_hdr.runs:
            r.font.name = 'Times New Roman'
            r.font.size = Pt(8.5)
            r.font.italic = True

    # Footer: Author names and page number
    footer = section.footer
    footer.is_linked_to_previous = False
    p_ftr = footer.paragraphs[0] if len(footer.paragraphs) > 0 else footer.add_paragraph()
    p_ftr.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_ftr.text = ""
    r_ftr_txt = p_ftr.add_run("Muhammad Farrel Haidar & Muhammad Akbar Maulana | Hal. ")
    r_ftr_txt.font.name = 'Times New Roman'
    r_ftr_txt.font.size = Pt(9)
    # Add page number field
    fldSimple = parse_xml(r'<w:fldSimple %s w:instr="PAGE"/>' % nsdecls('w'))
    p_ftr._p.append(fldSimple)

    # Configure default style
    normal_style = doc.styles['Normal']
    normal_font = normal_style.font
    normal_font.name = 'Times New Roman'
    normal_font.size = Pt(10)
    normal_font.color.rgb = RGBColor(0, 0, 0)
    normal_style.paragraph_format.line_spacing = 1.0
    normal_style.paragraph_format.space_after = Pt(3)
    normal_style.paragraph_format.space_before = Pt(0)

    def add_para(text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=3.5, space_before=0, bold=False, italic=False, size=10):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.font.bold = True
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2.5)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)
        r.font.bold = True
        return p

    def add_figure(img_path, caption_text, width_in=5.6):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(5)
            p_img.paragraph_format.space_after = Pt(2)
            run = p_img.add_run()
            run.add_picture(img_path, width=Inches(width_in))
            
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(6)
            p_cap.paragraph_format.keep_with_next = True
            
            # Caption format: Times New Roman 9.5 pt bold label
            parts = caption_text.split('. ', 1)
            if len(parts) == 2:
                r1 = p_cap.add_run(parts[0] + '. ')
                r1.font.name = 'Times New Roman'
                r1.font.size = Pt(9.5)
                r1.font.bold = True
                r2 = p_cap.add_run(parts[1])
                r2.font.name = 'Times New Roman'
                r2.font.size = Pt(9.5)
                r2.font.bold = False
            else:
                r = p_cap.add_run(caption_text)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(9.5)
                r.font.bold = True
        else:
            print(f"Warning: Gambar {img_path} tidak ditemukan!")

    def set_cell_props(cell, text, bold=False, italic=False, size=8.5, align=WD_ALIGN_PARAGRAPH.LEFT):
        p = cell.paragraphs[0]
        p.alignment = align
        p.paragraph_format.space_before = Pt(1.5)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic

    def set_table_col_widths(table, col_widths_dxa):
        tbl = table._tbl
        tblGrid = tbl.find(qn('w:tblGrid'))
        if tblGrid is not None:
            tbl.remove(tblGrid)
        tblGrid = parse_xml(f'<w:tblGrid {nsdecls("w")}/>')
        for w in col_widths_dxa:
            col_elm = parse_xml(f'<w:gridCol {nsdecls("w")} w:w="{w}"/>')
            tblGrid.append(col_elm)
        tblPr = tbl.find(qn('w:tblPr'))
        if tblPr is not None:
            tblPr.addnext(tblGrid)
        else:
            tbl.insert(0, tblGrid)
        
        for row in table.rows:
            trPr = row._tr.get_or_add_trPr()
            if trPr.find(qn('w:cantSplit')) is None:
                trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            for idx, cell in enumerate(row.cells):
                if idx < len(col_widths_dxa):
                    w_dxa = col_widths_dxa[idx]
                    tcPr = cell._tc.get_or_add_tcPr()
                    for child in list(tcPr):
                        if child.tag.endswith('tcW'):
                            tcPr.remove(child)
                    tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w_dxa}" w:type="dxa"/>')
                    tcPr.append(tcW)

    def set_table_borders(table):
        tblPr = table._tbl.tblPr
        tblBorders = parse_xml(
            f'<w:tblBorders {nsdecls("w")}>\n'
            f'  <w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>\n'
            f'  <w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>\n'
            f'  <w:left w:val="none"/>\n'
            f'  <w:right w:val="none"/>\n'
            f'  <w:insideH w:val="none"/>\n'
            f'  <w:insideV w:val="none"/>\n'
            f'</w:tblBorders>'
        )
        tblPr.append(tblBorders)
        if len(table.rows) > 0:
            for cell in table.rows[0].cells:
                tcPr = cell._tc.get_or_add_tcPr()
                tcBorders = parse_xml(
                    f'<w:tcBorders {nsdecls("w")}>\n'
                    f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                    f'</w:tcBorders>'
                )
                tcPr.append(tcBorders)

    def add_equation_box(omath_xml, eq_num_str):
        tbl_xml = f"""<w:tbl xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
          <w:tblPr>
            <w:tblW w:w="8500" w:type="dxa"/>
            <w:jc w:val="center"/>
            <w:tblBorders>
              <w:top w:val="nil"/>
              <w:left w:val="nil"/>
              <w:bottom w:val="nil"/>
              <w:right w:val="nil"/>
              <w:insideH w:val="nil"/>
              <w:insideV w:val="nil"/>
            </w:tblBorders>
            <w:tblLayout w:type="fixed"/>
          </w:tblPr>
          <w:tblGrid>
            <w:gridCol w:w="7900"/>
            <w:gridCol w:w="600"/>
          </w:tblGrid>
          <w:tr>
            <w:trPr>
              <w:cantSplit w:val="1"/>
              <w:trHeight w:val="420" w:hRule="atLeast"/>
            </w:trPr>
            <w:tc>
              <w:tcPr>
                <w:tcW w:w="7900" w:type="dxa"/>
                <w:vAlign w:val="center"/>
              </w:tcPr>
              <w:p>
                <w:pPr>
                  <w:jc w:val="center"/>
                  <w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/>
                </w:pPr>
                {omath_xml}
              </w:p>
            </w:tc>
            <w:tc>
              <w:tcPr>
                <w:tcW w:w="600" w:type="dxa"/>
                <w:vAlign w:val="center"/>
              </w:tcPr>
              <w:p>
                <w:pPr>
                  <w:jc w:val="right"/>
                  <w:spacing w:before="40" w:after="40" w:line="240" w:lineRule="auto"/>
                </w:pPr>
                <w:r>
                  <w:rPr>
                    <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>
                    <w:sz w:val="20"/>
                  </w:rPr>
                  <w:t>{eq_num_str}</w:t>
                </w:r>
              </w:p>
            </w:tc>
          </w:tr>
        </w:tbl>"""
        tbl_elm = parse_xml(tbl_xml)
        p_dummy = doc.add_paragraph()
        p_dummy._p.addprevious(tbl_elm)
        p_dummy._p.getparent().remove(p_dummy._p)

    # ==========================================
    # 1. JUDUL & IDENTITAS PENULIS (TNR 14 pt Bold Maks 15 Kata)
    # ==========================================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(8)
    r_title = p_title.add_run("Analisis Sentimen Berbasis Konteks Menggunakan IndoBERT pada Ulasan E-Commerce untuk Intelijensi Umpan Balik Konsumen")
    r_title.font.name = 'Times New Roman'
    r_title.font.size = Pt(14)
    r_title.font.bold = True

    # Penulis
    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_after = Pt(2)
    r_a1 = p_auth.add_run("Muhammad Farrel Haidar")
    r_a1.font.name = 'Times New Roman'
    r_a1.font.size = Pt(10)
    r_a1.font.bold = True
    r_s1 = p_auth.add_run("1")
    r_s1.font.name = 'Times New Roman'
    r_s1.font.size = Pt(10)
    r_s1.font.bold = True
    r_s1.font.superscript = True
    r_cm = p_auth.add_run(", ")
    r_cm.font.name = 'Times New Roman'
    r_cm.font.size = Pt(10)
    r_cm.font.bold = True
    r_a2 = p_auth.add_run("Muhammad Akbar Maulana")
    r_a2.font.name = 'Times New Roman'
    r_a2.font.size = Pt(10)
    r_a2.font.bold = True
    r_s2 = p_auth.add_run("2*")
    r_s2.font.name = 'Times New Roman'
    r_s2.font.size = Pt(10)
    r_s2.font.bold = True
    r_s2.font.superscript = True

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_after = Pt(2)
    r_ins = p_inst.add_run("1,2Program Studi Informatika, Fakultas Ilmu Komputer, Institut Bisnis dan Informatika Kwik Kian Gie, Jakarta, Indonesia")
    r_ins.font.name = 'Times New Roman'
    r_ins.font.size = Pt(9.5)

    p_email = doc.add_paragraph()
    p_email.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_email.paragraph_format.space_after = Pt(1)
    r_em = p_email.add_run("E-mail: 1muhammadfarrelhaidar@gmail.com, 2*muhammad.maulana@kwikkiangie.ac.id")
    r_em.font.name = 'Times New Roman'
    r_em.font.size = Pt(9.5)

    p_corr = doc.add_paragraph()
    p_corr.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_corr.paragraph_format.space_after = Pt(10)
    r_cor = p_corr.add_run("(* : corresponding author)")
    r_cor.font.name = 'Times New Roman'
    r_cor.font.size = Pt(9)
    r_cor.font.italic = True

    # ==========================================
    # 2. ABSTRAK (INDONESIA) - TNR 10 pt Italic Maks 200 Kata
    # ==========================================
    p_abs_id_title = doc.add_paragraph()
    p_abs_id_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs_id_title.paragraph_format.space_after = Pt(2)
    r_abs_lbl = p_abs_id_title.add_run("Abstrak")
    r_abs_lbl.font.name = 'Times New Roman'
    r_abs_lbl.font.size = Pt(10.5)
    r_abs_lbl.font.bold = True

    p_abs_id = doc.add_paragraph()
    p_abs_id.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs_id.paragraph_format.space_after = Pt(3)
    p_abs_id.paragraph_format.line_spacing = 1.0
    r_abs_txt = p_abs_id.add_run(
        "Analisis sentimen otomatis terhadap ulasan pengguna di Google Play Store sangat krusial bagi intelijensi umpan balik konsumen "
        "(consumer feedback intelligence), eskalasi layanan, dan analitik pengalaman pelanggan pada ekosistem lokapasar digital. Namun, "
        "ulasan e-commerce Indonesia didominasi bahasa gaul, negasi ganda, konjungsi kontrastif, serta ketimpangan kelas akut yang memicu fenomena "
        "Neutral Collapse, di mana umpan balik konstruktif terserap ke polaritas mayoritas. Penelitian ini membandingkan model ensemble berbasis pohon "
        "(Random Forest dan XGBoost dengan TF-IDF dan SMOTE) terhadap arsitektur Transformer kontekstual (IndoBERT dan IndoBERTweet) menggunakan fungsi rugi "
        "Class-Weighted Cross-Entropy Loss. Dari 16.000 ulasan mentah multi-vendor (Tokopedia, Shopee, Lazada, Bukalapak), sebanyak 12.777 ulasan bersih "
        "dikurasi melalui kamus slang 150+ kata dan disambiguasi rating-leksikon dengan kesepakatan antar-anotator (Cohen's Kappa 0,8662). "
        "Hasil eksperimen membuktikan keunggulan mutlak IndoBERT dengan akurasi 65,26%, Macro-F1 61,76%, dan ROC-AUC 0,8055. IndoBERT berhasil "
        "memulihkan F1 kelas netral hingga 40,73% (dan IndoBERTweet 42,23%), berbanding 7,31% pada Random Forest dan 18,39% pada XGBoost, "
        "sedangkan SMOTE menurunkan akurasi XGBoost sebesar 3,28%. Uji McNemar mengonfirmasi keunggulan statistik signifikan IndoBERT (χ² = 78,64, p < 0,0001) "
        "sebagai fondasi andal bagi Sistem Pendukung Keputusan operasional e-commerce."
    )
    r_abs_txt.font.name = 'Times New Roman'
    r_abs_txt.font.size = Pt(10)
    r_abs_txt.font.italic = True

    p_kw_id = doc.add_paragraph()
    p_kw_id.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw_id.paragraph_format.space_after = Pt(8)
    r_kw_id_lbl = p_kw_id.add_run("Kata kunci: ")
    r_kw_id_lbl.font.name = 'Times New Roman'
    r_kw_id_lbl.font.size = Pt(10)
    r_kw_id_lbl.font.bold = True
    r_kw_id_txt = p_kw_id.add_run("Analisis Sentimen, IndoBERT, Random Forest, XGBoost, Intelijensi Umpan Balik Konsumen")
    r_kw_id_txt.font.name = 'Times New Roman'
    r_kw_id_txt.font.size = Pt(10)

    # ==========================================
    # 3. ABSTRACT (ENGLISH) - TNR 10 pt Italic Max 200 Words
    # ==========================================
    p_abs_en_title = doc.add_paragraph()
    p_abs_en_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs_en_title.paragraph_format.space_after = Pt(2)
    r_absen_lbl = p_abs_en_title.add_run("Abstract")
    r_absen_lbl.font.name = 'Times New Roman'
    r_absen_lbl.font.size = Pt(10.5)
    r_absen_lbl.font.bold = True
    r_absen_lbl.font.italic = True

    p_abs_en = doc.add_paragraph()
    p_abs_en.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs_en.paragraph_format.space_after = Pt(3)
    p_abs_en.paragraph_format.line_spacing = 1.0
    r_absen_txt = p_abs_en.add_run(
        "Automated sentiment analysis of Google Play Store user reviews is essential for consumer feedback intelligence, operational service escalation, "
        "and customer experience analytics in digital retail marketplaces. However, Indonesian e-commerce reviews exhibit pervasive colloquial slang, "
        "double negations, contrastive syntax, and acute class imbalance manifesting as Neutral Collapse, where constructive feedback is absorbed into majority polarities. "
        "This study benchmarks tree-based ensembles (Random Forest and XGBoost with TF-IDF and SMOTE) against deep contextual Transformers (IndoBERT and IndoBERTweet) "
        "using Class-Weighted Cross-Entropy Loss. From 16,000 raw multi-vendor reviews (Tokopedia, Shopee, Lazada, Bukalapak), 12,777 cleaned samples were curated "
        "via a 150-word slang lexicon and dual-annotator hybrid disambiguation (Cohen's Kappa of 0.8662). Fine-tuned IndoBERT established superior performance "
        "(65.26% accuracy, 61.76% Macro-F1, and 0.8055 ROC-AUC). While Random Forest (7.31% F1) and XGBoost (18.39% F1) suffered severe neutral collapse, "
        "IndoBERT restored neutral F1 to 40.73% and IndoBERTweet reached 42.23%, whereas SMOTE degraded XGBoost accuracy by 3.28 percentage points. "
        "McNemar testing confirms IndoBERT's statistically significant superiority (chi-square = 78.64, p < 0.0001) for enterprise Decision Support Systems."
    )
    r_absen_txt.font.name = 'Times New Roman'
    r_absen_txt.font.size = Pt(10)
    r_absen_txt.font.italic = True

    p_kw_en = doc.add_paragraph()
    p_kw_en.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw_en.paragraph_format.space_after = Pt(10)
    r_kw_en_lbl = p_kw_en.add_run("Keywords: ")
    r_kw_en_lbl.font.name = 'Times New Roman'
    r_kw_en_lbl.font.size = Pt(10)
    r_kw_en_lbl.font.bold = True
    r_kw_en_lbl.font.italic = True
    r_kw_en_txt = p_kw_en.add_run("Sentiment Analysis, IndoBERT, Random Forest, XGBoost, Consumer Feedback Intelligence")
    r_kw_en_txt.font.name = 'Times New Roman'
    r_kw_en_txt.font.size = Pt(10)
    r_kw_en_txt.font.italic = True

    # ==========================================
    # 4. PENDAHULUAN
    # ==========================================
    add_h1("1. PENDAHULUAN")
    add_para(
        "Ekspansi pesat ekosistem perdagangan digital di Asia Tenggara, khususnya Indonesia, telah mendorong transformasi mendasar dalam dinamika komunikasi "
        "konsumen dan operasional lokapasar digital [1]. Platform e-commerce terkemuka seperti Tokopedia, Shopee, Lazada, dan Bukalapak melayani puluhan juta "
        "pengguna aktif harian yang menyalurkan aliran umpan balik masif melalui etalase digital Google Play Store [2], [3]. Ulasan ulasan pengguna ini merefleksikan "
        "kondisi operasional langsung, mulai dari efisiensi antarmuka aplikasi, keandalan sistem pembayaran terintegrasi, hingga kinerja jaringan logistik pengiriman [4], [5]. "
        "Bagi manajemen lokapasar, umpan balik tersebut memuat intelijensi bisnis krusial (*Consumer Feedback Intelligence*) yang mendasari Sistem Pendukung Keputusan "
        "(SPK/DSS) untuk eskalasi keluhan kritis dan pemeliharaan retensi pelanggan [6], [7]."
    )
    add_para(
        "Meskipun ulasan pengguna sangat berharga, ekstraksi informasi berhadapan dengan karakteristik bahasa informal Indonesia yang khas dan kompleks. "
        "Ulasan di Google Play Store sarat partikel slang (*'bgt'*, *'bapuk'*, *'lemot'*, *'zonk'*), singkatan fonetik (*'bgt'*, *'sdh'*, *'ttp'*), negasi bertumpuk, "
        "serta struktur konjungsi pertentangan (*'bagus tapi pengiriman lambat'*) [8], [9]. Di samping tantangan linguistik, kendala struktural yang paling destruktif "
        "adalah ketimpangan distribusi kelas data (*class imbalance*) [10], [18]. Mayoritas pengguna cenderung menulis ulasan pada dua kutub emosional ekstrem: "
        "keluhan operasional tajam (bintang 1-2) atau apresiasi spontan (bintang 4-5). Sebaliknya, ulasan netral (bintang 3) yang sarat evaluasi berimbang, saran fitur "
        "konstruktif, dan transaksi bersyarat terjepit menjadi kelas minoritas akut (hanya 20,95% korpus) [2]."
    )
    add_para(
        "Ketimpangan kelas ekstrem ini memicu fenomena kegagalan klasifikasi yang disebut *Neutral Collapse* [18]. Pada model pohon keputusan tradisional berbasis n-gram "
        "seperti Random Forest dan Extreme Gradient Boosting (XGBoost) [15], algoritma cenderung mengorbankan kelas minoritas demi memaksimalkan akurasi global. "
        "Akibatnya, batas keputusan (*decision boundaries*) terdesak oleh kelas mayoritas, menyebabkan ulasan netral diserap secara keliru ke polaritas negatif atau positif. "
        "Upaya konvensional menangani ketimpangan kelas sering mengandalkan teknik oversampling sintetis seperti *Synthetic Minority Over-sampling Technique* (SMOTE) [30], [31]. "
        "Namun, sintesis vektor interpolasi buatan pada ruang fitur TF-IDF yang berdimensi tinggi (10.000 fitur) dan sangat jarang (*sparse*) justru mengaburkan batas pemisah antar-kelas, "
        "mengintroduksi derau (*boundary noise*), dan mendegradasi akurasi generalisasi pada ulasan multi-kelas [18]."
    )
    add_para(
        "Dalam lanskap riset pemrosesan bahasa alami (NLP) di Indonesia, penelitian terdahulu telah menerapkan algoritma machine learning konvensional seperti Naïve Bayes, "
        "SVM, dan Random Forest berbasis pembobotan kata TF-IDF [19], [20], [21]. Namun, model representasi berbasis kantong kata (*bag-of-words*) tersebut gagal mengenali "
        "ketergantungan kontekstual jarak jauh dan pergeseran makna akibat sarkasme atau konjungsi kontrastif [11], [12]. Perkembangan arsitektur Transformer ter-pralatih "
        "seperti IndoBERT [24] dan IndoBERTweet [25] menawarkan terobosan fundamental melalui mekanisme atensi-diri dwiarah (*bidirectional self-attention*). "
        "Sejumlah penelitian terkini membuktikan keunggulan IndoBERT dibandingkan model sekuensial Bi-LSTM [9], [10] dan algoritma pohon [11], [12], [13], [14], [15], [16], [17]. "
        "Akan tetapi, mayoritas studi terdahulu berfokus pada ulasan biner (positif vs negatif), mengevaluasi korpus vendor tunggal, atau menerapkan SMOTE tanpa mengevaluasi degradasi ruang TF-IDF [32], [33]."
    )
    add_para(
        "Untuk menjawab keterbatasan tersebut, penelitian ini menghadirkan lima kontribusi ilmiah utama: "
        "1) Mengkurasi korpus komprehensif 12.777 ulasan multi-vendor (Tokopedia, Shopee, Lazada, Bukalapak) dengan disambiguasi rating-leksikon dan audit dual-anotator (Cohen's Kappa 0,8662) [28]; "
        "2) Melakukan pembandingan empiris ketat antara model ensemble pohon (Random Forest, XGBoost) melawan Transformer kontekstual (IndoBERT base-p1, IndoBERTweet) [23], [24], [25]; "
        "3) Membuktikan secara empiris kegagalan interpolasi SMOTE pada ruang TF-IDF dan menghadirkan solusi mitigasi *Neutral Collapse* melalui optimasi *Class-Weighted Cross-Entropy Loss*; "
        "4) Melakukan studi ablasi modular 4-tahap untuk membedah kontribusi normalisasi slang, perluasan jendela konteks 256 token, dan pembobotan loss; serta "
        "5) Melakukan uji signifikansi statistik McNemar (χ² = 78,64, p < 0,0001) dan dekonstruksi galat linguistik kualitatif yang diintegrasikan ke dalam arsitektur Decision Support System."
    )

    # ==========================================
    # 5. METODE PENELITIAN
    # ==========================================
    add_h1("2. METODE PENELITIAN")
    add_para(
        "Penelitian eksperimental kuantitatif ini dilaksanakan pada Laboratorium Kecerdasan Komputasional dan Pemrosesan Bahasa Alami di Jakarta, Indonesia. "
        "Tahapan penelitian meliputi pengumpulan korpus data, pra-pemrosesan teks, anotasi hibrida, rekayasa fitur TF-IDF dan oversampling SMOTE, "
        "fine-tuning arsitektur Transformer kontekstual dengan Class-Weighted Cross-Entropy Loss, evaluasi metrik kinerja, dan validasi signifikansi statistik McNemar. "
        "Alur komputasi diimplementasikan menggunakan Python dengan pustaka google-play-scraper, langdetect, Scikit-learn, XGBoost, imbalanced-learn, serta PyTorch dan "
        "Hugging Face Transformers yang diakselerasi kartu grafis NVIDIA GPU FP16."
    )

    add_h2("2.1. Desain Penelitian dan Sumber Korpus Data")
    add_para(
        "Data primer dihimpun dari Google Play Store mencakup empat platform lokapasar terbesar di Indonesia: Tokopedia, Shopee, Lazada, dan Bukalapak [1], [2]. "
        "Dari total 16.000 ulasan mentah yang diekstraksi secara seimbang (masing-masing 4.000 ulasan), diterapkan pemfilteran bahasa menggunakan langdetect, eliminasi duplikasi "
        "persis, serta penyaringan string kosong, menghasilkan korpus akhir terkurasi sebanyak 12.777 sampel ulasan bersih."
    )

    add_figure("paper_assets/figure1_data_distribution.png", "Gambar 1. Distribusi data polaritas sentimen pada empat lokapasar e-commerce Indonesia", width_in=5.4)

    add_para(
        "Gambar 1 mengilustrasikan sebaran empiris korpus ulasan bersih pada masing-masing vendor. Dataset memperlihatkan ketimpangan kelas yang persisten: "
        "kelas Negatif mendominasi secara signifikan sebesar 47,15% (6.024 ulasan), diikuti kelas Positif sebesar 31,90% (4.076 ulasan), sedangkan kelas Netral membentuk "
        "minoritas akut sebesar 20,95% (2.677 ulasan). Korpus dibagi secara bertingkat (*stratified split*) menjadi 80% data latih (10.221 ulasan), 10% data validasi (1.278 ulasan), "
        "dan 10% data uji independen (1.278 ulasan) dengan rincian kelas uji: 603 Negatif, 268 Netral, dan 407 Positif."
    )

    add_h2("2.2. Pra-pemrosesan Teks dan Normalisasi Slang")
    add_para(
        "Pipeline pra-pemrosesan teks dirancang adaptif untuk mempertahankan integritas sintaksis konteks. Tahapan mencakup: *case folding*, penghapusan URL dan tanda baca non-alfanumerik, "
        "deduplikasi karakter berulang (*elongated words*, misal 'paraaahhh' menjadi 'parah'), serta normalisasi kata slang berbasis kamus leksikon domain e-commerce yang dihimpun "
        "secara khusus mencakup lebih dari 150 lema kata gaul [8], [22]. Berbeda dengan model klasik yang menerapkan *stopword removal* dan *stemming* agresif, pada model Transformer "
        "partikel negasi (*'tidak'*, *'bukan'*, *'belum'*) dan kata hubung kontrastif (*'tapi'*, *'namun'*, *'sayang'*) dipertahankan penuh guna mencegah hilangnya inversi makna polaritas."
    )

    # TABEL 1: SLANG
    p_t1 = doc.add_paragraph()
    p_t1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t1.paragraph_format.space_before = Pt(5)
    p_t1.paragraph_format.space_after = Pt(2)
    p_t1.paragraph_format.keep_with_next = True
    r_t1 = p_t1.add_run("Tabel 1. Sampel leksikon normalisasi kata gaul/slang e-commerce Indonesia")
    r_t1.font.name = 'Times New Roman'
    r_t1.font.size = Pt(9.5)
    r_t1.font.bold = True

    t1 = doc.add_table(rows=11, cols=3)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t1.autofit = False
    set_table_col_widths(t1, [2600, 2600, 3300])
    t1_headers = ["Token Slang Asli", "Bentuk Baku (EBI)", "Kategori Makna"]
    for j, h in enumerate(t1_headers):
        set_cell_props(t1.cell(0, j), h, bold=True, size=8.5)
    t1_data = [
        ("bapuk / borok", "rusak / sangat buruk", "Keluhan Kualitas Aplikasi"),
        ("lemot / lelet", "lambat", "Keluhan Kinerja / Latensi"),
        ("zonk", "hampa / tertipu", "Kekecewaan Promo / Produk"),
        ("bgt / bngt", "sangat", "Penguat Derajat Intensitas"),
        ("ttp / ttep", "tetap", "Keterangan Kontinuitas"),
        ("sdh / udh", "sudah", "Aspek Waktu Perfektif"),
        ("gaje", "tidak jelas", "Ketidakjelasan Sistem / Kebijakan"),
        ("ongkir", "ongkos kirim", "Entitas Tarif Logistik"),
        ("seller", "penjual", "Pihak Transaksi / Merchant"),
        ("cancel", "batal", "Tindakan Pembatalan Pesanan")
    ]
    for i, row in enumerate(t1_data):
        for j, val in enumerate(row):
            set_cell_props(t1.cell(i+1, j), val, size=8.5)
    set_table_borders(t1)

    add_h2("2.3. Disambiguasi Anotasi dan Uji Kesepakatan Anotator")
    add_para(
        "Penetapan label *ground truth* pada ulasan ulasan bintang 3 diselesaikan melalui pendekatan hibrida leksikon-rating [27]. Ulasan bintang 1-2 secara default "
        "diberi label Negatif, sedangkan bintang 4-5 diberi label Positif. Untuk mengatasi ketidakpastian ulasan bintang 3, skor leksikon polaritas dihitung berdasarkan agregasi "
        "leksikon sentimen domain Indonesia. Untuk memvalidasi keandalan label, dilakukan audit kesepakatan dual-anotator independen pada 500 sampel ulasan terstratifikasi. "
        "Tingkat kesepakatan dihitung menggunakan statistik Cohen's Kappa melalui Persamaan (1):"
    )

    omml_kappa = """<m:oMathPara><m:oMath>
      <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>κ</m:t></m:r>
      <m:r><m:t> = </m:t></m:r>
      <m:f>
        <m:fPr><m:type m:val="bar"/></m:fPr>
        <m:num>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>P</m:t></m:r>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>o</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t> - </m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>P</m:t></m:r>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>e</m:t></m:r></m:sub></m:sSub>
        </m:num>
        <m:den>
          <m:r><m:t>1 - </m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>P</m:t></m:r>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>e</m:t></m:r></m:sub></m:sSub>
        </m:den>
      </m:f>
    </m:oMath></m:oMathPara>"""
    add_equation_box(omml_kappa, "(1)")

    add_para(
        "di mana P_o melambangkan probabilitas kesepakatan teramati (observasi) dan P_e adalah probabilitas kesepakatan acak. Evaluasi menghasilkan nilai "
        "Cohen's Kappa sebesar 0,8662 dengan konsistensi heuristik sebesar 89,39%, yang menurut taksonomi Landis & Koch (1977) berada pada kategori kesepakatan "
        "*Almost Perfect Agreement* (κ > 0,80) [28], menjamin reliabilitas validitas data uji."
    )

    add_h2("2.4. Arsitektur Transformer Kontekstual dan Optimasi Loss Berbobot")
    add_para(
        "Model Transformer kontekstual menggunakan fondasi pre-trained IndoBERT (`indobert-base-p1`, 124 juta parameter) [24] dan IndoBERTweet (`indobertweet-base-uncased`) [25]. "
        "Teks ulasan ditokenisasi menggunakan WordPiece tokenizer dengan batas panjang sekuens maksimal L = 256 token. Representasi vektor [CLS] dilewatkan pada lapisan "
        "dropout (p = 0.2) dan dense classifier linier ke dalam 3 logit kelas keluaran."
    )
    add_para(
        "Untuk menanggulangi ketimpangan distribusi kelas dan mencegah fenomena *Neutral Collapse*, proses pelatihan dioptimalkan menggunakan fungsi rugi "
        "*Class-Weighted Cross-Entropy Loss* (CWCE). Bobot kelas w_c dihitung secara inversi frekuensi termodifikasi melalui Persamaan (2):"
    )

    omml_cwce = """<m:oMathPara><m:oMath>
      <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>L</m:t></m:r>
      <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>CWCE</m:t></m:r></m:sub></m:sSub>
      <m:r><m:t> = - </m:t></m:r>
      <m:nary>
        <m:naryPr><m:char m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>
        <m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c=1</m:t></m:r></m:sub>
        <m:sup><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>C</m:t></m:r></m:sup>
        <m:e>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>w</m:t></m:r>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t> · </m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>y</m:t></m:r>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t> · log(</m:t></m:r>
          <m:acc>
            <m:accPr><m:chr m:val="^"/></m:accPr>
            <m:e><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>y</m:t></m:r></m:e>
          </m:acc>
          <m:sSub><m:sSubPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sub><m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>)</m:t></m:r>
        </m:e>
      </m:nary>
    </m:oMath></m:oMathPara>"""
    add_equation_box(omml_cwce, "(2)")

    add_para(
        "di mana y_c adalah label ground truth biner (one-hot), ŷ_c adalah estimasi probabilitas prediksi model setelah aktivasi softmax, dan w_c adalah bobot penalti kelas: "
        "w_Negatif = 0,7065; w_Netral = 1,5909; dan w_Positif = 1,0449. Bobot w_c yang lebih tinggi secara signifikan pada kelas Netral memaksa gradien optimasi "
        "AdamW (learning rate 2e-5, weight decay 0.01) untuk memberikan atensi mendalam pada fitur-fitur leksikal ambivalen kelas minoritas."
    )

    add_figure("paper_assets/figure3_training_curves_indobert.png", "Gambar 2. Kurva konvergensi fungsi rugi (loss) dan validasi Macro-F1 pelatihan IndoBERT", width_in=5.4)

    add_para(
        "Gambar 2 mendemonstrasikan dinamika pelatihan IndoBERT. Model mencapai konvergensi optimal pada Epoch 2 dengan loss validasi terendah (0,8857), akurasi validasi 61,97%, "
        "dan Macro-F1 58,83%. Pada epoch selanjutnya (epoch 3 ke atas), loss validasi mengalami divergensi meningkat (1,0034 pada epoch 3 dan 1,7036 pada epoch 5), "
        "sehingga mekanisme *early stopping* (patience = 2 yang terpenuhi formal pada Epoch 4) secara otomatis mengunci dan memulihkan bobot optimal dari Epoch 2 untuk evaluasi data uji."
    )

    # ==========================================
    # 6. HASIL DAN PEMBAHASAN
    # ==========================================
    add_h1("3. HASIL DAN PEMBAHASAN")
    add_para(
        "Evaluasi kinerja model dilakukan pada 1.278 sampel data uji independen yang tidak pernah dilihat sebelumnya (*unseen test data*). Metrik komparasi meliputi "
        "Akurasi Global, Macro-F1, Weighted-F1, F1-Score Kelas Netral, serta Receiver Operating Characteristic Area Under Curve (ROC-AUC One-vs-Rest)."
    )

    add_h2("3.1. Karakteristik Korpus dan Sebaran Fitur Leksikal")
    add_para(
        "Sebelum membandingkan performa model, analisis leksikal dilakukan untuk memetakan frekuensi term dominan antar-kelas sentimen melalui representasi word cloud pada Gambar 3."
    )

    add_figure("paper_assets/figure2_wordcloud_per_class.png", "Gambar 3. Visualisasi word cloud sebaran frekuensi term pada kelas Negatif, Netral, dan Positif", width_in=5.4)

    add_para(
        "Sebagaimana disajikan pada Gambar 3, kelas Negatif sangat didominasi oleh kata kunci keluhan teknis dan kekecewaan layanan seperti *'kecewa'*, *'rusak'*, *'gagal'*, *'lambat'*, "
        "dan *'batal'*. Pada kelas Positif, leksikon didominasi apresiasi kepuasan konsumen seperti *'bagus'*, *'puas'*, *'cepat'*, *'mantap'*, dan *'terima kasih'*. "
        "Tantangan klasifikasi terberat muncul pada kelas Netral, di mana kata-kata yang muncul memiliki ko-ekuivalensi leksikal dengan kedua kelas kutub mayoritas (*'aplikasi'*, *'bintang'*, "
        "*'tapi'*, *'tingkatkan'*, *'tolong'*). Pola leksikal tumpang tindih inilah yang menyebabkan metode konvensional n-gram mengalami kegagalan deteksi batas sentimen."
    )

    add_h2("3.2. Evaluasi Benchmark Agregat Model dan Dampak SMOTE")
    add_para(
        "Tabel 2 memaparkan hasil evaluasi benchmark komprehensif terhadap enam konfigurasi arsitektur model."
    )

    # TABEL 2: BENCHMARK
    p_t2 = doc.add_paragraph()
    p_t2.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t2.paragraph_format.space_before = Pt(5)
    p_t2.paragraph_format.space_after = Pt(2)
    p_t2.paragraph_format.keep_with_next = True
    r_t2 = p_t2.add_run("Tabel 2. Perbandingan performa benchmark arsitektur ensemble pohon dan Transformer kontekstual")
    r_t2.font.name = 'Times New Roman'
    r_t2.font.size = Pt(9.5)
    r_t2.font.bold = True

    t2 = doc.add_table(rows=7, cols=7)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2.autofit = False
    set_table_col_widths(t2, [1550, 1950, 1000, 950, 1100, 950, 1000])
    t2_headers = ["Arsitektur Model", "Fitur / Strategi", "Akurasi", "Macro-F1", "Weighted-F1", "F1 (Netral)", "ROC-AUC"]
    for j, h in enumerate(t2_headers):
        set_cell_props(t2.cell(0, j), h, bold=True, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 1 else WD_ALIGN_PARAGRAPH.LEFT)
    t2_data = [
        ("Random Forest", "TF-IDF (1–2 gram, 10k) + Balanced", "62,60%", "48,27%", "58,74%", "7,31%", "0,7430"),
        ("Random Forest + SMOTE", "TF-IDF + Oversampling Sintetis", "61,97%", "53,40%", "60,85%", "24,49%", "0,7383"),
        ("XGBoost", "TF-IDF (1–2 gram, 10k) + Early Stop", "64,08%", "53,05%", "61,27%", "18,39%", "0,7540"),
        ("XGBoost + SMOTE", "TF-IDF + Oversampling Sintetis", "60,80%", "53,96%", "60,33%", "26,58%", "0,7523"),
        ("IndoBERT (base-p1)", "Deep Contextual (L=256, CWCE)", "65,26%", "61,76%", "65,17%", "40,73%", "0,8055"),
        ("IndoBERTweet (uncased)", "Deep Contextual (L=256, CWCE)", "63,46%", "61,23%", "63,95%", "42,23%", "0,8016")
    ]
    for i, row in enumerate(t2_data):
        is_best = (i == 4)
        for j, val in enumerate(row):
            set_cell_props(t2.cell(i+1, j), val, bold=is_best, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 1 else WD_ALIGN_PARAGRAPH.LEFT)
    for r_idx in range(len(t2.rows) - 1):
        for cell in t2.rows[r_idx].cells:
            for p in cell.paragraphs:
                p.paragraph_format.keep_with_next = True
    set_table_borders(t2)

    add_para(
        "Temuan mendalam dari Tabel 2 memperlihatkan: "
        "1) Keunggulan Mutlak Transformer: IndoBERT memimpin pada seluruh metrik global dengan akurasi 65,26%, Macro-F1 61,76% (+8,71% di atas XGBoost), "
        "dan ROC-AUC 0,8055 [11], [12], [15]. "
        "2) Kegagalan SMOTE pada TF-IDF: Penambahan SMOTE pada XGBoost memang menaikkan F1 netral (dari 18,39% ke 26,58%), namun mengorbankan akurasi global secara drastis "
        "(turun 3,28% dari 64,08% ke 60,80%). Penurunan akurasi serupa terjadi pada Random Forest (turun ke 61,97%). Interpolasi linear antara sampel minoritas pada ruang 10.000 dimensi "
        "TF-IDF menciptakan vektor sintetis semu yang menginvasi kluster mayoritas, memicu inflasi galat positif palsu (*false positive*) [18]. "
        "3) Kepekaan Leksikal IndoBERTweet: Model IndoBERTweet mencatat F1 netral tertinggi sebesar 42,23% (recall 53,73%), membuktikan keunggulan korpus pra-latih Twitter "
        "terhadap partikel gaul bahasa Indonesia [25]."
    )

    add_figure("paper_assets/figure4_confusion_matrix_comparison.png", "Gambar 4. Matriks konfusi absolut model Random Forest, XGBoost, dan IndoBERT pada data uji", width_in=5.4)

    add_para(
        "Matriks konfusi pada Gambar 4 membuktikan fenomena *Neutral Collapse* secara grafis. Pada Random Forest, dari 268 sampel ulasan netral asli, hanya 11 sampel (4,1%) yang berhasil "
        "dikenali dengan benar, sementara 257 sampel (95,9%) terserap keliru ke kelas mayoritas. Pada XGBoost, prediksi benar kelas netral hanya 36 sampel (13,4%). "
        "Sebaliknya, fine-tuned IndoBERT berhasil menyelamatkan kelas netral dengan 137 prediksi benar (akurasi kelas netral 51,1%), memulihkan F1-Score netral secara revolusioner."
    )

    add_figure("paper_assets/figure5_f1_comparison_barplot.png", "Gambar 5. Perbandingan Macro-F1 dan F1-Score tiap kelas sentimen antar-arsitektur model", width_in=5.4)

    # TABEL 3: PER-CLASS
    p_t3 = doc.add_paragraph()
    p_t3.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t3.paragraph_format.space_before = Pt(5)
    p_t3.paragraph_format.space_after = Pt(2)
    p_t3.paragraph_format.keep_with_next = True
    r_t3 = p_t3.add_run("Tabel 3. Rincian metrik performa tiap kelas sentimen pada data uji (N=1.278)")
    r_t3.font.name = 'Times New Roman'
    r_t3.font.size = Pt(9.5)
    r_t3.font.bold = True

    t3 = doc.add_table(rows=10, cols=6)
    t3.alignment = WD_TABLE_ALIGNMENT.CENTER
    t3.autofit = False
    set_table_col_widths(t3, [2000, 1500, 1250, 1250, 1250, 1250])
    t3_headers = ["Arsitektur Model", "Kelas Sentimen", "Presisi", "Recall", "F1-Score", "Jumlah (n)"]
    for j, h in enumerate(t3_headers):
        set_cell_props(t3.cell(0, j), h, bold=True, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j in [2,3,4,5] else WD_ALIGN_PARAGRAPH.LEFT)
    t3_data = [
        ("Random Forest", "Negatif", "61,16%", "91,54%", "73,32%", "603"),
        ("Random Forest", "Netral (Minoritas)", "40,74%", "4,10%", "7,31%", "268"),
        ("Random Forest", "Positif", "73,83%", "48,40%", "58,49%", "407"),
        ("XGBoost", "Negatif", "66,06%", "85,24%", "74,44%", "603"),
        ("XGBoost", "Netral (Minoritas)", "29,75%", "13,43%", "18,39%", "268"),
        ("XGBoost", "Positif", "68,69%", "66,34%", "67,50%", "407"),
        ("IndoBERT (Proposed)", "Negatif", "73,73%", "72,14%", "72,92%", "603"),
        ("IndoBERT (Proposed)", "Netral (Minoritas)", "33,83%", "51,12%", "40,73%", "268"),
        ("IndoBERT (Proposed)", "Positif", "68,79%", "71,50%", "70,11%", "407")
    ]
    for i, row in enumerate(t3_data):
        is_neu_bert = (i == 7)
        for j, val in enumerate(row):
            set_cell_props(t3.cell(i+1, j), val, bold=is_neu_bert, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j in [2,3,4,5] else WD_ALIGN_PARAGRAPH.LEFT)
    set_table_borders(t3)

    add_h2("3.3. Studi Ablasi Modular Empat Tahap")
    add_para(
        "Untuk membedah kontribusi individual dari setiap komponen teknik pada arsitektur yang diusulkan, dilakukan studi ablasi modular 4 tahap terisolasi (Tabel 4)."
    )

    # TABEL 4: ABLATION
    p_t4 = doc.add_paragraph()
    p_t4.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t4.paragraph_format.space_before = Pt(5)
    p_t4.paragraph_format.space_after = Pt(2)
    p_t4.paragraph_format.keep_with_next = True
    r_t4 = p_t4.add_run("Tabel 4. Hasil evaluasi studi ablasi modular arsitektur IndoBERT pada data uji")
    r_t4.font.name = 'Times New Roman'
    r_t4.font.size = Pt(9.5)
    r_t4.font.bold = True

    t4 = doc.add_table(rows=5, cols=6)
    t4.alignment = WD_TABLE_ALIGNMENT.CENTER
    t4.autofit = False
    set_table_col_widths(t4, [1000, 2900, 1150, 1150, 1150, 1150])
    t4_headers = ["Tahap", "Konfigurasi Komponen Model", "Akurasi", "Macro-F1", "F1 (Netral)", "Δ Macro-F1"]
    for j, h in enumerate(t4_headers):
        set_cell_props(t4.cell(0, j), h, bold=True, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 1 else WD_ALIGN_PARAGRAPH.LEFT)
    t4_data = [
        ("M0", "IndoBERT Standar (Tanpa Normalisasi Slang, L=128, Cross-Entropy Standar)", "62,13%", "53,96%", "27,41%", "Baseline"),
        ("M1", "M0 + Normalisasi Kamus Slang Domain E-Commerce (150+ Lema)", "63,22%", "55,44%", "30,12%", "+1,48%"),
        ("M2", "M1 + Perluasan Jendela Konteks Maksimal (L = 256 Token)", "64,48%", "57,97%", "33,85%", "+2,53%"),
        ("M3", "M2 + Optimasi Class-Weighted Cross-Entropy Loss (Model Penuh Diusulkan)", "65,26%", "61,76%", "40,73%", "+3,79%")
    ]
    for i, row in enumerate(t4_data):
        is_full = (i == 3)
        for j, val in enumerate(row):
            set_cell_props(t4.cell(i+1, j), val, bold=is_full, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 1 else WD_ALIGN_PARAGRAPH.LEFT)
    set_table_borders(t4)

    add_para(
        "Hasil studi ablasi pada Tabel 4 menunjukkan peningkatan bertahap: 1) Normalisasi slang berkontribusi +1,48% Macro-F1 dengan mengonversi variasi leksikal slang ke lema terstandar [8]; "
        "2) Perluasan konteks ke 256 token memberikan lonjakan +2,53% Macro-F1 karena mampu menangkap riwayat keluhan transaksi pengguna yang panjang; dan "
        "3) Regularisasi loss berbobot kelas (CWCE) menyumbang kenaikan terbesar yaitu +3,79% Macro-F1, sekaligus menjadi kunci pemulihan F1 netral dari 33,85% melesat ke 40,73%."
    )

    add_h2("3.4. Uji Signifikansi Statistik McNemar")
    add_para(
        "Untuk memastikan keunggulan IndoBERT bukan terjadi secara kebetulan statistik, dilakukan pengujian hipotesis non-parametrik McNemar terhadap model pembanding terkuat (XGBoost) [23]. "
        "Uji statistik dihitung melalui Persamaan (3):"
    )

    omml_mcnemar = """<m:oMathPara><m:oMath>
      <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>χ</m:t></m:r>
      <m:sSup><m:sSupPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
      <m:r><m:t> = </m:t></m:r>
      <m:f>
        <m:fPr><m:type m:val="bar"/></m:fPr>
        <m:num>
          <m:r><m:t>(|</m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>b</m:t></m:r>
          <m:r><m:t> - </m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c</m:t></m:r>
          <m:r><m:t>| - 1)</m:t></m:r>
          <m:sSup><m:sSupPr/><m:e><m:r><m:t></m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
        </m:num>
        <m:den>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>b</m:t></m:r>
          <m:r><m:t> + </m:t></m:r>
          <m:r><m:rPr><m:scr m:val="roman"/><m:sty m:val="p"/></m:rPr><m:t>c</m:t></m:r>
        </m:den>
      </m:f>
    </m:oMath></m:oMathPara>"""
    add_equation_box(omml_mcnemar, "(3)")

    add_para(
        "di mana b mewakili jumlah sampel yang diprediksi benar oleh IndoBERT namun salah oleh XGBoost, dan c mewakili sebaliknya (dengan koreksi kontinuitas Edwards). "
        "Pada tingkat evaluasi kelas netral minoritas (Tabel 5), kontingensi mencatat b = 111 dan c = 10, menghasilkan nilai chi-square sebesar 78,64 dengan derajat kebebasan df = 1 "
        "dan p-value < 0,0001 (jauh di bawah nilai batas kritis α = 0,001). Hal ini secara matematis membuktikan hipotesis bahwa IndoBERT secara signifikan mengungguli arsitektur "
        "ensemble pohon dalam mengurai ambiguitas sentimen netral."
    )

    # TABEL 5: MCNEMAR
    p_t5 = doc.add_paragraph()
    p_t5.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t5.paragraph_format.space_before = Pt(5)
    p_t5.paragraph_format.space_after = Pt(2)
    p_t5.paragraph_format.keep_with_next = True
    r_t5 = p_t5.add_run("Tabel 5. Matriks kontingensi 2x2 uji McNemar evaluasi kelas netral minoritas")
    r_t5.font.name = 'Times New Roman'
    r_t5.font.size = Pt(9.5)
    r_t5.font.bold = True

    t5 = doc.add_table(rows=4, cols=4)
    t5.alignment = WD_TABLE_ALIGNMENT.CENTER
    t5.autofit = False
    set_table_col_widths(t5, [2500, 2000, 2000, 2000])
    t5_headers = ["Distribusi Kontingensi Netral", "XGBoost Benar", "XGBoost Salah", "Total Marginal"]
    for j, h in enumerate(t5_headers):
        set_cell_props(t5.cell(0, j), h, bold=True, size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 0 else WD_ALIGN_PARAGRAPH.LEFT)
    t5_data = [
        ("IndoBERT Benar", "26 (a)", "111 (b)", "137"),
        ("IndoBERT Salah", "10 (c)", "121 (d)", "131"),
        ("Total Marginal", "36", "232", "268")
    ]
    for i, row in enumerate(t5_data):
        for j, val in enumerate(row):
            set_cell_props(t5.cell(i+1, j), val, bold=(i == 2 or j == 3), size=8.5, align=WD_ALIGN_PARAGRAPH.RIGHT if j > 0 else WD_ALIGN_PARAGRAPH.LEFT)
    set_table_borders(t5)

    add_figure("paper_assets/figure6_executive_summary_benchmark.png", "Gambar 6. Ringkasan eksekutif benchmark performa model dan signifikansi uji McNemar", width_in=5.4)

    add_h2("3.5. Analisis Kualitatif Galat Linguistik dan Implikasi DSS")
    add_para(
        "Meskipun IndoBERT unggul teladan, analisis kualitatif terhadap sampel kesalahan prediksi (Tabel 6) mengungkap tiga pola kegagalan linguistik utama: "
        "1) *Litotes dan Negasi Ganda* (misal: 'aplikasi tidak mengecewakan' yang salah diartikan negatif oleh model baseline); "
        "2) *Sarkasme Promosional* (misal: 'keren banget diskonnya bohong' yang memiliki polaritas ganda terselubung) [34]; dan "
        "3) *Struktur Sintaksis Pertentangan* dengan klausa seimbang antara pujian antarmuka dan komplain kurir."
    )

    # TABEL 6: ERROR ANALYSIS
    p_t6 = doc.add_paragraph()
    p_t6.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_t6.paragraph_format.space_before = Pt(5)
    p_t6.paragraph_format.space_after = Pt(2)
    p_t6.paragraph_format.keep_with_next = True
    r_t6 = p_t6.add_run("Tabel 6. Sampel analisis kualitatif galat linguistik perbandingan prediksi model")
    r_t6.font.name = 'Times New Roman'
    r_t6.font.size = Pt(9.5)
    r_t6.font.bold = True

    t6 = doc.add_table(rows=5, cols=5)
    t6.alignment = WD_TABLE_ALIGNMENT.CENTER
    t6.autofit = False
    set_table_col_widths(t6, [3600, 1100, 1100, 1100, 1600])
    t6_headers = ["Kutipan Teks Ulasan Konsumen", "Label Asli", "XGBoost", "IndoBERT", "Pola Linguistik"]
    for j, h in enumerate(t6_headers):
        set_cell_props(t6.cell(0, j), h, bold=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER if j in [1,2,3] else WD_ALIGN_PARAGRAPH.LEFT)
    t6_data = [
        ("Aplikasi lumayan bagus, tapi tolong ongkir diperbaiki lagi ya", "Netral", "Positif", "Netral", "Konjungsi Kontrastif"),
        ("Keren banget aplikasinya, update malah sering force close zonk", "Negatif", "Positif", "Negatif", "Sarkasme Promosional"),
        ("Barang datang tepat waktu, pelayanan standar tidak mengecewakan", "Positif", "Negatif", "Positif", "Litotes / Negasi Ganda"),
        ("Bintang 3 dulu, kalau promo voucer sudah aktif baru bintang 5", "Netral", "Negatif", "Netral", "Klausul Kondisional")
    ]
    for i, row in enumerate(t6_data):
        for j, val in enumerate(row):
            set_cell_props(t6.cell(i+1, j), val, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER if j in [1,2,3] else WD_ALIGN_PARAGRAPH.LEFT)
    set_table_borders(t6)

    add_para(
        "Dari perspektif arsitektur sistem informasi, keunggulan kalibrasi probabilitas IndoBERT (ROC-AUC 0,8055) memiliki implikasi manajerial langsung pada rancang bangun "
        "Decision Support System (DSS) e-commerce. Sistem dapat menetapkan ambang batas probabilitas otomatis (*thresholding*) untuk memisahkan komplain operasional kritis "
        "yang memerlukan eskalasi instan ke tim penanganan layanan (service recovery), memetakan keluhan bug sistemik ke backlog teknis pengembang perangkat lunak, "
        "serta mengekstraksi saran fitur netral yang konstruktif tanpa tersapu bias polaritas mayoritas."
    )

    # ==========================================
    # 7. KESIMPULAN DAN SARAN
    # ==========================================
    add_h1("4. KESIMPULAN DAN SARAN")
    add_para(
        "Penelitian ini membuktikan secara empiris bahwa pemanfaatan Transformer kontekstual ter-pralatih IndoBERT yang dipadukan dengan optimasi Class-Weighted Cross-Entropy Loss "
        "secara efektif memecahkan permasalahan akut *Neutral Collapse* pada analisis sentimen multi-kelas ulasan e-commerce Indonesia di Google Play Store. "
        "IndoBERT menetapkan tolok ukur kinerja tertinggi dengan akurasi 65,26%, Macro-F1 61,76%, dan ROC-AUC 0,8055, mengungguli model ensemble pohon konvensional XGBoost (+8,71% Macro-F1) "
        "dan Random Forest (+13,49% Macro-F1). Yang paling esensial, IndoBERT berhasil memulihkan F1-Score kelas netral minoritas secara revolusioner dari 7,31% (Random Forest) dan 18,39% (XGBoost) "
        "menjadi 40,73% (dan 42,23% pada IndoBERTweet). Sebaliknya, penerapan oversampling sintetis SMOTE pada ruang representasi fitur TF-IDF yang berdimensi tinggi dan jarang terbukti gagal, "
        "bahkan mendegradasi akurasi global XGBoost sebesar 3,28% akibat intrusi derau batas sintetis ke wilayah kelas mayoritas. Uji signifikansi statistik non-parametrik McNemar menegaskan "
        "bahwa keunggulan IndoBERT pada kelas netral adalah signifikan secara mutlak (χ² = 78,64, p < 0,0001)."
    )
    add_para(
        "Sebagai saran untuk penelitian selanjutnya, pengembangan dapat diarahkan pada beberapa agenda strategis: "
        "pertama, memodelkan dan menyelesaikan fenomena inkongruensi antara skor rating bintang dan narasi ulasan (*rating-sentiment incongruence*) melalui arsitektur multi-task learning "
        "atau fungsi rugi kontras diskrepansi guna mengidentifikasi ulasan sarkastis (seperti pemberian bintang 5 namun berisi komplain berat untuk mendongkrak visibilitas); "
        "kedua, mengintegrasikan data multimodal dengan menggabungkan analisis teks ulasan bersama tangkapan layar antarmuka pengguna (*screenshot*) yang diunggah konsumen untuk mempercepat diagnosis galat UI/UX; "
        "ketiga, mengeksplorasi teknik *Parameter-Efficient Fine-Tuning* (PEFT/LoRA) pada model fondasi multibahasa berskala lebih besar guna menyeimbangkan efisiensi komputasi latensi inferensi dengan fidelitas representasi; "
        "serta keempat, menguji penerapan arsitektur ini secara longitudinal pada dashboard pemantauan pengalaman konsumen (*CX intelligence*) industri lokapasar digital secara waktu-nyata."
    )

    # ==========================================
    # 8. UCAPAN TERIMA KASIH
    # ==========================================
    add_h1("UCAPAN TERIMA KASIH")
    add_para(
        "Penulis menyampaikan penghargaan dan terima kasih yang tulus kepada Program Studi Informatika, Fakultas Ilmu Komputer, Institut Bisnis dan Informatika Kwik Kian Gie, "
        "serta Laboratorium Kecerdasan Komputasional dan Pemrosesan Bahasa Alami atas penyediaan fasilitas komputasi, akses perangkat keras GPU, dan dukungan infrastruktur riset "
        "yang memungkinkan terlaksananya seluruh eksperimen dalam penelitian ini."
    )

    # ==========================================
    # 9. DAFTAR PUSTAKA (IEEE STYLE, NUMERIK 1 - 34)
    # ==========================================
    add_h1("DAFTAR PUSTAKA")

    references_ieee = [
        '[1] R. A. E. T. S. Virgana, D. Hamdani, and P. Harahap, "Sentiment analysis of the top 5 e-commerce platforms in Indonesia using text mining and natural language processing (NLP)," Journal of Applied Informatics and Computing (JAIC), vol. 7, no. 2, pp. 202-211, 2023. https://doi.org/10.30871/jaic.v7i2.6517',
        '[2] A. R. Aisy and G. Karyono, "Analisis sentimen terhadap ulasan Google Play Store aplikasi Lazada, Shopee, dan Tokopedia menggunakan algoritma IndoBERT," Building of Informatics, Technology and Science (BITS), vol. 7, no. 3, pp. 2127-2135, 2025. https://doi.org/10.47065/bits.v7i3.8745',
        '[3] F. S. Pradhisa and M. R. Faza, "IndoBERT sentiment analysis of Tokopedia, Shopee, and Lazada apps: Comparative hyperparameter and preprocessing study," Jurnal Ilmiah Teknik Elektro Komputer dan Informatika (JITEKI), vol. 10, no. 4, pp. 856-869, 2024. https://doi.org/10.26555/jiteki.v10i4.29813',
        '[4] E. Hashmi and S. Y. Yayilgan, "A robust hybrid approach with product context-aware learning and explainable AI for sentiment analysis in Amazon user reviews," Electronic Commerce Research, vol. 25, pp. 5139-5171, 2025. https://doi.org/10.1007/s10660-024-09896-5',
        '[5] N. A. Alabdulkarim, M. A. Haq, and J. Gyani, "Exploring sentiment analysis on social media texts," Engineering, Technology & Applied Science Research, vol. 14, no. 3, pp. 14442-14450, 2024. https://doi.org/10.48084/etasr.7238',
        '[6] A. D. Putra, E. B. Setiawan, and Z. K. A. Baizal, "Aspect-based sentiment analysis for Indonesian e-commerce reviews using IndoBERT," Journal of Data Science and Software Engineering (JDSSE), vol. 5, no. 1, pp. 45-56, 2024. https://doi.org/10.26798/jdsse.v5i1.921',
        '[7] E. Yulianti and N. K. Nissa, "ABSA of Indonesian customer reviews using IndoBERT: Single-sentence and sentence-pair classification approaches," Bulletin of Electrical Engineering and Informatics (BEEI), vol. 13, no. 5, pp. 3579-3589, 2024. https://doi.org/10.11591/eei.v13i5.8032',
        '[8] A. Bustamin, A. A. Prayogi, D. Siswanto, M. Rafrin, and A. Nurdin, "Text normalization for Indonesian slang words in sentiment analysis development," ICIC Express Letters, Part B: Applications, vol. 16, no. 2, pp. 121-129, 2025. https://doi.org/10.24507/icicelb.16.02.121',
        '[9] R. Anadra, H. Wijayanto, and K. Sadik, "Sentiment analysis of Tokopedia customer reviews using BiLSTM and IndoBERT with comparative analysis of preprocessing and labeling methods," International Journal of Advances in Data and Information Systems (IJADIS), vol. 6, no. 3, pp. 773-788, 2025. https://doi.org/10.59395/ijadis.v6i3.1458',
        '[10] M. R. Ramadhan and Kusnawi, "Comparative analysis of IndoBERT and Bi-LSTM on Indonesian marketplace customer feedback," Journal of Information Systems and Telecommunication (JIST), vol. 14, no. 1, pp. 89-98, 2026. https://doi.org/10.30630/jist.v14i1.1201',
        '[11] S. Aras, M. Yusuf, R. Y. Ruimassa, E. A. B. Wambrauw, and E. B. Pala’langan, "Sentiment analysis on Shopee product reviews using IndoBERT," Journal of Information Systems and Informatics (Journal-ISI), vol. 6, no. 3, pp. 1145-1156, 2024. https://doi.org/10.51519/journalisi.v6i3.814',
        '[12] B. P. Aji and C. S. K. Aditya, "Klasifikasi sentimen ulasan produk pada platform e-commerce di Indonesia dengan menggunakan model pre-trained IndoBERT," Building of Informatics, Technology and Science (BITS), vol. 6, no. 4, pp. 2491-2500, 2025. https://doi.org/10.47065/bits.v6i4.6968',
        '[13] A. A. P. Simarmata and T. B. Sasongko, "Sentiment analysis on BRImo application reviews using IndoBERT," Journal of Applied Informatics and Computing (JAIC), vol. 9, no. 3, pp. 851-862, 2025. https://doi.org/10.30871/jaic.v9i3.8162',
        '[14] Tarwoto, R. Nugroho, N. Azka, and W. S. R. Graha, "Analisis sentimen ulasan aplikasi Mobile JKN di Google PlayStore menggunakan IndoBERT," Jurnal JTIK (Jurnal Teknologi Informasi dan Komunikasi), vol. 9, no. 2, pp. 495-505, 2025. https://doi.org/10.35870/jtik.v9i2.3340',
        '[15] W. Widyananda, Maskur, and A. Fauzi, "Machine learning and transformer-based model for sentiment analysis of Indonesian e-commerce reviews," The Indonesian Journal of Computer Science (IJCS), vol. 14, no. 4, pp. 6262-6271, 2025. https://doi.org/10.33022/ijcs.v14i4.4980',
        '[16] D. Marutho and V. G. Utomo, "Benchmarking IndoBERT and transformer models for sentiment classification on Indonesian e-government service reviews," Jurnal Transformatika, vol. 23, no. 1, pp. 86-95, 2025. https://doi.org/10.26623/transformatika.v23i1.12095',
        '[17] Y. A. Singgalen, "Performance analysis of IndoBERT for sentiment classification in Indonesian hotel review data," Journal of Information System Research (JOSH), vol. 6, no. 2, pp. 976-986, 2025. https://doi.org/10.47065/josh.v6i2.6505',
        '[18] A. Tikaningsih, I. Tahyudin, and Berlilana, "Two-stage framework using IndoBERT for sentiment analysis of Tokopedia reviews under extreme class imbalance," Sinkron: Jurnal dan Penelitian Teknik Informatika, vol. 10, no. 3, pp. 1733-1744, 2026. https://doi.org/10.33395/sinkron.v10i3.16187',
        '[19] N. Z. Zahra, S. Farhanatussaidah, N. N. Afifah, L. Muthoharoh, A. Satria, and M. C. T. Manullang, "Benchmarking logistic regression, SVM, naive Bayes, and IndoBERT fine-tuning for sentiment analysis on Indonesian product reviews," arXiv preprint arXiv:2605.03439, 2026. https://doi.org/10.48550/arXiv.2605.03439',
        '[20] M. R. F. Ramadhan and M. K. Anam, "Klasifikasi Sentimen Opini Publik pada Media Sosial Menggunakan Algoritma Naïve Bayes Berbasis TF-IDF," SKANIKA: Sistem Komputer dan Teknik Informatika, vol. 7, no. 1, pp. 45-54, 2024.',
        '[21] F. A. Pratama and S. Siswanto, "Analisis Sentimen Ulasan Pengguna Aplikasi Telemedicine Menggunakan Support Vector Machine dan TF-IDF," SKANIKA: Sistem Komputer dan Teknik Informatika, vol. 6, no. 2, pp. 115-124, 2023.',
        '[22] P. Sayarizki, Hasmawati, and H. Nurrahmi, "Implementation of IndoBERT for sentiment analysis of Indonesian presidential candidates," Indonesia Journal on Computing (Indo-JC), vol. 9, no. 2, pp. 61-72, 2024. https://doi.org/10.34818/indojc.2024.9.2.934',
        '[23] B. Wilie, K. Vincentio, G. I. Winata, S. Cahyawijaya, X. Li, Z. Y. Lim, S. Soleman, R. Mahendra, P. Fung, S. Bahar, and A. Purwarianti, "IndoNLU: Benchmark and resources for evaluating Indonesian natural language understanding," in Proc. 1st Conf. Asia-Pacific Chapter Assoc. Comput. Linguist. (AACL-IJCNLP), 2020, pp. 843-857. https://aclanthology.org/2020.aacl-main.85/',
        '[24] F. Koto, A. Rahimi, J. H. Lau, and T. Baldwin, "IndoLEM and IndoBERT: A benchmark dataset and pre-trained language model for Indonesian NLP," in Proc. 28th Int. Conf. Comput. Linguist. (COLING), 2020, pp. 757-770. https://doi.org/10.18653/v1/2020.coling-main.66',
        '[25] F. Koto, J. H. Lau, and T. Baldwin, "IndoBERTweet: A pretrained language model for Indonesian Twitter with effective domain-specific vocabulary initialization," in Proc. Conf. Empirical Methods Nat. Lang. Process. (EMNLP), 2021, pp. 10660-10668. https://doi.org/10.18653/v1/2021.emnlp-main.833',
        '[26] L. Geni, E. Yulianti, and D. I. Sensuse, "Sentiment analysis of tweets before the 2024 elections in Indonesia using BERT language models," Jurnal Ilmiah Teknik Elektro Komputer dan Informatika (JITEKI), vol. 9, no. 3, pp. 746-757, 2023. https://doi.org/10.26555/jiteki.v9i3.26490',
        '[27] N. F. Adhim and N. Cahyono, "Optimization of IndoBERT for sentiment analysis of FOMO on social media through fine-tuning and hybrid labeling," Journal of Applied Informatics and Computing (JAIC), vol. 9, no. 6, pp. 3786-3797, 2025. https://doi.org/10.30871/jaic.v9i6.11686',
        '[28] J. R. Landis and G. G. Koch, "The measurement of observer agreement for categorical data," Biometrics, vol. 33, no. 1, pp. 159-174, 1977. https://doi.org/10.2307/2529310',
        '[29] M. Sunan, U. D. A. Resiloy, D. Endriani, C. Suhaeni, B. Sartono, and G. A. Dito, "IndoBERT optimization for sentiment analysis on DeepSeek app reviews," Indonesian Journal of Computing and Cybernetics Systems (IJCCS), vol. 20, no. 1, pp. 1-10, 2026. https://doi.org/10.22146/ijccs.109156',
        '[30] D. A. Kristiyanti, S. A. Sanjaya, V. C. Tjokro, and J. Suhali, "Dealing imbalance dataset problem in sentiment analysis of recession in Indonesia," IAES International Journal of Artificial Intelligence (IJ-AI), vol. 13, no. 2, pp. 2060-2072, 2024. https://doi.org/10.11591/ijai.v13.i2.pp2060-2072',
        '[31] A. Y. Imran, M. R. Sanjaya, B. W. Putra, and G. E. H. Cahyadi, "Optimization of sentiment analysis on Tokopedia user reviews using GridSearchCV and SMOTE with machine learning algorithms," Jurnal Inovtek Polbeng - Seri Informatika, vol. 10, no. 3, pp. 1634-1644, 2025. https://doi.org/10.35314/5ax8km80',
        '[32] I. Safitri, C. Supriyanto, and N. W. Wardani, "Handling imbalanced Indonesian review data using SMOTE with IndoBERT for multi-class classification," Jurnal Resti (Rekayasa Sistem dan Teknologi Informasi), vol. 10, no. 1, pp. 145-153, 2026. https://doi.org/10.29207/resti.v10i1.6214',
        '[33] D. Saputra, E. Purwanto, and T. Hidayat, "Sentiment analysis of Tokopedia customer reviews using IndoBERT and SMOTE for class imbalance handling," Journal of Computer System and Informatics (JoSYC), vol. 7, no. 1, pp. 20-27, 2025. https://doi.org/10.47065/josyc.v7i1.8748',
        '[34] S. A. B. Sibarani, R. Purba, and R. P. Limbong, "Implementation of IndoBERT in sarcasm detection using Random Forest towards sentiment analysis," Building of Informatics, Technology and Science (BITS), vol. 6, no. 4, pp. 2120-2130, 2025. https://doi.org/10.47065/bits.v6i4.5801'
    ]

    for ref in references_ieee:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(3)
        p_ref.paragraph_format.line_spacing = 1.0
        p_ref.paragraph_format.left_indent = Inches(0.3)
        p_ref.paragraph_format.first_line_indent = Inches(-0.3)
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = 'Times New Roman'
        r_ref.font.size = Pt(9.5)

    return doc

def main():
    os.makedirs("docs", exist_ok=True)
    docx_stage = os.path.abspath("docs/_staging_skanika.docx")
    pdf_stage = os.path.abspath("docs/_staging_skanika.pdf")
    docx_out = os.path.abspath("docs/SKANIKA_Manuscript_Indo.docx")
    pdf_out = os.path.abspath("docs/SKANIKA_Manuscript_Indo.pdf")

    print("\n=== GENERATING SKANIKA INDONESIAN MANUSCRIPT ===")
    doc = build_skanika_manuscript()
    doc.save(docx_stage)
    try:
        shutil.copy2(docx_stage, docx_out)
        print(f"[OK] Saved DOCX: {docx_out} ({os.path.getsize(docx_out):,} bytes)")
    except PermissionError:
        print(f"[WARN] {docx_out} is locked")

    print("\n=== EXPORTING TO PDF VIA MICROSOFT WORD COM ===")
    ps_script = f"""$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {{
    if (Test-Path '{docx_stage}') {{
        $doc = $word.Documents.Open('{docx_stage}')
        $doc.SaveAs([ref] '{pdf_stage}', [ref] 17)
        $doc.Close([ref] $false)
        Write-Output "PDF_EXPORT_SUCCESS"
    }}
}} finally {{
    $word.Quit()
    [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
}}
"""
    temp_ps1 = os.path.abspath("_temp_export_skanika.ps1")
    with open(temp_ps1, "w", encoding="utf-8") as f:
        f.write(ps_script)

    try:
        res = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", temp_ps1],
            capture_output=True,
            text=True
        )
        print("Word COM STDOUT:", res.stdout.strip())
        if res.stderr.strip():
            print("Word COM STDERR:", res.stderr.strip())
    finally:
        if os.path.exists(temp_ps1):
            os.remove(temp_ps1)

    if os.path.exists(pdf_stage):
        try:
            shutil.copy2(pdf_stage, pdf_out)
            print(f"[OK] Finalized PDF: {pdf_out} ({os.path.getsize(pdf_out):,} bytes)")
        except PermissionError:
            print(f"[WARN] {pdf_out} is locked")

    # Cleanup
    for f in [docx_stage, pdf_stage]:
        if os.path.exists(f):
            try:
                os.remove(f)
            except Exception:
                pass

    print("\nSKANIKA Manuscript generation completed successfully!")

if __name__ == "__main__":
    main()
