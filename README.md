# Capitalmind Premium Lite — Full-Stack Assignment

This zip includes a **Python FastAPI backend** and a **React (Vite) frontend** that together implement:
- A **dashboard UI** similar to Capitalmind (Home, Portfolios, Experimentals, Account).
- A **market intelligence pipeline** that scrapes X/Twitter without paid APIs (snscrape), cleans data, computes TF‑IDF & sentiment, and exposes aggregated signals.

## How to Run (Two Terminals)
### 1) Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/bootstrap_nltk.py
uvicorn app.main:app --reload
```
API: http://localhost:8000

(optional) Scrape + analyze fresh tweets (no paid API):
```bash
python scripts/scrape_and_analyze.py --query "#nifty50 OR #sensex OR #intraday OR #banknifty" --since 1 --limit 600
```

### 2) Frontend
```bash
cd frontend
npm install
npm run dev
```
Open http://localhost:5173

## Replace with Your Own NAV File (Optional)
Put your Excel/CSV in `backend/data/` with columns like: `date, Focused, NIFTY50`.
The backend autodetects `sample_nav.csv`—rename yours to `sample_nav.csv` or adjust the loader in `app/main.py`.

## Structure
```
market-intel-capitalmind-dashboard/
  backend/
    app/main.py            # FastAPI app & endpoints
    data/                  # tweets.parquet, analysis_summary.json, sample_nav.csv, posts.json
    scripts/               # scrape + analyze, nltk bootstrap
    requirements.txt
  frontend/
    src/                   # React pages + charts
    package.json, vite.config.js, index.html
README.md
```
