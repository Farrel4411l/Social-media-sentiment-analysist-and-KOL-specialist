<!--
Author: Muhammad Farrel Haidar
Branch: penelitian (Empirical NLP Research & Academic Publications)
-->

# Research Pipeline & Publications — Indonesian E-Commerce Sentiment Analysis (Neutral Collapse)

> 🌿 **Branch Aktif: `penelitian`**  
> Branch ini dikhususkan untuk **eksperimen Machine Learning / Deep Learning NLP, dataset, notebook reproduksibilitas, aset visualisasi 300 DPI, dan naskah publikasi ilmiah (JISKa, SKANIKA, Scopus)**.  
> Untuk mengembangkan aplikasi **Produk MVP**, silakan pindah ke branch `produk` (`git checkout produk`). Lihat [AGENTS.md](AGENTS.md) dan [STRUCTURE.md](STRUCTURE.md).

---

## 📁 Struktur Branch `penelitian`

```text
penelitian/
├── data/
│   ├── raw/                        # 16.000 ulasan mentah Play Store (Tokopedia, Shopee, Lazada, Bukalapak)
│   ├── processed/                  # dataset_clean.csv (12.777 ulasan bersih)
│   ├── splits/                     # Stratified train (10.221), val (1.278), test (1.278)
│   ├── results/                    # Metrik CSV, training logs, McNemar & Cohen's Kappa JSON
│   └── manual_validation_300_dual_annotators.csv
│
├── models/
│   ├── README.md                   # Panduan bobot & checkpoint model riset
│   ├── tfidf_vectorizer.pkl        # TF-IDF (10k fitur)
│   ├── xgb_tfidf.pkl               # XGBoost classifier
│   ├── indobert_finetuned/         # Checkpoint kanonikal IndoBERT-base-p1
│   ├── indobertweet_finetuned/     # IndoBERTweet social domain variant
│   └── ...                         # Varian eksperimen lanjutan (p2, focal, smoothed, xlm_roberta, dll.)
│
├── notebooks/                      # 01_data_collection .. 05_comparative_analysis.ipynb
├── scraper/
│   └── gplay_scraper.py            # Bulk Google Play Store corpus scraper
│
├── scripts/                        # Pipeline eksekusi riset (run dari root branch penelitian)
│   ├── run_preprocessing.py
│   ├── train_baseline_rf_xgb.py
│   ├── train_baseline_smote.py
│   ├── train_indobert.py
│   ├── train_indobertweet.py
│   ├── run_comparative_analysis.py
│   ├── sync_notebooks.py
│   └── experiments/                # Eksperimen lanjutan 17 konfigurasi (lihat docs/update.md)
│
├── paper_assets/                   # Visualisasi 300 DPI, table1..4 CSV, error analysis, + exploratory/
├── publications/                   # Seluruh naskah & tooling penulisan jurnal
│   ├── drafts/                     # MANUSCRIPT_DRAFT_EN.md, brief_jurnal_scopus.md, V3 DRAFT.pdf
│   ├── templates/                  # Template JISKa 2025 & SKANIKA 2024
│   ├── jiska/                      # final/ (Camera Ready, Review Submission, Cover Letter) & revisions/ (1..11)
│   ├── skanika/                    # SKANIKA_Manuscript_Indo.* & Cover_Letter_SKANIKA_Indo.*
│   ├── tools/                      # Generator & verifikator DOCX/PDF
│   └── scratch_archive/            # Arsip skrip/file debug persamaan OMML & tabel
│
├── docs/
│   ├── IMPLEMENTATION_PLAN.md      # Rencana implementasi Opsi B
│   ├── README_reproducibility.md   # Panduan reproduksibilitas seed=42
│   └── update.md                   # Audit eksperimen semalam (17 konfigurasi, Bayes error ceiling)
│
├── AGENTS.md
├── STRUCTURE.md
└── requirements.txt
```

---

## 🔬 Ringkasan Hasil Benchmark Kanonikal (Test Set, $N = 1.278$)

| Model | Strategi | Accuracy | Macro-F1 | F1 Netral | ROC-AUC |
|---|---|:---:|:---:|:---:|:---:|
| **Random Forest** | TF-IDF (10k) + Balanced | 62.60% | 48.27% | 7.31% | 0.7430 |
| **Random Forest + SMOTE** | TF-IDF + SMOTE | 61.97% | 53.40% | 24.49% | 0.7383 |
| **XGBoost** | TF-IDF (10k) + Early Stop | 64.08% | 53.05% | 18.39% | 0.7540 |
| **XGBoost + SMOTE** | TF-IDF + SMOTE | 60.80% | 53.96% | 26.58% | 0.7523 |
| **IndoBERT (`base-p1`)** | `max_len=256`, Weighted CE | **65.26%** | **61.76%** | **40.73%** | **0.8055** |
| **IndoBERTweet** | `max_len=256`, Weighted CE | 63.46% | 61.23% | **42.23%** | 0.8016 |

- **Human IAA:** $\kappa = 0.8662$ ($N = 300$), Heuristic Consistency Audit: $89.39\%$.
- **McNemar Test (Subset Netral, $N = 268$):** $\chi^2 = 78.64, p < 0.0001$.
- **Catatan Reproduksibilitas:** Lihat [docs/README_reproducibility.md](docs/README_reproducibility.md) dan laporan eksperimen lanjutan di [docs/update.md](docs/update.md).

---

## 👨‍💻 Peneliti
- **Muhammad Farrel Haidar** — S1 Teknik Informatika, IBI Kwik Kian Gie (`muhammadfarrelhaidar@gmail.com`)
