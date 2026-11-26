<!--
Author: Muhammad Farrel Haidar
Branch: tugas-kuliah (College Coursework Archive)
-->

# Arsip Tugas Kuliah — Studi Kasus AI PR & KOL / Sentimen E-Commerce

> 🌿 **Branch Aktif: `tugas-kuliah`**  
> Branch ini mengisolasi seluruh tugas perkuliahan yang mengangkat tema/studi kasus yang sama agar tidak bercampur dengan kode **Produk MVP** (`git checkout produk`) maupun **Penelitian & Publikasi** (`git checkout penelitian`). Lihat [AGENTS.md](AGENTS.md) dan [STRUCTURE.md](STRUCTURE.md).

---

## 📁 Struktur Branch `tugas-kuliah`

```text
tugas-kuliah/
├── oop-java/                               # 1. Tugas Mata Kuliah Object-Oriented Programming (Java 21)
│   ├── src/
│   │   ├── Main.java                       # Driver demo simulasi Bad vs Good Campaign Engine
│   │   └── engine/
│   │       ├── BadKolCampaignEngine.java   # Anti-Pattern: God Method & Scope Leak Bug
│   │       └── GoodKolCampaignEngine.java  # Best Practice: Single Responsibility Principle
│   ├── README_JAVA_PRESENTATION.md         # Dokumentasi teknis proyek OOP Java
│   └── PRESENTASI_DOSEN.md                 # Materi presentasi di kelas
│
├── makalah-uts-skripsi-indo/               # 2. Makalah UTS / Draft Skripsi Bahasa Indonesia (IBI Kwik Kian Gie)
│   ├── output/
│   │   ├── Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2.docx
│   │   └── Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2.pdf
│   ├── assets/
│   │   ├── images.png                      # Logo IBI Kwik Kian Gie
│   │   └── diagram_kerangka_pemikiran.png  # Gambar 2.1 Diagram Kerangka Pemikiran (300 DPI)
│   ├── scripts/
│   │   ├── generate_skripsi_indo_pdf.py    # Generator dokumen Cover s.d. Bab II + Daftar Pustaka
│   │   └── generate_kerangka_pemikiran_diagram.py
│   └── references_template_ibikkg/         # Referensi format skripsi IBI KKG (Ervan Pratama Hasan, 2024)
│       ├── HALAMAN JUDUL.pdf
│       ├── BaB I - PENDAHULUAN.pdf
│       └── BAB II - KAJIAN PUSTAKA.pdf
│
├── AGENTS.md
├── STRUCTURE.md
└── .gitignore
```

---

## 🛠️ Cara Menjalankan Simulasi Java OOP (`oop-java/`)

Membutuhkan **JDK 21+** (menggunakan `var` dan *Switch Expression*):

```bash
cd oop-java/src
javac -d ../../out Main.java engine/BadKolCampaignEngine.java engine/GoodKolCampaignEngine.java
java -cp ../../out Main
```

---

## 👨‍💻 Identitas Mahasiswa
- **Nama:** Muhammad Farrel Haidar
- **NIM:** 54240178
- **Program Studi:** S1 Teknik Informatika — Institut Bisnis dan Informatika Kwik Kian Gie (IBI KKG)
- **Email:** [muhammadfarrelhaidar@gmail.com](mailto:muhammadfarrelhaidar@gmail.com)
