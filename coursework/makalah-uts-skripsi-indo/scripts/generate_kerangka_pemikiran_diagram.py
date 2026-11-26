# -*- coding: utf-8 -*-
"""
Generates high-resolution (300 DPI) Diagram Kerangka Pemikiran Penelitian
in Indonesian for BAB II Landasan Teori (Gambar 2.1).
"""

import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches

def create_kerangka_pemikiran():
    os.makedirs("paper_assets", exist_ok=True)
    fig, ax = plt.subplots(figsize=(10.5, 13.0), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 132)
    ax.axis("off")

    c_header = "#1B365D"
    c_prob_bg = "#FDECEC"
    c_prob_bd = "#B8332A"
    c_curr_bg = "#FFF6E5"
    c_curr_bd = "#C87A19"
    c_prop_bg = "#EBF3FA"
    c_prop_bd = "#1F5A9E"
    c_proc_bg = "#EEFAF4"
    c_proc_bd = "#1E7E52"
    c_res_bg = "#F2EEFA"
    c_res_bd = "#5B3E96"

    def draw_box(x, y, w, h, title, bullets, bg_color, bd_color, title_bg=None, fontsize_title=9.8, fontsize_body=8.8):
        rect = patches.FancyBboxPatch(
            (x, y), w, h,
            boxstyle="round,pad=0.4,rounding_size=1.2",
            linewidth=1.6, edgecolor=bd_color, facecolor=bg_color, zorder=2
        )
        ax.add_patch(rect)

        hdr_h = 3.6
        hdr_rect = patches.FancyBboxPatch(
            (x, y + h - hdr_h), w, hdr_h,
            boxstyle="round,pad=0.4,rounding_size=1.0",
            linewidth=1.2, edgecolor=bd_color, facecolor=title_bg or bd_color, zorder=3
        )
        ax.add_patch(hdr_rect)

        ax.text(
            x + w / 2, y + h - hdr_h / 2, title,
            color="white", fontsize=fontsize_title, fontweight="bold",
            ha="center", va="center", family="sans-serif", zorder=4
        )

        body_text = "\n".join(bullets)
        ax.text(
            x + 1.5, y + h - hdr_h - 1.1, body_text,
            color="#1A1A1A", fontsize=fontsize_body, fontweight="normal",
            ha="left", va="top", family="sans-serif", linespacing=1.34, zorder=4
        )

    def draw_arrow(x1, y1, x2, y2):
        ax.annotate(
            "", xy=(x2, y2), xytext=(x1, y1),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.8,head_width=0.5",
                lw=2.0, color="#2C3E50"
            ),
            zorder=5
        )

    # Top Title Banner
    banner = patches.FancyBboxPatch(
        (3, 125.8), 94, 4.6,
        boxstyle="round,pad=0.3,rounding_size=1.0",
        linewidth=1.5, edgecolor=c_header, facecolor=c_header, zorder=2
    )
    ax.add_patch(banner)
    ax.text(
        50, 128.1,
        "KERANGKA PEMIKIRAN PENELITIAN (RESEARCH FRAMEWORK)",
        color="white", fontsize=11.5, fontweight="bold", ha="center", va="center", zorder=3
    )

    # STAGE 1: FENOMENA & PERMASALAHAN (Y: 105.5 -> 123.5)
    draw_box(
        3, 105.2, 94, 18.2,
        "1. FENOMENA & PERMASALAHAN OPERASIONAL (ULASAN E-COMMERCE DI GOOGLE PLAY STORE)",
        [
            "• Fenomena Data: Ledakan ulasan pengguna di Google Play Store pada 4 aplikasi e-commerce terbesar di Indonesia (Tokopedia,",
            "  Shopee, Lazada, dan Bukalapak; 16.000 ulasan mentah lintas rating bintang 1–5 sebagai aset Consumer Feedback Intelligence).",
            "• Permasalahan Linguistik Kolokial: Dominasi bahasa gaul (slang >150 variasi), singkatan tidak baku, negasi ganda (litotes:",
            "  'tidak pernah kecewa'), konjungsi kontrastif lintas klausa ('bagus tapi pengiriman lambat'), dan sarkasme promosional.",
            "• Ambiguitas Rating Bintang 3: Ketidakselarasan rating bintang numerik dengan muatan sentimen tekstual (label contamination).",
            "• Ketimpangan Kelas Akut (Class Imbalance): Distribusi timpang (Negatif 47,15%, Positif 31,90%, Netral hanya 20,95%) yang",
            "  memicu patologi 'Neutral Collapse' (saran konstruktif & keluhan awal di kelas Netral terserap habis ke kelas mayoritas)."
        ],
        c_prob_bg, c_prob_bd
    )

    draw_arrow(50, 104.8, 50, 101.4)

    # STAGE 2: KONDISI SAAT INI VS GAP/NOVELTY (Y: 79.5 -> 101.0)
    draw_box(
        3, 79.5, 45, 21.5,
        "2A. KONDISI SISTEM SAAT INI (BASELINE)",
        [
            "• Representasi BoW / TF-IDF (10.000 fitur):",
            "  Buta terhadap urutan kata sintaksis, cakupan",
            "  negasi (litotes), dan polisemi kalimat majemuk.",
            "• Ensemble Pohon (Random Forest & XGBoost):",
            "  Mengalami Neutral Collapse parah (F1-Score kelas",
            "  Netral pada RF hanya 7,31% & XGBoost 18,39%).",
            "• Kelemahan Oversampling Sintetis (SMOTE):",
            "  Interpolasi linier pada ruang fitur TF-IDF jarang",
            "  menciptakan derau batas keputusan & menurunkan",
            "  akurasi XGBoost sebesar -3,28 poin persentase."
        ],
        c_curr_bg, c_curr_bd
    )

    draw_box(
        52, 79.5, 45, 21.5,
        "2B. RESEARCH GAP & NOVELTY (USULAN)",
        [
            "• Kesenjangan (Research Gap): Belum adanya kerangka",
            "  satu tahap (single-stage) yang mengintegrasikan",
            "  disambiguasi bintang 3 dan regularisasi fungsi",
            "  kerugian berbobot kelas pada korpus multi-vendor.",
            "• Kebaruan (Novelty):",
            "  1) Kamus >150 slang e-commerce + Disambiguasi",
            "     Hibrida Bintang 3 (terverifikasi κ = 0,8662).",
            "  2) Kapasitas konteks diperluas (L_seq = 256 token).",
            "  3) Fine-tuning IndoBERT & IndoBERTweet dengan",
            "     Class-Weighted Cross-Entropy Loss (CWCE)."
        ],
        c_prop_bg, c_prop_bd
    )

    draw_arrow(25.5, 79.1, 50, 75.3)
    draw_arrow(74.5, 79.1, 50, 75.3)

    # STAGE 3: PROSES PENELITIAN & METODOLOGI KUANTITATIF (Y: 47.0 -> 75.0)
    draw_box(
        3, 47.0, 94, 28.0,
        "3. PROSES PENELITIAN & METODOLOGI KUANTITATIF EKSPERIMENTAL",
        [
            "• Tahap 1 — Kurasi & Prapemrosesan Deterministik: Deduplikasi (-2.021), penyaringan panjang <10 karakter (-628), identifikasi",
            "  bahasa langdetect (-574), dan normalisasi >150 kata slang e-commerce → menghasilkan 12.777 ulasan bersih (retensi 79,86%).",
            "• Tahap 2 — Disambiguasi Hibrida & Uji Reliabilitas Ground-Truth: Penyaringan rating-leksikon pada ulasan bintang 3 yang",
            "  divalidasi oleh 2 anotator independen (N=300 sampel terstratifikasi; Cohen's Kappa κ = 0,8662) & audit heuristik (89,39%).",
            "• Tahap 3 — Partisi Dataset Terstratifikasi (Seed = 42): Data Pelatihan 80% (10.221 ulasan), Data Validasi 10% (1.278 ulasan),",
            "  dan Data Pengujian 10% (1.278 ulasan: 603 Negatif [47,18%], 268 Netral [20,97%], dan 407 Positif [31,85%]).",
            "• Tahap 4 — Pelatihan & Eksperimen Komparatif 6 Konfigurasi Model:",
            "  (1) RF + TF-IDF   (2) RF + TF-IDF + SMOTE   (3) XGBoost + TF-IDF   (4) XGBoost + TF-IDF + SMOTE",
            "  (5) IndoBERT-base-p1 (L_seq=256, CWCE, AdamW η=2e-5)   (6) IndoBERTweet-base-uncased (L_seq=256, CWCE).",
            "• Tahap 5 — Evaluasi Multidimensi & Pengujian Hipotesis: Pengukuran Overall Accuracy, Precision, Recall, Macro-F1, Weighted-F1,",
            "  Multi-Class ROC-AUC (OvR), Studi Ablasi Modular 4 Tahap, dan Uji Statistik Non-Parametrik McNemar (χ²)."
        ],
        c_proc_bg, c_proc_bd
    )

    draw_arrow(50, 46.6, 50, 43.2)

    # STAGE 4: PENGUJIAN HIPOTESIS KUANTITATIF (Y: 25.0 -> 43.0)
    draw_box(
        3, 25.0, 94, 18.0,
        "4. PENGUJIAN HIPOTESIS KUANTITATIF & TEMUAN EMPIRIS UTAMA",
        [
            "• Pembuktian Hipotesis 1 (H1 Diterima): Arsitektur Transformer kontekstual (IndoBERT) terbukti mengungguli algoritma ensemble",
            "  berbasis pohon (RF & XGBoost) dengan Akurasi tertinggi 65,26%, Macro-F1 61,76% (+8,71 poin persentase di atas XGBoost),",
            "  Weighted-F1 65,17%, dan kalibrasi probabilitas ROC-AUC 0,8055 (Studi Ablasi 4 tahap menyumbang +3,79 pp Macro-F1).",
            "• Pembuktian Hipotesis 2 (H2 Diterima): Penerapan Class-Weighted Cross-Entropy Loss (CWCE) pada IndoBERT dan IndoBERTweet",
            "  berhasil memecahkan fenomena Neutral Collapse secara signifikan (F1 Netral pulih dari 7,31% [RF] dan 18,39% [XGBoost] menjadi",
            "  40,73% [IndoBERT] dan 42,23% [IndoBERTweet]; Uji McNemar kelas Netral χ² = 78,64, p < 0,0001), sekaligus melampaui teknik",
            "  SMOTE yang justru menurunkan akurasi keseluruhan XGBoost sebesar 3,28 poin persentase."
        ],
        c_prop_bg, c_prop_bd, title_bg="#1B4F72"
    )

    draw_arrow(50, 24.6, 50, 21.2)

    # STAGE 5: HASIL AKHIR & INTEGRASI SISTEM PENDUKUNG KEPUTUSAN (Y: 1.5 -> 21.0)
    draw_box(
        3, 1.5, 94, 19.5,
        "5. HASIL AKHIR: INTEGRASI SISTEM PENDUKUNG KEPUTUSAN (DSS) & INTELIJENSI KONSUMEN",
        [
            "• Eskalasi Cacat Layanan Otomatis: Deteksi akurat gangguan aplikasi, pembayaran, dan logistik di Google Play Store tanpa",
            "  terjebak alarm palsu akibat litotes positif ('tidak pernah kecewa') maupun keluhan sarkasme promosional.",
            "• Pemulihan Visibilitas Umpan Balik Konstruktif (Kelas Netral): Saran penambahan fitur baru dan pertanyaan operasional dari",
            "  pengguna berhasil dipisahkan dari keluhan ekstrem dan dirutekan secara otomatis ke tim rekayasa produk (product engineering).",
            "• Rekomendasi Arsitektur Produksi: Panduan arsitektur mikroservis bertingkat (tiered microservice architecture) yang",
            "  menyeimbangkan efisiensi latensi (XGBoost) dan ketajaman pemahaman semantik kontekstual (IndoBERT) bagi instansi e-commerce."
        ],
        c_res_bg, c_res_bd
    )

    plt.tight_layout(pad=0.25)
    out_path = "paper_assets/diagram_kerangka_pemikiran.png"
    plt.savefig(out_path, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"[OK] Saved {out_path} ({os.path.getsize(out_path):,} bytes)")

if __name__ == "__main__":
    create_kerangka_pemikiran()
