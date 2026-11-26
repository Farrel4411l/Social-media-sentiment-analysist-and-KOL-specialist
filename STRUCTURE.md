# STRUCTURE.md — Panduan Struktur Folder & Strategi Branch

Dokumen ini menjelaskan **bagaimana dan mengapa** repositori ini dirapikan agar tim developer dan AI agent tidak kebingungan antara kode **Produk MVP**, **Tugas Kuliah**, dan **Uji Coba Penelitian / Publikasi Jurnal**.

---

## 1. Masalah Sebelum Perapian (Root Cause Kebingungan)

Sebelumnya, seluruh berkas berada di satu branch (`main`) dalam satu struktur campur aduk:
- **Produk MVP** (`api/`, `frontend/`, `rag/`, `run.bat`) bercampur dengan **dataset & model eksperimen riset** di dalam folder yang sama (`data/`, `models/`, `scraper/`).
- **Tugas Kuliah** (`src/*.java` untuk mata kuliah OOP Java, serta `docs_indo/` + generator Makalah UTS/Skripsi Bahasa Indonesia) berada di repo yang sama dengan sistem produksi dan paper jurnal.
- **Root directory** dipenuhi ~40+ skrip uji coba sekali pakai (`test_eq*.py`, `check_*.py`, `inspect_*.py`, `verify_rev*.py`), file temp/lock MS Word (`~$*.docx`, `mso333B.tmp`), template jurnal, dan salinan PDF duplikat.
- Folder `scripts/` mencampur pipeline training ML/NLP dengan generator/patcher DOCX & PDF (`generate_jiska_manuscript.py`, `generate_skripsi_indo_pdf.py`, dll.).

---

## 2. Solusi: Pemisahan 4 Branch + Struktur Domain Jelas

Repositori kini dipisah menjadi **1 branch overview (`main`)** dan **3 branch kerja terisolasi (`produk`, `penelitian`, `tugas-kuliah`)**:

### A. Branch `main` — Monorepo Overview (3 Domain Terpisah)
```text
main/
├── product/                        # [1] Cikal Bakal Produk MVP (AI PR & KOL Specialist DSS)
│   ├── api/                        # FastAPI REST endpoints (main.py)
│   ├── frontend/                   # Streamlit Dashboard (app.py)
│   ├── rag/                        # ChromaDB vectorstore & RAG orchestrator
│   ├── models/                     # Inference engines produk (sentiment_engine, budget_predictor, slm_generator)
│   ├── scraper/                    # Live social & news scraper (social_scraper.py)
│   ├── data/                       # Runtime data produk (budget_model.joblib, chroma_db/)
│   ├── prototypes/                 # Uji coba provider LLM awal (test_ddgs, test_g4f, test_gemini)
│   ├── requirements.txt
│   └── run.bat
│
├── research/                       # [2] Uji Coba Penelitian & Publikasi Jurnal
│   ├── data/                       # Dataset riset (raw 16k, processed 12.777, splits, results, IAA 300 sampel)
│   ├── models/                     # Artefak riset ringan (tfidf_vectorizer.pkl, xgb_tfidf.pkl, config/tokenizer HF)
│   ├── notebooks/                  # 5 Jupyter Notebooks (01..05)
│   ├── scraper/                    # Google Play Store bulk corpus scraper (gplay_scraper.py)
│   ├── scripts/                    # Pipeline ML/NLP kanonikal + subfolder experiments/ (10epochs, large, focal, p2, smoothed, xlm-r, ensemble)
│   ├── paper_assets/               # Grafik 300 DPI (figure1..6), table1..4 CSV, JSON statistik, + exploratory/
│   ├── publications/               # Seluruh aset penulisan paper:
│   │   ├── drafts/                 # MANUSCRIPT_DRAFT_EN.md, brief_jurnal_scopus.md, V3 DRAFT.pdf
│   │   ├── templates/              # Template resmi JISKa 2025 & SKANIKA 2024
│   │   ├── jiska/                  # final/ (Camera Ready, Review Submission, Cover Letter) & revisions/ (1..11)
│   │   ├── skanika/                # SKANIKA_Manuscript_Indo.* & Cover_Letter_SKANIKA_Indo.*
│   │   ├── tools/                  # Skrip generator, patcher, PDF exporter, & inspektor manuskrip
│   │   └── scratch_archive/        # Arsip ~40 skrip/artefak debug OMML equation & table dari root lama
│   ├── docs/                       # IMPLEMENTATION_PLAN.md, README_reproducibility.md, update.md
│   └── requirements.txt
│
├── coursework/                     # [3] Tugas Kuliah (Mengangkat Kasus Serupa)
│   ├── oop-java/                   # Mata Kuliah OOP Java 21 (src/Main.java, Bad/GoodKolCampaignEngine, README_JAVA_PRESENTATION.md, PRESENTASI_DOSEN.md)
│   └── makalah-uts-skripsi-indo/   # Makalah UTS / Draft Skripsi Cover–Bab II IBI KKG (output/, assets/, scripts/, references_template_ibikkg/)
│
├── AGENTS.md                       # Panduan khusus AI Agent
├── STRUCTURE.md                    # Dokumen panduan struktur ini
├── README.md                       # Dokumentasi utama repositori
└── .gitignore                      # Proteksi checkpoint >100MB, .env, IDE & temp files
```

### B. Branch `produk` — Fokus Kerja Pengembangan MVP
Saat mengerjakan produk MVP, **selalu bekerja di branch `produk` (`git checkout produk`)**.
Di branch ini, folder riset dan tugas kuliah telah diisolasi keluar, sedangkan struktur produk tetap berada di root agar path import Python (`api.main`, `models.*`, `rag.*`, `scraper.*`, `data/*`) dan `run.bat` langsung berjalan tanpa mengubah logika kode apa pun:

```text
produk/
├── api/                # Backend FastAPI
├── frontend/           # Dashboard Streamlit
├── rag/                # Vectorstore & Orchestrator RAG
├── models/             # sentiment_engine.py, budget_predictor.py, slm_generator.py
├── scraper/            # social_scraper.py (Apify Instagram & NewsAPI)
├── data/               # budget_model.joblib & chroma_db/
├── prototypes/         # test_ddgs.py, test_g4f.py, test_gemini.py
├── run.bat             # Launcher Windows (API :9998 + UI :8501)
├── requirements.txt
├── AGENTS.md
├── STRUCTURE.md
└── README.md
```

### C. Branch `penelitian` — Fokus Riset NLP & Publikasi
Berisi seluruh pipeline riset (`data/`, `models/`, `notebooks/`, `scraper/gplay_scraper.py`, `scripts/` + `scripts/experiments/`, `paper_assets/`, `publications/`, `docs/`). Folder `data/`, `models/`, `notebooks/`, `paper_assets/`, dan `scripts/` tetap di root sehingga skrip training & evaluasi ML tetap kompatibel tanpa modifikasi kode, sementara manuskrip, template, PDF revisi, dan skrip scratch dirapikan ke dalam `publications/`.

### D. Branch `tugas-kuliah` — Arsip Tugas Kuliah
Berisi khusus `oop-java/` dan `makalah-uts-skripsi-indo/` secara bersih tanpa mencampuri branch produk maupun penelitian.

---

## 3. Pemetaan Perubahan Utama (Sebelum vs Sesudah)

| Item Lama | Kategori Asli | Lokasi Baru (`main`) | Branch Khusus |
|---|---|---|---|
| `api/`, `frontend/`, `rag/`, `run.bat` | Cikal Bakal Produk | `product/{api,frontend,rag,run.bat}` | `produk` (di root) |
| `models/{sentiment_engine,budget_predictor,slm_generator}.py` | Cikal Bakal Produk | `product/models/` | `produk` (`models/`) |
| `scraper/social_scraper.py` | Cikal Bakal Produk | `product/scraper/` | `produk` (`scraper/`) |
| `data/{budget_model.joblib,chroma_db/}` | Cikal Bakal Produk | `product/data/` | `produk` (`data/`) |
| `test_ddgs.py`, `test_g4f.py`, `test_gemini.py` | Prototipe LLM Produk | `product/prototypes/` | `produk` (`prototypes/`) |
| `src/*.java`, `README_JAVA_PRESENTATION.md`, `PRESENTASI_DOSEN.md` | Tugas Kuliah (Java OOP) | `coursework/oop-java/` | `tugas-kuliah` |
| `docs_indo/`, `generate_skripsi_indo_pdf.py`, `generate_kerangka_pemikiran_diagram.py`, `diagram_kerangka_pemikiran.png` | Tugas Kuliah (UTS / Skripsi Indo) | `coursework/makalah-uts-skripsi-indo/` | `tugas-kuliah` |
| `docs/11_Skripsi_IndoBERT_Cover_sd_Bab2.pdf` | Duplikat biner persis dari `docs_indo/` | Dihapus duplikatnya (kanonikal di `makalah-uts-skripsi-indo/output/`) | `tugas-kuliah` |
| `data/{raw,processed,splits,results}/`, `notebooks/`, `scraper/gplay_scraper.py`, `scripts/{run_*,train_*,sync_notebooks.py}` | Riset NLP | `research/...` | `penelitian` (di root) |
| `scripts/{train_indobert_*,train_xlm_roberta,evaluate_*}.py` | Eksperimen Lanjutan (`update.md`) | `research/scripts/experiments/` | `penelitian` (`scripts/experiments/`) |
| `docs/` (JISKa, SKANIKA, Cover Letters), `Template*.docx`, `MANUSCRIPT_DRAFT_EN.md`, `brief_jurnal_scopus.md`, `V3 DRAFT.pdf` | Publikasi Jurnal | `research/publications/` | `penelitian` (`publications/`) |
| `scripts/{generate_*,apply_*,verify_doc*,audit_pages,check_pages,export_*,inspect_*}.py/.ps1` | Tooling Manuskrip | `research/publications/tools/` | `penelitian` (`publications/tools/`) |
| ~38 skrip & file tes OMML/DOCX di root (`test_eq*`, `check_*`, `inspect_*`, `verify_rev*`, dll.) | Scratch Debugging Manuskrip | `research/publications/scratch_archive/` | `penelitian` (`publications/scratch_archive/`) |
| `~$*.docx`, `mso333B.tmp` | Lock/Temp MS Word | Dihapus (aman, 0 konten hilang) | — |

---

## 4. Catatan File Besar & Lokal (`models/` ~41 GB & `.env`)

- Folder `models/` di root komputer lokal menyimpan bobot model dan checkpoint besar (`*.safetensors`, `*.pt`, `*.pth`, `checkpoint-*/`, `rf_tfidf.pkl`, `indobert_10epochs/`, `indobert_large_finetuned/`) yang masuk `.gitignore` karena melebihi batas ukuran file GitHub (100 MB).
- File-file tersebut sengaja **dipertahankan aman di disk lokal** agar tidak hilang ketika Anda berpindah antara branch `produk`, `penelitian`, `tugas-kuliah`, dan `main`.
- File `.env` (`APIFY_API_TOKEN`, `GEMINI_API_KEY`, `NEWS_API_KEY`) juga bersifat gitignored dan otomatis tersedia di semua branch saat Anda berpindah branch.
