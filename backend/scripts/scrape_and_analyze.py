import argparse, json, subprocess, sys, tempfile, os, re, time
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
from nltk.sentiment import SentimentIntensityAnalyzer
import nltk

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
DATA_DIR.mkdir(exist_ok=True, parents=True)

def run_snscrape(query: str, since_days: int = 1, limit: int = 2000):
    since_date = (datetime.utcnow() - timedelta(days=since_days)).date().isoformat()
    cmd = [
        sys.executable, "-m", "snscrape", "--jsonl",
        "--since", since_date,
        "twitter-search", f"{query} lang:en"
    ]
    print("Running:", " ".join(cmd))
    out = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    rows = []
    for i, line in enumerate(iter(out.stdout.readline, '')):
        try:
            j = json.loads(line)
            rows.append({
                "id": j.get("id"),
                "date": j.get("date"),
                "user": j.get("user", {}).get("username"),
                "content": j.get("content"),
                "retweetCount": j.get("retweetCount"),
                "likeCount": j.get("likeCount"),
                "replyCount": j.get("replyCount"),
                "quoteCount": j.get("quoteCount"),
                "hashtags": [t.get("name") for t in (j.get("hashtags") or [])],
                "mentions": [m.get("screenName") for m in (j.get("mentionedUsers") or [])]
            })
            if len(rows) >= limit:
                break
        except Exception:
            continue
    return pd.DataFrame(rows)

def clean_text(s: str) -> str:
    s = re.sub(r"http\S+", "", s or "")
    s = re.sub(r"[^\w\s#@]+", " ", s)
    s = re.sub("\s+", " ", s).strip()
    return s

def analyze(df: pd.DataFrame):
    if df.empty:
        return {}
    df = df.drop_duplicates(subset=["id"]).copy()
    df["content_clean"] = df["content"].apply(clean_text)
    # TF-IDF + SVD for low-dim embeddings
    tfidf = TfidfVectorizer(min_df=3, max_df=0.9, ngram_range=(1,2))
    X = tfidf.fit_transform(df["content_clean"])
    k = min(8, X.shape[1]-1) if X.shape[1] > 1 else 1
    svd = TruncatedSVD(n_components=k)
    emb = svd.fit_transform(X)
    # Sentiment
    nltk.download('vader_lexicon', quiet=True)
    sia = SentimentIntensityAnalyzer()
    sent = df["content_clean"].apply(lambda x: sia.polarity_scores(x)["compound"])
    df["sentiment"] = sent
    df["signal"] = 0.6*sent + 0.4*(emb[:,0] - emb[:,0].mean())/ (emb[:,0].std() + 1e-6)
    # Aggregate
    agg = {
        "n_tweets": int(df.shape[0]),
        "avg_sentiment": float(df["sentiment"].mean()),
        "signal_mean": float(df["signal"].mean()),
        "signal_std": float(df["signal"].std() or 0.0),
        "hashtags_top": (pd.Series(sum(df["hashtags"].tolist(), [])).value_counts().head(10).to_dict() if "hashtags" in df else {}),
        "updated_at": datetime.utcnow().isoformat() + "Z"
    }
    # Save parquet + json
    df.to_parquet(DATA_DIR/"tweets.parquet", index=False)
    with open(DATA_DIR/"analysis_summary.json","w") as f:
        json.dump(agg, f, indent=2)
    return agg

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", default="#nifty50 OR #sensex OR #intraday OR #banknifty")
    ap.add_argument("--since", type=int, default=1, help="days back")
    ap.add_argument("--limit", type=int, default=2000)
    args = ap.parse_args()

    try:
        df = run_snscrape(args.query, args.since, args.limit)
        agg = analyze(df)
        print("\nSaved to data/, summary:", json.dumps(agg, indent=2))
    except Exception as e:
        print("Error:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
