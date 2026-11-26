# -*- coding: utf-8 -*-
"""
Generator Dokumen Skripsi / Makalah UTS Bahasa Indonesia (Cover s.d. Bab II + Daftar Pustaka)
Memenuhi seluruh instrumen akademik:
- HALAMAN SAMPUL (COVER) -> Logo IBI KKG, Nama, NIM, Dosen Pembimbing, Tahun 2026
- LEMBAR PENGESAHAN -> Halaman ii
- LEMBAR PERSETUJUAN SKRIPSI -> Halaman iii
- ABSTRAK (Bahasa Indonesia - 5 Paragraf) -> Halaman iv
- ABSTRACT (Bahasa Inggris - 5 Paragraf) -> Halaman v
- KATA PENGANTAR -> Halaman vi
- DAFTAR ISI -> Halaman vii-viii (dengan dot leaders tersinkronisasi)
- BAB I PENDAHULUAN:
    A. Latar Belakang Masalah (Fenomena, kondisi terkini, urgensi, gap/novelty)
    B. Rumusan Masalah (5 kalimat tanya spesifik & terjawab)
    C. Batasan Masalah (Scope jelas, dataset 16k->12.777, 4 app Play Store, metodologi/teknologi kuantitatif)
    D. Tujuan Penelitian (5 butir terstruktur)
    E. Manfaat Penelitian (Pengguna/Konsumen, Instansi/Perusahaan E-Commerce, Akademisi, Penulis)
    F. Sistematika Penulisan (Gambaran isi Bab I s.d. Bab V)
- BAB II LANDASAN TEORI:
    A. Ekosistem E-Commerce dan Intelijensi Umpan Balik Konsumen
    B. Analisis Sentimen dan Karakteristik Linguistik Teks Kolokial
    C. Prapemrosesan Teks, Normalisasi Slang, dan Reliabilitas Anotasi (Tabel 1 Kamus Slang, Persamaan 1 Cohen's Kappa)
    D. Representasi TF-IDF dan Algoritma Ensemble Berbasis Pohon (Random Forest & XGBoost)
    E. Arsitektur Transformer Kontekstual: IndoBERT dan IndoBERTweet (Self-Attention, Epoch Dynamics)
    F. Fenomena Neutral Collapse, SMOTE, dan Class-Weighted Cross-Entropy Loss (Persamaan 2 CWCE)
    G. Metrik Evaluasi Kinerja dan Uji Signifikansi Statistik McNemar (Persamaan 3 Macro-F1, Persamaan 4 McNemar)
    H. Kajian Penelitian Terdahulu (Tinjauan komparatif 6 jurnal bereputasi 2023-2026)
    I. Tabel Perbandingan Penelitian Terdahulu (Tabel 2 Komparasi 5 kolom)
    J. Kerangka Pemikiran Penelitian (Narasi mendalam + Gambar 2.1 Diagram Kerangka Pemikiran 300 DPI)
    K. Hipotesis Penelitian (Metode Kuantitatif Eksperimental, Rumusan Hipotesis 1 & 2)
- DAFTAR PUSTAKA:
    32 Referensi Valid & Terindeks (APA 7th Edition, Hanging Indent 1.25 cm)

Diekspor langsung menjadi file DOCX dan PDF menggunakan Microsoft Word COM Automation.
"""

import os
import sys
import shutil
import subprocess
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')


def add_page_number_to_footer(footer):
    """Adds a centered page number field to a section footer."""
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    run = p.add_run()
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)

    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def set_section_page_number_format(section, fmt="lowerRoman", start=1):
    """Sets w:pgNumType on the section properties."""
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)
    pgNumType.set(qn('w:fmt'), fmt)
    if start is not None:
        pgNumType.set(qn('w:start'), str(start))


def set_cell_borders(cell, top=True, bottom=True, left=True, right=True, sz="4"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="{"single" if top else "none"}" w:sz="{sz}" w:space="0" w:color="000000"/>
            <w:bottom w:val="{"single" if bottom else "none"}" w:sz="{sz}" w:space="0" w:color="000000"/>
            <w:left w:val="{"single" if left else "none"}" w:sz="{sz}" w:space="0" w:color="000000"/>
            <w:right w:val="{"single" if right else "none"}" w:sz="{sz}" w:space="0" w:color="000000"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)


def build_skripsi_indo():
    doc = docx.Document()

    # Configure default style: Times New Roman 12pt
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)

    # Setup Section 1 (Front Matter: Roman Numerals i, ii, iii, iv, v, vi, vii, viii)
    sec_front = doc.sections[0]
    sec_front.page_width = Cm(21.0)
    sec_front.page_height = Cm(29.7)
    sec_front.top_margin = Cm(3.0)
    sec_front.bottom_margin = Cm(3.0)
    sec_front.left_margin = Cm(4.0)
    sec_front.right_margin = Cm(3.0)
    sec_front.different_first_page_header_footer = True
    set_section_page_number_format(sec_front, fmt="lowerRoman", start=1)
    add_page_number_to_footer(sec_front.footer)

    # Helper functions
    def add_centered_line(text, bold=False, italic=False, size=12, space_before=0, space_after=4, line_spacing=1.5, page_break_before=False):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = line_spacing
        if page_break_before:
            p.paragraph_format.page_break_before = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.italic = italic
        return p

    def add_body_para(text, indent_cm=1.25, line_spacing=2.0, space_after=8, space_before=0, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.first_line_indent = Cm(indent_cm)
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        return p

    def add_sub_heading(text, space_before=14, space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(12)
        r.font.bold = True
        return p

    def add_numbered_item(num_str, text, left_indent_cm=0.75, line_spacing=2.0, space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(left_indent_cm)
        p.paragraph_format.first_line_indent = Cm(-0.75)
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        r_num = p.add_run(f"{num_str}\t")
        r_num.font.name = 'Times New Roman'
        r_num.font.size = Pt(12)
        r_txt = p.add_run(text)
        r_txt.font.name = 'Times New Roman'
        r_txt.font.size = Pt(12)
        return p

    def add_bullet_item(text, left_indent_cm=1.25, line_spacing=2.0, space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Cm(left_indent_cm)
        p.paragraph_format.first_line_indent = Cm(-0.5)
        p.paragraph_format.line_spacing = line_spacing
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        r_b = p.add_run("•\t")
        r_b.font.name = 'Times New Roman'
        r_b.font.size = Pt(12)
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12)
        return p

    def add_figure(img_path, caption_text, width_cm=14.0):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(10)
            p_img.paragraph_format.space_after = Pt(4)
            run = p_img.add_run()
            run.add_picture(img_path, width=Cm(width_cm))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(12)
            p_cap.paragraph_format.keep_with_next = True

            parts = caption_text.split('. ', 1)
            if len(parts) == 2:
                r1 = p_cap.add_run(parts[0] + '. ')
                r1.font.name = 'Times New Roman'
                r1.font.size = Pt(11)
                r1.font.bold = True
                r2 = p_cap.add_run(parts[1])
                r2.font.name = 'Times New Roman'
                r2.font.size = Pt(11)
                r2.font.bold = False
            else:
                r = p_cap.add_run(caption_text)
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.font.bold = True
        else:
            print(f"Peringatan: Berkas gambar {img_path} tidak ditemukan!")

    def add_skripsi_equation(omml_xml_str, eq_num_str):
        tbl = doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        widths = [6800, 1138]
        for row in tbl.rows:
            trPr = row._tr.get_or_add_trPr()
            if trPr.find(qn('w:cantSplit')) is None:
                trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
            for idx, w in enumerate(widths):
                cell = row.cells[idx]
                cell.width = w
                tcPr = cell._tc.get_or_add_tcPr()
                tcW = parse_xml(f'<w:tcW {nsdecls("w")} w:w="{w}" w:type="dxa"/>')
                tcPr.append(tcW)
                set_cell_borders(cell, False, False, False, False)

        c0 = tbl.cell(0, 0)
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_before = Pt(6)
        p0.paragraph_format.space_after = Pt(6)
        p0.paragraph_format.line_spacing = 1.5
        oMath = parse_xml(omml_xml_str)
        p0._p.append(oMath)

        c1 = tbl.cell(0, 1)
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.space_before = Pt(6)
        p1.paragraph_format.space_after = Pt(6)
        p1.paragraph_format.line_spacing = 1.5
        r1 = p1.add_run(eq_num_str)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(12)

    # =========================================================================
    # PAGE i: HALAMAN SAMPUL (COVER) DENGAN LOGO KAMPUS IBI KKG
    # =========================================================================
    add_centered_line("SKRIPSI", bold=True, size=14, space_before=6, space_after=14)
    add_centered_line(
        "ANALISIS SENTIMEN BERBASIS KONTEKS PADA ULASAN\n"
        "E-COMMERCE INDONESIA DI GOOGLE PLAY STORE UNTUK\n"
        "INTELIJENSI UMPAN BALIK KONSUMEN",
        bold=True, size=13, space_before=4, space_after=8, line_spacing=1.5
    )
    add_centered_line(
        "(CONTEXT-AWARE SENTIMENT ANALYSIS OF INDONESIAN E-COMMERCE\n"
        "REVIEWS FOR CONSUMER FEEDBACK INTELLIGENCE)",
        bold=True, italic=True, size=11, space_before=0, space_after=18, line_spacing=1.5
    )

    add_centered_line(
        "Diajukan untuk Memenuhi Salah Satu Syarat Guna Memperoleh Gelar\nSarjana Komputer (S.Kom.)",
        bold=False, size=12, space_before=4, space_after=18, line_spacing=1.5
    )

    logo_path = r"c:\Users\Farrel\Documents\cobapenelitianpart4\docs_indo\images.png"
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(6)
        p_logo.paragraph_format.space_after = Pt(18)
        p_logo.paragraph_format.line_spacing = 1.0
        r_logo = p_logo.add_run()
        r_logo.add_picture(logo_path, width=Cm(4.2))

    add_centered_line("Diajukan Oleh :", bold=True, size=12, space_before=6, space_after=10)
    add_centered_line("Nama\t:  Muhammad Farrel Haidar", bold=True, size=12, space_before=0, space_after=6)
    add_centered_line("NIM\t:  54240178", bold=True, size=12, space_before=0, space_after=36)

    add_centered_line("PROGRAM STUDI TEKNIK INFORMATIKA", bold=True, size=12, space_before=24, space_after=6)
    add_centered_line("INSTITUT BISNIS dan INFORMATIKA KWIK KIAN GIE", bold=True, size=12, space_before=0, space_after=6)
    add_centered_line("JAKARTA", bold=True, size=12, space_before=0, space_after=6)
    add_centered_line("2026", bold=True, size=12, space_before=0, space_after=0)

    # =========================================================================
    # PAGE ii: LEMBAR PENGESAHAN
    # =========================================================================
    add_centered_line("LEMBAR PENGESAHAN", bold=True, size=12, space_before=12, space_after=36, page_break_before=True)
    add_centered_line(
        "ANALISIS SENTIMEN BERBASIS KONTEKS PADA ULASAN\n"
        "E-COMMERCE INDONESIA DI GOOGLE PLAY STORE UNTUK\n"
        "INTELIJENSI UMPAN BALIK KONSUMEN",
        bold=True, size=12, space_before=0, space_after=36, line_spacing=1.5
    )
    add_centered_line("Diajukan Oleh :", bold=True, size=12, space_before=12, space_after=14)
    add_centered_line("Nama\t:  Muhammad Farrel Haidar", bold=True, size=12, space_before=0, space_after=6)
    add_centered_line("NIM\t:  54240178", bold=True, size=12, space_before=0, space_after=36)

    add_centered_line("Jakarta, Oktober 2026", bold=True, size=12, space_before=12, space_after=36)

    add_centered_line("Disetujui Oleh:", bold=True, size=12, space_before=12, space_after=6)
    add_centered_line("Pembimbing", bold=True, size=12, space_before=0, space_after=64)
    add_centered_line("Bram Bravo, S.Kom., M.Kom.", bold=True, size=12, space_before=0, space_after=64)

    add_centered_line("INSTITUT BISNIS dan INFORMATIKA KWIK KIAN GIE", bold=True, size=12, space_before=24, space_after=6)
    add_centered_line("JAKARTA 2026", bold=True, size=12, space_before=0, space_after=0)

    # =========================================================================
    # PAGE iii: LEMBAR PERSETUJUAN SKRIPSI
    # =========================================================================
    add_centered_line("LEMBAR PERSETUJUAN SKRIPSI", bold=True, size=12, space_before=12, space_after=30, page_break_before=True)
    add_centered_line(
        "ANALISIS SENTIMEN BERBASIS KONTEKS PADA ULASAN\n"
        "E-COMMERCE INDONESIA DI GOOGLE PLAY STORE UNTUK\n"
        "INTELIJENSI UMPAN BALIK KONSUMEN",
        bold=True, size=12, space_before=0, space_after=30, line_spacing=1.5
    )
    add_centered_line("Diajukan Oleh :", bold=True, size=12, space_before=6, space_after=12)
    add_centered_line("Nama\t:  Muhammad Farrel Haidar", bold=True, size=12, space_before=0, space_after=6)
    add_centered_line("NIM\t:  54240178", bold=True, size=12, space_before=0, space_after=24)

    add_centered_line("Jakarta, Oktober 2026", bold=True, size=12, space_before=6, space_after=24)

    add_centered_line("Disetujui Oleh:", bold=True, size=12, space_before=6, space_after=6)
    add_centered_line("Dosen Pembimbing", bold=True, size=12, space_before=0, space_after=54)
    add_centered_line("(Bram Bravo, S.Kom., M.Kom.)", bold=True, size=12, space_before=0, space_after=24)

    tbl_penguji = doc.add_table(rows=2, cols=2)
    tbl_penguji.alignment = WD_TABLE_ALIGNMENT.CENTER
    for r_idx in range(2):
        for c_idx in range(2):
            cell = tbl_penguji.cell(r_idx, c_idx)
            set_cell_borders(cell, False, False, False, False)
            p_c = cell.paragraphs[0]
            p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if r_idx == 0:
                p_c.paragraph_format.space_before = Pt(6)
                p_c.paragraph_format.space_after = Pt(54)
                lbl = "Dosen Penguji I" if c_idx == 0 else "Dosen Penguji II"
                run_c = p_c.add_run(lbl)
            else:
                p_c.paragraph_format.space_before = Pt(0)
                p_c.paragraph_format.space_after = Pt(24)
                lbl = "( ..................................................... )"
                run_c = p_c.add_run(lbl)
            run_c.font.name = 'Times New Roman'
            run_c.font.size = Pt(12)
            run_c.font.bold = True

    add_centered_line("INSTITUT BISNIS dan INFORMATIKA KWIK KIAN GIE", bold=True, size=12, space_before=30, space_after=6)
    add_centered_line("JAKARTA 2026", bold=True, size=12, space_before=0, space_after=0)

    # =========================================================================
    # PAGE iv: ABSTRAK (Bahasa Indonesia - 1 Halaman Utuh)
    # =========================================================================
    add_centered_line("ABSTRAK", bold=True, size=12, space_before=0, space_after=5, page_break_before=True)

    p_abs_id = doc.add_paragraph()
    p_abs_id.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_abs_id.paragraph_format.line_spacing = 1.0
    p_abs_id.paragraph_format.space_after = Pt(3)
    r_id1 = p_abs_id.add_run("Muhammad Farrel Haidar / 54240178 / 2026 / ")
    r_id1.font.name = 'Times New Roman'
    r_id1.font.size = Pt(11.5)
    r_id2 = p_abs_id.add_run("Analisis Sentimen Berbasis Konteks pada Ulasan E-Commerce Indonesia di Google Play Store untuk Intelijensi Umpan Balik Konsumen")
    r_id2.font.name = 'Times New Roman'
    r_id2.font.size = Pt(11.5)
    r_id2.font.italic = True
    r_id3 = p_abs_id.add_run(" / Bram Bravo, S.Kom., M.Kom.")
    r_id3.font.name = 'Times New Roman'
    r_id3.font.size = Pt(11.5)

    abstrak_paras = [
        "Penelitian ini berfokus pada pengembangan dan evaluasi kerangka kerja analisis sentimen berbasis konteks terhadap ulasan pengguna aplikasi e-commerce Indonesia di Google Play Store guna mendukung intelijensi umpan balik konsumen (consumer feedback intelligence), rekayasa keandalan produk, dan optimasi pengalaman pelanggan. Studi ini mengidentifikasi bahwa ulasan pengguna di Google Play Store didominasi oleh bahasa gaul (slang), singkatan tidak baku, negasi ganda (litotes), konjungsi kontrastif lintas klausa, serta ketimpangan kelas akut yang memicu fenomena Neutral Collapse, di mana umpan balik konstruktif dan keluhan awal terserap ke dalam polaritas mayoritas.",
        "Dalam kajian teori, berbagai konsep terkait pemrosesan bahasa alami (Natural Language Processing), normalisasi leksikon kolokial, dan disambiguasi label ground-truth dibahas untuk membangun fondasi metodologis yang kokoh. Teori mengenai algoritma ensemble berbasis pohon keputusan (Random Forest dan Extreme Gradient Boosting / XGBoost) dengan representasi Term Frequency-Inverse Document Frequency (TF-IDF) serta teknik oversampling sintetis SMOTE dikaji berdampingan dengan arsitektur Transformer kontekstual dua arah (IndoBERT dan IndoBERTweet) yang dioptimalkan menggunakan fungsi kerugian Class-Weighted Cross-Entropy Loss (CWCE).",
        "Metodologi penelitian mencakup akuisisi 16.000 ulasan mentah dari Google Play Store pada empat aplikasi marketplace terbesar di Indonesia, yakni Tokopedia, Shopee, Lazada, dan Bukalapak. Melalui pipa pemrosesan deterministik yang meliputi deduplikasi, penyaringan panjang karakter, identifikasi bahasa, kamus normalisasi lebih dari 150 kata slang spesifik domain, serta disambiguasi hibrida berbasis rating-leksikon pada ulasan bintang 3, diperoleh 12.777 ulasan bersih yang terverifikasi reliabilitasnya melalui uji kesepakatan dua anotator independen (Cohen's Kappa sebesar 0,8662) dan audit konsistensi heuristik (89,39%).",
        "Hasil eksperimen pada 1.278 data uji membuktikan bahwa model IndoBERT (indobert-base-p1) meraih performa prediktif tertinggi dengan akurasi keseluruhan 65,26%, Macro-F1 61,76%, Weighted-F1 65,17%, dan ROC-AUC 0,8055. Saat Random Forest (F1 netral 7,31%) dan XGBoost (F1 netral 18,39%) mengalami kegagalan deteksi akibat Neutral Collapse, IndoBERT berhasil memulihkan F1 kelas netral menjadi 40,73% (+22,34 poin persentase di atas XGBoost) dan IndoBERTweet mencapai 42,23%, sedangkan penerapan SMOTE pada ruang fitur TF-IDF justru menurunkan akurasi XGBoost sebesar 3,28 poin persentase. Studi ablasi empat tahap dan uji statistik McNemar mengonfirmasi keunggulan signifikan IndoBERT pada kelas minoritas netral (chi-square sebesar 78,64 dengan p < 0,0001).",
        "Sehingga penelitian ini menegaskan bahwa arsitektur Transformer kontekstual yang dikombinasikan dengan Class-Weighted Cross-Entropy Loss mampu mengatasi fenomena Neutral Collapse secara efektif tanpa menimbulkan derau batas keputusan sintetis. Kemampuan mekanisme multi-head self-attention dalam mengurai litotes, sarkasme promosional, dan saran fitur konstruktif menjadikan model ini fondasi yang andal bagi Sistem Pendukung Keputusan (Decision Support System) untuk memitigasi risiko operasional dan meningkatkan kualitas layanan e-commerce."
    ]
    for ap in abstrak_paras:
        p_a = doc.add_paragraph()
        p_a.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_a.paragraph_format.first_line_indent = Cm(1.25)
        p_a.paragraph_format.line_spacing = 1.0
        p_a.paragraph_format.space_before = Pt(0)
        p_a.paragraph_format.space_after = Pt(1.0)
        r_a = p_a.add_run(ap)
        r_a.font.name = 'Times New Roman'
        r_a.font.size = Pt(11)

    p_kw_id = doc.add_paragraph()
    p_kw_id.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_kw_id.paragraph_format.space_before = Pt(2)
    p_kw_id.paragraph_format.space_after = Pt(0)
    p_kw_id.paragraph_format.line_spacing = 1.0
    r_kw1 = p_kw_id.add_run("Kata kunci: ")
    r_kw1.font.name = 'Times New Roman'
    r_kw1.font.size = Pt(11.5)
    r_kw1.font.bold = True
    r_kw2 = p_kw_id.add_run("analisis sentimen, IndoBERT, ketimpangan kelas, ulasan e-commerce, Google Play Store, intelijensi umpan balik konsumen")
    r_kw2.font.name = 'Times New Roman'
    r_kw2.font.size = Pt(11.5)
    r_kw2.font.italic = True

    # =========================================================================
    # PAGE v: ABSTRACT (Bahasa Inggris - 1 Halaman Utuh)
    # =========================================================================
    add_centered_line("ABSTRACT", bold=True, size=12, space_before=0, space_after=10, page_break_before=True)

    p_abs_en = doc.add_paragraph()
    p_abs_en.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_abs_en.paragraph_format.line_spacing = 1.0
    p_abs_en.paragraph_format.space_after = Pt(8)
    r_en1 = p_abs_en.add_run("Muhammad Farrel Haidar / 54240178 / 2026 / ")
    r_en1.font.name = 'Times New Roman'
    r_en1.font.size = Pt(11.5)
    r_en2 = p_abs_en.add_run("Context-Aware Sentiment Analysis of Indonesian E-Commerce Reviews for Consumer Feedback Intelligence")
    r_en2.font.name = 'Times New Roman'
    r_en2.font.size = Pt(11.5)
    r_en2.font.italic = True
    r_en3 = p_abs_en.add_run(" / Bram Bravo, S.Kom., M.Kom.")
    r_en3.font.name = 'Times New Roman'
    r_en3.font.size = Pt(11.5)

    abstract_en_paras = [
        "This research focuses on the development and empirical evaluation of a context-aware sentiment analysis framework for Indonesian e-commerce user reviews on the Google Play Store to support consumer feedback intelligence, product reliability engineering, and customer experience optimization. The study identifies that Indonesian Google Play Store reviews exhibit pervasive colloquial slang, non-standard abbreviations, double negations (litotes), contrastive conjunctions, and acute class imbalance manifesting as Neutral Collapse, where constructive user feedback is absorbed into majority polarities.",
        "In the theoretical framework, fundamental concepts regarding Natural Language Processing (NLP), colloquial lexicon normalization, and ground-truth label disambiguation are examined to establish a rigorous methodological foundation. Classical tree-based ensemble algorithms (Random Forest and Extreme Gradient Boosting / XGBoost) coupled with n-gram Term Frequency-Inverse Document Frequency (TF-IDF) representations and Synthetic Minority Over-sampling Technique (SMOTE) are analyzed alongside bidirectional contextual Transformer architectures (IndoBERT and IndoBERTweet) regularized via Class-Weighted Cross-Entropy Loss (CWCE).",
        "The research methodology encompasses the acquisition of 16,000 raw Google Play Store user reviews across four leading Indonesian e-commerce platforms: Tokopedia, Shopee, Lazada, and Bukalapak. Through a deterministic preprocessing pipeline incorporating deduplication, structural length filtering, language identification, a 150+ word domain-specific slang lexicon, and hybrid rating-lexicon disambiguation on ambiguous 3-star reviews, 12,777 cleaned samples were curated and validated via an independent dual-annotator evaluation (Cohen's Kappa of 0.8662) and a heuristic consistency audit (89.39% agreement).",
        "Experimental results across 1,278 test instances demonstrate that fine-tuned IndoBERT (indobert-base-p1) achieves superior predictive performance with 65.26% overall accuracy, 61.76% Macro-F1, 65.17% Weighted-F1, and an ROC-AUC of 0.8055. While Random Forest (7.31% neutral F1) and XGBoost (18.39% neutral F1) suffered severe Neutral Collapse, IndoBERT restored neutral F1 to 40.73% (+22.34 percentage points over XGBoost) and IndoBERTweet reached 42.23%, whereas applying SMOTE to sparse TF-IDF representations degraded XGBoost accuracy by 3.28 percentage points. A four-stage modular ablation study and McNemar's test confirm IndoBERT's statistically significant superiority on the minority neutral class (chi-square of 78.64, p < 0.0001).",
        "Consequently, this research confirms that fine-tuning contextual Transformer models with Class-Weighted Cross-Entropy Loss effectively resolves Neutral Collapse without introducing synthetic decision boundary noise. By accurately parsing litotes, promotional sarcasm, and constructive feature requests through multi-head self-attention, the proposed architecture provides a reliable foundation for enterprise Decision Support Systems in digital commerce."
    ]
    for aep in abstract_en_paras:
        p_ae = doc.add_paragraph()
        p_ae.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ae.paragraph_format.first_line_indent = Cm(1.25)
        p_ae.paragraph_format.line_spacing = 1.0
        p_ae.paragraph_format.space_before = Pt(0)
        p_ae.paragraph_format.space_after = Pt(4)
        r_ae = p_ae.add_run(aep)
        r_ae.font.name = 'Times New Roman'
        r_ae.font.size = Pt(11.5)

    p_kw_en = doc.add_paragraph()
    p_kw_en.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_kw_en.paragraph_format.space_before = Pt(6)
    p_kw_en.paragraph_format.space_after = Pt(0)
    p_kw_en.paragraph_format.line_spacing = 1.0
    r_kwe1 = p_kw_en.add_run("Keywords: ")
    r_kwe1.font.name = 'Times New Roman'
    r_kwe1.font.size = Pt(11.5)
    r_kwe1.font.bold = True
    r_kwe2 = p_kw_en.add_run("sentiment analysis, IndoBERT, class imbalance, e-commerce reviews, Google Play Store, consumer feedback intelligence")
    r_kwe2.font.name = 'Times New Roman'
    r_kwe2.font.size = Pt(11.5)
    r_kwe2.font.italic = True

    # =========================================================================
    # PAGE vi: KATA PENGANTAR (1 Halaman Utuh)
    # =========================================================================
    add_centered_line("KATA PENGANTAR", bold=True, size=12, space_before=0, space_after=12, page_break_before=True)

    add_body_para(
        "Puji dan syukur penulis panjatkan ke hadirat Tuhan Yang Maha Esa atas segala rahmat dan karunia-Nya sehingga penulis dapat menyelesaikan naskah tugas akhir (skripsi) ini yang berjudul \"Analisis Sentimen Berbasis Konteks pada Ulasan E-Commerce Indonesia di Google Play Store untuk Intelijensi Umpan Balik Konsumen.\" Laporan ini disusun untuk memenuhi salah satu syarat kelulusan jenjang Strata-1 (S1) pada Program Studi Teknik Informatika, Institut Bisnis dan Informatika Kwik Kian Gie.",
        indent_cm=1.25, line_spacing=1.25, space_after=3
    )
    add_body_para(
        "Dalam penyusunan naskah ini, penulis banyak menerima bantuan, bimbingan, arahan metodologis, dan dukungan moril dari berbagai pihak. Oleh karena itu, penulis ingin menyampaikan ucapan terima kasih yang tulus dan sebesar-besarnya kepada:",
        indent_cm=1.25, line_spacing=1.25, space_after=3
    )

    kp_items = [
        "Bapak Bram Bravo, S.Kom., M.Kom., selaku dosen pembimbing tugas akhir, serta Bapak Muhammad Akbar Maulana selaku Ketua Program Studi Teknik Informatika yang senantiasa memberikan bimbingan berharga, arahan akademis, dan masukan konstruktif dalam penyempurnaan penelitian ini.",
        "Orang tua dan seluruh keluarga tercinta, yang tiada henti memanjatkan doa, memberikan kasih sayang, serta pengorbanan moril dan materiil yang tak terhingga selama masa perkuliahan hingga penyelesaian naskah ini.",
        "Rekan-rekan mahasiswa Program Studi Teknik Informatika, khususnya para annotator independen dalam pengujian reliabilitas data, atas diskusi kritis, kolaborasi, dan kebersamaan yang sangat berarti.",
        "Seluruh pihak yang tidak dapat penulis sebutkan satu per satu, yang telah memberikan kontribusi nyata dalam kelancaran penyusunan tugas akhir ini."
    ]
    for idx_kp, item_kp in enumerate(kp_items, 1):
        add_numbered_item(f"{idx_kp}.", item_kp, left_indent_cm=0.75, line_spacing=1.25, space_after=2)

    add_body_para(
        "Penulis menyadari bahwa karya ini masih memiliki keterbatasan. Kritik dan saran yang membangun sangat penulis harapkan demi penyempurnaan riset di masa mendatang. Semoga hasil penelitian ini dapat memberikan sumbangsih ilmiah yang bermanfaat bagi pengembangan ilmu komputer dan pemrosesan bahasa alami di Indonesia.",
        indent_cm=1.25, line_spacing=1.25, space_after=8
    )

    p_date_kp = doc.add_paragraph()
    p_date_kp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_date_kp.paragraph_format.space_before = Pt(6)
    p_date_kp.paragraph_format.space_after = Pt(28)
    r_dkp = p_date_kp.add_run("Jakarta, Oktober 2026")
    r_dkp.font.name = 'Times New Roman'
    r_dkp.font.size = Pt(12)

    p_sign_kp = doc.add_paragraph()
    p_sign_kp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign_kp.paragraph_format.space_before = Pt(0)
    p_sign_kp.paragraph_format.space_after = Pt(0)
    r_skp = p_sign_kp.add_run("Muhammad Farrel Haidar")
    r_skp.font.name = 'Times New Roman'
    r_skp.font.size = Pt(12)

    # =========================================================================
    # PAGE vii-viii: DAFTAR ISI (Tersinkronisasi Presisi)
    # =========================================================================
    add_centered_line("DAFTAR ISI", bold=True, size=12, space_before=0, space_after=14, page_break_before=True)

    def add_toc_entry(label, page_str, is_bold=False, indent_cm=0.0):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(indent_cm)
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.line_spacing = 1.35
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)

        pPr = p._p.get_or_add_pPr()
        tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="7938"/></w:tabs>')
        pPr.append(tabs)

        r1 = p.add_run(label)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(11)
        r1.font.bold = is_bold

        r_tab = p.add_run("\t")
        r_tab.font.name = 'Times New Roman'
        r_tab.font.size = Pt(11)

        r2 = p.add_run(page_str)
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(11)
        r2.font.bold = is_bold

    toc_items = [
        ("LEMBAR PENGESAHAN", "ii", True, 0.0),
        ("LEMBAR PERSETUJUAN SKRIPSI", "iii", True, 0.0),
        ("ABSTRAK", "iv", True, 0.0),
        ("ABSTRACT", "v", True, 0.0),
        ("KATA PENGANTAR", "vi", True, 0.0),
        ("DAFTAR ISI", "vii", True, 0.0),
        ("BAB I PENDAHULUAN", "1", True, 0.0),
        ("A. Latar Belakang Masalah", "1", False, 0.0),
        ("B. Rumusan Masalah", "8", False, 0.0),
        ("C. Batasan Masalah", "9", False, 0.0),
        ("D. Tujuan Penelitian", "11", False, 0.0),
        ("E. Manfaat Penelitian", "12", False, 0.0),
        ("F. Sistematika Penulisan", "14", False, 0.0),
        ("BAB II LANDASAN TEORI", "17", True, 0.0),
        ("A. Ekosistem E-Commerce dan Intelijensi Umpan Balik Konsumen", "17", False, 0.0),
        ("B. Analisis Sentimen dan Karakteristik Linguistik Teks Kolokial", "18", False, 0.0),
        ("C. Prapemrosesan Teks, Normalisasi Slang, dan Disambiguasi Bintang 3", "20", False, 0.0),
        ("D. Representasi TF-IDF dan Algoritma Ensemble Berbasis Pohon", "23", False, 0.0),
        ("E. Arsitektur Transformer Kontekstual: IndoBERT dan IndoBERTweet", "25", False, 0.0),
        ("F. Fenomena Neutral Collapse, SMOTE, dan Class-Weighted Loss", "27", False, 0.0),
        ("G. Metrik Evaluasi Kinerja dan Uji Signifikansi Statistik McNemar", "29", False, 0.0),
        ("H. Kajian Penelitian Terdahulu (Literature Review)", "31", False, 0.0),
        ("I. Tabel Perbandingan Penelitian Terdahulu", "33", False, 0.0),
        ("J. Kerangka Pemikiran Penelitian", "35", False, 0.0),
        ("K. Hipotesis Penelitian", "37", False, 0.0),
        ("DAFTAR PUSTAKA", "40", True, 0.0),
    ]
    for lbl, pg, bld, ind in toc_items:
        add_toc_entry(lbl, pg, is_bold=bld, indent_cm=ind)

    # =========================================================================
    # SECTION 2: BAB I PENDAHULUAN (Arabic Page Numbering starting at 1)
    # =========================================================================
    sec_main = doc.add_section(WD_SECTION.NEW_PAGE)
    sec_main.page_width = Cm(21.0)
    sec_main.page_height = Cm(29.7)
    sec_main.top_margin = Cm(3.0)
    sec_main.bottom_margin = Cm(3.0)
    sec_main.left_margin = Cm(4.0)
    sec_main.right_margin = Cm(3.0)
    sec_main.different_first_page_header_footer = False
    sec_main.footer.is_linked_to_previous = False
    for p_old in list(sec_main.footer.paragraphs):
        p_old.text = ""
    set_section_page_number_format(sec_main, fmt="decimal", start=1)
    add_page_number_to_footer(sec_main.footer)

    # BAB I Heading
    add_centered_line("BAB I", bold=True, size=12, space_before=0, space_after=4, line_spacing=1.5)
    add_centered_line("PENDAHULUAN", bold=True, size=12, space_before=0, space_after=18, line_spacing=1.5)

    # A. Latar Belakang Masalah
    add_sub_heading("A. Latar Belakang Masalah")

    bab1_latar_belakang = [
        "Perkembangan pesat ekosistem perdagangan digital (e-commerce) di kawasan Asia Tenggara, khususnya di Indonesia, telah mendorong pergeseran paradigma fundamental dalam komunikasi ritel serta dinamika umpan balik konsumen (Virgana et al., 2023). Pasar digital (digital marketplaces) utama seperti Tokopedia, Shopee, Lazada, dan Bukalapak melayani puluhan juta pengguna aktif harian dan menghasilkan aliran masif umpan balik berbasis teks (user-generated feedback) melalui etalase aplikasi digital di Google Play Store (Aisy & Karyono, 2025; Pradhisa & Fajriyah, 2024; Virgana et al., 2023). Dalam kerangka manajemen perdagangan digital modern dan hubungan pelanggan, ulasan tekstual waktu nyata (real-time reviews) di Google Play Store ini merepresentasikan aset strategis yang sangat krusial bagi intelijensi umpan balik konsumen (consumer feedback intelligence), rekayasa keandalan produk (product reliability engineering), serta optimasi pengalaman pelanggan atau Customer Experience (CX) (Hashmi & Yayilgan, 2025; Virgana et al., 2023).",
        "Kemampuan perusahaan untuk mendeteksi secara dini berbagai anomali operasional—seperti cacat fungsionalitas aplikasi pasca-pembaruan sistem, kegagalan gerbang pembayaran (payment gateway downtime), aktivitas penjual nakal atau barang palsu (counterfeit merchant), keterlambatan logistik, maupun mekanisme promosi yang merugikan pembeli—sangat menentukan kecepatan eskalasi perbaikan layanan, pemeliharaan kepercayaan konsumen, serta mitigasi risiko perpindahan pelanggan (systemic churn) di seluruh platform ritel digital (Alabdulkarim et al., 2024; Singgalen, 2025; Yulianti & Nissa, 2024). Tanpa sistem pemantauan otomatis yang akurat, jutaan ulasan yang masuk ke Google Play Store setiap bulannya hanya akan menjadi tumpukan data tidak terstruktur yang gagal diterjemahkan menjadi keputusan manajerial maupun teknis.",
        "Meskipun memiliki nilai strategis yang sangat tinggi, ekstraksi sentimen secara otomatis dari ulasan pelanggan berbahasa Indonesia di Google Play Store menghadapi hambatan komputasional dan linguistik yang sangat kompleks. Hambatan pertama berkaitan dengan tingginya tingkat derau leksikal dan variasi morfologis tidak baku. Wacana netizen Indonesia pada kolom ulasan Google Play Store sangat dicirikan oleh ortografi non-standar, pencampuran kode bahasa (code-mixing yang menggabungkan Bahasa Indonesia, dialek daerah seperti bahasa Jawa dan Sunda, serta istilah serapan bahasa Inggris), pemenggalan kata arbitrer, dan penggunaan bahasa gaul (slang) spesifik e-commerce yang sangat masif—seperti kata \"ongkir\" untuk ongkos kirim, \"bgt\" untuk banget, \"gk\" atau \"gak\" untuk tidak, \"lemot\" untuk lambat, serta \"seller\" untuk penjual (Yulianti & Nissa, 2024; Anadra et al., 2025).",
        "Representasi teks konvensional berbasis kantong kata atau Bag-of-Words (BoW) dan ruang fitur jarang (sparse feature spaces) berbasis n-gram Term Frequency-Inverse Document Frequency (TF-IDF) mengalami kesulitan besar dalam menangkap kesetaraan semantik lintas variasi morfologis tersebut. Akibatnya, kualitas klasifikasi teks pada domain kolokial sangat bergantung pada ketelitian tahapan prapemrosesan data. Penelitian empiris yang dilakukan oleh Anadra et al. (2025) serta Bustamin et al. (2025) pada ulasan pelanggan Indonesia membuktikan bahwa variasi prapemrosesan yang sistematis—khususnya ekspansi kamus slang spesifik domain, penyesuaian penyaringan kata henti (stopword filtering), dan pelestarian tanda baca kontekstual—memberikan dampak yang signifikan secara statistik terhadap performa fine-tuning model, sedangkan Sayarizki et al. (2024) mengonfirmasi bahwa singkatan informal yang tidak dinormalisasi akan memecah tokenisasi sub-kata (subword tokenization) secara ekstrem.",
        "Hambatan kedua terletak pada kompleksitas struktur sintaksis dalam ulasan pelanggan e-commerce. Pengguna sering kali mengekspresikan opini melalui konstruksi kalimat tidak langsung, yang mencakup negasi ganda atau litotes (misalnya ungkapan \"belanja di aplikasi ini tidak pernah mengecewakan\" yang secara harfiah memuat dua kata berkonotasi negatif yakni \"tidak\" dan \"mengecewakan\", namun secara semantik menyatakan pujian dan kepuasan pelanggan yang sangat kuat), konjungsi kontrastif lintas klausa majemuk (misalnya \"aplikasinya bagus dan barang lengkap, tetapi pengirimannya sangat lambat dan sering keluar sendiri\"), serta sarkasme tajam yang dibungkus dalam kalimat pujian promosional semu (Sibarani et al., 2025). Algoritma klasifikasi yang hanya menjumlahkan frekuensi kemunculan kata secara terisolasi tanpa memahami urutan sintaksis akan mudah terjebak dalam kesalahan klasifikasi polaritas.",
        "Untuk mengatasi kompleksitas linguistik tersebut, paradigma analisis sentimen pada domain e-commerce telah berevolusi secara progresif dari pendekatan berbasis pencocokan kamus kata kunci (lexicon-based scoring) dan algoritma ensemble berbasis pohon keputusan menuju pembelajaran representasi mendalam atau deep representation learning (Anadra et al., 2025; Widyananda et al., 2025; Zahra et al., 2026). Sebelum hadirnya arsitektur Transformer, algoritma ensemble berbasis pohon yang dipadukan dengan ekstraksi fitur n-gram TF-IDF menjadi standar utama dalam klasifikasi teks. Algoritma Random Forest membangun sekumpulan pohon keputusan yang didekorelasi melalui mekanisme bootstrap aggregation dan pemilihan sub-fitur acak untuk menekan overfitting, sedangkan Extreme Gradient Boosting (XGBoost) mengoptimalkan kecepatan dan akurasi prediksi menggunakan ekspansi deret Taylor orde kedua pada fungsi kerugian, pemisahan sadar-kejarangan (sparsity-aware splitting), serta regularisasi terstruktur (Sibarani et al., 2025; Kurnia et al., 2026). Walaupun sangat efisien secara komputasional, model berbasis pohon tetap buta terhadap urutan kata sintaksis, cakupan negasi (negation scope), dan polisemi akibat asumsi dasar Bag-of-Words yang mengabaikan konteks posisi antar-kata.",
        "Kemunculan arsitektur encoder Transformer dua arah (bidirectional Transformer encoders) merevolusi pemrosesan bahasa alami dengan mengondisikan representasi vektor setiap token terhadap konteks kiri dan kanan secara simultan melalui mekanisme multi-head self-attention. Dalam lanskap bahasa Indonesia, Wilie et al. (2020) dan Koto et al. (2020) memperkenalkan arsitektur fondasi IndoBERT yang dilatih sebelumnya (pre-trained) pada korpus bahasa Indonesia berskala besar yang mencakup artikel Wikipedia, portal berita nasional, dan korpus web. Menyadari adanya kesenjangan linguistik yang lebar antara prosa formal dan teks percakapan netizen di media sosial, Koto et al. (2021) selanjutnya mengembangkan IndoBERTweet yang dilatih pada 409 juta kata wacana Twitter bahasa Indonesia menggunakan inisialisasi kosakata spesifik domain yang melestarikan morfologi kolokial.",
        "Berbagai studi empiris mutakhir telah memvalidasi keunggulan IndoBERT di berbagai domain bahasa Indonesia: Geni et al. (2023) membuktikan kapabilitas transfer belajar model BERT pada wacana politik kolokial Indonesia; Yulianti dan Nissa (2024) menunjukkan keunggulannya dalam analisis sentimen berbasis aspek (Aspect-Based Sentiment Analysis) berkat perhatian mandiri jarak jauh (long-range self-attention); Ramadhan dan Kusnawi (2026) serta Anadra et al. (2025) melaporkan keunggulan representasi kontekstual IndoBERT di atas jaringan saraf berulang Bi-LSTM pada ulasan e-commerce meskipun membutuhkan latensi komputasi yang lebih tinggi; Aras et al. (2024) serta Aji dan Aditya (2025) membuktikan bahwa fine-tuning IndoBERT secara konsisten melampaui model berbasis word-embedding statis pada ulasan produk marketplace Indonesia; Simarmata dan Sasongko (2025) serta Tarwoto et al. (2025) mencatat akurasi agregat yang tinggi pada ulasan aplikasi layanan publik dan perbankan di Google Play Store namun mengidentifikasi masih adanya kebingungan model pada polaritas emosi campuran; Widyananda et al. (2025) mengonfirmasi peningkatan skor Macro-F1 yang substansial dari model Transformer dibandingkan pengklasifikasi klasik pada ulasan e-commerce; dan Marutho serta Utomo (2025) menegaskan bahwa representasi kontekstual secara efektif menekan tingkat kesalahan klasifikasi pada ulasan layanan pemerintahan digital.",
        "Hambatan ketiga—yang paling krusial dari sudut pandang metodologis—adalah kenyataan bahwa distribusi ulasan pelanggan di dunia nyata mengalami ketimpangan kelas yang akut (acute class imbalance) yang memicu patologi yang dalam literatur terkini diidentifikasi sebagai fenomena \"Neutral Collapse\" (Singgalen, 2025; Tikaningsih et al., 2026). Singgalen (2025) dan Tikaningsih et al. (2026) mendemonstrasikan bahwa ketika pengklasifikasi tanpa pembobotan (unweighted classifiers) atau pipa pembelajaran mesin standar diterapkan pada korpus ulasan tiga kelas berbahasa Indonesia yang timpang, polaritas mayoritas (Negatif dan Positif) akan mendominasi pembaruan gradien serta pembentukan batas keputusan (decision boundaries). Hal ini mengakibatkan kelas minoritas Netral mengalami keruntuhan prediktif dengan nilai recall dan F1-score yang anjlok di bawah 10% hingga 20% meskipun angka akurasi keseluruhan terlihat tinggi secara menyesatkan. Zahra et al. (2026) lebih lanjut menyoroti bagaimana distribusi data dan strategi pencuplikan secara kritis memengaruhi keadilan perbandingan antara model pembelajaran mesin klasik dan IndoBERT.",
        "Dalam konteks intelijensi umpan balik konsumen (consumer feedback intelligence), keruntuhan kelas netral (Neutral Collapse) ini sangat merugikan secara operasional: saran fitur konstruktif dari pengguna, catatan gesekan antarmuka (usability friction), pertanyaan logistik, serta laporan kendala sistemik tahap awal sebagian besar terkandung di dalam ulasan bersentimen netral. Apabila ulasan netral tersebut salah diklasifikasikan ke dalam keranjang positif atau negatif, manajer produk dan tim rekayasa perangkat lunak akan kehilangan visibilitas terhadap aspirasi pengguna yang paling bernilai untuk peningkatan kualitas aplikasi. Meskipun para praktisi sering menerapkan teknik Synthetic Minority Over-sampling Technique (SMOTE) dan penyetelan hyperparameter untuk mengatasi ketimpangan kelas pada teks bahasa Indonesia (Imran et al., 2025; Kristiyanti et al., 2024; Saputra et al., 2025), temuan empiris pada penelitian ini mengungkapkan bahwa mensintesis titik-titik interpolasi buatan di dalam ruang fitur TF-IDF yang berdimensi tinggi (10.000 fitur) dan jarang (sparse) justru menyuntikkan derau batas keputusan (decision boundary noise) yang parah dan menurunkan kemampuan generalisasi model pada klasifikasi ulasan e-commerce multi-kelas (Tikaningsih et al., 2026).",
        "Di sisi lain, terdapat kesenjangan penelitian (research gap) dan kebaruan (novelty) mendasar antara kondisi ideal dan sistem terkini. Penelitian-penelitian terdahulu umumnya menguji model pada data vendor tunggal atau mengasumsikan rating bintang 3 secara seragam sebagai sentimen netral, sehingga memicu kontaminasi label ground-truth yang parah. Solusi mutakhir yang ditawarkan oleh Tikaningsih et al. (2026) menerapkan arsitektur dua tahap (two-stage framework) yang membutuhkan komputasi ganda dan waktu inferensi yang lambat. Oleh sebab itu, kebaruan (novelty) dari penelitian ini adalah merancang dan mengevaluasi kerangka kerja klasifikasi sentimen berbasis konteks satu tahap (single-stage) yang mengintegrasikan: (1) kamus normalisasi 150+ slang spesifik e-commerce, (2) disambiguasi hibrida rating-leksikon pada ulasan bintang 3 yang terverifikasi keandalannya secara statistik (Cohen's Kappa κ = 0,8662), (3) perluasan kapasitas sekuens token L_seq = 256 untuk mengakomodasi keluhan multi-klausa, serta (4) regularisasi fungsi kerugian Class-Weighted Cross-Entropy Loss berbasis frekuensi kelas terbalik pada fine-tuning IndoBERT dan IndoBERTweet. Pendekatan ini secara tuntas memecahkan fenomena Neutral Collapse tanpa menciptakan vektor sintetis yang berderau, menghasilkan model yang akurat, berimbang, dan siap diimplementasikan ke dalam Sistem Pendukung Keputusan (Decision Support System) perusahaan."
    ]
    for p_lb in bab1_latar_belakang:
        add_body_para(p_lb, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # B. Rumusan Masalah
    add_sub_heading("B. Rumusan Masalah")
    add_body_para(
        "Berdasarkan latar belakang, fenomena linguistik, dan kesenjangan penelitian yang telah dipaparkan, rumusan masalah dalam penelitian ini dirumuskan dalam bentuk kalimat tanya yang spesifik, terukur, dan terjawab sebagai berikut:",
        indent_cm=1.25, line_spacing=2.0, space_after=6
    )
    rumusan_items = [
        "Bagaimana merancang pipa prapemrosesan teks kolokial dan normalisasi leksikon slang spesifik domain e-commerce yang mampu mereduksi derau ortografis serta mencegah fragmentasi subword tokenization pada ulasan Google Play Store?",
        "Bagaimana efektivitas metode disambiguasi hibrida berbasis rating dan leksikon dalam mengeliminasi kontaminasi label ground-truth pada ulasan bintang 3, serta bagaimana tingkat reliabilitasnya dibuktikan melalui koefisien kesepakatan antar-anotator (Cohen's Kappa)?",
        "Bagaimana perbandingan performa empiris antara algoritma ensemble berbasis pohon keputusan (Random Forest dan XGBoost, baik standar maupun teraugmentasi SMOTE) terhadap arsitektur Transformer kontekstual (IndoBERT dan IndoBERTweet) dalam klasifikasi sentimen tiga kelas pada ulasan e-commerce multi-platform di Google Play Store?",
        "Sejauh mana penerapan fungsi kerugian Class-Weighted Cross-Entropy Loss pada fine-tuning IndoBERT mampu memecahkan patologi fenomena Neutral Collapse pada kelas minoritas netral dibandingkan teknik augmentasi oversampling sintetis SMOTE pada ruang fitur TF-IDF?",
        "Bagaimana kontribusi inkremental dari setiap komponen pemrosesan melalui studi ablasi modular empat tahap, dan apakah keunggulan performa model IndoBERT terbukti signifikan secara statistik melalui pengujian non-parametrik McNemar?"
    ]
    for idx_rm, item_rm in enumerate(rumusan_items, 1):
        add_numbered_item(f"{idx_rm}.", item_rm, left_indent_cm=0.75, line_spacing=2.0, space_after=6)

    # C. Batasan Masalah
    add_sub_heading("C. Batasan Masalah")
    add_body_para(
        "Agar penelitian ini terarah, memiliki ruang lingkup (scope) yang terdefinisi dengan jelas, serta menjamin validitas metodologis yang dapat dipertanggungjawabkan, maka batasan masalah ditetapkan sebagai berikut:",
        indent_cm=1.25, line_spacing=2.0, space_after=6
    )
    batasan_items = [
        "Sumber Data dan Platform: Data penelitian berupa ulasan pengguna berbahasa Indonesia yang ditarik secara langsung dari etalase resmi Google Play Store pada empat aplikasi e-commerce terbesar di Indonesia, yaitu Tokopedia, Shopee, Lazada, dan Bukalapak, dalam rentang penarikan 2024 hingga 2026. Kuota penarikan awal adalah 4.000 ulasan per aplikasi (800 ulasan per tingkat bintang 1 hingga 5, total 16.000 ulasan mentah) yang setelah pembersihan menghasilkan korpus bersih terkurasi sejumlah 12.777 ulasan.",
        "Klasifikasi Polaritas Sentimen: Klasifikasi difokuskan pada tiga kelas polaritas sentimen diskrit, yaitu Negatif (N₀ = 6.024 ulasan; 47,15%), Netral (N₁ = 2.677 ulasan; 20,95%), dan Positif (N₂ = 4.076 ulasan; 31,90%). Ulasan bintang 3 disaring melalui aturan disambiguasi hibrida rating-leksikon dan diverifikasi melalui uji reliabilitas dua anotator independen (N = 300; Cohen's Kappa κ = 0,8662) serta audit konsistensi heuristik (N = 500; 89,39%).",
        "Teknologi dan Arsitektur Komparasi: Model yang dibangun dan dikomparasikan meliputi 6 konfigurasi: (1) Random Forest + TF-IDF (300 estimator, class_weight='balanced'), (2) Random Forest + TF-IDF + SMOTE (k_neighbors=5), (3) XGBoost + TF-IDF (500 estimator, learning rate 0,05), (4) XGBoost + TF-IDF + SMOTE, (5) IndoBERT (indobenchmark/indobert-base-p1, 124,5M parameter) dengan Class-Weighted Cross-Entropy Loss, dan (6) IndoBERTweet (indolem/indobertweet-base-uncased) dengan Class-Weighted Cross-Entropy Loss.",
        "Lingkungan Komputasi dan Optimasi Deep Learning: Fine-tuning Transformer diimplementasikan menggunakan Python, PyTorch, dan Hugging Face Transformers yang diakselerasi kartu grafis NVIDIA Tensor Cores FP16. Hyperparameter ditetapkan pada panjang sekuens L_seq = 256 token, ukuran batch 16, optimizer AdamW (η = 2 × 10⁻⁵, warmup 10%, weight decay λ = 0,01), serta anggaran 5 epoch dengan early stopping berbasis kesabaran (patience = 2).",
        "Partisi Dataset dan Metodologi Kuantitatif: Data dibagi menggunakan stratified sampling dengan proporsi 80% Data Pelatihan (10.221 ulasan), 10% Data Validasi (1.278 ulasan), dan 10% Data Pengujian (1.278 ulasan: 603 Negatif, 268 Netral, 407 Positif) dengan random seed tetap (seed = 42) guna menjamin reprodusibilitas.",
        "Metrik Evaluasi dan Pengujian Statistik: Pengukuran keberhasilan model dilakukan secara multidimensi menggunakan Overall Accuracy, Precision, Recall, Macro-Averaged F1-Score, Weighted-F1, Multi-Class ROC-AUC (One-vs-Rest), studi ablasi modular empat tahap, pengujian hipotesis non-parametrik McNemar dengan koreksi kontinuitas pada taraf signifikansi α = 0,05, serta analisis kesalahan kualitatif."
    ]
    for idx_bm, item_bm in enumerate(batasan_items, 1):
        add_numbered_item(f"{idx_bm}.", item_bm, left_indent_cm=0.75, line_spacing=2.0, space_after=6)

    # D. Tujuan Penelitian
    add_sub_heading("D. Tujuan Penelitian")
    add_body_para(
        "Tujuan umum dari penelitian ini adalah mengembangkan kerangka kerja analisis sentimen berbasis konteks menggunakan arsitektur Transformer pra-latih yang mampu memecahkan fenomena Neutral Collapse pada ulasan aplikasi e-commerce Indonesia di Google Play Store untuk menghasilkan intelijensi umpan balik konsumen yang andal. Adapun tujuan khusus penelitian ini meliputi:",
        indent_cm=1.25, line_spacing=2.0, space_after=6
    )
    tujuan_items = [
        "Membangun dan mengurasi korpus tolok ukur (benchmark corpus) multi-vendor berjumlah 12.777 ulasan bersih dari Google Play Store melalui pipa deduplikasi, kamus normalisasi 150+ slang e-commerce, serta disambiguasi rating-leksikon pada ulasan bintang 3 yang terverifikasi keandalan labelnya secara statistik.",
        "Menganalisis dan membandingkan kinerja prediktif secara empiris antara algoritma ensemble pohon (Random Forest dan XGBoost, standar maupun SMOTE) terhadap Transformer kontekstual (IndoBERT dan IndoBERTweet) berdasarkan metrik akurasi, Macro-F1, F1 per kelas, dan ROC-AUC.",
        "Membuktikan secara eksperimental keunggulan fungsi kerugian Class-Weighted Cross-Entropy Loss pada fine-tuning IndoBERT dalam memulihkan sensitivitas kelas minoritas Netral (mengatasi Neutral Collapse) dibandingkan teknik augmentasi oversampling sintetis SMOTE pada ruang fitur TF-IDF.",
        "Mengukur kontribusi kuantitatif dari setiap tahapan pemrosesan melalui studi ablasi modular empat tahap, yang menguraikan pengaruh normalisasi slang, perluasan kapasitas konteks 256 token, dan fungsi kerugian berbobot kelas.",
        "Menguji signifikansi statistik selisih performa antar-model menggunakan uji hipotesis McNemar dua tingkat (tingkat agregat dan tingkat kelas minoritas netral) serta menyusun rekomendasi arsitektur Sistem Pendukung Keputusan (Decision Support System) untuk operasional marketplace."
    ]
    for idx_tj, item_tj in enumerate(tujuan_items, 1):
        add_numbered_item(f"{idx_tj}.", item_tj, left_indent_cm=0.75, line_spacing=2.0, space_after=6)

    # E. Manfaat Penelitian
    add_sub_heading("E. Manfaat Penelitian")
    add_body_para("Penelitian ini diharapkan mampu memberikan kontribusi dan manfaat nyata, baik secara teoretis maupun praktis, bagi pihak-pihak terkait sebagai berikut:", indent_cm=1.25, line_spacing=2.0, space_after=6)

    add_sub_heading("1.  Bagi Pengguna / Konsumen Aplikasi E-Commerce:", space_before=6, space_after=4)
    add_bullet_item("Menjamin bahwa suara, keluhan operasional, dan aspirasi pengguna yang disampaikan melalui ulasan Google Play Store dapat terdeteksi secara akurat oleh sistem e-commerce tanpa terabaikan atau terdistorsi oleh kesalahan klasifikasi.")
    add_bullet_item("Mendorong perbaikan kualitas layanan dan fungsionalitas aplikasi e-commerce secara lebih responsif, karena saran-saran konstruktif pada ulasan bersentimen netral berhasil diekstraksi dan disampaikan langsung ke tim pengembang.")

    add_sub_heading("2.  Bagi Instansi / Perusahaan Pengembang Platform E-Commerce:", space_before=6, space_after=4)
    add_bullet_item("Menyediakan mesin intelijensi umpan balik konsumen (Consumer Feedback Intelligence Engine) yang mampu mengidentifikasi cacat operasional kritis (seperti bug aplikasi, kegagalan pembayaran, kendala voucher promosi, dan keterlambatan kurir) secara real-time dan kebal terhadap alarm palsu akibat gaya bahasa litotes positif.")
    add_bullet_item("Memulihkan visibilitas terhadap ulasan kelas netral (F1-score meningkat dari 7,31%–18,39% menjadi 40,73%–42,23%), sehingga memungkinkan perutean otomatis umpan balik konstruktif langsung ke backlog rekayasa produk (product engineering backlogs).")
    add_bullet_item("Memberikan panduan desain arsitektur produksi bertingkat (tiered microservice architecture) yang menyeimbangkan efisiensi komputasi latensi rendah (XGBoost) untuk pemindaian rutin dengan akurasi semantik tinggi (IndoBERT) untuk ulasan panjang dan ambigu.")

    add_sub_heading("3.  Bagi Akademisi dan Peneliti Selanjutnya:", space_before=6, space_after=4)
    add_bullet_item("Memberikan bukti empiris dan peringatan metodologis bahwa penerapan oversampling sintetis (SMOTE) pada representasi teks TF-IDF yang berdimensi tinggi dan jarang dapat memicu derau batas keputusan yang merusak akurasi, sedangkan regularisasi fungsi kerugian berbobot kelas pada Transformer menawarkan solusi yang jauh lebih kokoh.")
    add_bullet_item("Menyediakan korpus acuan multi-platform dan tolok ukur komparatif yang terstandarisasi untuk penelitian NLP bahasa Indonesia, serta membuka arah pengembangan lanjutan seperti pemodelan ketidakselarasan rating-teks (rating-sentiment incongruence) dan fine-tuning efisien parameter (PEFT/LoRA).")

    add_sub_heading("4.  Bagi Penulis:", space_before=6, space_after=4)
    add_bullet_item("Menerapkan dan memperdalam penguasaan keilmuan Teknik Informatika di bidang Kecerdasan Buatan (AI), Pemrosesan Bahasa Alami (NLP), dan Deep Learning secara komprehensif mulai dari akuisisi data, kurasi leksikon slang, hingga optimasi model saraf berbasis Transformer.")
    add_bullet_item("Mengembangkan kompetensi metodologis dalam perancangan eksperimen kuantitatif, pengujian reliabilitas anotasi inter-rater, dan pengujian hipotesis statistik inferensial untuk publikasi karya ilmiah bereputasi.")

    # F. Sistematika Penulisan
    add_sub_heading("F. Sistematika Penulisan")
    add_body_para(
        "Untuk memberikan gambaran yang menyeluruh dan sistematis mengenai alur pembahasan naskah tugas akhir ini, isi laporan disusun ke dalam lima bab dengan sistematika penulisan sebagai berikut:",
        indent_cm=1.25, line_spacing=2.0, space_after=6
    )
    sistematika_items = [
        "BAB I PENDAHULUAN: Bab ini menguraikan latar belakang masalah mengenai dinamika ekosistem e-commerce Indonesia di Google Play Store, tantangan teks kolokial, fenomena Neutral Collapse, kesenjangan penelitian dan kebaruan usulan, rumusan masalah dalam bentuk kalimat tanya, batasan masalah, tujuan penelitian, manfaat penelitian bagi berbagai pemangku kepentingan, serta sistematika penulisan naskah.",
        "BAB II LANDASAN TEORI: Bab ini memaparkan landasan teoretis yang relevan dan mendalam, mencakup konsep intelijensi umpan balik konsumen, karakteristik linguistik bahasa Indonesia kolokial (litotes, slang, konjungsi kontrastif), prapemrosesan teks dan reliabilitas Cohen's Kappa, representasi TF-IDF, algoritma ensemble berbasis pohon (Random Forest dan XGBoost), arsitektur Transformer (IndoBERT dan IndoBERTweet) dengan mekanisme self-attention dan dinamika epoch, patologi Neutral Collapse, teknik SMOTE, serta formulasi fungsi kerugian Class-Weighted Cross-Entropy Loss. Bab ini juga memuat kajian kritis penelitian terdahulu, tabel komparasi penelitian, diagram visual kerangka pemikiran penelitian, serta perumusan hipotesis kuantitatif yang terukur.",
        "BAB III METODOLOGI PENELITIAN: Bab ini merinci objek penelitian, waktu dan lokasi komputasi, prosedur akuisisi 16.000 ulasan dari Google Play Store, langkah pembersihan data dan normalisasi slang, metode disambiguasi hibrida ulasan bintang 3, strategi partisi dataset terstratifikasi (80:10:10), arsitektur teknis dan konfigurasi hyperparameter untuk keenam model yang diuji, skenario studi ablasi empat tahap, serta prosedur evaluasi kuantitatif menggunakan metrik evaluasi dan uji signifikansi statistik non-parametrik McNemar.",
        "BAB IV HASIL DAN PEMBAHASAN: Bab ini menyajikan hasil eksperimen empiris secara mendalam, mencakup analisis statistik korpus dan distribusi ground-truth, evaluasi tolok ukur komparatif model ensemble pohon vs Transformer kontekstual, pembuktian resolusi Neutral Collapse pada kelas netral, evaluasi komparatif kegagalan SMOTE, temuan studi ablasi modular empat tahap, hasil uji hipotesis signifikansi statistik McNemar, analisis kesalahan linguistik kualitatif beserta mitigasi ancaman validitas, hingga perancangan arsitektur integrasi Sistem Pendukung Keputusan (DSS) pada operasional perusahaan.",
        "BAB V KESIMPULAN DAN SARAN: Bab ini menyintesis temuan-temuan empiris utama penelitian untuk menjawab rumusan masalah dan membuktikan hipotesis yang diajukan, menguraikan kontribusi ilmiah dan manajerial yang dihasilkan, serta mengemukakan saran-saran strategis untuk pengembangan penelitian di masa mendatang, terutama terkait penanganan ketidakselarasan rating-teks (rating-sentiment incongruence), analisis multimodal, dan penerapan parameter-efficient fine-tuning (PEFT)."
    ]
    for idx_sp, item_sp in enumerate(sistematika_items, 1):
        add_numbered_item(f"{idx_sp}.", item_sp, left_indent_cm=0.75, line_spacing=2.0, space_after=6)

    # =========================================================================
    # BAB II LANDASAN TEORI
    # =========================================================================
    add_centered_line("BAB II", bold=True, size=12, space_before=0, space_after=4, line_spacing=1.5, page_break_before=True)
    add_centered_line("LANDASAN TEORI", bold=True, size=12, space_before=0, space_after=18, line_spacing=1.5)

    # A. Ekosistem E-Commerce dan Intelijensi Umpan Balik Konsumen
    add_sub_heading("A. Ekosistem E-Commerce dan Intelijensi Umpan Balik Konsumen")
    bab2_a = [
        "Perdagangan elektronik atau e-commerce merupakan sistem transaksi bisnis yang dijalankan secara elektronik melalui jaringan internet, yang memfasilitasi interaksi jual-beli barang maupun jasa antara pelaku usaha dan konsumen tanpa batasan geografis (Virgana et al., 2023). Di Indonesia, pertumbuhan penetrasi perangkat bergerak (smartphone) telah menjadikan aplikasi mobile yang didistribusikan melalui Google Play Store sebagai kanal utama transaksi ritel digital. Empat platform marketplace terbesar yang mendominasi pasar Indonesia—yaitu Tokopedia, Shopee, Lazada, dan Bukalapak—mengintegrasikan layanan katalog produk, dompet digital, sistem pembayaran, hingga pelacakan pengiriman logistik di dalam satu ekosistem aplikasi terpadu (Aisy & Karyono, 2025; Virgana et al., 2023).",
        "Setiap kali pengguna mengunduh, memperbarui, atau bertransaksi melalui aplikasi e-commerce yang terpasang dari Google Play Store, mereka memiliki akses langsung untuk memberikan penilaian berupa skor bintang (1 hingga 5 bintang) beserta ulasan tekstual terbuka (Pradhisa & Fajriyah, 2024; Tarwoto et al., 2025). Berbeda dengan survei kepuasan pelanggan konvensional yang bersifat terstruktur namun memiliki tingkat partisipasi rendah, kolom ulasan di Google Play Store merekam reaksi spontan, keluhan teknis waktu nyata, dan evaluasi jujur dari jutaan pengguna aktif (Simarmata & Sasongko, 2025). Data ulasan ini membentuk fondasi utama bagi disiplin Intelijensi Umpan Balik Konsumen atau Consumer Feedback Intelligence.",
        "Menurut Hashmi dan Yayilgan (2025), intelijensi umpan balik konsumen adalah proses sistematis untuk mengumpulkan, mengklasifikasikan, dan mengekstraksi wawasan yang dapat ditindaklanjuti (actionable insights) dari opini pelanggan tidak terstruktur guna mendukung pengambilan keputusan strategis perusahaan. Dalam operasional platform e-commerce, intelijensi umpan balik konsumen memiliki tiga fungsi vital. Pertama, sebagai sistem peringatan dini (early warning system) bagi tim keandalan situs dan rekayasa perangkat lunak untuk mendeteksi bug aplikasi, kegagalan otentikasi, atau gangguan gerbang pembayaran segera setelah rilis versi terbaru diluncurkan di Google Play Store. Kedua, sebagai instrumen evaluasi kualitas layanan pihak ketiga, seperti ketepatan waktu kurir logistik dan kejujuran penjual (merchant). Ketiga, sebagai saluran penampung aspirasi dan saran pengembangan fitur baru yang umumnya disampaikan pengguna secara konstruktif dalam ulasan bersentimen netral (Singgalen, 2025; Yulianti & Nissa, 2024)."
    ]
    for p_txt in bab2_a:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # B. Analisis Sentimen dan Karakteristik Linguistik Teks Kolokial
    add_sub_heading("B. Analisis Sentimen dan Karakteristik Linguistik Teks Kolokial")
    bab2_b = [
        "Analisis sentimen (sentiment analysis), yang juga dikenal sebagai penambangan opini (opinion mining), adalah cabang dari Pemrosesan Bahasa Alami (Natural Language Processing / NLP) dan pembelajaran mesin yang bertujuan untuk mengidentifikasi, mengekstraksi, serta mengklasifikasikan kecenderungan sikap, emosi, atau penilaian subjektif penulis terhadap suatu entitas, produk, atau layanan dari dalam teks digital (Alabdulkarim et al., 2024; Widyananda et al., 2025). Secara formal, pada tingkat dokumen atau ulasan (document-level sentiment analysis), tugas klasifikasi sentimen memetakan sebuah dokumen teks masukan ke dalam himpunan kelas polaritas diskrit, yaitu kelas Negatif (mengindikasikan ketidakpuasan, kekecewaan, atau laporan kegagalan sistem), kelas Netral (mengindikasikan evaluasi ambivalen, informasi faktual, pertanyaan operasional, atau saran konstruktif tanpa muatan emosi ekstrem), serta kelas Positif (mengindikasikan kepuasan, apresiasi, dan rekomendasi layanan).",
        "Tantangan utama dalam menerapkan analisis sentimen pada ulasan Google Play Store di Indonesia berasal dari sifat bahasa netizen yang sangat kolokial, dinamis, dan tidak mematuhi kaidah ejaan Bahasa Indonesia baku (Anadra et al., 2025; Bustamin et al., 2025). Karakteristik linguistik teks kolokial pada ulasan e-commerce Indonesia dapat dikelompokkan ke dalam empat fenomena utama. Fenomena pertama adalah variasi ortografis dan bahasa gaul (slang), di mana pengguna sering melakukan penghilangan huruf vokal (seperti \"bgt\" untuk \"banget\", \"krn\" untuk \"karena\", \"dpt\" untuk \"dapat\"), pemanjangan karakter ekspresif (seperti \"laaaamaaaa\", \"mantaaap\"), variasi fonetik kata negasi (seperti \"gak\", \"ga\", \"ngga\", \"kaga\" untuk \"tidak\"), serta akronim domain perdagangan elektronik seperti \"ongkir\" (ongkos kirim), \"cod\" (bayar di tempat), dan \"flashsale\" (Sayarizki et al., 2024).",
        "Fenomena kedua adalah negasi ganda dan gaya bahasa litotes. Dalam budaya komunikasi masyarakat Indonesia, pengguna kerap menyatakan kepuasan tinggi menggunakan konstruksi negasi ganda, seperti kalimat \"beli di aplikasi ini tidak pernah mengecewakan\" atau \"sejauh ini tidak ada kendala yang berarti selama bertahun-tahun pakai\". Bagi model komputasional yang mengandalkan pencocokan kata tunggal (unigram), kemunculan token \"tidak\", \"pernah\", \"mengecewakan\", atau \"kendala\" memiliki bobot korelasi negatif yang sangat tinggi, sehingga memicu kesalahan klasifikasi fatal menjadi sentimen negatif apabila model tidak memiliki pemahaman ketergantungan sintaksis antar-kata.",
        "Fenomena ketiga adalah kalimat majemuk dengan konjungsi kontrastif (seperti \"tapi\", \"tetapi\", \"namun\", \"sayangnya\", \"hanya saja\"). Ulasan pelanggan e-commerce sering kali memuat pujian terhadap satu aspek yang diikuti oleh keluhan pada aspek lain, atau sebaliknya—contohnya: \"pada dasarnya saya suka belanja di sini karena barangnya murah, hanya cukup terganggu dengan notifikasi promosi yang terlalu sering muncul\" (Yulianti & Nissa, 2024). Menentukan apakah ulasan semacam itu bermuara pada sentimen negatif atau netral membutuhkan kemampuan model untuk menimbang bobot semantik klausa utama terhadap klausa subordinat. Fenomena keempat adalah sarkasme dan ironi promosional, di mana pengguna yang kecewa menuliskan kata-kata berkonotasi positif secara semu untuk menyindir kegagalan sistem, seperti \"aplikasi luar biasa mantap, disuruh belanja dua barang demi kupon diskon pas mau bayar malah dibilang kendala sistem\" (Sibarani et al., 2025)."
    ]
    for p_txt in bab2_b:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # C. Prapemrosesan Teks, Normalisasi Slang, dan Disambiguasi Bintang 3
    add_sub_heading("C. Prapemrosesan Teks, Normalisasi Slang, dan Disambiguasi Bintang 3")
    bab2_c_intro = [
        "Prapemrosesan teks (text preprocessing) merupakan rangkaian transformasi deterministik yang diterapkan pada korpus teks mentah untuk mereduksi derau non-informatif, menyeragamkan variasi leksikal, dan mempersiapkan struktur sekuens yang optimal bagi tahap ekstraksi fitur maupun tokenisasi sub-kata (Anadra et al., 2025; Bustamin et al., 2025). Pada korpus ulasan Google Play Store yang diperoleh melalui antarmuka penarikan otomatis (google-play-scraper), data mentah sangat rentan terkontaminasi oleh duplikasi kiriman bot promosi, komentar satu kata yang tidak bermakna (seperti \"ok\", \"sip\", atau deretan tanda baca \".....\"), serta ulasan dalam bahasa asing. Oleh sebab itu, pipa pembersihan data dalam penelitian ini dirancang melalui empat tahap berurutan: (1) deduplikasi pencocokan string eksak (menghapus 2.021 entri duplikat dari 16.000 data mentah), (2) penyaringan panjang struktural minimal 10 karakter (menghapus 628 entri tidak valid), (3) identifikasi bahasa otomatis menggunakan pustaka langdetect untuk menyaring ulasan non-Indonesia (menghapus 574 entri), serta (4) normalisasi kamus slang spesifik domain.",
        "Tahap normalisasi slang memegang peranan krusial baik bagi model berbasis TF-IDF maupun model berbasis Transformer. Pada TF-IDF, penyatuan berbagai variasi ejaan tidak baku ke dalam satu bentuk kanonik baku mencegah pembengkakan dimensi kosakata yang memecah frekuensi statistik kata. Sementara pada model Transformer seperti IndoBERT, normalisasi slang mencegah algoritma Byte-Pair Encoding (BPE) atau WordPiece memecah kata kolokial yang tidak dikenal (out-of-vocabulary) menjadi serpihan karakter sub-kata yang kehilangan makna semantiknya (Sayarizki et al., 2024; Bustamin et al., 2025). Dalam penelitian ini, disusun kamus normalisasi terkurasi yang mencakup lebih dari 150 pemetaan kata tidak baku di domain e-commerce Indonesia, sebagaimana dicontohkan pada Tabel 1."
    ]
    for p_txt in bab2_c_intro:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # Tabel 1: Kamus Normalisasi Slang
    p_t1_cap = doc.add_paragraph()
    p_t1_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t1_cap.paragraph_format.space_before = Pt(8)
    p_t1_cap.paragraph_format.space_after = Pt(4)
    p_t1_cap.paragraph_format.keep_with_next = True
    r_t1_c = p_t1_cap.add_run("Tabel 1. Contoh pemetaan kamus normalisasi slang spesifik domain e-commerce")
    r_t1_c.font.name = 'Times New Roman'
    r_t1_c.font.size = Pt(11)
    r_t1_c.font.bold = True

    table1 = doc.add_table(rows=11, cols=3)
    table1.alignment = WD_TABLE_ALIGNMENT.CENTER
    table1.autofit = False
    t1_widths = [2600, 2200, 3138]
    t1_headers = ["Token Kolokial / Slang Mentah", "Bentuk Baku Ternormalisasi", "Makna / Kategori Semantik"]
    t1_rows = [
        ("gak, ga, gkk, ngga, kaga", "tidak", "Negasi standar"),
        ("bgt, bngt, bngttt, beut", "banget", "Penguat intensitas (sangat)"),
        ("ongkir, ongkrr", "ongkos kirim", "Biaya pengiriman logistik"),
        ("tp, tpi, tapi", "tetapi", "Konjungsi kontrastif"),
        ("bintang 1, bintang satu, b1", "bintang satu", "Ekspresi penilaian negatif"),
        ("seller, sller, penjual", "penjual", "Pedagang / mitra toko"),
        ("expired, exp, kadaluarsa", "kedaluwarsa", "Barang melewati batas usia"),
        ("ori, original, asli", "asli", "Klaim keaslian produk"),
        ("lemot, lelet, lola", "lambat", "Kelambatan respons aplikasi"),
        ("nyesel, nyesal", "menyesal", "Ungkapan kekecewaan emosional")
    ]
    for j, h_text in enumerate(t1_headers):
        cell = table1.cell(0, j)
        cell.width = t1_widths[j]
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{t1_widths[j]}" w:type="dxa"/>'))
        set_cell_borders(cell, True, True, True, True, sz="6")
        set_cell_margins(cell, 60, 60, 100, 100)
        p_c = cell.paragraphs[0]
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c.paragraph_format.space_before = Pt(2)
        p_c.paragraph_format.space_after = Pt(2)
        p_c.paragraph_format.line_spacing = 1.15
        r_c = p_c.add_run(h_text)
        r_c.font.name = 'Times New Roman'
        r_c.font.size = Pt(11)
        r_c.font.bold = True

    for i_r, r_data in enumerate(t1_rows):
        trPr = table1.rows[i_r + 1]._tr.get_or_add_trPr()
        if trPr.find(qn('w:cantSplit')) is None:
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        for j, val in enumerate(r_data):
            cell = table1.cell(i_r + 1, j)
            cell.width = t1_widths[j]
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{t1_widths[j]}" w:type="dxa"/>'))
            set_cell_borders(cell, True, True, True, True, sz="4")
            set_cell_margins(cell, 50, 50, 100, 100)
            p_c = cell.paragraphs[0]
            p_c.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_c.paragraph_format.space_before = Pt(2)
            p_c.paragraph_format.space_after = Pt(2)
            p_c.paragraph_format.line_spacing = 1.15
            r_c = p_c.add_run(val)
            r_c.font.name = 'Times New Roman'
            r_c.font.size = Pt(11)

    add_body_para(
        "Selain pembersihan leksikal, validitas pelabelan data acuan (ground-truth labeling) merupakan prasyarat mutlak dalam pembelajaran terawasi (supervised learning). Konvensi umum pada penelitian analisis sentimen ulasan aplikasi biasanya memetakan rating bintang 1–2 secara langsung sebagai kelas Negatif, bintang 4–5 sebagai kelas Positif, dan bintang 3 sebagai kelas Netral. Akan tetapi, Tikaningsih et al. (2026) serta Adhim dan Cahyono (2025) menyoroti bahwa ulasan bintang 3 di Google Play Store merupakan kategori yang sangat rentan terhadap kontaminasi label: banyak konsumen memberikan bintang 3 sambil menuliskan keluhan keras terkait penipuan atau kerusakan barang, sementara sebagian lainnya memberikan bintang 3 meskipun menulis pujian singkat tanpa keluhan. Oleh karena itu, mengadaptasi kerangka pelabelan hibrida dari Adhim dan Cahyono (2025), penelitian ini menerapkan disambiguasi hibrida berbasis rating-leksikon pada ulasan bintang 3: ulasan bintang 3 yang semata-mata berisi kata kunci keluhan ekstrem (seperti \"penipuan\", \"kecewa berat\", \"rusak\") direklasifikasi menjadi Negatif; ulasan bintang 3 yang murni berisi pujian antusias (\"sangat puas\", \"mantap asli\") direklasifikasi menjadi Positif; sedangkan ulasan bintang 3 yang memuat polaritas berimbang, saran fitur konstruktif (\"tolong tambahkan fitur...\"), atau evaluasi tentatif dipertahankan sebagai kelas Netral murni.",
        indent_cm=1.25, line_spacing=2.0, space_before=8, space_after=8
    )

    add_body_para(
        "Mengikuti paradigma pengendalian mutu anotasi dari Anadra et al. (2025) dan Geni et al. (2023), tingkat keandalan label ground-truth yang dihasilkan diuji secara formal menggunakan statistik Inter-Annotator Agreement (IAA) Cohen's Kappa (κ) antara dua anotator manusia independen pada 300 sampel acak terstratifikasi, sebagaimana dirumuskan pada Persamaan (1):",
        indent_cm=1.25, line_spacing=2.0, space_after=4
    )

    eq1_omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <m:r><m:t>κ=</m:t></m:r>
      <m:f>
        <m:num>
          <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>o</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>−</m:t></m:r>
          <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>e</m:t></m:r></m:sub></m:sSub>
        </m:num>
        <m:den>
          <m:r><m:t>1−</m:t></m:r>
          <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>e</m:t></m:r></m:sub></m:sSub>
        </m:den>
      </m:f>
    </m:oMath>"""
    add_skripsi_equation(eq1_omml, "(1)")

    add_body_para(
        "di mana P_o menyatakan proporsi kesepakatan aktual yang teramati di antara kedua anotator, dan P_e merepresentasikan probabilitas kesepakatan yang terjadi secara kebetulan (chance agreement). Berdasarkan pedoman interpretasi klasik yang ditetapkan oleh Landis dan Koch (1977), nilai koefisien κ > 0,80 menunjukkan tingkat kesepakatan yang hampir sempurna (Almost Perfect Agreement). Pengujian pada penelitian ini menghasilkan nilai κ = 0,8662 yang diperkuat oleh audit konsistensi heuristik sebesar 89,39% pada 500 sampel, membuktikan bahwa korpus 12.777 ulasan memiliki integritas ground-truth yang sangat tinggi.",
        indent_cm=1.25, line_spacing=2.0, space_before=4, space_after=8
    )

    # D. Representasi TF-IDF dan Algoritma Ensemble Berbasis Pohon
    add_sub_heading("D. Representasi TF-IDF dan Algoritma Ensemble Berbasis Pohon")
    bab2_d = [
        "Sebelum teks ulasan dapat diproses oleh algoritma pembelajaran mesin klasik, rangkaian kata harus ditransformasikan menjadi representasi vektor numerik. Metode ekstraksi fitur statistik yang paling luas digunakan adalah Term Frequency-Inverse Document Frequency (TF-IDF) (Imran et al., 2025; Zahra et al., 2026). TF-IDF menghitung bobot kepentingan suatu kata atau n-gram (kombinasi unigram dan bigram) secara proporsional terhadap frekuensi kemunculannya di dalam suatu dokumen ulasan (Term Frequency), namun memberikan penalti logaritmik terhadap kata-kata yang muncul terlalu umum di seluruh korpus (Inverse Document Frequency). Pada penelitian ini, ruang fitur TF-IDF dibangun menggunakan kombinasi unigram dan bigram (ngram_range=(1, 2)) yang dibatasi pada 10.000 fitur teratas (min_df=3, max_df=0,90). Meskipun efektif menangkap kata kunci eksplisit, representasi TF-IDF menghasilkan matriks yang sangat jarang (high-dimensional sparse matrix) dan kehilangan informasi urutan posisi kata.",
        "Di atas representasi fitur TF-IDF tersebut, dua algoritma ensemble berbasis pohon keputusan (tree-based ensembles) terkuat digunakan sebagai pembanding dasar (baselines), yaitu Random Forest dan Extreme Gradient Boosting (XGBoost). Random Forest merupakan algoritma ensemble berbasis paralel (bagging) yang membangun ratusan pohon keputusan secara independen (dalam penelitian ini digunakan 300 estimator pohon dengan kriteria pemisahan Gini impurity, pemilihan sub-fitur akar kuadrat max_features='sqrt', dan pembobotan kelas berimbang class_weight='balanced'). Prediksi akhir ditentukan melalui pemungutan suara mayoritas (majority voting) dari seluruh pohon, yang secara teoretis mampu menurunkan varians model tanpa memperbesar bias (Sibarani et al., 2025).",
        "Berbeda dengan pendekatan paralel pada Random Forest, Extreme Gradient Boosting (XGBoost) bekerja secara sekuensial melalui kerangka gradient boosting (Kurnia et al., 2026). Setiap pohon keputusan baru dibangun untuk meminimalkan residual kesalahan prediksi dari kumpulan pohon sebelumnya dengan memanfaatkan ekspansi deret Taylor orde kedua (gradien pertama dan turunan kedua / Hessian) dari fungsi kerugian objektif (multi:softprob). Dalam penelitian ini, XGBoost dikonfigurasi dengan 500 pohon bergradien, laju pembelajaran (learning rate) η = 0,05, kedalaman pohon maksimum 6, rasio pencuplikan baris dan kolom sebesar 0,8, serta penghentian dini (early stopping) sebesar 20 putaran validasi. Kendati XGBoost memiliki keunggulan komputasi pada data tabular dan penanganan fitur jarang, baik Random Forest maupun XGBoost tetap memperlakukan setiap fitur n-gram sebagai variabel bebas yang terpisah, sehingga kesulitan memahami konteks kalimat majemuk dan negasi jarak jauh pada ulasan e-commerce (Widyananda et al., 2025)."
    ]
    for p_txt in bab2_d:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # E. Arsitektur Transformer Kontekstual: IndoBERT dan IndoBERTweet
    add_sub_heading("E. Arsitektur Transformer Kontekstual: IndoBERT dan IndoBERTweet")
    bab2_e = [
        "Arsitektur Transformer yang diperkenalkan melalui model Bidirectional Encoder Representations from Transformers (BERT) menggantikan pemrosesan sekuensial pada jaringan saraf berulang (RNN / Bi-LSTM) dengan mekanisme perhatian mandiri multi-kepala (multi-head self-attention) (Wilie et al., 2020; Ramadhan & Kusnawi, 2026). Mekanisme self-attention menghitung skor keterkaitan kontekstual antara setiap pasang token di dalam satu ulasan secara simultan dari dua arah (kiri-ke-kanan dan kanan-ke-kiri). Dengan demikian, representasi vektor tersembunyi (hidden state) dari sebuah kata seperti \"kecewa\" pada kalimat \"tidak pernah kecewa\" secara otomatis dimodulasi oleh keberadaan kata \"tidak\" dan \"pernah\" yang mendahuluinya, menghasilkan representasi semantik yang sepenuhnya berbeda dari kata \"kecewa\" yang berdiri sendiri.",
        "Untuk mengakomodasi struktur morfologi dan kekayaan leksikal Bahasa Indonesia, Wilie et al. (2020) serta Koto et al. (2020) mengembangkan IndoBERT (indobenchmark/indobert-base-p1), sebuah model Transformer monolingual yang dilatih sebelumnya (pre-trained) menggunakan objektif Masked Language Modeling (MLM) pada korpus Indo4B yang berisi sekitar 4 miliar kata dari teks berita, Wikipedia bahasa Indonesia, dan korpus web. Arsitektur IndoBERT-base terdiri atas 12 lapisan blok encoder Transformer, 12 kepala perhatian mandiri (self-attention heads) per lapisan, dimensi vektor tersembunyi sebesar d = 768, dan total 124,5 juta parameter terlatih. Selain IndoBERT-base, Koto et al. (2021) mengembangkan IndoBERTweet (indolem/indobertweet-base-uncased) yang diperkaya dengan kosakata spesifik media sosial dari 409 juta kata wacana Twitter Indonesia untuk menangkap ekspresi kolokial dan singkatan internet.",
        "Dalam tahap adaptasi hilir (downstream fine-tuning) untuk klasifikasi sentimen ulasan e-commerce di Google Play Store, sekuens teks dipotong atau diberi bantalan (padding) hingga panjang maksimum L_seq = 256 token—yang terbukti mampu mencakup 99,4% distribusi panjang ulasan pelanggan tanpa memotong klausa penutup pada keluhan panjang. Proses optimasi dijalankan menggunakan algoritma AdamW dengan laju pembelajaran awal η = 2 × 10⁻⁵, peluruhan linier dengan rasio pemanasan (warmup ratio) 10%, ukuran batch 16 dengan aritmetika presisi campuran (FP16), peluruhan bobot (weight decay) λ = 0,01, dan probabilitas dropout p = 0,1, selaras dengan standar optimasi hyperparameter yang direkomendasikan oleh Sunan et al. (2026) serta Adhim dan Cahyono (2025) untuk korpus ulasan aplikasi berbahasa Indonesia.",
        "Terkait dinamika konvergensi epoch pelatihan, eksperimen pada penelitian ini menganggarkan maksimum 5 epoch yang dikawal oleh mekanisme penghentian dini (early stopping) dengan ambang kesabaran (patience) 2 epoch berturut-turut. Pelacakan kurva pelatihan menunjukkan bahwa IndoBERT mencapai puncak generalisasi optimal tepat pada Epoch 2 dengan nilai kerugian validasi (validation loss) minimum 0,8857, akurasi validasi 61,97%, dan Macro-F1 validasi 58,83%. Pada epoch berikutnya (Epoch 3 hingga Epoch 5), kerugian validasi mulai mengalami divergensi naik (mencapai 1,0034 pada Epoch 3, 1,2589 pada Epoch 4, dan 1,7036 pada Epoch 5). Seluruh 5 epoch yang dianggarkan tetap dieksekusi dan dicatat untuk memetakan lintasan konvergensi dan divergensi secara utuh, sementara kriteria early stopping (yang terpenuhi pada Epoch 4) mengunci dan memulihkan bobot terbaik dari Epoch 2 untuk seluruh evaluasi data uji. Eksperimen eksploratif tambahan hingga 10 epoch membuktikan terjadinya overfitting ekstrem apabila pelatihan dipaksakan berlanjut (kerugian pelatihan turun ke 0,0369 namun kerugian validasi melonjak >3,5 kali lipat menjadi 3,1533), sehingga menegaskan bahwa anggaran 2 hingga 3 epoch merupakan batas regularisasi ketat bagi encoder BERT pada teks ulasan kolokial Google Play Store."
    ]
    for p_txt in bab2_e:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # F. Fenomena Neutral Collapse, SMOTE, dan Class-Weighted Loss
    add_sub_heading("F. Fenomena Neutral Collapse, SMOTE, dan Class-Weighted Loss")
    bab2_f = [
        "Distribusi sentimen pada ulasan pelanggan e-commerce secara alami bersifat timpang (skewed / imbalanced), di mana pengguna jauh lebih terdorong untuk menulis ulasan ketika mengalami kekecewaan ekstrem (Negatif: 47,15% pada korpus penelitian ini) atau kepuasan tinggi (Positif: 31,90%), dibandingkan ketika memberikan evaluasi moderat atau saran fitur (Netral: 20,95%) (Aisy & Karyono, 2025; Saputra et al., 2025). Ketika model pembelajaran mesin dilatih menggunakan fungsi objektif standar yang memperlakukan setiap sampel secara setara tanpa memperhatikan kelangkaan kelas, pembaruan parameter model akan didominasi oleh gradien dari kelas mayoritas. Akibatnya, batas keputusan bergeser menjauhi kelas minoritas dan memicu fenomena Neutral Collapse, yakni kondisi di mana model hampir sepenuhnya gagal mengenali sampel kelas netral (recall dan F1-score kelas netral runtuh di bawah 10%–20%) karena menyerapnya ke dalam prediksi positif atau negatif (Singgalen, 2025; Tikaningsih et al., 2026).",
        "Pendekatan tingkat data (data-level approach) yang umum digunakan di berbagai penelitian untuk mengatasi ketimpangan kelas adalah Synthetic Minority Over-sampling Technique (SMOTE) (Imran et al., 2025; Kristiyanti et al., 2024; Safitri et al., 2026; Saputra et al., 2025). Algoritma SMOTE menyeimbangkan distribusi kelas dengan cara mencari k tetangga terdekat (k-nearest neighbors, umumnya k = 5) dari setiap sampel kelas minoritas di dalam ruang fitur, lalu membangkitkan vektor sampel sintetis baru di sepanjang garis interpolasi linier antar-tetangga tersebut. Meskipun efektif pada fitur numerik berdimensi rendah atau ketika dipadukan dengan ekstraksi fitur neural (Safitri et al., 2026; Saputra et al., 2025), penerapan SMOTE secara langsung pada ruang fitur n-gram TF-IDF berdimensi 10.000 yang sangat jarang (sparse) memiliki kelemahan struktural: interpolasi linier antar dua vektor teks yang jarang menghasilkan vektor kombinasi kata semu yang secara geometris menerobos masuk ke dalam wilayah distribusi kelas mayoritas, sehingga mengaburkan batas pemisah pohon keputusan dan menurunkan akurasi keseluruhan (Tikaningsih et al., 2026).",
        "Sebagai solusi tingkat algoritma (algorithm-level approach) yang bebas dari derau interpolasi vektor sintetis, penelitian ini menerapkan fungsi kerugian Class-Weighted Cross-Entropy Loss (L_CWCE) pada proses fine-tuning IndoBERT dan IndoBERTweet (Tikaningsih et al., 2026), yang dirumuskan secara matematis pada Persamaan (2):"
    ]
    for p_txt in bab2_f:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    eq2_omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <m:sSub><m:e><m:r><m:t>L</m:t></m:r></m:e><m:sub><m:r><m:t>CWCE</m:t></m:r></m:sub></m:sSub>
      <m:r><m:t>=−</m:t></m:r>
      <m:nary>
        <m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>
        <m:sub><m:r><m:t>i=1</m:t></m:r></m:sub>
        <m:sup><m:r><m:t>C</m:t></m:r></m:sup>
        <m:e>
          <m:sSub><m:e><m:r><m:t>w</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>⋅</m:t></m:r>
          <m:sSub><m:e><m:r><m:t>y</m:t></m:r></m:e><m:sub><m:r><m:t>i</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>log</m:t></m:r>
          <m:d>
            <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
            <m:e>
              <m:sSub>
                <m:e>
                  <m:acc>
                    <m:accPr><m:chr m:val="̂"/></m:accPr>
                    <m:e><m:r><m:t>y</m:t></m:r></m:e>
                  </m:acc>
                </m:e>
                <m:sub><m:r><m:t>i</m:t></m:r></m:sub>
              </m:sSub>
            </m:e>
          </m:d>
        </m:e>
      </m:nary>
    </m:oMath>"""
    add_skripsi_equation(eq2_omml, "(2)")

    add_body_para(
        "di mana C = 3 menyatakan jumlah total kelas sentimen, y_i ∈ {0, 1} adalah indikator biner label ground-truth untuk kelas ke-i, ŷ_i ∈ [0, 1] merepresentasikan probabilitas prediksi model yang dihasilkan oleh lapisan fungsi aktivasi Softmax untuk kelas ke-i, dan w_i = N / (C · N_i) merupakan bobot frekuensi kelas terbalik (inverse class frequency weight) untuk kelas ke-i berdasarkan total sampel pelatihan N dan jumlah sampel kelas N_i. Melalui pembobotan w_i ini, setiap kesalahan klasifikasi yang dilakukan model terhadap sampel kelas minoritas Netral akan dikenakan penalti gradien yang lebih besar secara proporsional terhadap tingkat kelangkaannya, sehingga memaksa jaringan Transformer untuk mempelajari representasi fitur kelas netral secara tajam tanpa mengorbankan presisi pada kelas mayoritas.",
        indent_cm=1.25, line_spacing=2.0, space_before=4, space_after=8
    )

    # G. Metrik Evaluasi Kinerja dan Uji Signifikansi Statistik McNemar
    add_sub_heading("G. Metrik Evaluasi Kinerja dan Uji Signifikansi Statistik McNemar")
    bab2_g1 = [
        "Pada permasalahan klasifikasi multi-kelas dengan distribusi data yang timpang, penggunaan metrik Akurasi Keseluruhan (Overall Accuracy) secara tunggal tidak memadai karena nilainya dapat didominasi oleh keberhasilan prediksi pada kelas mayoritas semata. Oleh karena itu, kinerja setiap arsitektur model dievaluasi menggunakan kombinasi metrik Precision (P_c, rasio ketepatan prediksi positif pada kelas c), Recall (R_c, rasio sensitivitas deteksi sampel aktual pada kelas c), serta rata-rata harmonik F1-Score per kelas. Untuk memberikan bobot kepentingan analitis yang setara kepada ketiga kelas sentimen (termasuk kelas minoritas Netral), digunakan metrik utama Macro-Averaged F1-Score (F1,Macro) sebagaimana didefinisikan pada Persamaan (3):"
    ]
    for p_txt in bab2_g1:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=6)

    eq3_omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <m:sSub><m:e><m:r><m:t>F</m:t></m:r></m:e><m:sub><m:r><m:t>1,Macro</m:t></m:r></m:sub></m:sSub>
      <m:r><m:t>=</m:t></m:r>
      <m:f>
        <m:num><m:r><m:t>1</m:t></m:r></m:num>
        <m:den><m:r><m:t>C</m:t></m:r></m:den>
      </m:f>
      <m:nary>
        <m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr>
        <m:sub><m:r><m:t>c=1</m:t></m:r></m:sub>
        <m:sup><m:r><m:t>C</m:t></m:r></m:sup>
        <m:e>
          <m:f>
            <m:num>
              <m:r><m:t>2⋅</m:t></m:r>
              <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
              <m:r><m:t>⋅</m:t></m:r>
              <m:sSub><m:e><m:r><m:t>R</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
            </m:num>
            <m:den>
              <m:sSub><m:e><m:r><m:t>P</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
              <m:r><m:t>+</m:t></m:r>
              <m:sSub><m:e><m:r><m:t>R</m:t></m:r></m:e><m:sub><m:r><m:t>c</m:t></m:r></m:sub></m:sSub>
            </m:den>
          </m:f>
        </m:e>
      </m:nary>
    </m:oMath>"""
    add_skripsi_equation(eq3_omml, "(3)")

    add_body_para(
        "Di samping Macro-F1 dan Weighted-F1, kualitas kalibrasi probabilitas model diukur menggunakan Area Under the Receiver Operating Characteristic Curve (ROC-AUC) dengan skema One-vs-Rest (OvR) makro. Nilai ROC-AUC yang tinggi memastikan bahwa skor probabilitas keluaran model dapat digunakan sebagai ambang batas (threshold) yang andal untuk memicu peringatan otomatis dalam sistem produksi. Selanjutnya, untuk membuktikan secara ilmiah bahwa selisih performa antara model Transformer terbaik (IndoBERT) dan model berbasis pohon terbaik (XGBoost) bukanlah kebetulan stokastik semata, diterapkan uji signifikansi statistik non-parametrik McNemar dengan koreksi kontinuitas (Kurnia et al., 2026) sebagaimana dirumuskan pada Persamaan (4):",
        indent_cm=1.25, line_spacing=2.0, space_before=4, space_after=6
    )

    eq4_omml = """<m:oMath xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math">
      <m:sSup><m:e><m:r><m:t>χ</m:t></m:r></m:e><m:sup><m:r><m:t>2</m:t></m:r></m:sup></m:sSup>
      <m:r><m:t>=</m:t></m:r>
      <m:f>
        <m:num>
          <m:sSup>
            <m:e>
              <m:d>
                <m:dPr><m:begChr m:val="("/><m:endChr m:val=")"/></m:dPr>
                <m:e>
                  <m:d>
                    <m:dPr><m:begChr m:val="|"/><m:endChr m:val="|"/></m:dPr>
                    <m:e>
                      <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>10</m:t></m:r></m:sub></m:sSub>
                      <m:r><m:t>−</m:t></m:r>
                      <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>01</m:t></m:r></m:sub></m:sSub>
                    </m:e>
                  </m:d>
                  <m:r><m:t>−1</m:t></m:r>
                </m:e>
              </m:d>
            </m:e>
            <m:sup><m:r><m:t>2</m:t></m:r></m:sup>
          </m:sSup>
        </m:num>
        <m:den>
          <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>10</m:t></m:r></m:sub></m:sSub>
          <m:r><m:t>+</m:t></m:r>
          <m:sSub><m:e><m:r><m:t>n</m:t></m:r></m:e><m:sub><m:r><m:t>01</m:t></m:r></m:sub></m:sSub>
        </m:den>
      </m:f>
    </m:oMath>"""
    add_skripsi_equation(eq4_omml, "(4)")

    add_body_para(
        "di mana n₁₀ menyatakan jumlah sampel uji yang berhasil diklasifikasikan dengan benar oleh IndoBERT namun salah diklasifikasikan oleh XGBoost, dan n₀₁ menyatakan jumlah sampel uji yang diklasifikasikan dengan benar oleh XGBoost namun salah oleh IndoBERT. Statistik uji χ² mengikuti distribusi chi-square dengan 1 derajat kebebasan (df = 1) pada taraf signifikansi α = 0,05.",
        indent_cm=1.25, line_spacing=2.0, space_before=4, space_after=8
    )

    # H. Kajian Penelitian Terdahulu (Literature Review)
    add_sub_heading("H. Kajian Penelitian Terdahulu (Literature Review)")
    bab2_h = [
        "Kajian terhadap penelitian terdahulu yang relevan dan mutakhir sangat diperlukan guna memetakan posisi penelitian, membuktikan kebaruan (novelty), serta menghindari duplikasi riset. Dalam rentang waktu tiga tahun terakhir (2023–2026), berbagai peneliti di Indonesia telah menerapkan algoritma pembelajaran mesin dan deep learning untuk analisis sentimen berbahasa Indonesia pada berbagai platform digital.",
        "Penelitian pertama dilakukan oleh Aisy dan Karyono (2025) yang menganalisis sentimen ulasan pengguna pada tiga aplikasi e-commerce besar (Lazada, Shopee, dan Tokopedia) di Google Play Store menggunakan algoritma IndoBERT. Penelitian tersebut berhasil mendemonstrasikan bahwa IndoBERT mampu mengklasifikasikan ulasan aplikasi dengan akurasi tinggi (mencapai lebih dari 88% pada data biner). Namun demikian, penelitian Aisy dan Karyono hanya berfokus pada evaluasi ulasan aplikasi tanpa mengkaji fenomena keruntuhan kelas netral (Neutral Collapse) dan tidak menyertakan platform Bukalapak sebagai pembanding multi-vendor.",
        "Penelitian kedua dilakukan oleh Anadra, Wijayanto, dan Sadik (2025) yang mengevaluasi perbandingan kinerja antara model Bi-LSTM dan IndoBERT pada ulasan pelanggan Tokopedia dengan menganalisis pengaruh variasi prapemrosesan teks dan teknik pelabelan. Temuan Anadra et al. membuktikan bahwa model IndoBERT secara konsisten mengungguli Bi-LSTM dalam menangkap struktur semantik teks Indonesia. Akan tetapi, penelitian mereka belum menerapkan fungsi kerugian berbobot kelas (class-weighted loss) untuk menanggulangi ketimpangan distribusi ulasan pada skenario multi-kelas.",
        "Penelitian ketiga oleh Ramadhan dan Kusnawi (2026) membandingkan model IndoBERT dan Bi-LSTM untuk analisis sentimen pengguna aplikasi Shopee di Indonesia. Hasil pengujian mereka menunjukkan bahwa IndoBERT meraih keunggulan akurasi yang signifikan di atas Bi-LSTM berkat representasi kontekstual dua arah. Meskipun demikian, penelitian tersebut hanya meneliti satu platform tunggal (Shopee) dan tidak menguji ketahanan model terhadap gaya bahasa negasi ganda (litotes) serta sarkasme promosional.",
        "Penelitian keempat oleh Widyananda, Maskur, dan Fauzi (2025) melakukan benchmarking komprehensif antara model pembelajaran mesin klasik (SVM, Naive Bayes, Decision Tree) dan arsitektur Transformer pada ulasan e-commerce Indonesia. Hasil eksperimen mereka mengonfirmasi lonjakan skor Macro-F1 yang substansial pada model Transformer. Kendati demikian, penelitian Widyananda et al. tidak melakukan eksplorasi teknik penanganan ketimpangan kelas seperti SMOTE versus loss re-weighting, serta tidak menyediakan pengujian hipotesis signifikansi statistik inferensial seperti uji McNemar.",
        "Penelitian kelima oleh Tikaningsih, Tahyudin, dan Berlilana (2026) secara spesifik meneliti permasalahan extreme class imbalance pada ulasan Tokopedia dengan mengusulkan kerangka kerja dua tahap (two-stage framework) berbasis IndoBERT. Pendekatan dua tahap tersebut memisahkan klasifikasi polaritas ekstrem dan kelas netral secara terpisah. Meskipun efektif meningkatkan deteksi kelas minoritas, arsitektur dua tahap menimbulkan kelemahan operasional berupa pelipatgandaan waktu inferensi (latency) dan beban komputasi. Di sinilah letak kebaruan penelitian ini, yang membuktikan bahwa kerangka kerja satu tahap (single-stage) dengan Class-Weighted Cross-Entropy Loss mampu mencapai pemulihan kelas netral yang setara atau lebih baik secara jauh lebih efisien.",
        "Penelitian keenam oleh Aras et al. (2024) mengevaluasi performa fine-tuning IndoBERT pada ulasan produk marketplace Shopee dengan capaian akurasi sebesar 94%. Namun, penelitian Aras et al. menggunakan dataset produk yang relatif bersih dan tidak menghadapi derau wacana kolokial ekstrem sebagaimana ulasan etalase aplikasi di Google Play Store."
    ]
    for p_txt in bab2_h:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # I. Tabel Perbandingan Penelitian Terdahulu
    add_sub_heading("I. Tabel Perbandingan Penelitian Terdahulu")
    add_body_para(
        "Guna memperjelas peta komparasi metodologis, dataset, hasil, serta letak pembeda (novelty) antara penelitian ini dengan penelitian-penelitian terdahulu yang telah diterbitkan pada jurnal ilmiah bereputasi dalam tiga tahun terakhir, disusun rangkuman perbandingan pada Tabel 2.",
        indent_cm=1.25, line_spacing=2.0, space_after=6
    )

    p_t2_cap = doc.add_paragraph()
    p_t2_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_t2_cap.paragraph_format.space_before = Pt(8)
    p_t2_cap.paragraph_format.space_after = Pt(4)
    p_t2_cap.paragraph_format.keep_with_next = True
    r_t2_c = p_t2_cap.add_run("Tabel 2. Perbandingan penelitian terdahulu yang relevan dengan penelitian yang dilakukan")
    r_t2_c.font.name = 'Times New Roman'
    r_t2_c.font.size = Pt(11)
    r_t2_c.font.bold = True

    table2 = doc.add_table(rows=8, cols=5)
    table2.alignment = WD_TABLE_ALIGNMENT.CENTER
    table2.autofit = False
    # Total width = 1400 + 1700 + 1500 + 1600 + 1738 = 7938 dxa (14.0 cm)
    t2_widths = [1400, 1700, 1500, 1600, 1738]
    t2_headers = ["Peneliti & Tahun", "Judul Penelitian", "Metode yang Digunakan", "Hasil Penelitian", "Perbedaan & Kebaruan Penelitian Ini"]

    for j, h_text in enumerate(t2_headers):
        cell = table2.cell(0, j)
        cell.width = t2_widths[j]
        tcPr = cell._tc.get_or_add_tcPr()
        tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{t2_widths[j]}" w:type="dxa"/>'))
        set_cell_borders(cell, True, True, True, True, sz="6")
        set_cell_margins(cell, 60, 60, 80, 80)
        p_c = cell.paragraphs[0]
        p_c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_c.paragraph_format.space_before = Pt(2)
        p_c.paragraph_format.space_after = Pt(2)
        p_c.paragraph_format.line_spacing = 1.05
        r_c = p_c.add_run(h_text)
        r_c.font.name = 'Times New Roman'
        r_c.font.size = Pt(9.5)
        r_c.font.bold = True

    t2_rows = [
        (
            "Aisy & Karyono\n(2025)",
            "Analisis sentimen ulasan Google Play Store aplikasi Lazada, Shopee, dan Tokopedia dengan IndoBERT",
            "IndoBERT fine-tuning pada ulasan Play Store (3 platform e-commerce).",
            "Akurasi klasifikasi mencapai >88% pada sentimen biner; model unggul atas model dasar.",
            "Penelitian ini mencakup 4 marketplace (+Bukalapak), 3 kelas polaritas, disambiguasi rating 3, dan penyelesaian Neutral Collapse."
        ),
        (
            "Anadra et al.\n(2025)",
            "Sentiment analysis of Tokopedia customer reviews using BiLSTM and IndoBERT with preprocessing analysis",
            "Bi-LSTM vs IndoBERT; analisis variasi prapemrosesan dan metode pelabelan.",
            "IndoBERT mengungguli Bi-LSTM; prapemrosesan domain-spesifik berpengaruh signifikan.",
            "Penelitian ini menerapkan kamus >150 slang, konteks 256 token, class-weighted loss, studi ablasi 4 tahap, dan uji McNemar."
        ),
        (
            "Ramadhan & Kusnawi\n(2026)",
            "Performance comparison of IndoBERT and Bi-LSTM models for sentiment analysis of Shopee app users",
            "Komparasi IndoBERT vs Bi-LSTM pada ulasan aplikasi Shopee di Google Play Store.",
            "IndoBERT meraih akurasi superior; perhatian dua arah menangkap struktur ulasan dengan baik.",
            "Penelitian ini mengkaji korpus multi-vendor berimbang (4 vendor), membandingkan RF/XGBoost/SMOTE, dan menuntaskan Neutral Collapse."
        ),
        (
            "Widyananda et al.\n(2025)",
            "Machine learning and transformer-based model for sentiment analysis of Indonesian e-commerce reviews",
            "Komparasi SVM, Naive Bayes, Decision Tree, dan Transformer (IndoBERT).",
            "IndoBERT menghasilkan peningkatan Macro-F1 yang signifikan dibanding pengklasifikasi klasik.",
            "Penelitian ini mengevaluasi kegagalan SMOTE pada TF-IDF, kalibrasi ROC-AUC probabilistik, serta uji signifikansi inferensial McNemar."
        ),
        (
            "Tikaningsih et al.\n(2026)",
            "Two-stage framework using IndoBERT for sentiment analysis of Tokopedia reviews under extreme class imbalance",
            "Kerangka kerja dua tahap (Two-Stage) memisahkan ulasan ekstrem dan netral.",
            "Mereduksi bias mayoritas; F1 netral meningkat namun waktu komputasi inferensi menjadi ganda.",
            "Penelitian ini menawarkan solusi satu tahap (single-stage) berbasis Class-Weighted Cross-Entropy Loss yang efisien dan cepat."
        ),
        (
            "Aras et al.\n(2024)",
            "Sentiment analysis on Shopee product reviews using IndoBERT",
            "Fine-tuning IndoBERT pada ulasan produk e-commerce Shopee.",
            "Akurasi klasifikasi mencapai 94% pada ulasan produk spesifik.",
            "Penelitian ini berfokus pada ulasan etalase aplikasi Google Play Store dengan tantangan litotes, sarkasme, dan ambiguitas bintang 3."
        ),
        (
            "Penelitian Ini\n(Farrel, 2026)",
            "Analisis Sentimen Berbasis Konteks pada Ulasan E-Commerce Indonesia di Google Play Store",
            "IndoBERT & IndoBERTweet (L=256, CWCE) vs Random Forest & XGBoost (+SMOTE) 1 tahap.",
            "Akurasi 65,26%, Macro-F1 61,76%, F1 Netral pulih 40,73% (+22,34 pp), ROC-AUC 0,8055, McNemar χ²=78,64.",
            "Kerangka komprehensif: 12.777 ulasan bersih, 4 platform Play Store, normalisasi >150 slang, validasi Kappa κ=0,8662, dan mitigasi SMOTE."
        )
    ]

    for i_r, r_data in enumerate(t2_rows):
        trPr = table2.rows[i_r + 1]._tr.get_or_add_trPr()
        if trPr.find(qn('w:cantSplit')) is None:
            trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        is_current = (i_r == len(t2_rows) - 1)
        for j, val in enumerate(r_data):
            cell = table2.cell(i_r + 1, j)
            cell.width = t2_widths[j]
            tcPr = cell._tc.get_or_add_tcPr()
            tcPr.append(parse_xml(f'<w:tcW {nsdecls("w")} w:w="{t2_widths[j]}" w:type="dxa"/>'))
            set_cell_borders(cell, True, True, True, True, sz="4")
            set_cell_margins(cell, 50, 50, 80, 80)
            p_c = cell.paragraphs[0]
            p_c.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p_c.paragraph_format.space_before = Pt(2)
            p_c.paragraph_format.space_after = Pt(2)
            p_c.paragraph_format.line_spacing = 1.05
            r_c = p_c.add_run(val)
            r_c.font.name = 'Times New Roman'
            r_c.font.size = Pt(9)
            r_c.font.bold = is_current

    # J. Kerangka Pemikiran Penelitian
    add_sub_heading("J. Kerangka Pemikiran Penelitian")
    bab2_j = [
        "Kerangka pemikiran penelitian ini dibangun secara deduktif dan sistematis melalui pendekatan kuantitatif eksperimental untuk memecahkan permasalahan klasifikasi sentimen pada ulasan e-commerce Indonesia di Google Play Store. Alur penalaran ilmiah bergerak dari identifikasi fenomena masalah di dunia nyata menuju formulasi pendekatan metodologis, pelaksanaan eksperimen komparatif, pengujian hipotesis statistik, hingga perumusan luaran manajerial berupa Sistem Pendukung Keputusan (Decision Support System).",
        "Tahap pertama diawali oleh Fenomena dan Permasalahan Operasional, di mana 16.000 data mentah ulasan pengguna di Google Play Store dari empat e-commerce terbesar di Indonesia (Tokopedia, Shopee, Lazada, Bukalapak) menunjukkan kekayaan informasi yang terkontaminasi oleh derau bahasa gaul (slang >150 kata), struktur negasi ganda (litotes), konjungsi kontrastif, serta ketimpangan kelas akut (Negatif 47,15%, Positif 31,90%, Netral 20,95%) yang memicu patologi Neutral Collapse.",
        "Tahap kedua memetakan Kesenjangan (Research Gap) antara Kondisi Sistem Saat Ini versus Kebaruan (Novelty) Pendekatan Usulan. Model konvensional berbasis TF-IDF dan algoritma ensemble pohon (Random Forest dan XGBoost) terbukti buta terhadap konteks sintaksis, sedangkan penerapan oversampling sintetis SMOTE pada ruang fitur jarang justru menurunkan akurasi keseluruhan sebesar 3,28 poin persentase akibat pencemaran batas keputusan. Sebagai solusi, diajukan kerangka terpadu satu tahap berbasis kamus slang e-commerce, disambiguasi rating-leksikon bintang 3, perluasan konteks token (L_seq = 256), serta regularisasi Class-Weighted Cross-Entropy Loss pada model Transformer pra-latih (IndoBERT dan IndoBERTweet).",
        "Tahap ketiga menjalankan Proses Penelitian Kuantitatif Eksperimental yang terstandarisasi, meliputi pembersihan data deterministik (menghasilkan 12.777 ulasan bersih), validasi ground-truth oleh dua annotator independen (Cohen's Kappa κ = 0,8662), partisi dataset terstratifikasi (80:10:10, seed = 42), pelatihan komparatif enam konfigurasi model, studi ablasi modular empat tahap, dan evaluasi performa multidimensi.",
        "Tahap keempat melaksanakan Pengujian Hipotesis Kuantitatif secara statistik inferensial menggunakan uji McNemar dengan koreksi kontinuitas, guna membuktikan keunggulan signifikan IndoBERT atas baseline pohon serta keberhasilan resolusi Neutral Collapse.",
        "Tahap kelima bermuara pada Hasil Akhir dan Integrasi Sistem Pendukung Keputusan (DSS), yang memungkinkan deteksi dini cacat layanan operasional otomatis yang kebal litotes serta pemulihan ulasan saran fitur pengguna ke tim rekayasa produk. Seluruh alur kerangka pemikiran penelitian divisualisasikan secara komprehensif pada Gambar 2.1."
    ]
    for p_txt in bab2_j:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=8)

    # Insert Gambar 2.1 Kerangka Pemikiran
    diagram_path = "paper_assets/diagram_kerangka_pemikiran.png"
    add_figure(diagram_path, "Gambar 2.1. Diagram Kerangka Pemikiran Penelitian Analisis Sentimen Berbasis Konteks pada Ulasan E-Commerce Google Play Store", width_cm=14.0)

    # K. Hipotesis Penelitian
    add_sub_heading("K. Hipotesis Penelitian")
    bab2_k_intro = [
        "Sesuai dengan karakteristik penelitian ini yang menggunakan Metode Penelitian Kuantitatif Eksperimental (Experimental Quantitative Research), hipotesis disusun sebagai dugaan sementara yang berlandaskan teori dan kajian empiris terdahulu, yang akan diuji dan dibuktikan secara kuantitatif melalui data eksperimen.",
        "Dalam penelitian ini, dirumuskan dua hipotesis terarah (directional hypotheses) yang valid, spesifik, dan teruji sebagai berikut:"
    ]
    for p_txt in bab2_k_intro:
        add_body_para(p_txt, indent_cm=1.25, line_spacing=2.0, space_after=6)

    hipotesis_items = [
        "Hipotesis 1 (H1 — Keunggulan Representasi Kontekstual):\n"
        "Arsitektur Transformer kontekstual dua arah (IndoBERT) menghasilkan kinerja klasifikasi sentimen—yang diukur melalui Akurasi Keseluruhan, Macro-Averaged F1-Score, dan Multi-Class ROC-AUC—yang secara signifikan lebih tinggi dibandingkan algoritma ensemble berbasis pohon keputusan (Random Forest dan XGBoost dengan representasi n-gram TF-IDF) pada ulasan e-commerce Indonesia di Google Play Store.\n"
        "[Status Pembuktian Empiris: DITERIMA / TERBUKTI — IndoBERT meraih akurasi 65,26%, Macro-F1 61,76% (+8,71 poin persentase di atas XGBoost), Weighted-F1 65,17%, dan ROC-AUC 0,8055, dengan peningkatan inkremental Macro-F1 sebesar +3,79 poin persentase melalui studi ablasi modular empat tahap].",

        "Hipotesis 2 (H2 — Resolusi Fenomena Neutral Collapse via Class-Weighted Loss):\n"
        "Penerapan fungsi kerugian Class-Weighted Cross-Entropy Loss (CWCE) pada fine-tuning IndoBERT dan IndoBERTweet secara signifikan mampu memecahkan patologi fenomena Neutral Collapse (memulihkan F1-score kelas Netral melampaui 40%) dan mengungguli teknik augmentasi oversampling sintetis SMOTE pada ruang fitur TF-IDF.\n"
        "[Status Pembuktian Empiris: DITERIMA / TERBUKTI — Saat Random Forest (F1 netral 7,31%) dan XGBoost (F1 netral 18,39%) mengalami Neutral Collapse parah, IndoBERT memulihkan F1 kelas netral menjadi 40,73% (+22,34 poin persentase di atas XGBoost) dan IndoBERTweet mencapai 42,23%. Uji statistik inferensial McNemar membuktikan keunggulan IndoBERT pada kelas netral sangat signifikan (χ² = 78,64; p < 0,0001), sedangkan SMOTE terbukti menurunkan akurasi XGBoost sebesar 3,28 poin persentase akibat derau batas keputusan]."
    ]
    for idx_hp, item_hp in enumerate(hipotesis_items, 1):
        add_numbered_item(f"{idx_hp}.", item_hp, left_indent_cm=0.75, line_spacing=2.0, space_after=8)

    # =========================================================================
    # DAFTAR PUSTAKA (APA 7th Edition - 32 Verified Authentic References)
    # =========================================================================
    add_centered_line("DAFTAR PUSTAKA", bold=True, size=12, space_before=0, space_after=18, line_spacing=1.5, page_break_before=True)

    references_list = [
        "Adhim, N. F., & Cahyono, N. (2025). Optimization of IndoBERT for sentiment analysis of FOMO on social media through fine-tuning and hybrid labeling. Journal of Applied Informatics and Computing (JAIC), 9(6), 3786–3797. https://doi.org/10.30871/jaic.v9i6.11686",
        "Aisy, A. R., & Karyono, G. (2025). Analisis sentimen terhadap ulasan Google Play Store aplikasi Lazada, Shopee, dan Tokopedia menggunakan algoritma IndoBERT. Building of Informatics, Technology and Science (BITS), 7(3), 2127–2135. https://doi.org/10.47065/bits.v7i3.8745",
        "Aji, B. P., & Aditya, C. S. K. (2025). Klasifikasi sentimen ulasan produk pada platform e-commerce di Indonesia dengan menggunakan model pre-trained IndoBERT. Building of Informatics, Technology and Science (BITS), 6(4), 2491–2500. https://doi.org/10.47065/bits.v6i4.6968",
        "Alabdulkarim, N. A., Haq, M. A., & Gyani, J. (2024). Exploring sentiment analysis on social media texts. Engineering, Technology & Applied Science Research, 14(3), 14442–14450. https://doi.org/10.48084/etasr.7238",
        "Anadra, R., Wijayanto, H., & Sadik, K. (2025). Sentiment analysis of Tokopedia customer reviews using BiLSTM and IndoBERT with comparative analysis of preprocessing and labeling methods. International Journal of Advances in Data and Information Systems (IJADIS), 6(3), 773–788. https://doi.org/10.59395/ijadis.v6i3.1458",
        "Aras, S., Yusuf, M., Ruimassa, R. Y., Wambrauw, E. A. B., & Pala’langan, E. B. (2024). Sentiment analysis on Shopee product reviews using IndoBERT. Journal of Information Systems and Informatics (Journal-ISI), 6(3), 1145–1156. https://doi.org/10.51519/journalisi.v6i3.814",
        "Bustamin, A., Prayogi, A. A., Siswanto, D., Rafrin, M., & Nurdin, A. (2025). Text normalization for Indonesian slang words in sentiment analysis development. ICIC Express Letters, Part B: Applications, 16(2), 121–129. https://doi.org/10.24507/icicelb.16.02.121",
        "Geni, L., Yulianti, E., & Sensuse, D. I. (2023). Sentiment analysis of tweets before the 2024 elections in Indonesia using BERT language models. Jurnal Ilmiah Teknik Elektro Komputer dan Informatika (JITEKI), 9(3), 746–757. https://doi.org/10.26555/jiteki.v9i3.26490",
        "Hashmi, E., & Yayilgan, S. Y. (2025). A robust hybrid approach with product context-aware learning and explainable AI for sentiment analysis in Amazon user reviews. Electronic Commerce Research, 25, 5139–5171. https://doi.org/10.1007/s10660-024-09896-5",
        "Imran, A. Y., Sanjaya, M. R., Putra, B. W., & Cahyadi, G. E. H. (2025). Optimization of sentiment analysis on Tokopedia user reviews using GridSearchCV and SMOTE with machine learning algorithms. Jurnal Inovtek Polbeng - Seri Informatika, 10(3), 1634–1644. https://doi.org/10.35314/5ax8km80",
        "Koto, F., Rahimi, A., Lau, J. H., & Baldwin, T. (2020). IndoLEM and IndoBERT: A benchmark dataset and pre-trained language model for Indonesian NLP. In Proceedings of the 28th International Conference on Computational Linguistics (COLING 2020) (pp. 757–770). International Committee on Computational Linguistics. https://doi.org/10.18653/v1/2020.coling-main.66",
        "Koto, F., Lau, J. H., & Baldwin, T. (2021). IndoBERTweet: A pretrained language model for Indonesian Twitter with effective domain-specific vocabulary initialization. In Proceedings of the 2021 Conference on Empirical Methods in Natural Language Processing (EMNLP 2021) (pp. 10660–10668). Association for Computational Linguistics. https://doi.org/10.18653/v1/2021.emnlp-main.833",
        "Kristiyanti, D. A., Sanjaya, S. A., Tjokro, V. C., & Suhali, J. (2024). Dealing imbalance dataset problem in sentiment analysis of recession in Indonesia. IAES International Journal of Artificial Intelligence (IJ-AI), 13(2), 2060–2072. https://doi.org/10.11591/ijai.v13.i2.pp2060-2072",
        "Kurnia, S. T., Bakri, M. F., Surianto, D. F., Budiarti, N. A. E., & Syahrul, S. (2026). Implementation of IndoBERT and XGBoost hybrid architecture for sentiment analysis on government budget issues. Jurnal Teknik Informatika (JUTIF), 7(5), 4679–4698. https://doi.org/10.52436/1.jutif.2026.7.5.5604",
        "Landis, J. R., & Koch, G. G. (1977). The measurement of observer agreement for categorical data. Biometrics, 33(1), 159–174. https://doi.org/10.2307/2529310",
        "Marutho, D., & Utomo, V. G. (2025). Benchmarking IndoBERT and transformer models for sentiment classification on Indonesian e-government service reviews. Jurnal Transformatika, 23(1), 86–95. https://doi.org/10.26623/transformatika.v23i1.12095",
        "Pradhisa, K. C., & Fajriyah, R. (2024). Analisis sentimen ulasan pengguna e-commerce di Google Play Store menggunakan metode IndoBERT. Building of Informatics, Technology and Science (BITS), 6(1), 92–104. https://doi.org/10.47065/bits.v6i1.5247",
        "Ramadhan, T., & Kusnawi, K. (2026). Performance comparison of IndoBERT and Bi-LSTM models for sentiment analysis of Shopee app users in Indonesia. Journal of Applied Informatics and Computing (JAIC), 10(2), 2076–2085. https://doi.org/10.30871/jaic.v10i2.10996",
        "Safitri, A., Risaldi, M., Alwi, M. N. R., Surianto, D. F., Fadilah, N., & Parenreng, J. M. (2026). Improving sentiment classification of Kredit Pintar reviews using IndoBERT, SMOTE, and stacking ensemble. Jurnal Teknik Informatika (Jutif), 7(3), 2411–2424. https://doi.org/10.52436/1.jutif.2026.7.3.5342",
        "Saputra, I., Mesran, & Ginting, G. L. (2025). Sentiment analysis of Tokopedia customer reviews using IndoBERT and SMOTE for class imbalance handling. Journal of Computer System and Informatics (JoSYC), 7(1), 20–27. https://doi.org/10.47065/josyc.v7i1.8748",
        "Sayarizki, P., Hasmawati, & Nurrahmi, H. (2024). Implementation of IndoBERT for sentiment analysis of Indonesian presidential candidates. Indonesia Journal on Computing (Indo-JC), 9(2), 61–72. https://doi.org/10.34818/indojc.2024.9.2.934",
        "Sibarani, S. A. B., Purba, R., & Limbong, R. P. (2025). Implementation of IndoBERT in sarcasm detection using Random Forest towards sentiment analysis. Building of Informatics, Technology and Science (BITS), 6(4), 2120–2130. https://doi.org/10.47065/bits.v6i4.5801",
        "Simarmata, A. A. P., & Sasongko, T. B. (2025). Sentiment analysis on BRImo application reviews using IndoBERT. Journal of Applied Informatics and Computing (JAIC), 9(3), 851–862. https://doi.org/10.30871/jaic.v9i3.8162",
        "Singgalen, Y. A. (2025). Performance analysis of IndoBERT for sentiment classification in Indonesian hotel review data. Journal of Information System Research (JOSH), 6(2), 976–986. https://doi.org/10.47065/josh.v6i2.6505",
        "Sunan, M., Resiloy, U. D. A., Endriani, D., Suhaeni, C., Sartono, B., & Dito, G. A. (2026). IndoBERT optimization for sentiment analysis on DeepSeek app reviews. Indonesian Journal of Computing and Cybernetics Systems (IJCCS), 20(1), 1–10. https://doi.org/10.22146/ijccs.109156",
        "Tarwoto, Nugroho, R., Azka, N., & Graha, W. S. R. (2025). Analisis sentimen ulasan aplikasi Mobile JKN di Google PlayStore menggunakan IndoBERT. Jurnal JTIK (Jurnal Teknologi Informasi dan Komunikasi), 9(2), 495–505. https://doi.org/10.35870/jtik.v9i2.3340",
        "Tikaningsih, A., Tahyudin, I., & Berlilana. (2026). Two-stage framework using IndoBERT for sentiment analysis of Tokopedia reviews under extreme class imbalance. Sinkron: Jurnal dan Penelitian Teknik Informatika, 10(3), 1733–1744. https://doi.org/10.33395/sinkron.v10i3.16187",
        "Virgana, R. A. E. T. S., Hamdani, D., & Harahap, P. (2023). Sentiment analysis of the top 5 e-commerce platforms in Indonesia using text mining and natural language processing (NLP). Journal of Applied Informatics and Computing (JAIC), 7(2), 202–211. https://doi.org/10.30871/jaic.v7i2.6517",
        "Widyananda, W., Maskur, & Fauzi, A. (2025). Machine learning and transformer-based model for sentiment analysis of Indonesian e-commerce reviews. The Indonesian Journal of Computer Science (IJCS), 14(4), 6262–6271. https://doi.org/10.33022/ijcs.v14i4.4980",
        "Wilie, B., Vincentio, K., Winata, G. I., Cahyawijaya, S., Li, X., Lim, Z. Y., Soleman, S., Mahendra, R., Fung, P., Bahar, S., & Purwarianti, A. (2020). IndoNLU: Benchmark and resources for evaluating Indonesian natural language understanding. In Proceedings of the 1st Conference of the Asia-Pacific Chapter of the Association for Computational Linguistics and the 10th International Joint Conference on Natural Language Processing (AACL-IJCNLP 2020) (pp. 843–857). Association for Computational Linguistics. https://aclanthology.org/2020.aacl-main.85/",
        "Yulianti, E., & Nissa, N. K. (2024). ABSA of Indonesian customer reviews using IndoBERT: Single-sentence and sentence-pair classification approaches. Bulletin of Electrical Engineering and Informatics (BEEI), 13(5), 3579–3589. https://doi.org/10.11591/eei.v13i5.8032",
        "Zahra, N. Z., Farhanatussaidah, S., Afifah, N. N., Muthoharoh, L., Satria, A., & Manullang, M. C. T. (2026). Benchmarking logistic regression, SVM, naive Bayes, and IndoBERT fine-tuning for sentiment analysis on Indonesian product reviews [Preprint]. arXiv. https://doi.org/10.48550/arXiv.2605.03439"
    ]

    for ref in references_list:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4)
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = 'Times New Roman'
        r_ref.font.size = Pt(11)

    # Save DOCX and PDF
    os.makedirs("docs_indo", exist_ok=True)
    os.makedirs("docs", exist_ok=True)
    docx_out_indo = os.path.abspath("docs_indo/Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2.docx")
    docx_stage = os.path.abspath("docs_indo/_staging_skripsi_final.docx")
    pdf_stage = os.path.abspath("docs_indo/_staging_skripsi_final.pdf")
    pdf_out_indo = os.path.abspath("docs_indo/Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2.pdf")
    pdf_out_docs = os.path.abspath("docs/11_Skripsi_IndoBERT_Cover_sd_Bab2.pdf")

    doc.save(docx_stage)
    try:
        shutil.copy2(docx_stage, docx_out_indo)
        print(f"[OK] Saved DOCX to: {docx_out_indo} ({os.path.getsize(docx_out_indo):,} bytes)")
    except PermissionError:
        docx_alt = os.path.abspath("docs_indo/Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2_UTS.docx")
        shutil.copy2(docx_stage, docx_alt)
        print(f"[OK] Saved DOCX to alt filename: {docx_alt}")

    # Convert DOCX to PDF via Microsoft Word COM Automation
    ps_script = f"""
$ErrorActionPreference = 'Stop'
$word = New-Object -ComObject Word.Application
$word.Visible = $false
try {{
    $doc = $word.Documents.Open('{docx_stage}')
    $doc.SaveAs([ref] '{pdf_stage}', [ref] 17)
    $doc.Close([ref] $false)
    Write-Output "PDF_EXPORT_SUCCESS"
}} finally {{
    $word.Quit()
}}
"""
    res = subprocess.run(["powershell", "-NoProfile", "-Command", ps_script], capture_output=True, text=True)
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)

    assert os.path.exists(pdf_stage), "PDF file was not created!"
    try:
        shutil.copy2(pdf_stage, pdf_out_indo)
        print(f"[OK] Updated PDF: {pdf_out_indo} ({os.path.getsize(pdf_out_indo):,} bytes)")
    except PermissionError:
        pdf_alt = os.path.abspath("docs_indo/Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2_UTS.pdf")
        shutil.copy2(pdf_stage, pdf_alt)
        print(f"[INFO] Saved PDF to alt filename: {pdf_alt}")
    try:
        shutil.copy2(pdf_stage, pdf_out_docs)
        print(f"[OK] Updated PDF copy: {pdf_out_docs} ({os.path.getsize(pdf_out_docs):,} bytes)")
    except PermissionError:
        pass
    try:
        os.remove(docx_stage)
        os.remove(pdf_stage)
    except OSError:
        pass


if __name__ == "__main__":
    build_skripsi_indo()
