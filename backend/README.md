# Backend (FastAPI): Real-time Market Intelligence + Portfolio Dashboard

## Quick Start
```bash
cd backend
python -m venv .venv && source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt

# first-time only (download nltk lexicon)
python scripts/bootstrap_nltk.py

# (optional) run scraper to collect tweets using snscrape (no paid API)
python scripts/scrape_and_analyze.py --query "#nifty50 OR #sensex OR #intraday OR #banknifty" --since 1 --limit 600

# start API
uvicorn app.main:app --reload
```
API will be at: http://localhost:8000

## Endpoints
- `GET /api/health` → health check
- `GET /api/posts` → mock latest posts (Home)
- `GET /api/portfolios/returns` → trailing returns table computed from `data/sample_nav.csv`
- `GET /api/portfolios/equity-curve` → equity curve & drawdown series
- `GET /api/sentiment/summary` → aggregated sentiment & signals from last scraping run
- `POST /api/trigger/scrape` → kick off async scrape+analyze job (simple background thread)

## Notes
- Scraper uses **snscrape** (no official API) and stores cleaned tweets in `data/tweets.parquet`.
- Analysis pipeline creates TF-IDF features + simple sentiment (VADER) → saves `data/analysis_summary.json`.
- NAV sample is in `data/sample_nav.csv` (feel free to replace with your Excel export; the code autodetects columns).
