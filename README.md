<!--
Author: Muhammad Farrel Haidar
Project: AI PR & KOL Specialist DSS, Empirical NLP Research & Academic Archive
-->

# AI PR & KOL Specialist: Product MVP, Empirical NLP Research & Coursework Repository

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100%2B-009688.svg)](https://fastapi.tiangolo.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B.svg)](https://streamlit.io/)
[![HuggingFace IndoBERT](https://img.shields.io/badge/HuggingFace-IndoBERT-yellow.svg)](https://huggingface.co/indobenchmark/indobert-base-p1)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Repositori ini telah dirapikan dan dipisahkan berdasarkan **3 domain utama** serta **branch khusus** agar tim pengembang dan AI agent dapat langsung berfokus pada pembuatan **MVP Produk** tanpa kebingungan oleh berkas penelitian maupun tugas kuliah.

> 📖 **Panduan Wajib untuk Tim & AI Agent:**
> - [STRUCTURE.md](STRUCTURE.md) — Pemetaan lengkap struktur folder, histori perapian, dan strategi branch.
> - [AGENTS.md](AGENTS.md) — Aturan navigasi & batasan khusus untuk AI Coding Agents.

---

## 🌿 Strategi Branch Repositori

| Branch | Tujuan | Kondisi Struktur |
|---|---|---|
| **`produk`** | **Pengembangan MVP Produk** (*AI PR & KOL Specialist DSS*) | Hanya berisi kode & runtime produk (`api/`, `frontend/`, `rag/`, `models/`, `scraper/`, `data/`, `prototypes/`, `run.bat`) di root agar langsung siap dijalankan. |
| **`penelitian`** | **Uji Coba Riset NLP & Publikasi Jurnal** | Berisi korpus 16k→12.777 ulasan, notebook, skrip training & eksperimen (`update.md`), aset 300 DPI, serta manuskrip JISKa/SKANIKA/Scopus. |
| **`tugas-kuliah`** | **Arsip Tugas Kuliah** | Berisi tugas mata kuliah Java OOP (`oop-java/`) dan Makalah UTS / Draft Skripsi Bahasa Indonesia (`makalah-uts-skripsi-indo/`). |
| **`main`** *(branch ini)* | **Monorepo Overview Terstruktur** | Menyimpan seluruh komponen secara terpisah ke dalam 3 folder: [`product/`](product/), [`research/`](research/), dan [`coursework/`](coursework/). |

Untuk mulai fokus mengembangkan MVP produk:
```bash
git checkout produk
```

---

## 📁 Ringkasan Struktur Folder (`main`)

```text
cobapenelitianpart4/
├── product/                        # [1] Cikal Bakal Produk (MVP AI PR & KOL Specialist DSS)
│   ├── api/                        # FastAPI backend (main.py)
│   ├── frontend/                   # Streamlit dashboard (app.py)
│   ├── rag/                        # ChromaDB vectorstore & RAG orchestrator
│   ├── models/                     # sentiment_engine.py, budget_predictor.py, slm_generator.py
│   ├── scraper/                    # social_scraper.py (Apify Instagram & NewsAPI)
│   ├── data/                       # budget_model.joblib & chroma_db/
│   ├── prototypes/                 # Uji coba LLM awal (test_ddgs, test_g4f, test_gemini)
│   ├── requirements.txt
│   └── run.bat
│
├── research/                       # [2] Uji Coba Penelitian & Publikasi Jurnal
│   ├── data/                       # Dataset raw (16k), clean (12.777), splits, IAA, results
│   ├── models/                     # TF-IDF, XGBoost, tokenizer/config IndoBERT/XLM-R, README.md
│   ├── notebooks/                  # 01_data_collection .. 05_comparative_analysis.ipynb
│   ├── scraper/                    # Google Play Store scraper (gplay_scraper.py)
│   ├── scripts/                    # Pipeline Opsi B + experiments/ (overnight runs & ensemble)
│   ├── paper_assets/               # Grafik 300 DPI, table1..4, statistik McNemar/Kappa
│   ├── publications/               # drafts/, templates/, jiska/, skanika/, tools/, scratch_archive/
│   ├── docs/                       # IMPLEMENTATION_PLAN.md, README_reproducibility.md, update.md
│   └── requirements.txt
│
├── coursework/                     # [3] Tugas Kuliah (Tema/Masalah Serupa)
│   ├── oop-java/                   # Java 21 OOP Demo (src/, README_JAVA_PRESENTATION.md, PRESENTASI_DOSEN.md)
│   └── makalah-uts-skripsi-indo/   # Makalah UTS / Skripsi Cover–Bab II IBI KKG (output/, assets/, scripts/, references_template_ibikkg/)
│
├── AGENTS.md                       # Instruksi navigasi khusus AI Agents
├── STRUCTURE.md                    # Dokumentasi detail struktur & strategi branch
└── README.md                       # Dokumentasi utama ini
```

---

## 🔬 Ringkasan Singkat Komponen Utama

1. **Cikal Bakal Produk (`product/` — aktif di branch `produk`):**
   - Pipeline DSS end-to-end: Scraping keyword (Apify Instagram + NewsAPI) $\rightarrow$ Analisis Sentimen & Emosi (`sentiment_engine.py`) $\rightarrow$ Retrieval Framework Marketing via ChromaDB (`rag/`) $\rightarrow$ Pembuatan KOL Brief JSON via Gemini API/MockLLM (`slm_generator.py`) $\rightarrow$ Estimasi Budget & Proyeksi ROI (`budget_predictor.py`).
2. **Uji Coba Penelitian (`research/` — aktif di branch `penelitian`):**
   - Studi komparatif *Neutral Collapse* pada 12.777 ulasan bersih e-commerce Indonesia (Tokopedia, Shopee, Lazada, Bukalapak; Cohen's Kappa $\kappa = 0.8662$).
   - Benchmark utama Opsi B: IndoBERT-base-p1 meraih **Akurasi 65.26%, Macro-F1 61.76%, F1-Netral 40.73%, ROC-AUC 0.8055** (McNemar Netral $\chi^2 = 78.64, p < 0.0001$), disertai 17 variasi eksperimen lanjutan di `research/docs/update.md` dan naskah siap terbit untuk JISKa, SKANIKA, dan Scopus.
3. **Tugas Kuliah (`coursework/` — aktif di branch `tugas-kuliah`):**
   - **Java OOP:** Demonstrasi *God Method & Scope Leak* (`BadKolCampaignEngine.java`) vs *Single Responsibility Principle* (`GoodKolCampaignEngine.java`).
   - **Makalah UTS / Draft Skripsi Bahasa Indonesia:** Naskah Cover s.d. Bab II & Daftar Pustaka format IBI Kwik Kian Gie (`Skripsi_Analisis_Sentimen_IndoBERT_Cover_sd_Bab2.pdf`).

---

## 👨‍💻 Kontributor & Peneliti
- **Nama:** Muhammad Farrel Haidar (*Lead Researcher & Developer*)
- **Program Studi:** S1 Teknik Informatika (Angkatan 2024, Semester 5)
- **Email:** [muhammadfarrelhaidar@gmail.com](mailto:muhammadfarrelhaidar@gmail.com)
- **LinkedIn:** [Muhammad Farrel Haidar](https://www.linkedin.com/in/muhammad-farrel-haidar-69364238a)
- **GitHub:** [Farrel4411l](https://github.com/Farrel4411l)
