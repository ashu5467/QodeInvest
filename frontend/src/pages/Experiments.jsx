import React, { useEffect, useState } from 'react'

export default function Experiments(){
  const [sent, setSent] = useState(null)
  useEffect(()=>{
    fetch('http://localhost:8000/api/sentiment/summary').then(r=>r.json()).then(setSent)
  },[])

  return (
    <div className="card">
      <h3>Market Sentiment (X/Twitter)</h3>
      {!sent ? <p>Loading...</p> : (
        <div>
          <p><b>Tweets:</b> {sent.n_tweets}</p>
          <p><b>Avg sentiment:</b> {Number(sent.avg_sentiment || 0).toFixed(3)}</p>
          <p><b>Signal mean:</b> {Number(sent.signal_mean || 0).toFixed(3)} &nbsp; <b>σ:</b> {Number(sent.signal_std || 0).toFixed(3)}</p>
          <div>
            <b>Top hashtags</b>
            <ul>
              {sent.hashtags_top ? Object.entries(sent.hashtags_top).map(([k,v]) => (<li key={k}>#{k}: {v}</li>)) : null}
            </ul>
          </div>
          <small>Updated: {sent.updated_at || '-'}</small>
        </div>
      )}
    </div>
  )
}
