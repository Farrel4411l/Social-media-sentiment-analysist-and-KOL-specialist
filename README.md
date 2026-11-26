<!--
Author: Muhammad Farrel Haidar
Branch: produk (AI PR & KOL Specialist DSS - MVP Product)
-->

# AI PR & KOL Specialist — MVP Product (`produk`)

> 🌿 **Branch Aktif: `produk`**  
> Branch ini khusus untuk **pengembangan Produk MVP**. Seluruh berkas penelitian, dataset training, manuskrip jurnal, dan tugas kuliah telah dipisahkan ke branch `penelitian` dan `tugas-kuliah`. Lihat [AGENTS.md](AGENTS.md) dan [STRUCTURE.md](STRUCTURE.md).

---

## 📁 Struktur Direktori Produk MVP

```text
produk/
├── api/
│   ├── __init__.py
│   └── main.py                 # FastAPI Backend (/analyze-sentiment, /generate-brief, /predict-budget, /generate-campaign-auto)
├── frontend/
│   └── app.py                  # Streamlit Dashboard UI
├── rag/
│   ├── __init__.py
│   ├── vectorstore.py          # ChromaDB Vector Store (Framework AIDA, PAS, Cialdini, Scarcity)
│   └── orchestrator.py         # RAG + SLM Pipeline Orchestrator
├── models/
│   ├── __init__.py
│   ├── sentiment_engine.py     # Mesin sentimen aktif (saat ini: VADER + GoogleTranslator + TextBlob)
│   ├── budget_predictor.py     # XGBRegressor estimasi budget & proyeksi ROI KOL
│   └── slm_generator.py        # Generator JSON KOL Brief (Gemini API + fallback MockLLM)
├── scraper/
│   ├── __init__.py
│   └── social_scraper.py       # Multi-source live scraper (Apify Instagram + NewsAPI)
├── data/
│   ├── __init__.py
│   ├── budget_model.joblib     # Serialized XGBoost budget model
│   └── chroma_db/              # Persisted Chroma vector database
├── prototypes/                 # Skrip uji coba awal provider LLM
│   ├── test_ddgs.py
│   ├── test_g4f.py
│   └── test_gemini.py
├── run.bat                     # Launcher satu-klik Windows (Backend :9998 + Frontend :8501)
├── requirements.txt            # Dependensi Python
├── AGENTS.md                   # Aturan navigasi khusus AI Agents
└── STRUCTURE.md                # Peta struktur folder & strategi branch
```

> **Catatan Lokal:** Folder `.idea/`, `out/`, file `.env`, dan subfolder bobot riset di dalam `models/` (`*_finetuned/`, `indobert_10epochs/`, `rf_tfidf.pkl`) bersifat *gitignored* di disk lokal agar artefak eksperimen tidak hilang saat berpindah branch. Jangan pernah di-commit ke branch `produk`.

---

## 🏗️ Alur Kerja Sistem MVP

```text
Streamlit UI (frontend/app.py)
   │  POST /generate-campaign-auto
   ▼
FastAPI Backend (api/main.py)
   ├─► 1. Live Scraper (scraper/social_scraper.py) ──► Apify Instagram + NewsAPI
   ├─► 2. Sentiment Engine (models/sentiment_engine.py)
   ├─► 3. RAG + Brief Generator (rag/orchestrator.py + rag/vectorstore.py + models/slm_generator.py)
   └─► 4. Budget & ROI Predictor (models/budget_predictor.py + data/budget_model.joblib)
```

---

## 🚀 Cara Menjalankan MVP

### 1. Siapkan Environment Variables (`.env`)
Pastikan file `.env` (gitignored) di root berisi token yang dibutuhkan untuk mode live API:
- `APIFY_API_TOKEN` — untuk scraping Instagram (`apify/instagram-scraper`)
- `NEWS_API_KEY` — untuk scraping berita via NewsAPI
- `GEMINI_API_KEY` — opsional (bisa juga diisi di sidebar Streamlit); jika kosong, `StrategistSLMGenerator` otomatis memakai fallback `MockLLM`.

### 2. Jalankan Aplikasi
**Opsi A — Launcher Windows (`run.bat`):**
```bat
run.bat
```
- Backend FastAPI: `http://localhost:9998` (Swagger Docs: `http://localhost:9998/docs`)
- Frontend Streamlit: `http://localhost:8501`

**Opsi B — Jalankan Manual di 2 Terminal:**
```bash
# Terminal 1: Backend API (Port 9998 sesuai default UI frontend/app.py)
uvicorn api.main:app --host 0.0.0.0 --port 9998

# Terminal 2: Frontend Streamlit
streamlit run frontend/app.py --server.port 8501
```

---

## 📌 Status Teknis Cikal Bakal MVP Saat Ini (Untuk Roadmap Tim)

1. **Sentiment Engine (`models/sentiment_engine.py`):** Saat ini masih menggunakan `VADER` + `GoogleTranslator` + `TextBlob` (prototipe awal). Model IndoBERT hasil riset komparatif tersimpan di branch `penelitian` bila nantinya ingin diintegrasikan ke pipeline produksi.
2. **Budget Predictor (`models/budget_predictor.py`):** Saat ini masih dilatih menggunakan generator data sintetik (`train_dummy_model()`).
3. **Knowledge Base RAG (`rag/vectorstore.py`):** Saat ini berisi 4 dokumen framework awal (AIDA, PAS, Cialdini Social Proof, Scarcity).
