from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pathlib import Path
import pandas as pd, json, threading, subprocess, sys, os
from datetime import datetime

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

app = FastAPI(title="Market Intelligence & Portfolio API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/health")
def health():
    return {"ok": True, "ts": datetime.utcnow().isoformat() + "Z"}

@app.get("/api/posts")
def posts():
    with open(DATA_DIR/"posts.json") as f:
        return json.load(f)

def _load_nav():
    # Autodetect CSV with columns: date, Focused, NIFTY50
    fp = DATA_DIR / "sample_nav.csv"
    df = pd.read_csv(fp, parse_dates=["date"]).sort_values("date")
    return df

@app.get("/api/portfolios/returns")
def trailing_returns():
    df = _load_nav().copy()
    df.set_index("date", inplace=True)
    horizons = {
        "1D": 1, "1W": 5, "1M": 21, "3M": 63, "6M": 126, "1Y": 252, "3Y": 756
    }
    latest = df.iloc[-1]
    out = []
    for name, lookback in horizons.items():
        if len(df) > lookback:
            prev = df.iloc[-lookback]
            ret = (latest/prev - 1.0)*100
            row = {"horizon": name}
            for col in df.columns:
                row[col] = round(float(ret[col]), 2)
            out.append(row)
    return out

@app.get("/api/portfolios/equity-curve")
def equity_curve():
    df = _load_nav().copy()
    # Compute drawdown on Focused for example
    focus = df["Focused"]
    rolling_max = focus.cummax()
    dd = (focus/rolling_max - 1.0)*100.0
    return {
        "dates": df["date"].dt.strftime("%Y-%m-%d").tolist(),
        "focused": df["Focused"].round(2).tolist(),
        "nifty": df["NIFTY50"].round(2).tolist(),
        "drawdown": dd.round(2).tolist()
    }

@app.get("/api/sentiment/summary")
def sentiment_summary():
    fp = DATA_DIR / "analysis_summary.json"
    if not fp.exists():
        return {"n_tweets": 0, "avg_sentiment": 0, "signal_mean": 0, "signal_std": 0, "hashtags_top": {}, "updated_at": None}
    with open(fp) as f:
        return json.load(f)

def run_scrape_job():
    cmd = [sys.executable, str(Path(__file__).resolve().parents[1] / "scripts" / "scrape_and_analyze.py")]
    subprocess.Popen(cmd)

@app.post("/api/trigger/scrape")
def trigger_scrape(background_tasks: BackgroundTasks):
    background_tasks.add_task(run_scrape_job)
    return {"started": True}
