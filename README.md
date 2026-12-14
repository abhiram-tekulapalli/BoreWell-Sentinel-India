# BoreWell Sentinel India

<p align="center">
  <img src="assets/readme_assets/header.svg" alt="BoreWell Sentinel India" width="100%" />
</p>

<p align="center">
  <a href="https://python.org"><img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"></a>
  <a href="https://fastapi.tiangolo.com"><img src="https://img.shields.io/badge/FastAPI-0.115+-009688?style=for-the-badge&logo=fastapi&logoColor=white" alt="FastAPI"></a>
  <a href="https://react.dev"><img src="https://img.shields.io/badge/React-18+-61DAFB?style=for-the-badge&logo=react&logoColor=black" alt="React"></a>
  <a href="https://leafletjs.com"><img src="https://img.shields.io/badge/Leaflet-1.9+-199900?style=for-the-badge&logo=leaflet&logoColor=white" alt="Leaflet"></a>
  <a href="https://scikit-learn.org"><img src="https://img.shields.io/badge/Scikit--Learn-1.5+-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" alt="Scikit-Learn"></a>
  <a href="https://pandas.pydata.org"><img src="https://img.shields.io/badge/Pandas-2.2+-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge" alt="License"></a>
</p>

---

## 🎯 Overview

**BoreWell Sentinel India** is an end-to-end machine learning and analytics platform for groundwater quality monitoring across India. It transforms raw CGWB (Central Ground Water Board) chemical parameter data into actionable testing priorities and interactive maps. The trained multi-contaminant model is documented in the notebooks and evaluation reports but is **not served by the API**: there is no prediction endpoint.

---

## 🔑 Key Capabilities

| Module | Description |
|--------|-------------|
| **Data Pipeline** | 11 notebooks: collection → cleaning → EDA → feature engineering → modeling → deployment |
| **ML Prediction** | Offline multi-contaminant regressors (pH, EC, Chloride, Bicarbonate, Sulphate, Calcium, Magnesium, Sodium). Evaluated in phase 9; **not exposed by the API** |
| **Testing Prioritization** | Evidence-based ranking of 24,199 locations into P1/P2/P3 tiers |
| **Temporal Analysis** | Trend detection (Kendall's τ, Theil-Sen) for chemical parameters over time |
| **Trace Alerts** | Separate register for sparse trace-element observations (As, Cu, Pb, Zn, Ni, Cd, Cr, Fe/Mn) |
| **Interactive Map** | Leaflet + marker clustering for 24K+ locations with Andhra Pradesh coordinate corrections |
| **REST API** | 10 FastAPI endpoints for dashboard, search, site details, alerts, and map data |

---

## 🏗️ Architecture

```
BoreWell Sentinel India/
├── app/
│   ├── backend/                 # FastAPI application
│   │   ├── config.py            # Paths, constants, version
│   │   ├── main.py              # API routes (10 endpoints)
│   │   └── services/
│   │       └── data_service.py  # Cached data loader + validation
│   └── frontend/                # React + Vite SPA
│       ├── src/
│       │   ├── App.jsx          # Main app (overview, sites, alerts)
│       │   ├── MapExplorer.jsx  # Interactive Leaflet map
│       │   ├── styles.css       # Design system
│       │   └── main.jsx         # Entry point
│       └── package.json
├── data/
│   ├── raw/                     # Original CGWB CSV files (30 state files)
│   ├── extracted/               # Unzipped state CSVs
│   └── processed/               # Master processed dataset (214 MB)
├── models/
│   └── phase_6/
│       └── phase6_model_bundle.joblib  # Trained ML model (1.8 GB, not served)
├── notebooks/                   # 11 analysis notebooks (00-10)
├── reports/                     # Phase outputs (EDA, modeling, evaluation, etc.)
└── requirements.txt
```

---

## 📊 Data Source

**Central Ground Water Board (CGWB)** — *Ground Water Quality Chemical Parameters Manual (1961–2025)*

- 30 state/UT-wise CSV files
- 8 chemical parameters: pH, EC, Chloride, Bicarbonate, Sulphate, Calcium, Magnesium, Sodium
- ~24,199 provisional spatial groups (clustered stations)
- Historical records spanning 1961–2025

> ⚠️ **Disclaimer**: All predictions and priority scores are **research estimates**, not laboratory measurements or certifications of groundwater safety.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.12 (pinned in `app/.python-version`)
- Node.js 18+
- 8+ GB RAM only if you load the 1.8 GB model bundle yourself; the API does not

### Backend Setup

```bash
cd "BoreWell Sentinel India"

# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Download model (see Model Setup below)
# Place phase6_model_bundle.joblib in models/phase_6/

# Start API server (from the repository root)
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000 --app-dir app
```

API available at:
- **Swagger UI**: http://127.0.0.1:8000/docs
- **ReDoc**: http://127.0.0.1:8000/redoc
- **Health**: http://127.0.0.1:8000/health

### Frontend Setup

```bash
cd app/frontend
npm install
npm run dev
```

Frontend at **http://127.0.0.1:5173**

### Model Setup

The trained model (`phase6_model_bundle.joblib`, 1.8 GB) is **not included** due to size.

**Option 1: Download from release** (recommended)
```bash
mkdir -p models/phase_6
# Download from GitHub Releases or your storage provider
```

**Option 2: Train yourself**
```bash
jupyter notebook notebooks/06_multicontaminant_prediction.ipynb
```

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Project info & version |
| `/health` | GET | Service health & data readiness (503 until ready) |
| `/api/v1/dashboard/summary` | GET | Overview stats (tiers, alerts, means) |
| `/api/v1/dashboard/states` | GET | Location counts by state |
| `/api/v1/sites` | GET | Search/filter locations (paginated) |
| `/api/v1/sites/{site_id}` | GET | Detailed site profile + parameter actions |
| `/api/v1/alerts/trace` | GET | Trace-element alert register |
| `/api/v1/metadata/targets` | GET | Parameter metadata (units, transforms) |
| `/api/v1/map/sites` | GET | GeoJSON-ready points for mapping |
| `/api/v1/map/coordinate-groups` | GET | Clustered coordinate groups with popups |

### Example Requests

```bash
# Dashboard summary
curl http://127.0.0.1:8000/api/v1/dashboard/summary

# Search P1 sites in Maharashtra
curl "http://127.0.0.1:8000/api/v1/sites?state=Maharashtra&tier=P1%20%E2%80%94%20Highest%2010%25&limit=10"

# Site details
curl "http://127.0.0.1:8000/api/v1/sites/INDIA%7CMH%7CNAGPUR%7C12345"

# Trace alerts in Gujarat
curl "http://127.0.0.1:8000/api/v1/alerts/trace?state=Gujarat"
```

---

## 📓 Notebook Pipeline

| Notebook | Phase | Purpose |
|----------|-------|---------|
| `00_environment_check.ipynb` | 0 | Verify dependencies, paths, data access |
| `01_dataset_collection.ipynb` | 1 | Download & extract CGWB state CSVs |
| `02_dataset_audit.ipynb` | 2 | Schema validation, missingness, duplicates |
| `03_data_cleaning_integration.ipynb` | 3 | Standardize, merge, create spatial groups |
| `04_exploratory_analysis.ipynb` | 4 | Distributions, correlations, geographic patterns |
| `05_feature_engineering_target_preparation.ipynb` | 5 | Features, targets, train/test splits |
| `06_multicontaminant_prediction.ipynb` | 6 | Train multi-output regressors (1.8 GB model) |
| `07_temporal_analysis.ipynb` | 7 | Trend detection (Kendall's τ, Theil-Sen) |
| `08_testing_prioritization.ipynb` | 8 | Priority scoring, tiering, action registers |
| `09_model_evaluation.ipynb` | 9 | Cross-validation, error analysis, calibration |
| `10_web_application_deployment.ipynb` | 10 | API testing, frontend integration, deployment prep |

Run sequentially: `jupyter notebook notebooks/00_environment_check.ipynb`

---

## 🌐 Frontend Features

| Feature | Description |
|---------|-------------|
| **Overview Dashboard** | Hero metrics, tier distribution (Recharts), top states, ranked locations |
| **Site Explorer** | Full-text search, state/tier filters, paginated results (12/page), detail panel |
| **Trace Alerts** | Separate register for 8 trace elements, filterable & sortable table |
| **Groundwater Map** | Leaflet + OSM, marker clustering (24K+), AP corrections (241 sites), interactive popups |

---

## 🎯 Priority Scoring Methodology

```
Testing_priority_score = 
  w1 × Chemical_risk_score           # Historical exceedances
+ w2 × Data_uncertainty_score        # Sparse measurements, high variability
+ w3 × (1 - Chemical_coverage_fraction)  # Few parameters tested
+ w4 × Temporal_trend_penalty        # Significant increasing trends
```

**Tiers** (percentile-based):
- **P1 — Highest 10%** → Immediate baseline + targeted testing
- **P2 — Next 15%** → Targeted retesting + overdue parameters
- **P3 — Remaining** → Routine monitoring schedule

Each location receives **8 parameter-specific recommendations** (Baseline / Targeted Retest / Overdue / Routine Due).

---

## 🗺️ Andhra Pradesh Map Correction

241 sites in Andhra Pradesh had coordinate metadata placing them outside state boundaries. Phase 10 applied manual overrides using `reports/map_quality/phase10_andhra_pradesh_map_overrides.csv` — **only for map display**, and the file is read once at startup. Original CGWB metadata is preserved in all API responses and analysis.

---

## ⚙️ Configuration

Key settings in `app/backend/config.py`:

```python
APP_VERSION = "0.1.0"
DATASET_LOCATION_COUNT = _env_int("DATASET_LOCATION_COUNT", 24199)
PARAMETERS_PER_LOCATION = _env_int("PARAMETERS_PER_LOCATION", 8)
ALLOWED_ORIGINS = os.getenv("ALLOWED_ORIGINS", "...").split(",")

# Data paths (resolved from the repository root)
SITE_PRIORITY_PATH = reports/testing_prioritization/phase_8/phase8_site_priority_register.csv
SITE_ACTION_PATH   = reports/testing_prioritization/phase_8/phase8_site_action_register.csv
PARAMETER_ACTION_PATH = reports/testing_prioritization/phase_8/phase8_parameter_action_register.csv
TRACE_ALERT_PATH   = reports/testing_prioritization/phase_8/phase8_sparse_trace_alert_register.csv
MODEL_BUNDLE_PATH  = models/phase_6/phase6_model_bundle.joblib
```

Environment overrides:

| Variable | Default | Purpose |
|---|---|---|
| `DATASET_LOCATION_COUNT` | `24199` | Exact site count asserted at startup |
| `PARAMETERS_PER_LOCATION` | `8` | Parameter rows required per site |
| `ALLOWED_ORIGINS` | `http://localhost:5173,http://127.0.0.1:5173` | Comma-separated CORS origins |

Frontend: Set `VITE_API_BASE_URL` in `.env` for production (default: `http://127.0.0.1:8000` in dev).

---

## ✅ Verification

```bash
.venv/Scripts/python.exe -m pytest tests -q   # Windows
.venv/bin/python -m pytest tests -q          # macOS/Linux
```

The suite starts the real FastAPI app (running the startup data validation), then checks health/readiness, dashboard totals, pagination, 404/422 handling, and the Andhra Pradesh map overrides. It needs the register CSVs under `reports/`.

---

## 🐳 Deployment

Two real deployment files live in the repository now — the snippets that used
to be inline here referenced files (`app/frontend/nginx.conf`, a `models/`
copy) that were never committed.

### Backend container — `Dockerfile` (repo root)

```bash
docker build -t borewell-sentinel .
docker run -p 8000:8000 -e ALLOWED_ORIGINS=https://your-frontend.example borewell-sentinel
```

The API is a container workload, not a serverless function: it parses ~112 MB
of register CSVs at startup (`app/reports/`), which is beyond serverless bundle
limits. `app/Dockerfile` is the same image for hosts whose build context is
`app/` alone.

### Frontend — Vercel (`vercel.json`)

`vercel.json` builds `app/frontend` (`npm ci`, `npm run build`, output
`app/frontend/dist`) and rewrites `/api/*` and `/health` to the API host.
Replace `REPLACE-WITH-YOUR-API-HOST` in both rewrites with your backend's
hostname before deploying — Vercel does not expand environment variables in
rewrites.

Set `ALLOWED_ORIGINS` on the backend to the frontend's origin, and
`VITE_API_BASE_URL` at build time only if the frontend is served from another
host than the API.

Locally the Vite dev server proxies `/api` and `/health` to `127.0.0.1:8000`,
so `npm run dev` in `app/frontend` needs no cross-origin setup.

A `vercel.toml` file was removed: having both it and `vercel.json` made Vercel
reject the project with "multiple configuration files found".

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details. The 1.89 GB model bundle and the CGWB source data are not distributed in this repository; check CGWB's terms before redistributing the data.

---

## 🙏 Acknowledgments

- **Central Ground Water Board (CGWB)** — Open data provider
- **OpenStreetMap contributors** — Map tiles
- **scikit-learn, pandas, FastAPI, React, Leaflet** — Core libraries

---

<p align="center">
  <img src="assets/readme_assets/footer.svg" alt="Footer" width="100%" />
</p>