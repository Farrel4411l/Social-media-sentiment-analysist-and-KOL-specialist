# AGENTS.md — AI Agent & Team Navigation Guide

> **WAJIB DIBACA OLEH AI AGENT & KONTRIBUTOR SEBELUM MEMBUAT PERUBAHAN APA PUN.**
> Repositori ini memiliki **4 branch dengan tanggung jawab terpisah** agar fokus pengembangan **Produk MVP** tidak tercampur dengan **Riset/Publikasi** maupun **Tugas Kuliah**.

---

## 1. Cek Branch Aktif Terlebih Dahulu

Sebelum membaca atau mengedit file, **selalu periksa branch aktif** (`git branch --show-current`):

| Branch | Fokus Utama | Apa yang Boleh Dikerjakan di Branch Ini |
|---|---|---|
| **`produk`** | **Pengembangan Produk MVP** (*AI PR & KOL Specialist DSS*) | Backend FastAPI (`api/`), Frontend Streamlit (`frontend/`), RAG (`rag/`), Live Scraper (`scraper/`), Engine Inferensi (`models/`), Runtime Data (`data/`), fitur MVP baru. |
| **`penelitian`** | **Riset NLP & Publikasi Jurnal** (Scopus / JISKa / SKANIKA) | Dataset Play Store (`data/`), Notebooks (`notebooks/`), Skrip Training/Evaluasi (`scripts/`), Grafik/Tabel (`paper_assets/`), Manuskrip & Template (`publications/`). |
| **`tugas-kuliah`** | **Arsip Tugas Kuliah** | Tugas OOP Java (`oop-java/`) dan Makalah UTS / Draft Skripsi Bahasa Indonesia (`makalah-uts-skripsi-indo/`). |
| **`main`** | **Monorepo Overview / Indeks Terstruktur** | Gambaran menyeluruh yang memisahkan seluruh proyek ke dalam 3 folder top-level: `product/`, `research/`, dan `coursework/`. Jangan menjalankan server produk langsung dari `main` tanpa menyesuaikan working directory — gunakan branch `produk`. |

---

## 2. Peta Lokasi Kode & Aturan Anti-Kebingungan

### A. Aturan Khusus untuk Fokus Produk MVP (`produk`)
1. **Working Branch:** Pastikan berada di branch `produk` (`git checkout produk`).
2. **Entry Points Aplikasi:**
   - Backend FastAPI: `uvicorn api.main:app --host 0.0.0.0 --port 9998` (atau port `8000` jika dijalankan langsung via `python -m api.main`)
   - Frontend Streamlit: `streamlit run frontend/app.py --server.port 8501`
   - One-click Windows launcher: `run.bat`
3. **Alur Runtime Produk Saat Ini:**
   - `frontend/app.py` -> memanggil `POST /generate-campaign-auto` di `api/main.py`
   - `api/main.py` -> memanggil `scraper/social_scraper.py` (Apify Instagram & NewsAPI) -> `models/sentiment_engine.py` -> `rag/orchestrator.py` (ChromaDB di `data/chroma_db/` + `models/slm_generator.py` via Gemini API / fallback MockLLM) -> `models/budget_predictor.py` (`data/budget_model.joblib`)
4. **Catatan Teknis Penting (Jangan Salah Asumsi):**
   - `models/sentiment_engine.py` pada versi cikal bakal MVP **saat ini masih menggunakan `VADER` + `GoogleTranslator` + `TextBlob`**, **belum** terintegrasi dengan model IndoBERT hasil riset (`indobert_finetuned`). Jika diminta mengintegrasikan IndoBERT ke produk, ambil bobot dari hasil riset di branch `penelitian` secara terencana tanpa merusak kontrak output API (`sentiment`, `polarity_score`, `dominant_emotion`, `aspects`, `pain_points`).
   - `models/budget_predictor.py` menggunakan `XGBRegressor` yang dilatih pada data sintetik (`data/budget_model.joblib`).
5. **JANGAN lakukan hal berikut di branch `produk`:**
   - Jangan menambahkan dataset riset (`data/raw/`, `data/splits/`), file `.docx`/`.pdf` manuskrip, atau tugas Java ke branch `produk`.
   - Jangan meng-commit file `.env` atau bobot model besar (`*.safetensors`, `*.pt`, `*.pth`, `rf_tfidf.pkl`).

### B. Artefak Lokal Gitignored yang Tetap Ada di Disk Saat Pindah Branch
Repositori lokal menyimpan artefak besar yang masuk `.gitignore` agar **tidak terhapus** saat berpindah branch dan tidak melebihi batas ukuran GitHub:
- `models/` (di root): berisi ~41 GB bobot & checkpoint riset lokal (`*.safetensors`, `checkpoint-*/`, `rf_tfidf.pkl`, `indobert_10epochs/`, `indobert_large_finetuned/`). **Jangan dihapus dan jangan di-commit.** Jika Anda berada di branch `produk` atau `main` dan melihat folder-folder checkpoint tersebut di `models/`, itu adalah cache lokal gitignored untuk branch `penelitian`.
- `.env`: menyimpan `APIFY_API_TOKEN`, `GEMINI_API_KEY`, dan `NEWS_API_KEY`.
- `.idea/`, `out/`, `cobapenelitianpart4.iml`: konfigurasi/output build lokal IntelliJ IDEA.

### C. Aturan Penempatan File Baru (Clean Repo Hygiene)
- **Skrip uji coba cepat produk** -> taruh di `prototypes/` (branch `produk`) atau `product/prototypes/` (di `main`), **bukan** di root.
- **Skrip eksperimen ML lanjutan** -> taruh di `scripts/experiments/` (branch `penelitian`) atau `research/scripts/experiments/` (di `main`).
- **Draft/revisi/script bantu formatting jurnal** -> taruh di `publications/` (branch `penelitian`), **jangan** taruh file `test_*.py`, `check_*.py`, atau `*.docx` di root repositori.
- **Lock/temp file MS Word (`~$*.docx`, `*.tmp`)** -> otomatis di-ignore di `.gitignore`, jangan pernah di-commit.

---

## 3. Ringkasan Struktur Folder Detail

Lihat [STRUCTURE.md](STRUCTURE.md) untuk pemetaan lengkap file-per-file antara struktur lama dan struktur baru di keempat branch.
